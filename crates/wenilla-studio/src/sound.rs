//! What is heard: the song, the voices and the sounds, mixed by ffmpeg, and how a voice moves a mouth.

use std::fmt::Write as _;
use std::path::{Path, PathBuf};
use std::process::Command;

use anyhow::{bail, Context, Result};
use serde::Deserialize;
use wenilla_take::MOUTHS_PER_SECOND;

use crate::edit::Edit;

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Sound {
    at: f64,
    pub file: PathBuf,
    #[serde(default)]
    from: f64,
    seconds: Option<f64>,
    #[serde(default)]
    gain: f64,
    #[serde(default)]
    fade_in: f64,
    #[serde(default)]
    fade_out: f64,
    #[serde(default)]
    under: bool,
}

impl Edit {
    /// Every file with sound in it, in the order ffmpeg gets them.
    pub fn heard(&self) -> impl Iterator<Item = &PathBuf> {
        let said = self.say.iter().map(|s| &s.file);
        self.song
            .iter()
            .chain(said)
            .chain(self.sound.iter().map(|s| &s.file))
    }

    /// By how many decibels the mix has to change to be as loud as the edit wants it.
    pub fn off_by(&self, base: &Path) -> Result<f64> {
        if self.heard().next().is_none() {
            return Ok(0.0);
        }
        let mut listen = Command::new("ffmpeg");
        // Input 0 is the picture's.
        listen.args(["-hide_banner", "-f", "lavfi", "-i", "anullsrc"]);
        for file in self.heard() {
            listen.arg("-i").arg(base.join(file));
        }
        let heard = listen
            .args([
                "-filter_complex",
                &format!("{};[a]ebur128[m]", self.mix(0.0)),
            ])
            .args(["-map", "[m]", "-t", &self.seconds.to_string()])
            .args(["-f", "null", "-"])
            .output()
            .context("starting ffmpeg")?;
        let said = String::from_utf8_lossy(&heard.stderr);
        let Some(loud) = loudness(&said) else {
            bail!("ffmpeg could not measure the mix: {said}");
        };
        // Silence is -70, and no gain makes it a voice.
        Ok(if loud > -60.0 { self.loud - loud } else { 0.0 })
    }

    /// The ffmpeg filter that lays [`Self::heard`]'s files, inputs 1 and on, into `[a]`, `gain`
    /// decibels louder than they are.
    pub fn mix(&self, gain: f64) -> String {
        let mut out = String::new();
        let (mut over, mut under, mut voices) = (String::new(), String::new(), String::new());
        let mut input = 0;
        let mut lay = |to: &mut String, at: f64, gain: f64, trim: &str| {
            input += 1;
            let _ = write!(
                out,
                "[{input}:a]aresample=48000,aformat=channel_layouts=stereo{trim},\
                 volume={gain}dB,adelay={}:all=1[s{input}];",
                (at * 1000.0).round().max(0.0)
            );
            let _ = write!(to, "[s{input}]");
        };
        if self.song.is_some() {
            lay(&mut over, 0.0, 0.0, "");
        }
        for s in &self.say {
            lay(&mut voices, s.at, s.gain, "");
        }
        for s in &self.sound {
            let mut trim = format!(",atrim=start={}", s.from);
            if let Some(seconds) = s.seconds {
                let _ = write!(trim, ":duration={seconds}");
            }
            trim.push_str(",asetpts=PTS-STARTPTS");
            if s.fade_in > 0.0 {
                let _ = write!(trim, ",afade=t=in:d={}", s.fade_in);
            }
            if let Some(seconds) = s.seconds.filter(|_| s.fade_out > 0.0) {
                let from = (seconds - s.fade_out).max(0.0);
                let _ = write!(trim, ",afade=t=out:st={from}:d={}", s.fade_out);
            }
            let to = if s.under { &mut under } else { &mut over };
            lay(to, s.at, s.gain, &trim);
        }
        let mixed = |inputs: &str| {
            let n = inputs.matches('[').count();
            format!("{inputs}amix=inputs={n}:normalize=0:dropout_transition=0")
        };
        let mut last = String::new();
        if !voices.is_empty() && !under.is_empty() {
            let _ = write!(
                out,
                "{},apad,asplit[voice][key];{}[low];[low][key]sidechaincompress=threshold=0.03:\
                 ratio=4:attack=60:release=500[ducked];",
                mixed(&voices),
                mixed(&under)
            );
            last.push_str("[voice][ducked]");
        } else {
            last.push_str(&voices);
            last.push_str(&under);
        }
        last.push_str(&over);
        if last.is_empty() {
            out.push_str("anullsrc=r=48000:cl=stereo[a]");
        } else {
            let _ = write!(
                out,
                "{},volume={gain:.2}dB,alimiter=limit=0.84:level=0,apad[a]",
                mixed(&last)
            );
        }
        out
    }
}

