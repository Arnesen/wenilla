//! An edit: shots laid out on a song, a conversation or a guide, with what is written over them, as
//! TOML.
//!
//! ```toml
//! seconds = 69.6
//! song = "song.mp3"            # paths are relative to this file; may be left out
//! loud = -14.0                 # LUFS, what the apps play videos at, and this when left out
//! gamma = 1.2                  # above 1 lifts the dark parts; 1 when left out
//! fps = 24                     # 60 when left out, which is what a game looks like; 24 is film
//! grade = "vignette=PI/5"      # an ffmpeg filter over the finished picture, under the words
//! font = "Friz Quadrata TT"    # Impact when left out
//! fonts = "fonts"              # a folder with fonts the machine does not have
//!
//! [every]                      # what every cut has that does not say otherwise
//! take = "takes/fight.take"
//! samples = 32
//! shutter = 0.5
//! [actor.Morticus]             # what a [[guest]] of this name is that does not say otherwise, so
//! take = "takes/cast.take"     # that a cut only has to say where they stand
//! [look.close]                 # and what those have that are `like = "close"`
//! aperture = 0.03
//!
//! [[cut]]
//! at = 3.78                    # the second it starts; it lasts until the next one
//! like = "close"
//! flash = true                 # start on a white flash
//! mark = "pull"                # this and the rest is a shot's: see `wenilla_take::shot`
//! from = 1.5
//! key = [{ at = 0.0, around = "Magmadar", look = [0.0, 0.0, 4.0], distance = 20.0, angle = 180.0, height = 3.0 }]
//!
//! [[say]]                      # heard, written, and it moves the mouth of whoever says it
//! at = 2.0
//! file = "voice/one.wav"
//! who = "Ada"                  # left out for a voice from nowhere
//! words = [["One.", 0.1], ["Two.", 0.6]] # each word and when it comes, seconds into the file;
//!                              # from `voice/one.toml` when left out
//! colour = "C79C6E"            # of the word being said
//! gain = 0.0                   # decibels
//!
//! [[sound]]
//! at = 9.0
//! file = "splash.wav"
//! from = 0.0                   # seconds into the file
//! seconds = 2.0                # how much of it; all when left out
//! gain = -6.0
//! fade_in = 0.0
//! fade_out = 0.5
//! under = true                 # steps back while someone speaks, as music should
//! ```
//!
//! What is written over the picture, sung lines, titles, pins, zones, trails and cards, is in
//! [`crate::words`].
//!
//! A cut is filmed once and kept beside the video, so changing one films one.

use std::collections::BTreeMap;
use std::hash::{DefaultHasher, Hash, Hasher};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Mutex;

use anyhow::{bail, Context, Result};
use serde::Deserialize;
use wenilla_take::{Shot, Take, Talk, Track, MOUTHS_PER_SECOND};

use crate::sound::{mouth, Sound};
use crate::words::{line_y, lit, Card, Line, Picture, Pin, Title, Trail, Zone, W};

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Edit {
    pub song: Option<PathBuf>,
    pub seconds: f64,
    fps: Option<u32>,
    grade: Option<String>,
    #[serde(default = "default_font")]
    pub font: String,
    fonts: Option<PathBuf>,
    #[serde(default = "one")]
    gamma: f64,
    #[serde(default = "as_the_apps")]
    pub loud: f64,
    /// Read by [`Edit::read`], since most of a cut is a shot.
    #[serde(skip)]
    pub cut: Vec<Cut>,
    #[serde(default)]
    pub line: Vec<Line>,
    #[serde(default)]
    pub title: Vec<Title>,
    #[serde(default)]
    pub say: Vec<Say>,
    #[serde(default)]
    pub sound: Vec<Sound>,
    #[serde(default)]
    pub pin: Vec<Pin>,
    #[serde(default)]
    pub zone: Vec<Zone>,
    #[serde(default)]
    pub trail: Vec<Trail>,
    #[serde(default)]
    pub picture: Vec<Picture>,
    #[serde(default)]
    pub card: Vec<Card>,
}

