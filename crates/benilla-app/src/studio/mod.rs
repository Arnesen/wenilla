//! The studio: films a take (`wenilla_take`), a recorded world session, with a scripted camera and
//! no server. Compiled in by the `studio` feature only, and added by a launcher through
//! [`crate::run_with`]; the game itself never knows it is being filmed.
//!
//! The recording character is the camera. It is left out of the world, the interface is never
//! loaded, and every clock the world runs on is the film's: each frame is worth `1 / fps` seconds
//! however long it took to draw.
//!
//! - [`replay`]: the take, fed into the net drain where the socket's thread would.
//! - [`film`]: the clock, from an empty world to the last frame, and the camera.
//! - [`direct`]: what the shot has the actors do, and its lights.
//! - `guest`: whom the shot brings along from another take, or from the game's models alone.
//! - `frames`: the finished pictures, sent to an encoder. Desktop only; nothing else here is.

mod direct;
mod film;
#[cfg(not(target_arch = "wasm32"))]
mod frames;
mod guest;
mod replay;

use bevy::prelude::*;
use wenilla_take::{Shot, Take};

/// The picture's size in pixels, and its frames per second.
#[derive(Debug, Clone, Copy, PartialEq, Eq, Resource)]
pub struct Format {
    pub width: u32,
    pub height: u32,
    pub fps: u32,
}

/// Films one shot of one take, then ends the app.
pub struct StudioPlugin {
    pub take: Take,
    pub shot: Shot,
    pub format: Format,
    /// The video to write. A failed encode ends the app with an error.
    #[cfg(not(target_arch = "wasm32"))]
    pub out: std::path::PathBuf,
    /// The world's time of day, in minutes after midnight; the take's own when `None`.
    pub minute: Option<u32>,
}

impl Plugin for StudioPlugin {
    fn build(&self, app: &mut App) {
        // Nobody plays: the controls, the camera shake and the interface stand down.
        app.insert_resource(crate::run_mode::CaptureMode)
            .insert_resource(self.format);
        film::build(app, self);
        #[cfg(not(target_arch = "wasm32"))]
        app.add_plugins(frames::FramesPlugin {
            out: self.out.clone(),
        });
    }
}
