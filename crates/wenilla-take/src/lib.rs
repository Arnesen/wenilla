//! The studio's file formats, shared by the director that records (`wenilla-studio`) and the client
//! that films (`benilla-app`'s `studio` feature), with no game or engine dependency.
//!
//! - [`take`]: a recorded world session, every server packet with the time it arrived.
//! - [`shot`]: which seconds of a take to film, and the camera's path through them.
//! - [`track`]: where everything was in each picture of the film, for what is drawn over it.

pub mod shot;
pub mod take;
pub mod track;

pub use shot::{
    bearing, Act, Gait, Gaze, Guest, Key, Light, Place, Pose, Route, Shot, Talk, MOUTHS_PER_SECOND,
};
pub use take::{Entry, Header, Take, TakeWriter};
pub use track::{Frame, Track};