#[derive(Debug)]
pub struct Cut {
    pub at: f64,
    take: PathBuf,
    pub flash: bool,
    shot: Shot,
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Say {
    pub at: f64,
    pub file: PathBuf,
    who: Option<String>,
    #[serde(default)]
    pub words: Vec<(String, f64)>,
    #[serde(default = "lit")]
    pub colour: String,
    #[serde(default)]
    pub gain: f64,
    #[serde(default = "say_size")]
    pub size: f64,
    #[serde(default = "line_y")]
    pub y: f64,
}

/// The words of a voice, in a file of its name beside it.
#[derive(Deserialize)]
struct Said {
    words: Vec<(String, f64)>,
}

fn say_size() -> f64 {
    84.0
}

fn as_the_apps() -> f64 {
    -14.0
}

fn default_font() -> String {
    "Impact".into()
}

fn one() -> f64 {
    1.0
}

/// How the video is made: its picture, and how many shots are filmed at a time.
pub struct Format {
    pub width: u32,
    pub height: u32,
    pub fps: u32,
    /// Drawings to a picture, at most: a draft makes do with few.
    pub samples: u32,
    pub jobs: usize,
}

/// `over` laid on `under`: what both have is `over`'s.
fn laid(under: &toml::Table, over: &toml::Table) -> toml::Table {
    let mut out = under.clone();
    out.extend(over.clone());
    out
}

impl Cut {
    fn read(mut table: toml::Table) -> Result<Self> {
        let mut own = |name: &str| table.remove(name);
        let at = own("at").context("a [[cut]] needs `at`")?;
        let take = own("take").context("a [[cut]] needs a `take`")?;
        let flash = own("flash").map_or(Ok(false), toml::Value::try_into)?;
        own("like");
        // Its real length depends on the next cut's start.
        table.insert("seconds".into(), 1.0.into());
        Ok(Self {
            at: at.try_into()?,
            take: take.try_into()?,
            flash,
            shot: table.try_into()?,
        })
    }
}

impl Edit {
    pub fn open(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading the edit {}", path.display()))?;
        let read = || -> Result<Self> {
            let mut edit = Self::parse(&text)?;
            for s in edit.say.iter_mut().filter(|s| s.words.is_empty()) {
                let beside = path.with_file_name(&s.file).with_extension("toml");
                if let Ok(text) = std::fs::read_to_string(&beside) {
                    let said: Said = toml::from_str(&text)?;
                    s.words = said.words;
                }
            }
            Ok(edit)
        };
        read().with_context(|| format!("{}", path.display()))
    }

    /// The file's tables, with each cut on top of what it is like.
    fn read(text: &str) -> Result<Self> {
        let mut whole: toml::Table = toml::from_str(text)?;
        let mut part = |name: &str| whole.remove(name);
        let cuts = part("cut").context("an edit needs a [[cut]]")?;
        let cuts: Vec<toml::Table> = cuts.try_into()?;
        let none = || toml::Value::Table(toml::Table::new());
        let every: toml::Table = part("every").unwrap_or_else(none).try_into()?;
        let looks: BTreeMap<String, toml::Table> = part("look").unwrap_or_else(none).try_into()?;
        let actors = part("actor").unwrap_or_else(none);
        let actors: BTreeMap<String, toml::Table> = actors.try_into()?;
        let mut edit: Self = whole.try_into()?;
        for (i, cut) in cuts.iter().enumerate() {
            let base = match cut.get("like").and_then(|v| v.as_str()) {
                Some(name) => {
                    let look = looks.get(name);
                    let look =
                        look.with_context(|| format!("cut {i}: there is no [look.{name}]"))?;
                    laid(&every, look)
                }
                None => every.clone(),
            };
            let mut cut = laid(&base, cut);
            if let Some(guests) = cut.get_mut("guest").and_then(|g| g.as_array_mut()) {
                for guest in guests.iter_mut().filter_map(|g| g.as_table_mut()) {
                    let who = guest.get("who").and_then(|w| w.as_str());
                    if let Some(actor) = who.and_then(|w| actors.get(w)) {
                        *guest = laid(actor, guest);
                    }
                }
            }
            let cut = Cut::read(cut).with_context(|| format!("cut {i}"))?;
            edit.cut.push(cut);
        }
        Ok(edit)
    }

