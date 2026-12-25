//! A shot: the seconds of a take to film and the camera's path through them, as TOML.
//!
//! ```toml
//! from = 41.2            # seconds into the take, or after `mark` when one is named
//! mark = "pull"
//! seconds = 10.0
//! speed = 0.5            # how fast the scene runs; the shot stays `seconds` long. 1 when left out
//! backdrop = [0.1, 0.0, 0.0] # drawn in place of the sky: in a cave, where rooms far off are not
//! hide = ["Molten Giant"] # characters, or all creatures of a name, that stand in the way
//!
//! [[key]]                # at least one; the camera passes through each on a smooth curve
//! at = 0.0               # seconds into the shot
//! around = "Magmadar"    # the unit to frame, by name; leave out for a fixed point
//! look = [0.0, 0.0, 2.0] # what to look at: an offset from the unit, or a world point
//! distance = 18.0        # yards from there
//! angle = 200.0          # degrees around it, in world directions (0 = north, 90 = west)
//! height = 3.0           # yards above it
//! fov = 45.0             # vertical field of view, degrees
//! ```

use std::path::Path;

use anyhow::{bail, Context, Result};
use serde::{Deserialize, Serialize};

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Shot {
    #[serde(default)]
    pub from: f64,
    #[serde(default)]
    pub mark: Option<String>,
    pub seconds: f64,
    #[serde(default = "full_speed")]
    pub speed: f64,
    #[serde(default)]
    pub backdrop: Option<[f32; 3]>,
    #[serde(default)]
    pub hide: Vec<String>,
    pub key: Vec<Key>,
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Key {
    pub at: f64,
    #[serde(default)]
    pub around: Option<String>,
    pub look: [f32; 3],
    pub distance: f32,
    pub angle: f32,
    pub height: f32,
    #[serde(default = "default_fov")]
    pub fov: f32,
}

fn full_speed() -> f64 {
    1.0
}

fn default_fov() -> f32 {
    45.0
}

/// The camera at one instant, in the game's coordinates (x north, y west, z up; yards).
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Pose {
    pub eye: [f32; 3],
    pub look: [f32; 3],
    /// Vertical, degrees.
    pub fov: f32,
}

impl Shot {
    pub fn open(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading the shot {}", path.display()))?;
        Self::parse(&text).with_context(|| format!("{}", path.display()))
    }

    pub fn parse(text: &str) -> Result<Self> {
        let shot: Self = toml::from_str(text)?;
        if !(shot.seconds > 0.0 && shot.seconds.is_finite()) {
            bail!("`seconds` must be above zero");
        }
        if !(0.05..=5.0).contains(&shot.speed) {
            bail!("`speed` is from 0.05 to 5; got {}", shot.speed);
        }
        if shot.key.is_empty() {
            bail!("a shot needs at least one [[key]]");
        }
        if shot.key.windows(2).any(|w| w[1].at <= w[0].at) {
            bail!("each [[key]] must come later than the one before it");
        }
        for k in &shot.key {
            if !(1.0..=150.0).contains(&k.fov) {
                bail!("`fov` is in degrees, from 1 to 150; got {}", k.fov);
            }
            if k.distance <= 0.0 && k.height == 0.0 {
                bail!("the camera cannot stand on the point it looks at");
            }
        }
        Ok(shot)
    }

    /// Every unit the shot frames, once each.
    pub fn subjects(&self) -> Vec<&str> {
        let mut out: Vec<&str> = Vec::new();
        for name in self.key.iter().filter_map(|k| k.around.as_deref()) {
            if !out.contains(&name) {
                out.push(name);
            }
        }
        out
    }

    /// The camera `t` seconds into the shot. `subject` answers where a named unit stands now;
    /// `None` when one it needs is not there.
    ///
    /// The path runs through what each key means at this instant, not through where its unit stood
    /// when the key was written, so a moving subject stays framed. Angles interpolate as numbers:
    /// 350 to 370 is a small turn, 350 to 10 most of a circle the other way.
    pub fn pose(&self, t: f64, subject: impl Fn(&str) -> Option<[f32; 3]>) -> Option<Pose> {
        let i = self.key.iter().rposition(|k| k.at <= t).unwrap_or(0);
        let j = (i + 1).min(self.key.len() - 1);
        let u = if i == j {
            0.0
        } else {
            let (a, b) = (self.key[i].at, self.key[j].at);
            (((t - a) / (b - a)).clamp(0.0, 1.0)) as f32
        };
        let around = [i.saturating_sub(1), i, j, (j + 1).min(self.key.len() - 1)];
        let mut p = [[0.0f32; 7]; 4];
        for (row, &k) in p.iter_mut().zip(&around) {
            let key = &self.key[k];
            let base = match key.around.as_deref() {
                Some(name) => subject(name)?,
                None => [0.0; 3],
            };
            *row = [
                base[0] + key.look[0],
                base[1] + key.look[1],
                base[2] + key.look[2],
                key.distance,
                key.angle,
                key.height,
                key.fov,
            ];
        }
        let times = around.map(|k| self.key[k].at as f32);
        let v: [f32; 7] =
            std::array::from_fn(|c| hermite([p[0][c], p[1][c], p[2][c], p[3][c]], times, u));
        let (sin, cos) = v[4].to_radians().sin_cos();
        let look = [v[0], v[1], v[2]];
        Some(Pose {
            eye: [look[0] + v[3] * cos, look[1] + v[3] * sin, look[2] + v[5]],
            look,
            fov: v[6].clamp(1.0, 150.0),
        })
    }
}

/// A cubic through `p[1]` and `p[2]` at `u` of the way, its slope at each the one between its
/// neighbours (Catmull-Rom over uneven times). At a path's ends the neighbour repeats and the slope
/// is zero, so a camera move eases in and out.
fn hermite(p: [f32; 4], t: [f32; 4], u: f32) -> f32 {
    let span = t[2] - t[1];
    if span <= 0.0 {
        return p[1];
    }
    let slope = |a: usize, b: usize, c: usize| {
        if a == b || b == c || t[a] == t[b] || t[b] == t[c] {
            0.0
        } else {
            (p[c] - p[a]) / (t[c] - t[a]) * span
        }
    };
    let (m1, m2) = (slope(0, 1, 2), slope(1, 2, 3));
    let (u2, u3) = (u * u, u * u * u);
    (2.0 * u3 - 3.0 * u2 + 1.0) * p[1]
        + (u3 - 2.0 * u2 + u) * m1
        + (3.0 * u2 - 2.0 * u3) * p[2]
        + (u3 - u2) * m2
}

#[cfg(test)]
mod tests {
    use super::*;

    const TWO: &str = r#"
        mark = "pull"
        seconds = 4.0
        [[key]]
        at = 0.0
        around = "Hound"
        look = [0.0, 0.0, 2.0]
        distance = 10.0
        angle = 0.0
        height = 3.0
        [[key]]
        at = 4.0
        around = "Hound"
        look = [0.0, 0.0, 2.0]
        distance = 20.0
        angle = 90.0
        height = 3.0
        fov = 30.0
    "#;

    fn close(a: [f32; 3], b: [f32; 3]) {
        for i in 0..3 {
            assert!((a[i] - b[i]).abs() < 1e-3, "{a:?} is not {b:?}");
        }
    }

    #[test]
    fn the_camera_starts_and_ends_on_its_keys() {
        let shot = Shot::parse(TWO).unwrap();
        let hound = |_: &str| Some([100.0, 50.0, 0.0]);
        let first = shot.pose(0.0, hound).unwrap();
        close(first.look, [100.0, 50.0, 2.0]);
        close(first.eye, [110.0, 50.0, 5.0]);
        assert_eq!(first.fov, 45.0);
        for t in [4.0, 9.0] {
            let last = shot.pose(t, hound).unwrap();
            close(last.eye, [100.0, 70.0, 5.0]);
            assert!((last.fov - 30.0).abs() < 1e-3);
        }
    }

    #[test]
    fn a_moving_subject_carries_the_camera_with_it() {
        let shot = Shot::parse(TWO).unwrap();
        let at = |x: f32| shot.pose(2.0, |_| Some([x, 0.0, 0.0])).unwrap();
        let (a, b) = (at(0.0), at(5.0));
        close([a.eye[0] + 5.0, a.eye[1], a.eye[2]], b.eye);
        close([a.look[0] + 5.0, a.look[1], a.look[2]], b.look);
    }

    #[test]
    fn a_missing_subject_is_no_pose() {
        let shot = Shot::parse(TWO).unwrap();
        assert_eq!(shot.pose(1.0, |_| None), None);
        assert_eq!(shot.subjects(), ["Hound"]);
    }

    /// The path has no jump at a key between two others, in place or in speed.
    #[test]
    fn a_middle_key_is_passed_smoothly() {
        let mut shot = Shot::parse(TWO).unwrap();
        let mut mid = shot.key[0].clone();
        mid.at = 1.0;
        mid.distance = 14.0;
        shot.key.insert(1, mid);
        let d = |t: f64| shot.pose(t, |_| Some([0.0; 3])).unwrap().fov;
        let x = |t: f64| shot.pose(t, |_| Some([0.0; 3])).unwrap().eye;
        let e = 1e-3;
        // The camera moves about 5 yards a second here, so "no jump" is measured over far less.
        let instant = 1e-5;
        close(x(1.0 - instant), x(1.0 + instant));
        let speed = |a: f64, b: f64| (x(b)[1] - x(a)[1]) / (b - a) as f32;
        let (before, after) = (speed(1.0 - 2.0 * e, 1.0 - e), speed(1.0 + e, 1.0 + 2.0 * e));
        assert!((before - after).abs() < 0.2, "{before} then {after}");
        assert!(d(1.0) <= 45.001);
    }

    #[test]
    fn a_shot_that_cannot_be_filmed_is_refused() {
        for (from, to) in [
            ("seconds = 4.0", "seconds = 0.0"),
            ("seconds = 4.0", "seconds = 4.0\nspeed = 0.0"),
            ("at = 4.0", "at = 0.0"),
            ("fov = 30.0", "fov = 0.0"),
            ("fov = 30.0", "zoom = 2.0"),
        ] {
            let text = TWO.replace(from, to);
            assert_ne!(text, TWO);
            assert!(Shot::parse(&text).is_err(), "{to} was accepted");
        }
        assert!(Shot::parse("seconds = 1.0\nkey = []").is_err());
    }
}
