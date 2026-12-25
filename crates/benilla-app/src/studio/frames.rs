//! The pictures: drawn into an image of the film's own size, whatever the window's, read back, and
//! piped to `ffmpeg` in order. Nothing is written to disk but the video.

use std::collections::BTreeMap;
use std::io::Write;
use std::path::PathBuf;
use std::process::{Child, Command, Stdio};

use bevy::asset::RenderAssetUsages;
use bevy::camera::{ImageRenderTarget, RenderTarget};
use bevy::prelude::*;
use bevy::render::render_resource::{Extent3d, TextureDimension, TextureFormat, TextureUsages};
use bevy::render::view::screenshot::{Screenshot, ScreenshotCaptured};
use bevy::window::PrimaryWindow;

use super::film::Film;
use super::Format;
use crate::ui_pass::PlayerUiCamera;
use crate::world_backdrop::RenderScale;

pub(super) struct FramesPlugin {
    pub(super) out: PathBuf,
}

/// The image the last camera draws into, and the encoder its pictures go to.
#[derive(Resource)]
struct Reel {
    out: PathBuf,
    target: Option<ImageRenderTarget>,
    encoder: Option<Child>,
    /// Pictures read back ahead of their turn.
    waiting: BTreeMap<u32, Vec<u8>>,
    asked: u32,
    written: u32,
    failed: bool,
}

/// Which picture a screenshot is of.
#[derive(Component)]
struct Picture(u32);

impl Plugin for FramesPlugin {
    fn build(&self, app: &mut App) {
        app.insert_resource(Reel {
            out: self.out.clone(),
            target: None,
            encoder: None,
            waiting: BTreeMap::new(),
            asked: 0,
            written: 0,
            failed: false,
        })
        .add_systems(Update, fit_target)
        .add_systems(
            Update,
            (shoot, wrap)
                .chain()
                .after(benilla_world::schedule::WorldStage::Present),
        )
        .add_observer(collect);
    }
}

/// Point the camera that writes the final picture at an image of the film's size, and have the
/// world drawn at that size too.
fn fit_target(
    format: Res<Format>,
    film: Res<Film>,
    mut exit: MessageWriter<AppExit>,
    mut reel: ResMut<Reel>,
    mut images: ResMut<Assets<Image>>,
    mut windows: Query<&mut Window, With<PrimaryWindow>>,
    mut scale: ResMut<RenderScale>,
    mut cameras: Query<&mut RenderTarget, With<PlayerUiCamera>>,
) {
    let Ok(mut window) = windows.single_mut() else {
        return;
    };
    if window.resizable {
        window.resizable = false;
        window.enabled_buttons.maximize = false;
    }
    let wanted = format.width as f32 / window.physical_width().max(1) as f32;
    if scale.0 != wanted {
        scale.0 = wanted;
    }
    // The world is drawn for the window's shape, so a window of another one would squash the picture.
    let height = window.physical_height() as f32 * wanted;
    if film.picture.is_some() && (height / format.height as f32 - 1.0).abs() > 0.02 {
        error!(
            "studio: the window is {}x{}, not the picture's shape; the film would be squashed",
            window.physical_width(),
            window.physical_height()
        );
        exit.write(AppExit::error());
    }
    let size = Extent3d {
        width: format.width,
        height: format.height,
        depth_or_array_layers: 1,
    };
    let target = reel.target.get_or_insert_with(|| {
        let mut image = Image::new_uninit(
            size,
            TextureDimension::D2,
            TextureFormat::Rgba8UnormSrgb,
            RenderAssetUsages::RENDER_WORLD,
        );
        image.texture_descriptor.usage = TextureUsages::RENDER_ATTACHMENT | TextureUsages::COPY_SRC;
        ImageRenderTarget {
            handle: images.add(image),
            scale_factor: 1.0,
        }
    });
    target.scale_factor = format.width as f32 / window.width().max(1.0);
    for mut at in &mut cameras {
        if !matches!(&*at, RenderTarget::Image(t) if t == target) {
            *at = RenderTarget::Image(target.clone());
        }
    }
}

/// Ask for the picture this frame draws.
fn shoot(mut commands: Commands, film: Res<Film>, mut reel: ResMut<Reel>) {
    let (Some(picture), Some(target)) = (film.picture, reel.target.clone()) else {
        return;
    };
    commands.spawn((Screenshot(RenderTarget::Image(target)), Picture(picture)));
    reel.asked += 1;
}

/// A picture came back from the graphics card: write it, and any that waited for it.
fn collect(
    shot: On<ScreenshotCaptured>,
    pictures: Query<&Picture>,
    format: Res<Format>,
    mut reel: ResMut<Reel>,
) {
    let Ok(picture) = pictures.get(shot.entity) else {
        return;
    };
    let Some(data) = shot.image.data.clone() else {
        return;
    };
    let reel = &mut *reel;
    reel.waiting.insert(picture.0, data);
    while let Some(data) = reel.waiting.remove(&reel.written) {
        if let Err(e) = write(reel, *format, &data) {
            error!("studio: the encoder stopped: {e}");
            reel.failed = true;
        }
        reel.written += 1;
    }
}

fn write(reel: &mut Reel, format: Format, data: &[u8]) -> std::io::Result<()> {
    if reel.failed {
        return Ok(());
    }
    if reel.encoder.is_none() {
        reel.encoder = Some(encoder(&reel.out, format)?);
    }
    let pipe = reel.encoder.as_mut().and_then(|e| e.stdin.as_mut());
    pipe.expect("spawned with a pipe").write_all(data)
}

/// `ffmpeg`, taking raw pictures and writing H.264 with the colours tagged, so a player shows the
/// ones the game drew.
fn encoder(out: &std::path::Path, format: Format) -> std::io::Result<Child> {
    let size = format!("{}x{}", format.width, format.height);
    let fps = format.fps.to_string();
    Command::new("ffmpeg")
        .args(["-hide_banner", "-loglevel", "error", "-y"])
        .args([
            "-f", "rawvideo", "-pix_fmt", "rgba", "-s", &size, "-r", &fps,
        ])
        .args(["-i", "-"])
        .args(["-vf", "scale=out_color_matrix=bt709:out_range=tv"])
        .args(["-c:v", "libx264", "-preset", "medium", "-crf", "16"])
        .args(["-pix_fmt", "yuv420p", "-colorspace", "bt709"])
        .args(["-color_primaries", "bt709", "-color_trc", "bt709"])
        .args(["-movflags", "+faststart"])
        .arg(out)
        .stdin(Stdio::piped())
        .spawn()
}

/// Close the video and the app once every picture is in.
fn wrap(film: Res<Film>, mut reel: ResMut<Reel>, mut exit: MessageWriter<AppExit>) {
    if !(film.done() && reel.written == reel.asked) && !reel.failed {
        return;
    }
    let ended = reel.encoder.take().map(|mut encoder| {
        drop(encoder.stdin.take());
        encoder.wait()
    });
    match ended {
        Some(Ok(status)) if status.success() && !reel.failed => {
            info!(
                "studio: {} pictures in {}",
                reel.written,
                reel.out.display()
            );
            exit.write(AppExit::Success);
        }
        None if !reel.failed && reel.asked > 0 => {}
        ended => {
            error!("studio: no video ({ended:?})");
            exit.write(AppExit::error());
        }
    }
}