    pub fn parse(text: &str) -> Result<Self> {
        let edit = Self::read(text)?;
        if edit.cut.first().is_none_or(|c| c.at != 0.0) {
            bail!("the first [[cut]] must be `at = 0.0`");
        }
        if edit.cut.windows(2).any(|w| w[1].at <= w[0].at) {
            bail!("each [[cut]] must come later than the one before it");
        }
        if edit.cut.last().is_some_and(|c| c.at >= edit.seconds) {
            bail!("the last [[cut]] starts after the video has ended");
        }
        if !(0.1..=10.0).contains(&edit.gamma) {
            bail!("`gamma` is from 0.1 to 10; got {}", edit.gamma);
        }
        for line in &edit.line {
            let times: Vec<f64> = line
                .words
                .iter()
                .map(|(_, at)| *at)
                .chain([line.until])
                .collect();
            if line.words.is_empty() || times.windows(2).any(|w| w[1] <= w[0]) {
                bail!("the words of {:?} are not in order", line.words);
            }
        }
        for (what, at, until) in edit.written() {
            if until <= at {
                bail!("the {what} at {at} ends before it starts");
            }
        }
        for c in edit.colours() {
            if c.len() != 6 || !c.chars().all(|c| c.is_ascii_hexdigit()) {
                bail!("a colour is RRGGBB; got `{c}`");
            }
        }
        for s in &edit.say {
            if s.words.windows(2).any(|w| w[1].1 <= w[0].1) {
                bail!("the words of {:?} are not in order", s.words);
            }
        }
        Ok(edit)
    }

    /// Each cut's pictures, first and one past the last. Counted from the song's start, so that no
    /// cut drifts from the music by the rounding of those before it.
    pub fn pictures(&self, fps: u32) -> Vec<(u32, u32)> {
        let picture = |s: f64| (s * f64::from(fps)).round() as u32;
        self.cut
            .iter()
            .enumerate()
            .map(|(i, c)| {
                let end = self.cut.get(i + 1).map_or(self.seconds, |n| n.at);
                (picture(c.at), picture(end))
            })
            .collect()
    }

