//! An edit: shots laid out on a song, with words over them, as TOML.
//!
//! ```toml
//! song = "song.mp3"            # paths are relative to this file
//! seconds = 69.6
//! gamma = 1.2                  # above 1 lifts the dark parts; 1 when left out
//!
//! [[cut]]
//! at = 3.78                    # the song's second it starts; it lasts until the next one
//! take = "takes/fight.take"
//! mark = "pull"                # mark, from, speed, backdrop, hide and key are a shot's
//! from = 1.5
//! flash = true                 # start on a white flash
//! [[cut.key]]
//! at = 0.0
//! around = "Magmadar"
//! look = [0.0, 0.0, 4.0]
//! distance = 20.0
//! angle = 180.0
//! height = 3.0
//!
//! [[line]]                     # sung words, lit one after the other
//! until = 6.6
//! words = [["HERE", 3.78], ["WE GO", 4.56]]
//!
//! [[title]]
//! at = 50.4
//! until = 51.0
//! text = "40"
//! size = 300
//! y = 0.3                      # its middle: 0 is the top of the picture, 1 the bottom
//! ```
//!
//! A cut is filmed once and kept beside the video, so changing one films one.

use std::fmt::Write as _;
use std::hash::{DefaultHasher, Hash, Hasher};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Mutex;

use anyhow::{bail, Context, Result};
use serde::Deserialize;
use wenilla_take::{Key, Shot, Take};

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Edit {
    song: PathBuf,
    seconds: f64,
    #[serde(default = "default_font")]
    font: String,
    #[serde(default = "one")]
    gamma: f64,
    cut: Vec<Cut>,
    #[serde(default)]
    line: Vec<Line>,
    #[serde(default)]
    title: Vec<Title>,
}

