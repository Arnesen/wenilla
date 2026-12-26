//! A shot: the seconds of a take to film and the camera's path through them, as TOML.
//!
//! ```toml
//! from = 41.2            # seconds into the take, or after `mark` when one is named
//! mark = "pull"
//! seconds = 10.0
//! speed = 0.5            # how fast the scene runs; the shot stays `seconds` long. 1 when left out
//! backdrop = [0.1, 0.0, 0.0] # drawn in place of the sky: in a cave, where rooms far off are not
//! hide = ["Molten Giant"] # characters, or all creatures of a name, that stand in the way
//! quiet = true           # leaves out the spells and gestures of the take; an [[act]] still plays
//! exposure = 0.8         # how bright the scene's own light is; lamps are not dimmed with it
//! minute = 1200          # the time of day, minutes after midnight; the take's when left out
//! tabards = true         # guild tabards, blank for a guild without a crest, are left off if not
//! watch = ["Ada"]        # units whose places are written down beside the film, for `track`
//!
//! [[key]]                # at least one; the camera passes through each on a smooth curve
//! at = 0.0               # seconds into the shot
//! around = "Magmadar"    # the unit to frame, by name; leave out for a fixed point.
//!                        # "Magmadar's head" follows the head, wherever the unit's pose puts it
//! look = [0.0, 0.0, 2.0] # what to look at: an offset from the unit, or a world point
//! distance = 18.0        # yards from there
//! angle = 200.0          # degrees around it, in world directions (0 = north, 90 = west)
//! height = 3.0           # yards above it
//! fov = 45.0             # vertical field of view, degrees
//! toward = "Ada"         # `angle` is counted from the direction to this unit: 0 looks into a face
//!                        # turned to Ada, 180 over the shoulder at her. `look` turns too: its x
//!                        # is then towards her, its y to the left of that
//! roll = 0.0             # degrees the camera leans
//! focus = "Ada"          # the unit in focus; what `look` says when left out
//! ```
//!
//! Of several creatures of one name, `Magma Elemental#2` is the second.
//!
//! What makes it look filmed. Each picture is the mean of `samples` drawings, taken at slightly
//! different times and places on the lens:
//!
//! ```toml
//! samples = 32           # drawings to a picture; 1 when left out, and then the rest is nothing
//! shutter = 0.5          # the part of a picture's time the film is exposed: motion blur
//! aperture = 0.04        # the lens's radius, yards: what is out of focus blurs
//! shake = 0.3            # degrees a hand holding the camera would let it stray
//! ```
//!
//! What the actors do beyond what the take recorded, at seconds into the shot:
//!
//! ```toml
//! [[light]]
//! around = "Ada"         # leave out for a world point
//! place = [2.0, 1.0, 3.0]
//! toward = "Bo"          # turns `place`, so that +x points at this unit
//! color = [1.0, 0.6, 0.3]
//! range = 12.0           # yards
//! flicker = 0.2          # as a fire does: the part of its light that comes and goes
//! [[act]]
//! who = "Ada"
//! at = 0.5
//! emote = 5              # an `Emotes.dbc` row: 1 talk, 5 exclaim, 6 ask, 11 laugh, 25 point
//! # or, one of these instead:
//! # cast = 10151         # a spell, by its `Spell.dbc` row
//! # takes = 1.5          # its cast time; it goes off this much after `at`
//! # strike = "Bo"        # one swing of the weapon at this unit
//! # stand = 1            # 0 stands up, 1 sits down, 3 sleeps, 7 drops dead, 8 kneels
//! # draw = true          # weapons in hand; false puts them away
//! # an act before the shot, at up to -3, is over when it begins
//! toward = "Bo"          # whom a spell is cast at
//! [[talk]]
//! who = "Ada"
//! at = 0.4
//! mouth = "0147998630"   # how far the mouth is open, 0 to 9, thirty to a second
//! [[gaze]]
//! who = "Ada"
//! at = 0.0
//! toward = "Bo"          # turn the head to this unit; ahead again when left out
//! tilt = -10.0           # degrees up
//! turn = 0.0             # and to the left
//! [[path]]               # carries a unit off, whatever the take says it did
//! who = "Bo"
//! how = "fall"           # or "run", "stand": what its legs do. "stand" when left out
//! ground = false         # heights in `place` are above the ground there
//! floor = false          # or, indoors: puts them on the floor within a few yards of `place`
//! key = [{ at = 0.0, place = [0.0, 0.0, 9.0], yaw = 90.0 }, { at = 1.0, place = [0.0, 5.0, 0.0], pitch = 200.0 }]
//!                        # who runs without a `yaw` faces where they are going
//! ```
//!
//! And whom the take has never seen:
//!
//! ```toml
//! [[guest]]
//! who = "Morticus"       # the name they go by in this shot
//! take = "takes/cast.take" # another take they are in, as they were when it ended
//! is = "Lost Dragon"     # their name there, when it is not `who`: the same one can come twice
//! # or, any creature without a take:
//! # model = 8570         # a `CreatureDisplayInfo.dbc` row
//! place = [1.0, 2.0, 0.0]
//! yaw = 90.0
//! ground = true          # as a path's; a [[path]] of the same name carries them on
//! scale = 1.0            # their own when left out
//! mount = 2404           # what they ride, a `CreatureDisplayInfo.dbc` row
//! state = 10             # what they keep doing, an `Emotes.dbc` row: 10 dances
//! without = [0, 15]      # equipment slots left empty: 0 the helmet, 15 to 17 the weapons
//! look = [0, 1, 4, 2, 3] # a player's skin, face, hair, hair colour and beard, not their own
//! ```

