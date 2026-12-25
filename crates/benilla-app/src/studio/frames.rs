//! The pictures: drawn into an image of the film's own size, whatever the window's, read back, and
//! piped to `ffmpeg` in order. Nothing is written to disk but the video.
//!
//! A picture of several samples is their mean, taken in light and not in the numbers a screen
//! stores, and with the brightest parts weighed up: a spark drawn at the screen's limit was far
//! brighter than that, and its blur should glow.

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
    waiting: BTreeMap<u32, Exposure>,
    /// The light of each stored number.
    light: Vec<f32>,
    /// Pictures asked for.
    asked: u32,
    written: u32,
    failed: bool,
}

/// Which picture a screenshot is of.
#[derive(Component)]
struct Picture(u32);

/// A picture while its samples come in: their summed light, red, green and blue in turn.
struct Exposure {
    sum: Vec<f32>,
    samples: u32,
}

/// How much brighter than the screen's white its white was: `light / (1 - GLARE * light)`.
const GLARE: f32 = 0.75;

/// The light of each number an 8-bit sRGB channel holds.
fn light_table() -> Vec<f32> {
    (0..=255u8)
        .map(|b| {
            let g = f32::from(b) / 255.0;
            let l = if g <= 0.04045 {
                g / 12.92
            } else {
                ((g + 0.055) / 1.055).powf(2.4)
            };
            l / (1.0 - GLARE * l)
        })
        .collect()
}

/// The 16-bit sRGB number of a mean light.
fn number(light: f32) -> u16 {
    let l = light / (1.0 + GLARE * light);
    let g = if l <= 0.003_130_8 {
        l * 12.92
    } else {
        1.055 * l.powf(1.0 / 2.4) - 0.055
    };
    (g * 65535.0).round().clamp(0.0, 65535.0) as u16
}

/// How many threads share a picture's rows.
const HANDS: usize = 6;

impl Exposure {
    fn new(format: Format) -> Self {
        Self {
            sum: vec![0.0; format.width as usize * format.height as usize * 3],
            samples: 0,
        }
    }

    fn add(&mut self, data: &[u8], light: &[f32]) {
        self.samples += 1;
        let part = (self.sum.len() / 3).div_ceil(HANDS).max(1);
        std::thread::scope(|s| {
            for (sum, data) in self.sum.chunks_mut(part * 3).zip(data.chunks(part * 4)) {
                s.spawn(move || {
                    for (sum, px) in sum.chunks_exact_mut(3).zip(data.chunks_exact(4)) {
                        for c in 0..3 {
                            sum[c] += light[usize::from(px[c])];
                        }
                    }
                });
            }
        });
    }

    /// The mean as `rgb48le`.
    fn develop(&self) -> Vec<u8> {
        let mut out = vec![0u8; self.sum.len() * 2];
        let part = (self.sum.len() / 3).div_ceil(HANDS).max(1) * 3;
        let each = 1.0 / self.samples.max(1) as f32;
        std::thread::scope(|s| {
            for (out, sum) in out.chunks_mut(part * 2).zip(self.sum.chunks(part)) {
                s.spawn(move || {
                    for (out, sum) in out.chunks_exact_mut(2).zip(sum) {
                        out.copy_from_slice(&number(sum * each).to_le_bytes());
                    }
                });
            }
        });
        out
    }
}

impl Plugin for FramesPlugin {
    fn build(&self, app: &mut App) {
        app.insert_resource(Reel {
            out: self.out.clone(),
            target: None,
            encoder: None,
            waiting: BTreeMap::new(),
            light: light_table(),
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
    let (Some((picture, sample)), Some(target)) = (film.picture, reel.target.clone()) else {
        return;
    };
    commands.spawn((Screenshot(RenderTarget::Image(target)), Picture(picture)));
    if sample == 0 {
        reel.asked += 1;
    }
}

/// A sample came back from the graphics card: add it to its picture, and write that when it was
/// the last, with any that waited for it.
fn collect(
    shot: On<ScreenshotCaptured>,
    pictures: Query<&Picture>,
    format: Res<Format>,
    film: Res<Film>,
    mut reel: ResMut<Reel>,
) {
    let Ok(picture) = pictures.get(shot.entity) else {
        return;
    };
    let Some(data) = shot.image.data.as_deref() else {
        return;
    };
    let reel = &mut *reel;
    reel.waiting
        .entry(picture.0)
        .or_insert_with(|| Exposure::new(*format))
        .add(data, &reel.light);
    let samples = film.shot().samples;
    while let Some(whole) = reel
        .waiting
        .first_entry()
        .filter(|e| *e.key() == reel.written && e.get().samples == samples)
    {
        let data = whole.remove().develop();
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
            "-f", "rawvideo", "-pix_fmt", "rgb48le", "-s", &size, "-r", &fps,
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
            if let Err(e) = film.track.save(&reel.out.with_extension("track")) {
                error!("studio: {e:#}");
                exit.write(AppExit::error());
                return;
            }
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

#[cfg(test)]
mod tests {
    use super::*;

    const TWO: Format = Format {
        width: 2,
        height: 1,
        fps: 24,
    };

    fn developed(samples: &[[u8; 8]]) -> Vec<u16> {
        let light = light_table();
        let mut e = Exposure::new(TWO);
        for s in samples {
            e.add(s, &light);
        }
        let out = e.develop();
        out.chunks(2)
            .map(|b| u16::from_le_bytes([b[0], b[1]]))
            .collect()
    }

    /// 257 takes an 8-bit number to the same brightness in 16 bits.
    #[test]
    fn a_still_picture_comes_out_as_it_went_in() {
        let px = [0, 1, 100, 255, 200, 254, 255, 255];
        let out = developed(&[px; 5]);
        for (a, b) in out.iter().zip([0u8, 1, 100, 200, 254, 255]) {
            assert!(a.abs_diff(u16::from(b) * 257) <= 2, "{out:?}");
        }
    }

    #[test]
    fn a_spark_seen_part_of_the_time_still_glows() {
        let mut lit = [[0u8; 8]; 4];
        lit[0][0] = 255;
        lit[0][4] = 100;
        let out = developed(&lit);
        // The spark keeps over two thirds of its number; a dim thing fades to its share of light.
        assert!(out[0] > 45_000, "{out:?}");
        assert!(out[3] < 60 * 257, "{out:?}");
    }
}