    /// The shot of every cut. `mouths` has how [`Self::say`]'s lines move a mouth, in their order.
    fn shots(&self, fps: u32, mouths: &[String]) -> Vec<Shot> {
        let talk = |a: f64, b: f64| -> Vec<Talk> {
            let heard =
                self.say.iter().zip(mouths).filter(|(s, mouth)| {
                    s.at < b && s.at + mouth.len() as f64 / MOUTHS_PER_SECOND > a
                });
            heard
                .filter_map(|(s, mouth)| {
                    Some(Talk {
                        who: s.who.clone()?,
                        // Counted in thousandths, so that a cut that only moved is not filmed anew.
                        at: ((s.at - a) * 1000.0).round() / 1000.0,
                        mouth: mouth.clone(),
                    })
                })
                .collect()
        };
        self.cut
            .iter()
            .zip(self.pictures(fps))
            .map(|(c, (a, b))| {
                (
                    c,
                    f64::from(a) / f64::from(fps),
                    f64::from(b) / f64::from(fps),
                )
            })
            .map(|(c, a, b)| Shot {
                seconds: b - a,
                talk: talk(a, b),
                watch: self.watched(a, b),
                ..c.shot.clone()
            })
            .collect()
    }
}

/// The kept film of a shot: named after everything its picture depends on.
fn kept(shot: &str, take: &Path, film: &Path, f: &Format) -> Result<String> {
    let mut h = DefaultHasher::new();
    shot.hash(&mut h);
    (f.width, f.height, f.fps).hash(&mut h);
    for file in [take, film] {
        let about = std::fs::metadata(file).with_context(|| format!("{}", file.display()))?;
        (file, about.len(), about.modified()?).hash(&mut h);
    }
    Ok(format!("{:016x}", h.finish()))
}

/// Film every cut, join them, write the words over them and lay the song under them.
pub fn make(path: &Path, film: &Path, out: &Path, f: &Format) -> Result<()> {
    let edit = Edit::open(path)?;
    let f = &Format {
        // A draft of a film is at most as fine in time as the film.
        fps: edit.fps.map_or(f.fps, |fps| fps.min(f.fps)),
        ..*f
    };
    let base = path.parent().unwrap_or(Path::new("."));
    let mouths: Vec<String> = edit
        .say
        .iter()
        .map(|s| mouth(&base.join(&s.file)))
        .collect::<Result<_>>()?;
    let mut dir = out.as_os_str().to_owned();
    dir.push(".shots");
    let dir = PathBuf::from(dir);
    std::fs::create_dir_all(&dir)?;

    let mut films = Vec::new();
    for (i, (cut, mut shot)) in edit.cut.iter().zip(edit.shots(f.fps, &mouths)).enumerate() {
        shot.samples = shot.samples.min(f.samples);
        for take in shot.guest.iter_mut().filter_map(|g| g.take.as_mut()) {
            *take = std::path::absolute(base.join(&*take))?;
        }
        let take = base.join(&cut.take);
        let text = toml::to_string(&shot)?;
        Shot::parse(&text).with_context(|| format!("cut {i}, at {}", cut.at))?;
        if let Some(mark) = &cut.shot.mark {
            if Take::open(&take)?.mark(mark).is_none() {
                bail!("cut {i}: {} has no mark `{mark}`", take.display());
            }
        }
        let name = kept(&text, &take, film, f)?;
        films.push((take, text, dir.join(name)));
    }

    let wanted: Vec<usize> = (0..films.len())
        .filter(|&i| !films[i].2.with_extension("mp4").exists())
        .collect();
    println!("{} cuts, {} to film", films.len(), wanted.len());
    let next = AtomicUsize::new(0);
    let failed = Mutex::new(Vec::new());
    std::thread::scope(|s| {
        for _ in 0..f.jobs.max(1) {
            s.spawn(|| {
                while let Some(&i) = wanted.get(next.fetch_add(1, Ordering::Relaxed)) {
                    let (take, shot, to) = &films[i];
                    match film_one(film, take, shot, to, f) {
                        Ok(()) => println!("cut {i}, at {:.2}: filmed", edit.cut[i].at),
                        Err(e) => failed
                            .lock()
                            .expect("no thread panics while it holds this")
                            .push(format!("cut {i}, at {:.2}: {e:#}", edit.cut[i].at)),
                    }
                }
            });
        }
    });
    let failed = failed.into_inner().expect("the threads have ended");
    if !failed.is_empty() {
        bail!("not every cut was filmed:\n{}", failed.join("\n"));
    }

    // ffmpeg runs in the shots' folder, since a drive's colon cannot be written in a filter.
    let list: String = films
        .iter()
        .map(|(_, _, to)| {
            let name = to.file_name().unwrap_or_default().to_string_lossy();
            format!("file '{name}.mp4'\n")
        })
        .collect();
    std::fs::write(dir.join("cuts.txt"), list)?;
    let tracks: Vec<Track> = films
        .iter()
        .map(|(_, _, to)| Track::open(&to.with_extension("track")))
        .collect::<Result<_>>()?;
    std::fs::write(dir.join("under.ass"), edit.under(&tracks, f.fps))?;
    std::fs::write(dir.join("over.ass"), edit.over())?;
    // Copied, since the filter that needs them cannot be told of a path with a drive in it.
    std::fs::create_dir_all(dir.join("fonts"))?;
    if let Some(fonts) = &edit.fonts {
        for font in std::fs::read_dir(base.join(fonts)).context("the `fonts` folder")? {
            let font = font?;
            std::fs::copy(font.path(), dir.join("fonts").join(font.file_name()))?;
        }
    }
    let mut join = Command::new("ffmpeg");
    join.current_dir(&dir)
        .args(["-v", "error", "-y", "-f", "concat", "-safe", "0"])
        .args(["-i", "cuts.txt"]);
    for file in edit.heard() {
        join.arg("-i").arg(std::path::absolute(base.join(file))?);
    }
    let pictures = edit.pictures_shown();
    for p in &pictures {
        join.arg("-i").arg(std::path::absolute(base.join(&p.file))?);
    }
    let grade = edit
        .grade
        .as_deref()
        .map_or(String::new(), |g| format!("{g},"));
    // The words come after the grade, so that they stay as they are.
    let mut picture = format!(
        "[0:v]eq=gamma={},{grade}ass=under.ass:fontsdir=fonts[p0];",
        edit.gamma
    );
    let first = 1 + edit.heard().count();
    let small = f64::from(f.width) / W;
    for (i, p) in pictures.iter().enumerate() {
        picture.push_str(&p.laid(first + i, i, small));
    }
    // In a file, since a long edit has more to say than Windows allows on one command line.
    std::fs::write(
        dir.join("join.filter"),
        format!(
            "{picture}[p{}]ass=over.ass:fontsdir=fonts,format=yuv420p[v];{}",
            pictures.len(),
            edit.mix(edit.off_by(base)?)
        ),
    )?;
    let status = join
        .args(["-/filter_complex", "join.filter"])
        .args(["-map", "[v]", "-map", "[a]", "-t"])
        .arg(edit.seconds.to_string())
        .args(["-c:v", "libx264", "-preset", "medium", "-crf", "17"])
        .args(["-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"])
        .arg(std::path::absolute(out)?)
        .status()
        .context("starting ffmpeg")?;
    if !status.success() {
        bail!("ffmpeg could not join the cuts");
    }
    println!("{}", out.display());
    Ok(())
}

fn film_one(film: &Path, take: &Path, shot: &str, to: &Path, f: &Format) -> Result<()> {
    let (toml, log, part) = (
        to.with_extension("toml"),
        to.with_extension("log"),
        to.with_extension("part.mp4"),
    );
    std::fs::write(&toml, shot)?;
    let log_file = std::fs::File::create(&log)?;
    let status = Command::new(film)
        .arg(take)
        .arg(&toml)
        .arg(&part)
        .args(["--size", &format!("{}x{}", f.width, f.height)])
        .args(["--fps", &f.fps.to_string()])
        .stdout(Stdio::from(log_file.try_clone()?))
        .stderr(Stdio::from(log_file))
        .status()
        .with_context(|| format!("starting {}", film.display()))?;
    if !status.success() {
        bail!("the film program failed; see {}", log.display());
    }
    std::fs::rename(part.with_extension("track"), to.with_extension("track"))?;
    // Only a finished film gets the name that is looked for next time.
    std::fs::rename(&part, to.with_extension("mp4"))?;
    Ok(())
}

#[cfg(test)]
pub mod tests {
    use super::*;