use std::path::{Path, PathBuf};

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
    #[serde(default)]
    pub quiet: bool,
    #[serde(default = "as_it_is")]
    pub exposure: f32,
    #[serde(default)]
    pub minute: Option<u32>,
    #[serde(default)]
    pub tabards: bool,
    #[serde(default)]
    pub watch: Vec<String>,
    #[serde(default = "one_sample")]
    pub samples: u32,
    #[serde(default)]
    pub shutter: f64,
    #[serde(default)]
    pub aperture: f32,
    #[serde(default)]
    pub shake: f32,
    pub key: Vec<Key>,
    #[serde(default)]
    pub light: Vec<Light>,
    #[serde(default)]
    pub act: Vec<Act>,
    #[serde(default)]
    pub talk: Vec<Talk>,
    #[serde(default)]
    pub gaze: Vec<Gaze>,
    #[serde(default)]
    pub path: Vec<Route>,
    #[serde(default)]
    pub guest: Vec<Guest>,
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Guest {
    pub who: String,
    pub take: Option<PathBuf>,
    pub is: Option<String>,
    pub model: Option<u32>,
    pub place: [f32; 3],
    #[serde(default)]
    pub yaw: f32,
    #[serde(default)]
    pub ground: bool,
    #[serde(default)]
    pub floor: bool,
    pub scale: Option<f32>,
    #[serde(default)]
    pub mount: u32,
    #[serde(default)]
    pub state: u32,
    #[serde(default)]
    pub without: Vec<u8>,
    pub look: Option<[u8; 5]>,
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Light {
    #[serde(default)]
    pub around: Option<String>,
    #[serde(default)]
    pub toward: Option<String>,
    pub place: [f32; 3],
    pub color: [f32; 3],
    pub range: f32,
    #[serde(default)]
    pub flicker: f32,
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Act {
    pub who: String,
    pub at: f64,
    pub emote: Option<u32>,
    pub cast: Option<u32>,
    #[serde(default)]
    pub takes: f64,
    pub strike: Option<String>,
    pub stand: Option<u8>,
    pub draw: Option<bool>,
    pub toward: Option<String>,
}

impl Act {
    /// How many things it says to do, which should be one.
    fn does(&self) -> usize {
        usize::from(self.emote.is_some())
            + usize::from(self.cast.is_some())
            + usize::from(self.strike.is_some())
            + usize::from(self.stand.is_some())
            + usize::from(self.draw.is_some())
    }
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Talk {
    pub who: String,
    pub at: f64,
    pub mouth: String,
}

/// How many of [`Talk::mouth`]'s digits a second has.
pub const MOUTHS_PER_SECOND: f64 = 30.0;

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Gaze {
    pub who: String,
    pub at: f64,
    #[serde(default)]
    pub toward: Option<String>,
    #[serde(default)]
    pub tilt: f32,
    #[serde(default)]
    pub turn: f32,
}

#[derive(Debug, Clone, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Route {
    pub who: String,
    #[serde(default)]
    pub how: Gait,
    #[serde(default)]
    pub ground: bool,
    #[serde(default)]
    pub floor: bool,
    pub key: Vec<Place>,
}

#[derive(Debug, Clone, Copy, Default, PartialEq, Eq, Deserialize, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Gait {
    #[default]
    Stand,
    Run,
    Fall,
}

/// Where a unit on a [`Route`] is: its feet, and how far it is turned about its middle.
#[derive(Debug, Clone, Copy, PartialEq, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Place {
    pub at: f64,
    pub place: [f32; 3],
    /// Degrees, 0 = north, 90 = west.
    pub yaw: Option<f32>,
    /// Degrees, head back.
    #[serde(default)]
    pub pitch: f32,
    #[serde(default)]
    pub roll: f32,
}

