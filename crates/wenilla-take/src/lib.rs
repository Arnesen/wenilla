//! The studio's file formats, shared by the director that records (`wenilla-studio`) and the client
//! that films (`benilla-app`'s `studio` feature), with no game or engine dependency.
//!
//! - [`take`]: a recorded world session, every server packet with the time it arrived.
//! - [`shot`]: which seconds of a take to film, and the camera's path through them.

pub mod shot;
pub mod take;

pub use shot::{Key, Pose, Shot};
pub use take::{Entry, Header, Take, TakeWriter};