    pub const EDIT: &str = r#"
        song = "song.mp3"
        seconds = 3.0
        [[cut]]
        at = 0.0
        take = "a.take"
        [[cut.key]]
        at = 0.0
        look = [0.0, 0.0, 0.0]
        distance = 5.0
        angle = 0.0
        height = 1.0
        [[cut]]
        at = 1.01
        take = "a.take"
        flash = true
        [[cut.key]]
        at = 0.0
        look = [0.0, 0.0, 0.0]
        distance = 5.0
        angle = 0.0
        height = 1.0
        [[line]]
        until = 2.0
        words = [["GOOD", 0.5], ["BOY", 1.25]]
        [[title]]
        at = 2.0
        until = 2.5
        text = "4{0}"
        colour = "FF8000"
    "#;

    #[test]
    fn a_guest_is_what_their_actor_says() {
        let cast = "[actor.Ada]\ntake = \"cast.take\"\nscale = 2.0\n";
        let guest = "take = \"a.take\"\n        guest = [{ who = \"Ada\", place = [1, 2, 3], scale = 3.0 }]";
        let edit = EDIT.replacen("take = \"a.take\"", guest, 1);
        let read = Edit::parse(&format!("{edit}\n{cast}")).unwrap();
        let ada = &read.cut[0].shot.guest[0];
        assert_eq!(ada.take.as_deref(), Some(Path::new("cast.take")));
        assert_eq!(ada.scale, Some(3.0));
    }

