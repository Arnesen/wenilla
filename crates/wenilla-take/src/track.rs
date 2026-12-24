//! A track: where the camera and the units a shot watches were in every picture of a film, so that
//! something can be drawn over the film and stay where it belongs in the world.

use std::path::Path;

use anyhow::{Context, Result};
use serde::{Deserialize, Serialize};

/// Nearer than this many yards in front of the eye, nothing is drawn.
const NEAR: f32 = 0.3;

#[derive(Debug, Clone, Default, PartialEq, Deserialize, Serialize)]
pub struct Track {
    /// The units watched, in the order of [`Frame::places`].
    pub names: Vec<String>,
    pub frames: Vec<Frame>,
}

/// One picture, in the game's coordinates.
#[derive(Debug, Clone, Default, PartialEq, Deserialize, Serialize)]
pub struct Frame {
    pub eye: [f32; 3],
    /// Unit vectors.
    pub ahead: [f32; 3],
    pub right: [f32; 3],
    pub up: [f32; 3],
    /// Vertical, degrees.
    pub fov: f32,
    /// Feet, and the way each faces in degrees; nothing for a unit out of view.
    pub places: Vec<Option<[f32; 4]>>,
}

impl Track {
    pub fn open(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading the track {}", path.display()))?;
        serde_json::from_str(&text).with_context(|| format!("{}", path.display()))
    }

    pub fn save(&self, path: &Path) -> Result<()> {
        std::fs::write(path, serde_json::to_string(self)?)
            .with_context(|| format!("writing the track {}", path.display()))
    }

    /// Where a unit is in a picture.
    pub fn place(&self, frame: usize, name: &str) -> Option<[f32; 4]> {
        let i = self.names.iter().position(|n| n == name)?;
        *self.frames.get(frame)?.places.get(i)?
    }
}

impl Frame {
    /// A point as the eye has it: to its right, above it and ahead of it, yards.
    fn seen(&self, p: [f32; 3]) -> [f32; 3] {
        let d: [f32; 3] = std::array::from_fn(|i| p[i] - self.eye[i]);
        [self.right, self.up, self.ahead].map(|a| (0..3).map(|i| a[i] * d[i]).sum())
    }

    /// Where on a picture of `size` a point eye coordinates name is.
    fn on(&self, [x, y, z]: [f32; 3], size: [f32; 2]) -> [f32; 2] {
        let scale = size[1] / 2.0 / (self.fov.to_radians() / 2.0).tan() / z;
        [size[0] / 2.0 + x * scale, size[1] / 2.0 - y * scale]
    }

    /// Where a point of the world is on a picture of `size`; nothing when it is behind the camera.
    pub fn point(&self, p: [f32; 3], size: [f32; 2]) -> Option<[f32; 2]> {
        let e = self.seen(p);
        (e[2] >= NEAR).then(|| self.on(e, size))
    }

    /// A flat shape on a picture of `size`, cut off where it passes the camera.
    pub fn shape(&self, corners: &[[f32; 3]], size: [f32; 2]) -> Vec<[f32; 2]> {
        let seen: Vec<[f32; 3]> = corners.iter().map(|&c| self.seen(c)).collect();
        let mut out = Vec::new();
        for (i, &b) in seen.iter().enumerate() {
            let a = seen[(i + seen.len() - 1) % seen.len()];
            if (a[2] >= NEAR) != (b[2] >= NEAR) {
                let u = (NEAR - a[2]) / (b[2] - a[2]);
                let mut c: [f32; 3] = std::array::from_fn(|k| a[k] + (b[k] - a[k]) * u);
                c[2] = NEAR;
                out.push(self.on(c, size));
            }
            if b[2] >= NEAR {
                out.push(self.on(b, size));
            }
        }
        out
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// At the origin, looking north; 90 degrees from the picture's top to its bottom.
    fn frame() -> Frame {
        Frame {
            eye: [0.0; 3],
            ahead: [1.0, 0.0, 0.0],
            right: [0.0, -1.0, 0.0],
            up: [0.0, 0.0, 1.0],
            fov: 90.0,
            places: vec![Some([10.0, 0.0, 0.0, 90.0])],
        }
    }

    const SIZE: [f32; 2] = [1080.0, 1920.0];

    #[test]
    fn a_point_lands_where_the_camera_saw_it() {
        let f = frame();
        let near = |a: Option<[f32; 2]>, b: [f32; 2]| {
            let a = a.unwrap();
            assert!(
                (a[0] - b[0]).abs() < 0.01 && (a[1] - b[1]).abs() < 0.01,
                "{a:?}"
            );
        };
        near(f.point([10.0, 0.0, 0.0], SIZE), [540.0, 960.0]);
        // Five yards west and ten up, ten ahead: left of the middle, and at the top edge.
        near(f.point([10.0, 5.0, 10.0], SIZE), [60.0, 0.0]);
        assert_eq!(f.point([-1.0, 0.0, 0.0], SIZE), None);
    }

    #[test]
    fn a_shape_the_camera_stands_in_is_cut_off_and_not_turned_inside_out() {
        let f = frame();
        let square = [[-5.0, 5.0], [5.0, 5.0], [5.0, -5.0], [-5.0, -5.0]];
        let seen = f.shape(&square.map(|[x, y]| [x, y, -1.0]), SIZE);
        assert_eq!(seen.len(), 4);
        assert!(
            seen.iter().all(|p| p[1] > 960.0),
            "below the horizon: {seen:?}"
        );
        assert!(f.shape(&[[-1.0, 0.0, 0.0]; 3], SIZE).is_empty());
    }

    #[test]
    fn a_track_reads_back_the_same() {
        let t = Track {
            names: vec!["Ada".into()],
            frames: vec![frame()],
        };
        let again: Track = serde_json::from_str(&serde_json::to_string(&t).unwrap()).unwrap();
        assert_eq!(again, t);
        assert_eq!(t.place(0, "Ada"), Some([10.0, 0.0, 0.0, 90.0]));
        assert_eq!((t.place(1, "Ada"), t.place(0, "Bo")), (None, None));
    }
}