fn as_it_is() -> f32 {
    1.0
}

fn one_sample() -> u32 {
    1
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
    #[serde(default)]
    pub toward: Option<String>,
    #[serde(default)]
    pub roll: f32,
    #[serde(default)]
    pub focus: Option<String>,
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
    /// Degrees the camera leans to its right.
    pub roll: f32,
    /// Yards from the eye to what is sharp.
    pub focus: f32,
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
            if k.toward.is_some() && k.around.is_none() {
                bail!("`toward` turns the camera around a unit, and `around` names none");
            }
        }
        if !(1..=256).contains(&shot.samples) {
            bail!("`samples` is from 1 to 256; got {}", shot.samples);
        }
        if !(0.0..=1.0).contains(&shot.shutter) {
            bail!("`shutter` is from 0 to 1; got {}", shot.shutter);
        }
        if !(0.0..=4.0).contains(&shot.exposure) || shot.minute.is_some_and(|m| m >= 1440) {
            bail!("`exposure` is from 0 to 4 and `minute` below 1440");
        }
        if !(0.0..=1.0).contains(&shot.aperture) || !(0.0..=20.0).contains(&shot.shake) {
            bail!("`aperture` is from 0 to 1 and `shake` from 0 to 20");
        }
        if let Some(t) = shot
            .talk
            .iter()
            .find(|t| !t.mouth.bytes().all(|b| b.is_ascii_digit()))
        {
            bail!("{}'s `mouth` is digits only", t.who);
        }
        if let Some(a) = shot.act.iter().find(|a| a.does() != 1) {
            bail!(
                "{}'s [[act]] at {} does {} things, not one",
                a.who,
                a.at,
                a.does()
            );
        }
        for p in &shot.path {
            if p.key.is_empty() || p.key.windows(2).any(|w| w[1].at <= w[0].at) {
                bail!("{}'s path needs keys, each later than the last", p.who);
            }
        }
        if let Some(g) = shot
            .guest
            .iter()
            .find(|g| g.take.is_some() == g.model.is_some())
        {
            bail!("{} comes from a `take` or is a `model`: one of them", g.who);
        }
        Ok(shot)
    }

    /// Every unit the shot needs the place of, once each.
    pub fn subjects(&self) -> Vec<&str> {
        let mut out: Vec<&str> = Vec::new();
        let keys = self
            .key
            .iter()
            .flat_map(|k| [&k.around, &k.toward, &k.focus]);
        let lights = self.light.iter().flat_map(|l| [&l.around, &l.toward]);
        let gazes = self.gaze.iter().map(|g| &g.toward);
        let named = keys.chain(lights).chain(gazes);
        let named = named.filter_map(Option::as_deref);
        for name in named.chain(self.watch.iter().map(String::as_str)) {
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
        let mut p = [[0.0f32; 8]; 4];
        for (row, &k) in p.iter_mut().zip(&around) {
            let key = &self.key[k];
            let base = match key.around.as_deref() {
                Some(name) => subject(name)?,
                None => [0.0; 3],
            };
            let front = match key.toward.as_deref() {
                Some(name) => bearing(base, subject(name)?),
                None => 0.0,
            };
            let (sin, cos) = front.to_radians().sin_cos();
            *row = [
                base[0] + key.look[0] * cos - key.look[1] * sin,
                base[1] + key.look[0] * sin + key.look[1] * cos,
                base[2] + key.look[2],
                key.distance,
                key.angle + front,
                key.height,
                key.fov,
                key.roll,
            ];
        }
        let times = around.map(|k| self.key[k].at as f32);
        let v: [f32; 8] =
            std::array::from_fn(|c| hermite([p[0][c], p[1][c], p[2][c], p[3][c]], times, u));
        let (sin, cos) = v[4].to_radians().sin_cos();
        let look = [v[0], v[1], v[2]];
        let eye = [look[0] + v[3] * cos, look[1] + v[3] * sin, look[2] + v[5]];
        let sharp = |k: usize| -> Option<f32> {
            Some(match self.key[k].focus.as_deref() {
                // At the height looked at: a unit's place is its feet.
                Some(name) => {
                    let at = subject(name)?;
                    far(eye, [at[0], at[1], look[2]])
                }
                None => far(eye, look),
            })
        };
        let (a, b) = (sharp(i)?, sharp(j)?);
        Some(Pose {
            eye,
            look,
            fov: v[6].clamp(1.0, 150.0),
            roll: v[7],
            focus: (a + (b - a) * u * u * (3.0 - 2.0 * u)).max(0.1),
        })
    }
}