    #[test]
    fn the_cuts_fill_the_song_to_the_picture() {
        let edit = Edit::parse(EDIT).unwrap();
        assert_eq!(edit.pictures(60), [(0, 61), (61, 180)]);
        let whole: f64 = edit.shots(60, &[]).iter().map(|s| s.seconds).sum();
        assert!((whole - 3.0).abs() < 1e-9);
    }

    #[test]
    fn the_shots_written_out_read_back_the_same() {
        for shot in Edit::parse(EDIT).unwrap().shots(30, &[]) {
            assert_eq!(Shot::parse(&toml::to_string(&shot).unwrap()).unwrap(), shot);
        }
    }

    #[test]
    fn a_cut_has_what_it_is_like_unless_it_says_otherwise() {
        let text = EDIT.replacen(
            "[[cut]]",
            "[every]\nsamples = 8\nquiet = true\n[look.slow]\nspeed = 0.5\nsamples = 4\n[[cut]]",
            1,
        );
        let text = text.replacen("at = 1.01", "at = 1.01\nlike = 'slow'\nspeed = 0.25", 1);
        let shots = Edit::parse(&text).unwrap().shots(60, &[]);
        assert_eq!(
            (shots[0].samples, shots[0].speed, shots[0].quiet),
            (8, 1.0, true)
        );
        assert_eq!(
            (shots[1].samples, shots[1].speed, shots[1].quiet),
            (4, 0.25, true)
        );
        assert!(Edit::parse(&text.replace("'slow'", "'fast'")).is_err());
        assert!(Edit::parse(&text.replace("speed = 0.25", "sped = 0.25")).is_err());
    }

    #[test]
    fn the_examples_can_be_used() {
        let dir = Path::new(env!("CARGO_MANIFEST_DIR"));
        let files = |sub: &str| {
            std::fs::read_dir(dir.join(sub))
                .unwrap()
                .map(|f| f.unwrap().path())
        };
        for scene in files("scenes") {
            crate::scene::Scene::open(&scene).unwrap();
        }
        for edit in files("edits") {
            for shot in Edit::open(&edit).unwrap().shots(60, &[]) {
                Shot::parse(&toml::to_string(&shot).unwrap()).unwrap();
            }
        }
        for shot in files("shots") {
            Shot::open(&shot).unwrap();
        }
    }

    #[test]
    fn an_edit_that_cannot_be_made_is_refused() {
        for (from, to) in [
            ("at = 0.0\n        take", "at = 0.5\n        take"),
            ("at = 1.01", "at = 0.0"),
            ("at = 1.01", "at = 3.0"),
            ("[\"BOY\", 1.25]", "[\"BOY\", 0.25]"),
            ("until = 2.5", "until = 2.0"),
            ("seconds = 3.0", "seconds = 3.0\n        gamma = 0.0"),
            ("FF8000", "orange"),
        ] {
            let text = EDIT.replacen(from, to, 1);
            assert_ne!(text, EDIT, "{from}");
            assert!(Edit::parse(&text).is_err(), "{to} was accepted");
        }
    }

    pub const TALK: &str = r#"
        [[say]]
        at = 0.8
        file = "one.wav"
        who = "Ada"
        words = [["One.", 0.1], ["Two", 0.6], ["three", 0.9]]
        colour = "C79C6E"
        [[sound]]
        at = 0.5
        file = "music.wav"
        seconds = 2.0
        fade_out = 0.5
        under = true
        [[sound]]
        at = 2.0
        file = "splash.wav"
        gain = -6.0
    "#;

    #[test]
    fn who_speaks_moves_their_mouth_in_every_cut_it_runs_over() {
        let edit = Edit::parse(&format!("{EDIT}{TALK}")).unwrap();
        // Half a second of speech, from 0.8: over the cut at 1.017.
        let shots = edit.shots(60, &["9".repeat(15)]);
        assert_eq!(shots[0].talk[0].at, 0.8);
        assert_eq!(shots[1].talk[0].at, -0.217);
        let short = edit.shots(60, &["9".repeat(3)]);
        assert_eq!((short[0].talk.len(), short[1].talk.len()), (1, 0));
    }
}