/// The loudness of the whole, from what ffmpeg's `ebur128` prints: the last of its `I:`s.
fn loudness(said: &str) -> Option<f64> {
    let (_, after) = said.rsplit_once("I:")?;
    after.split_whitespace().next()?.parse().ok()
}

/// How the mouth of whoever says `file` moves: its loudness, as [`Talk::mouth`] has it.
pub fn mouth(file: &Path) -> Result<String> {
    const RATE: usize = 16_000;
    let said = Command::new("ffmpeg")
        .args(["-v", "error", "-i"])
        .arg(file)
        .args(["-f", "s16le", "-ac", "1", "-ar", &RATE.to_string(), "-"])
        .output()
        .context("starting ffmpeg")?;
    if !said.status.success() {
        bail!("no sound in {}", file.display());
    }
    let samples: Vec<f32> = said
        .stdout
        .as_chunks()
        .0
        .iter()
        .map(|&b| f32::from(i16::from_le_bytes(b)) / 32768.0)
        .collect();
    Ok(opening(
        &samples,
        (RATE as f64 / MOUTHS_PER_SECOND) as usize,
    ))
}

/// One digit for every `window` samples: wide open at the loudest, shut where it is quiet.
fn opening(samples: &[f32], window: usize) -> String {
    let loud: Vec<f32> = samples
        .chunks(window)
        .map(|w| (w.iter().map(|s| s * s).sum::<f32>() / w.len() as f32).sqrt())
        .collect();
    let mut order = loud.clone();
    order.sort_by(f32::total_cmp);
    // Not the very loudest, which is one syllable.
    let full = order.get(order.len() * 9 / 10).copied().unwrap_or(0.0);
    loud.iter()
        .map(|l| {
            let part = if full > 1e-4 { l / full } else { 0.0 };
            let part = ((part - 0.12) / 0.88).clamp(0.0, 1.0).powf(0.8);
            char::from(b'0' + (part * 9.0).round() as u8)
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::edit::tests::{EDIT, TALK};

    #[test]
    fn the_music_steps_back_for_a_voice() {
        let mix = Edit::parse(&format!("{EDIT}{TALK}")).unwrap().mix(0.0);
        // Input 1 is the song, 2 the voice, 3 the music under it, 4 the splash.
        assert!(mix.contains("[s2]amix=inputs=1"), "{mix}");
        assert!(mix.contains("[s3]amix=inputs=1"), "{mix}");
        assert!(
            mix.contains("[voice][ducked][s1][s4]amix=inputs=4"),
            "{mix}"
        );
        assert!(mix.contains("afade=t=out:st=1.5:d=0.5"), "{mix}");
        let alone = Edit::parse(EDIT).unwrap().mix(0.0);
        assert!(
            alone.contains("[s1]amix=inputs=1") && !alone.contains("ducked"),
            "{alone}"
        );
    }

    #[test]
    fn the_whole_is_measured_and_not_a_moment() {
        let said = "t: 0.1 M: -20.0 S: -70.0 I: -30.0 LUFS\n Summary:\n  I:  -18.4 LUFS\n";
        assert_eq!(loudness(said), Some(-18.4));
        assert_eq!(loudness("no such filter"), None);
        // Nothing to hear is nothing to change.
        let still = Edit::parse(&EDIT.replace("song = ", "grade = ")).unwrap();
        assert_eq!(still.off_by(Path::new(".")).unwrap(), 0.0);
    }

    #[test]
    fn a_mouth_opens_with_the_voice() {
        let mut said = vec![0.0; 100];
        said.extend([0.5; 200]);
        said.extend([0.0; 100]);
        assert_eq!(opening(&said, 100), "0990");
        assert_eq!(opening(&[0.0; 200], 100), "00");
    }
}