impl Route {
    /// The unit's place `t` seconds into the shot, on a smooth curve through the keys.
    pub fn at(&self, t: f64) -> Place {
        let yaw = || self.on_curve(t, |p| p.yaw.unwrap_or(0.0));
        Place {
            at: t,
            place: [0, 1, 2].map(|a| self.on_curve(t, |p| p.place[a])),
            yaw: Some(self.heading(t).unwrap_or_else(yaw)),
            pitch: self.on_curve(t, |p| p.pitch),
            roll: self.on_curve(t, |p| p.roll),
        }
    }

    fn on_curve(&self, t: f64, of: impl Fn(&Place) -> f32) -> f32 {
        let i = self.key.iter().rposition(|k| k.at <= t).unwrap_or(0);
        let last = self.key.len() - 1;
        let around = [i.saturating_sub(1), i, (i + 1).min(last), (i + 2).min(last)];
        let times = around.map(|k| self.key[k].at as f32);
        let span = times[2] - times[1];
        let u = if span > 0.0 {
            ((t as f32 - times[1]) / span).clamp(0.0, 1.0)
        } else {
            0.0
        };
        through(around.map(|k| of(&self.key[k])), times, u)
    }

    /// Where someone running looks when no key says: the way they go, or last went.
    fn heading(&self, t: f64) -> Option<f32> {
        const STEP: f64 = 0.05;
        if self.how != Gait::Run || self.key.iter().any(|k| k.yaw.is_some()) {
            return None;
        }
        let (first, last) = (self.key.first()?.at, self.key.last()?.at);
        let t = t.clamp(first, (last - STEP).max(first));
        let [from, to] = [t, t + STEP].map(|t| [0, 1, 2].map(|a| self.on_curve(t, |p| p.place[a])));
        (from != to).then(|| bearing(from, to))
    }
}

impl Talk {
    /// How far the mouth is open `t` seconds into the shot, 0 to 1.
    pub fn open(&self, t: f64) -> f32 {
        let i = (t - self.at) * MOUTHS_PER_SECOND;
        let digit = |i: f64| {
            let b = (i >= 0.0).then(|| self.mouth.as_bytes().get(i as usize));
            b.flatten().map_or(0.0, |b| f32::from(b - b'0') / 9.0)
        };
        let (a, b) = (digit(i.floor()), digit(i.floor() + 1.0));
        a + (b - a) * (i - i.floor()) as f32
    }
}

/// The direction from one point to another over the ground, degrees, 0 = north, 90 = west.
pub fn bearing(from: [f32; 3], to: [f32; 3]) -> f32 {
    (to[1] - from[1]).atan2(to[0] - from[0]).to_degrees()
}

fn far(a: [f32; 3], b: [f32; 3]) -> f32 {
    (0..3).map(|i| (a[i] - b[i]).powi(2)).sum::<f32>().sqrt()
}