fn default_font() -> String {
    "Impact".into()
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
struct Cut {
    at: f64,
    take: PathBuf,
    mark: Option<String>,
    #[serde(default)]
    from: f64,
    #[serde(default = "one")]
    speed: f64,
    backdrop: Option<[f32; 3]>,
    #[serde(default)]
    hide: Vec<String>,
    #[serde(default)]
    flash: bool,
    key: Vec<Key>,
}

fn one() -> f64 {
    1.0
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
struct Line {
    words: Vec<(String, f64)>,
    until: f64,
    #[serde(default = "line_size")]
    size: f64,
    #[serde(default = "line_y")]
    y: f64,
}

fn line_size() -> f64 {
    120.0
}

fn line_y() -> f64 {
    0.72
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
struct Title {
    at: f64,
    until: f64,
    text: String,
    #[serde(default = "line_size")]
    size: f64,
    #[serde(default = "line_y")]
    y: f64,
    /// `RRGGBB`.
    #[serde(default = "white")]
    colour: String,
}

fn white() -> String {
    "FFFFFF".into()
}

/// How the video is made: its picture, and how many shots are filmed at a time.
pub struct Format {
    pub width: u32,
    pub height: u32,
    pub fps: u32,
    pub jobs: usize,
}

impl Edit {
    pub fn open(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading the edit {}", path.display()))?;
        Self::parse(&text).with_context(|| format!("{}", path.display()))
    }

    fn parse(text: &str) -> Result<Self> {
        let edit: Self = toml::from_str(text)?;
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
        for t in &edit.title {
            if t.until <= t.at {
                bail!("the title `{}` ends before it starts", t.text);
            }
            if t.colour.len() != 6 || !t.colour.chars().all(|c| c.is_ascii_hexdigit()) {
                bail!("a colour is RRGGBB; got `{}`", t.colour);
            }
        }
        Ok(edit)
    }

    /// Each cut's pictures, first and one past the last. Counted from the song's start, so that no
    /// cut drifts from the music by the rounding of those before it.
    fn pictures(&self, fps: u32) -> Vec<(u32, u32)> {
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

    fn shots(&self, fps: u32) -> Vec<Shot> {
        self.cut
            .iter()
            .zip(self.pictures(fps))
            .map(|(c, (a, b))| Shot {
                mark: c.mark.clone(),
                from: c.from,
                seconds: f64::from(b - a) / f64::from(fps),
                speed: c.speed,
                backdrop: c.backdrop,
                hide: c.hide.clone(),
                key: c.key.clone(),
            })
            .collect()
    }

    /// The words, titles and flashes as subtitles, in the 1080 by 1920 picture's points.
    fn subtitles(&self) -> String {
        const W: f64 = 1080.0;
        const H: f64 = 1920.0;
        let mut out = format!(
            "[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\n\
             ScaledBorderAndShadow: yes\nWrapStyle: 2\n\n[V4+ Styles]\n\
             Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, \
             BorderStyle, Outline, Shadow, Alignment\n\
             Style: Words,{},100,&H00FFFFFF,&H00000000,&H80000000,0,1,9,4,5\n\n[Events]\n\
             Format: Layer, Start, End, Style, Text\n",
            self.font
        );
        let mut event = |layer: u32, from: f64, to: f64, text: &str| {
            let _ = writeln!(
                out,
                "Dialogue: {layer},{},{},Words,{text}",
                clock(from),
                clock(to)
            );
        };
        for cut in self.cut.iter().filter(|c| c.flash) {
            event(
                0,
                cut.at,
                cut.at + 0.2,
                &format!(
                    "{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\fad(0,170)\\p1}}\
                     m 0 0 l {W} 0 l {W} {H} l 0 {H}{{\\p0}}"
                ),
            );
        }
        for line in &self.line {
            for (i, (_, at)) in line.words.iter().enumerate() {
                let until = line.words.get(i + 1).map_or(line.until, |(_, at)| *at);
                let mut text = format!(
                    "{{\\pos({:.0},{:.0})\\fs{:.0}}}",
                    W / 2.0,
                    H * line.y,
                    line.size
                );
                for (j, (word, _)) in line.words.iter().enumerate() {
                    // The word being sung is lit and jumps; those to come wait in grey.
                    text.push_str(match j.cmp(&i) {
                        std::cmp::Ordering::Less => "{\\r\\1c&HFFFFFF&",
                        std::cmp::Ordering::Equal => {
                            "{\\r\\1c&H1EC8FF&\\fscx122\\fscy122\\t(0,140,\\fscx104\\fscy104)"
                        }
                        std::cmp::Ordering::Greater => "{\\r\\1c&HFFFFFF&\\1a&H70&\\3a&H70&",
                    });
                    let _ = write!(text, "\\fs{:.0}}}{}", line.size, plain(word));
                    if j + 1 < line.words.len() && !word.ends_with("\\N") {
                        text.push(' ');
                    }
                }
                event(1, *at, until, &text);
            }
        }
        for t in &self.title {
            let c = &t.colour;
            let text = format!(
                "{{\\pos({:.0},{:.0})\\fs{:.0}\\1c&H{}{}{}&\\fscx125\\fscy125\
                 \\t(0,120,\\fscx100\\fscy100)}}{}",
                W / 2.0,
                H * t.y,
                t.size,
                &c[4..6],
                &c[2..4],
                &c[0..2],
                plain(&t.text)
            );
            event(2, t.at, t.until, &text);
        }
        out
    }
}

/// Text that is only text: braces would start a subtitle command.
fn plain(text: &str) -> String {
    text.replace(['{', '}'], "").replace('\n', "\\N")
}

fn clock(s: f64) -> String {
    let c = (s * 100.0).round() as u64;
    format!(
        "{}:{:02}:{:02}.{:02}",
        c / 360_000,
        c / 6000 % 60,
        c / 100 % 60,
        c % 100
    )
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
    let base = path.parent().unwrap_or(Path::new("."));
    let mut dir = out.as_os_str().to_owned();
    dir.push(".shots");
    let dir = PathBuf::from(dir);
    std::fs::create_dir_all(&dir)?;

    let mut films = Vec::new();
    for (i, (cut, shot)) in edit.cut.iter().zip(edit.shots(f.fps)).enumerate() {
        let take = base.join(&cut.take);
        let text = toml::to_string(&shot)?;
        Shot::parse(&text).with_context(|| format!("cut {i}, at {}", cut.at))?;
        if let Some(mark) = &cut.mark {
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
    std::fs::write(dir.join("words.ass"), edit.subtitles())?;
    let status = Command::new("ffmpeg")
        .current_dir(&dir)
        .args(["-v", "error", "-y", "-f", "concat", "-safe", "0"])
        .args(["-i", "cuts.txt", "-i"])
        .arg(std::path::absolute(base.join(&edit.song))?)
        .args(["-map", "0:v", "-map", "1:a", "-t"])
        .arg(edit.seconds.to_string())
        .arg("-vf")
        // Before the words, which stay as they are.
        .arg(format!(
            "eq=gamma={},ass=words.ass,format=yuv420p",
            edit.gamma
        ))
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
    // Only a finished film gets the name that is looked for next time.
    std::fs::rename(&part, to.with_extension("mp4"))?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    const EDIT: &str = r#"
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
    fn the_cuts_fill_the_song_to_the_picture() {
        let edit = Edit::parse(EDIT).unwrap();
        assert_eq!(edit.pictures(60), [(0, 61), (61, 180)]);
        let whole: f64 = edit.shots(60).iter().map(|s| s.seconds).sum();
        assert!((whole - 3.0).abs() < 1e-9);
    }

    #[test]
    fn the_shots_written_out_read_back_the_same() {
        for shot in Edit::parse(EDIT).unwrap().shots(30) {
            assert_eq!(Shot::parse(&toml::to_string(&shot).unwrap()).unwrap(), shot);
        }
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
            for shot in Edit::open(&edit).unwrap().shots(60) {
                Shot::parse(&toml::to_string(&shot).unwrap()).unwrap();
            }
        }
        for shot in files("shots") {
            Shot::open(&shot).unwrap();
        }
    }

    #[test]
    fn words_light_up_one_at_a_time() {
        let s = Edit::parse(EDIT).unwrap().subtitles();
        assert!(s.contains("Dialogue: 1,0:00:00.50,0:00:01.25,"), "{s}");
        assert!(s.contains("Dialogue: 1,0:00:01.25,0:00:02.00,"), "{s}");
        assert!(s.contains("Dialogue: 0,0:00:01.01,0:00:01.21,"), "{s}");
        // Colours are blue first here, and a brace in the text is no command.
        assert!(s.contains("&H0080FF&"), "{s}");
        assert!(s.trim_end().ends_with("}40"), "{s}");
        assert_eq!(clock(3661.239), "1:01:01.24");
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
}
