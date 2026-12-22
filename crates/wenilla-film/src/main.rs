//! `wenilla-film`: films a shot of a recorded take.
//!
//! ```text
//! WOW_DATA=/path/to/WoW/Data wenilla-film scene.take shot.toml out.mp4
//! ```
//!
//! No server runs and nothing is sent anywhere. It needs the 1.12.1 game data, `ffmpeg` on the
//! path, and a graphics card.

use std::path::PathBuf;

use anyhow::{Context, Result};
use benilla_app::studio::{Format, StudioPlugin};
use benilla_app::BuildId;
use clap::Parser;
use wenilla_take::{Shot, Take};

#[cfg(not(debug_assertions))]
#[global_allocator]
static ALLOC: mimalloc::MiMalloc = mimalloc::MiMalloc;

#[derive(Parser)]
#[command(about = "Film a shot of a recorded take")]
struct Args {
    take: PathBuf,
    shot: PathBuf,
    /// The video to write; an existing one is replaced.
    out: PathBuf,
    /// The picture's size in pixels.
    #[arg(long, default_value = "1080x1920", value_parser = size)]
    size: (u32, u32),
    #[arg(long, default_value_t = 60, value_parser = clap::value_parser!(u32).range(1..=240))]
    fps: u32,
    /// The time of day as minutes after midnight, in place of the take's.
    #[arg(long, value_parser = clap::value_parser!(u32).range(0..1440))]
    minute: Option<u32>,
}

fn size(text: &str) -> Result<(u32, u32), String> {
    let (w, h) = text.split_once('x').ok_or("write it as WIDTHxHEIGHT")?;
    let axis = |v: &str| match v.parse::<u32>() {
        // H.264 halves the colour in both directions, so both must be even.
        Ok(n) if (64..=4096).contains(&n) && n % 2 == 0 => Ok(n),
        _ => Err(format!("`{v}` must be an even number from 64 to 4096")),
    };
    Ok((axis(w)?, axis(h)?))
}

/// A window of the picture's shape, a quarter of its size when that is wide and high enough: under
/// about 200 points Windows widens one by itself, and the world would be drawn for the wrong shape.
fn window(width: u32, height: u32) -> String {
    const LEAST: f32 = 270.0;
    let (w, h) = (width as f32, height as f32);
    let by = (LEAST / w.min(h)).max(0.25);
    format!("{}x{}", (w * by).round(), (h * by).round())
}

fn main() -> Result<std::process::ExitCode> {
    let args = Args::parse();
    let take = Take::open(&args.take)?;
    let shot = Shot::open(&args.shot)?;
    // Relative paths are the caller's: the client works from its own folder.
    let out = std::path::absolute(&args.out).context("the video's path")?;
    let (width, height) = args.size;

    // What the client reads from its environment while it builds. A film makes no sound, opens a
    // small window of the picture's shape, grows no random grass and animates everyone at any
    // distance. Nothing else runs in this process yet, so the environment is ours to set.
    for (key, value) in [
        ("WOW_NOSOUND", "1".to_string()),
        ("WOW_NOVSYNC", "1".to_string()),
        ("WOW_UNATTENDED", "1".to_string()),
        ("WOW_CLUTTER_DENSITY", "0".to_string()),
        ("WOW_NO_ANIM_LOD", "1".to_string()),
        ("WOW_WIN", window(width, height)),
    ] {
        if std::env::var_os(key).is_none() {
            std::env::set_var(key, value);
        }
    }
    let build = BuildId {
        version: env!("CARGO_PKG_VERSION"),
        describe: env!("BENILLA_GIT_DESCRIBE"),
        sha: env!("BENILLA_GIT_SHA"),
        short: env!("BENILLA_GIT_SHORT"),
        date: env!("BENILLA_GIT_DATE"),
        profile: env!("BENILLA_PROFILE"),
        project_dir: env!("BENILLA_PROJECT_DIR"),
        ..Default::default()
    };
    let exit = benilla_app::run_with(build, |app| {
        app.add_plugins(StudioPlugin {
            take,
            shot,
            format: Format {
                width,
                height,
                fps: args.fps,
            },
            out,
            minute: args.minute,
        });
    });
    Ok(match exit {
        benilla_app::AppExit::Success => std::process::ExitCode::SUCCESS,
        benilla_app::AppExit::Error(code) => std::process::ExitCode::from(code.get()),
    })
}

#[cfg(test)]
mod tests {
    use super::window;

    #[test]
    fn the_window_keeps_the_pictures_shape_and_never_gets_too_small() {
        assert_eq!(window(1080, 1920), "270x480");
        assert_eq!(window(540, 960), "270x480");
        assert_eq!(window(1920, 1080), "480x270");
        assert_eq!(window(4096, 4096), "1024x1024");
    }
}