/// [`hermite`], but at a path's ends the slope is the end's own: a thing thrown does not ease in.
fn through(mut p: [f32; 4], mut t: [f32; 4], u: f32) -> f32 {
    if t[0] == t[1] {
        (p[0], t[0]) = (2.0 * p[1] - p[2], 2.0 * t[1] - t[2]);
    }
    if t[3] == t[2] {
        (p[3], t[3]) = (2.0 * p[2] - p[1], 2.0 * t[2] - t[1]);
    }
    hermite(p, t, u)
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
            ("seconds = 4.0", "seconds = 4.0\nsamples = 0"),
            ("seconds = 4.0", "seconds = 4.0\nshutter = 2.0"),
        ] {
            let text = TWO.replace(from, to);
            assert_ne!(text, TWO);
            assert!(Shot::parse(&text).is_err(), "{to} was accepted");
        }
        assert!(Shot::parse("seconds = 1.0\nkey = []").is_err());
    }

    /// Ada stands 10 yards west of the hound: at angle 0 the camera is on her side of it.
    #[test]
    fn an_angle_toward_someone_turns_with_them() {
        let text = TWO.replace(
            "angle = 0.0",
            "angle = 0.0\n        toward = \"Ada\"\n        focus = \"Ada\"",
        );
        let shot = Shot::parse(&text).unwrap();
        assert_eq!(shot.subjects(), ["Hound", "Ada"]);
        let who = |name: &str| {
            Some(if name == "Ada" {
                [0.0, 10.0, 0.0]
            } else {
                [0.0; 3]
            })
        };
        let first = shot.pose(0.0, who).unwrap();
        close(first.eye, [0.0, 10.0, 5.0]);
        assert!((first.focus - 3.0).abs() < 1e-3, "{}", first.focus);
        let last = shot.pose(4.0, who).unwrap();
        assert!((last.focus - (400.0f32 + 9.0).sqrt()).abs() < 1e-3);
        // A yard ahead of its middle is a yard towards her.
        let ahead = Shot::parse(&text.replace("look = [0.0,", "look = [1.0,")).unwrap();
        close(ahead.pose(0.0, who).unwrap().look, [0.0, 1.0, 2.0]);
    }

    #[test]
    fn a_mouth_follows_its_digits_and_closes_after() {
        let t = Talk {
            who: "Ada".into(),
            at: 1.0,
            mouth: "090".into(),
        };
        assert_eq!((t.open(0.5), t.open(1.0), t.open(2.0)), (0.0, 0.0, 0.0));
        assert!((t.open(1.0 + 1.0 / MOUTHS_PER_SECOND) - 1.0).abs() < 1e-3);
        assert!((t.open(1.0 + 0.5 / MOUTHS_PER_SECOND) - 0.5).abs() < 1e-3);
    }

    /// A straight throw at one speed stays at that speed, ends included.
    #[test]
    fn a_runner_faces_where_they_go_unless_told() {
        let route = |keys: &str, how: &str| -> Route {
            let text = format!("who = \"Bo\"\nhow = \"{how}\"\nkey = [{keys}]");
            toml::from_str(&text).unwrap()
        };
        let west = "{ at = 0, place = [0, 0, 0] }, { at = 2, place = [0, 9, 0] }";
        let yaw = |r: &Route, t| r.at(t).yaw.unwrap();
        for t in [-1.0, 0.0, 1.0, 2.0, 5.0] {
            assert!((yaw(&route(west, "run"), t) - 90.0).abs() < 0.1, "{t}");
        }
        assert_eq!(yaw(&route(west, "stand"), 1.0), 0.0);
        let told =
            "{ at = 0, place = [0, 0, 0], yaw = 10 }, { at = 2, place = [0, 9, 0], yaw = 10 }";
        assert!((yaw(&route(told, "run"), 1.0) - 10.0).abs() < 1e-3);
    }

    #[test]
    fn a_guest_comes_from_one_place() {
        let guest = |more: &str| {
            Shot::parse(&format!(
                "seconds = 1\n[[key]]\nat = 0\nlook = [0, 0, 0]\ndistance = 1\nangle = 0\nheight = 0\n[[guest]]\nwho = \"Bo\"\nplace = [0, 0, 0]\n{more}"
            ))
        };
        assert!(guest("model = 8570").is_ok());
        assert!(guest("take = \"a.take\"\nis = \"Ada\"").is_ok());
        assert!(guest("").is_err());
        assert!(guest("model = 8570\ntake = \"a.take\"").is_err());
    }

    #[test]
    fn a_path_does_not_ease() {
        let place = |at: f64, x: f32| Place {
            at,
            place: [x, 0.0, 0.0],
            yaw: None,
            pitch: 0.0,
            roll: 0.0,
        };
        let p = Route {
            who: "Bo".into(),
            ground: false,
            floor: false,
            how: Gait::Fall,
            key: vec![place(0.0, 0.0), place(1.0, 10.0), place(2.0, 20.0)],
        };
        for t in [0.1, 0.5, 1.2, 1.9] {
            assert!((p.at(t).place[0] - 10.0 * t as f32).abs() < 1e-3, "{t}");
        }
        assert_eq!(p.at(9.0).place[0], 20.0);
    }

    #[test]
    fn an_act_is_one_thing() {
        let key = "[[key]]\nat = 0.0\nlook = [0.0, 0.0, 0.0]\ndistance = 5.0\nangle = 0.0\nheight = 1.0\n";
        let act = |what: &str| {
            Shot::parse(&format!(
                "seconds = 1.0\n{key}[[act]]\nwho = \"Ada\"\nat = 0.0\n{what}\n"
            ))
        };
        let shot = act("cast = 133\ntoward = \"Bo\"").unwrap();
        assert_eq!((shot.act[0].cast, shot.act[0].takes), (Some(133), 0.0));
        assert!(act("stand = 1").is_ok());
        assert!(act("").is_err());
        assert!(act("emote = 1\nstand = 1").is_err());
    }
}
