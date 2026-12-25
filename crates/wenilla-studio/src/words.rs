//! What is written over the film: sung lines, speech, titles, and the marks and cards of a guide, as
//! two sheets of subtitles. `under` lies below the pictures and `over` above them.
//!
//! ```toml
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
//!
//! [[pin]]                      # words that stay on something in the world
//! at = 1.0
//! until = 4.0
//! text = "MANKRIK"
//! who = "Mankrik"              # or place = [-449.0, -2641.0, 96.0]
//! up = 2.6                     # yards above it
//!
//! [[zone]]                     # a shape on the ground
//! at = 1.0
//! until = 4.0
//! who = "Onyxia"               # or a place
//! radius = 30.0
//! inner = 0.0                  # above 0, a ring
//! arc = 90.0                   # how much of the circle, 360 when left out,
//! turn = 180.0                 # and where its middle is from the unit's front, to the left
//! colour = "FF3020"
//!
//! [[trail]]                    # an arrow over the ground through these places
//! at = 1.0
//! until = 4.0
//! places = [[0.0, 0.0, 10.0], [20.0, 5.0, 11.0]]
//! width = 1.5                  # yards
//! grow = 1.0                   # seconds it takes to get there
//!
//! [[picture]]
//! at = 1.0
//! until = 4.0
//! file = "map.png"
//! x = 0.5                      # its middle
//! y = 0.4
//! width = 0.8                  # of the picture's
//!
//! [[card]]                     # a list, such as of loot
//! at = 1.0
//! until = 6.0
//! y = 0.2                      # its top
//! title = "LOOT"
//! rows = [{ icon = "sword.png", text = "Deathbringer", note = "8%", colour = "A335EE", after = 0.5 }]
//! ```

use std::fmt::Write as _;
use std::path::PathBuf;

use serde::Deserialize;
use wenilla_take::Track;

use crate::edit::Edit;

/// The picture all sizes and places are given for; a smaller one is scaled down.
pub const W: f64 = 1080.0;
pub const H: f64 = 1920.0;

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Line {
    pub words: Vec<(String, f64)>,
    pub until: f64,
    #[serde(default = "line_size")]
    size: f64,
    #[serde(default = "line_y")]
    y: f64,
    /// `RRGGBB`, of the word being sung.
    #[serde(default = "lit")]
    pub colour: String,
}

pub fn lit() -> String {
    "FFC81E".into()
}

fn line_size() -> f64 {
    120.0
}

pub fn line_y() -> f64 {
    0.72
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Title {
    pub at: f64,
    pub until: f64,
    text: String,
    #[serde(default = "line_size")]
    size: f64,
    #[serde(default = "line_y")]
    y: f64,
    /// `RRGGBB`.
    #[serde(default = "white")]
    pub colour: String,
}

fn white() -> String {
    "FFFFFF".into()
}

/// Words that stay on something in the world.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Pin {
    at: f64,
    until: f64,
    text: String,
    who: Option<String>,
    place: Option<[f32; 3]>,
    #[serde(default)]
    up: f32,
    #[serde(default = "pin_size")]
    size: f64,
    #[serde(default = "white")]
    colour: String,
}

fn pin_size() -> f64 {
    56.0
}

/// A disc, ring or wedge on the ground.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Zone {
    at: f64,
    until: f64,
    who: Option<String>,
    place: Option<[f32; 3]>,
    radius: f32,
    #[serde(default)]
    inner: f32,
    #[serde(default = "round")]
    arc: f32,
    #[serde(default)]
    turn: f32,
    #[serde(default = "danger")]
    colour: String,
}

fn round() -> f32 {
    360.0
}

fn danger() -> String {
    "FF3020".into()
}

/// An arrow over the ground.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Trail {
    at: f64,
    until: f64,
    places: Vec<[f32; 3]>,
    #[serde(default = "yard")]
    width: f32,
    #[serde(default)]
    grow: f64,
    #[serde(default = "lit")]
    colour: String,
}

fn yard() -> f32 {
    1.0
}

/// An image over the film.
#[derive(Debug, Clone, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Picture {
    at: f64,
    until: f64,
    pub file: PathBuf,
    #[serde(default = "middle")]
    x: f64,
    #[serde(default = "middle")]
    y: f64,
    #[serde(default = "middle")]
    width: f64,
}

fn middle() -> f64 {
    0.5
}

/// A list on a dark panel, each row with an icon.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Card {
    at: f64,
    until: f64,
    y: f64,
    #[serde(default)]
    title: String,
    rows: Vec<Row>,
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
struct Row {
    icon: Option<PathBuf>,
    text: String,
    /// At the right edge.
    #[serde(default)]
    note: String,
    #[serde(default = "white")]
    colour: String,
    /// Seconds after the card.
    #[serde(default)]
    after: f64,
}

/// A card's measures, in the picture's points.
const CARD: [f64; 2] = [70.0, W - 70.0];
const CARD_TITLE: f64 = 104.0;
const CARD_ROW: f64 = 112.0;
const CARD_ICON: f64 = 88.0;
const CARD_EDGE: f64 = 24.0;

impl Card {
    fn title_height(&self) -> f64 {
        if self.title.is_empty() {
            CARD_EDGE
        } else {
            CARD_TITLE
        }
    }

    /// The middle of row `i`.
    fn row(&self, i: usize) -> f64 {
        H * self.y + self.title_height() + CARD_ROW * (i as f64 + 0.5)
    }
}

impl Picture {
    /// The ffmpeg filter that lays input `input` on `[p<n>]`, for a picture `small` times the full
    /// size. It comes up from a little below.
    pub fn laid(&self, input: usize, n: usize, small: f64) -> String {
        let Self { at, until, .. } = self;
        format!(
            "[{input}:v]scale={:.0}:-2:flags=lanczos,format=rgba[i{n}];[p{n}][i{n}]overlay=\
             x={:.1}-w/2:y='{:.1}-h/2+{:.1}*exp(-12*(t-{at}))':eval=frame:\
             enable='between(t,{at},{until})'[p{}];",
            (self.width * W * small).round(),
            self.x * W * small,
            self.y * H * small,
            50.0 * small,
            n + 1
        )
    }
}

const HEAD: &str = "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\
     ScaledBorderAndShadow: yes\nWrapStyle: 2\n\n[V4+ Styles]\n\
     Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, \
     BorderStyle, Outline, Shadow, Alignment\n";

/// One sheet of subtitles.
struct Sheet(String);

impl Sheet {
    fn new(font: &str) -> Self {
        Self(format!(
            "{HEAD}Style: Words,{font},100,&H00FFFFFF,&H00000000,&H80000000,0,1,9,4,5\n\n[Events]\n\
             Format: Layer, Start, End, Style, Text\n"
        ))
    }

    fn put(&mut self, layer: u32, from: f64, to: f64, text: &str) {
        let (from, to) = (clock(from), clock(to));
        let _ = writeln!(self.0, "Dialogue: {layer},{from},{to},Words,{text}");
    }

    /// Something that is elsewhere in every picture, on for picture `n` only.
    fn put_once(&mut self, layer: u32, n: usize, fps: u32, text: &str) {
        // A touch early, since a time is cut to a hundredth and must not fall behind its picture.
        let at = |n: usize| ((n as f64 / f64::from(fps) * 100.0 - 0.2).floor() / 100.0).max(0.0);
        self.put(layer, at(n), at(n + 1), text);
    }
}

/// The order subtitles have a colour's parts in.
fn bgr(c: &str) -> String {
    format!("{}{}{}", &c[4..6], &c[2..4], &c[0..2])
}

/// Closed outlines as a drawing, in eighths of a point.
fn drawing(shapes: &[Vec<[f32; 2]>]) -> String {
    let mut out = String::new();
    for shape in shapes.iter().filter(|s| s.len() > 2) {
        for (i, [x, y]) in shape.iter().enumerate() {
            let step = match i {
                0 => "m ",
                1 => "l ",
                _ => "",
            };
            let _ = write!(out, "{step}{:.0} {:.0} ", x * 8.0, y * 8.0);
        }
    }
    out
}

/// A drawing on the ground: see-through, with a firm edge.
fn on_the_ground(colour: &str, shapes: &[Vec<[f32; 2]>]) -> Option<String> {
    let drawn = drawing(shapes);
    let c = bgr(colour);
    (!drawn.is_empty()).then(|| {
        format!(
            "{{\\an7\\pos(0,0)\\shad0\\bord4\\1c&H{c}&\\1a&H90&\\3c&H{c}&\\3a&H30&\\p4}}{drawn}{{\\p0}}"
        )
    })
}

/// How far something that takes `over` seconds to appear has come: fast at first.
fn grown(t: f64, over: f64) -> f32 {
    if over <= 0.0 {
        return 1.0;
    }
    let left = 1.0 - (t / over).clamp(0.0, 1.0);
    (1.0 - left * left) as f32
}

impl Zone {
    /// Its outlines on the ground around `at`, `[x, y, z, facing]`.
    fn outlines(&self, at: [f32; 4], grown: f32) -> Vec<Vec<[f32; 3]>> {
        const STEP: f32 = 6.0;
        let steps = (self.arc / STEP).ceil().max(3.0) as usize;
        let middle = at[3] + self.turn;
        let edge = |radius: f32| -> Vec<[f32; 3]> {
            (0..=steps)
                .map(|i| {
                    let a = middle - self.arc / 2.0 + self.arc * i as f32 / steps as f32;
                    let (sin, cos) = a.to_radians().sin_cos();
                    [at[0] + radius * cos, at[1] + radius * sin, at[2] + 0.1]
                })
                .collect()
        };
        let mut outer = edge(self.radius * grown);
        let mut inner = edge(self.inner * grown);
        inner.reverse();
        if self.arc >= 360.0 {
            return match self.inner > 0.0 {
                true => vec![outer, inner],
                false => vec![outer],
            };
        }
        if self.inner > 0.0 {
            outer.extend(inner);
        } else {
            outer.push([at[0], at[1], at[2] + 0.1]);
        }
        vec![outer]
    }
}

impl Trail {
    /// The arrow as far as `part` of its way: a strip, and the head at its end.
    fn outlines(&self, part: f32) -> Vec<Vec<[f32; 3]>> {
        let flat = |a: [f32; 3], b: [f32; 3]| (b[0] - a[0]).hypot(b[1] - a[1]);
        let whole: f32 = self.places.windows(2).map(|w| flat(w[0], w[1])).sum();
        let mut left = whole * part;
        let mut line = vec![self.places[0]];
        for w in self.places.windows(2) {
            let long = flat(w[0], w[1]);
            let u = (left / long.max(1e-3)).min(1.0);
            line.push(std::array::from_fn(|i| w[0][i] + (w[1][i] - w[0][i]) * u));
            left -= long;
            if left <= 0.0 {
                break;
            }
        }
        // Each place's sides, square to the way through it.
        let half = self.width / 2.0;
        let side = |i: usize, by: f32| -> [f32; 3] {
            let (a, b) = (line[i.saturating_sub(1)], line[(i + 1).min(line.len() - 1)]);
            let long = flat(a, b).max(1e-3);
            let [x, y, z] = line[i];
            [
                x - (b[1] - a[1]) / long * by,
                y + (b[0] - a[0]) / long * by,
                z + 0.1,
            ]
        };
        let end = line.len() - 1;
        let (a, b) = (line[end - 1], line[end]);
        let long = flat(a, b).max(1e-3);
        let tip = 3.0 * self.width;
        let ahead = [
            b[0] + (b[0] - a[0]) / long * tip,
            b[1] + (b[1] - a[1]) / long * tip,
            b[2] + 0.1,
        ];
        let mut out: Vec<[f32; 3]> = (0..=end).map(|i| side(i, half)).collect();
        out.extend([side(end, half * 3.0), ahead, side(end, -half * 3.0)]);
        out.extend((0..=end).rev().map(|i| side(i, -half)));
        vec![out]
    }
}

impl Edit {
    /// Everything that is there from one second to another.
    pub fn written(&self) -> impl Iterator<Item = (&'static str, f64, f64)> + '_ {
        let titles = self.title.iter().map(|t| ("title", t.at, t.until));
        let pins = self.pin.iter().map(|p| ("pin", p.at, p.until));
        let zones = self.zone.iter().map(|z| ("zone", z.at, z.until));
        let trails = self.trail.iter().map(|t| ("trail", t.at, t.until));
        let pictures = self.picture.iter().map(|p| ("picture", p.at, p.until));
        let cards = self.card.iter().map(|c| ("card", c.at, c.until));
        let all = titles.chain(pins).chain(zones);
        all.chain(trails).chain(pictures).chain(cards)
    }

    pub fn colours(&self) -> impl Iterator<Item = &String> {
        let titles = self.title.iter().map(|t| &t.colour);
        let lines = self.line.iter().map(|l| &l.colour);
        let says = self.say.iter().map(|s| &s.colour);
        let pins = self.pin.iter().map(|p| &p.colour);
        let zones = self.zone.iter().map(|z| &z.colour);
        let trails = self.trail.iter().map(|t| &t.colour);
        let rows = self.card.iter().flat_map(|c| &c.rows).map(|r| &r.colour);
        let all = titles.chain(lines).chain(says).chain(pins);
        all.chain(zones).chain(trails).chain(rows)
    }

    /// The units that something is drawn on between two seconds.
    pub fn watched(&self, a: f64, b: f64) -> Vec<String> {
        let pins = self.pin.iter().map(|p| (&p.who, p.at, p.until));
        let zones = self.zone.iter().map(|z| (&z.who, z.at, z.until));
        let mut out: Vec<String> = Vec::new();
        for (who, at, until) in pins.chain(zones) {
            if let Some(who) = who.as_ref().filter(|_| at < b && until > a) {
                if !out.contains(who) {
                    out.push(who.clone());
                }
            }
        }
        out
    }

    /// The images of the edit, and the icons of its cards.
    pub fn pictures_shown(&self) -> Vec<Picture> {
        let mut out = self.picture.clone();
        for card in &self.card {
            for (i, row) in card.rows.iter().enumerate() {
                let Some(icon) = &row.icon else { continue };
                out.push(Picture {
                    at: card.at + row.after,
                    until: card.until,
                    file: icon.clone(),
                    x: (CARD[0] + CARD_EDGE + CARD_ICON / 2.0) / W,
                    y: card.row(i) / H,
                    width: CARD_ICON / W,
                });
            }
        }
        out
    }

    /// What lies on the world, and the cards' panels. `tracks` are those of the cuts.
    pub fn under(&self, tracks: &[Track], fps: u32) -> String {
        const SIZE: [f32; 2] = [W as f32, H as f32];
        let mut sheet = Sheet::new(&self.font);
        for (track, (first, end)) in tracks.iter().zip(self.pictures(fps)) {
            for n in first..end {
                let t = f64::from(n) / f64::from(fps);
                let i = (n - first) as usize;
                let Some(frame) = track.frames.get(i) else {
                    continue;
                };
                let on = |at: f64, until: f64| at <= t && t < until;
                let find = |who: &Option<String>, place: Option<[f32; 3]>| match who {
                    Some(who) => track.place(i, who),
                    None => place.map(|[x, y, z]| [x, y, z, 0.0]),
                };
                let flat = |shapes: Vec<Vec<[f32; 3]>>| -> Vec<Vec<[f32; 2]>> {
                    shapes.iter().map(|s| frame.shape(s, SIZE)).collect()
                };
                for z in self.zone.iter().filter(|z| on(z.at, z.until)) {
                    let at = find(&z.who, z.place);
                    let shapes = at.map(|at| flat(z.outlines(at, grown(t - z.at, 0.3))));
                    if let Some(text) = shapes.and_then(|s| on_the_ground(&z.colour, &s)) {
                        sheet.put_once(0, n as usize, fps, &text);
                    }
                }
                for l in self.trail.iter().filter(|l| on(l.at, l.until)) {
                    let shapes = flat(l.outlines(grown(t - l.at, l.grow)));
                    if let Some(text) = on_the_ground(&l.colour, &shapes) {
                        sheet.put_once(0, n as usize, fps, &text);
                    }
                }
                for p in self.pin.iter().filter(|p| on(p.at, p.until)) {
                    let at = find(&p.who, p.place);
                    let at = at.and_then(|[x, y, z, _]| frame.point([x, y, z + p.up], SIZE));
                    let Some([x, y]) = at else { continue };
                    let pop = 100.0 * f64::from(grown(t - p.at, 0.15));
                    let text = format!(
                        "{{\\an2\\pos({x:.1},{y:.1})\\fs{:.0}\\bord5\\shad2\\fscx{pop:.0}\\fscy{pop:.0}\\1c&H{}&}}{}",
                        p.size,
                        bgr(&p.colour),
                        plain(&p.text)
                    );
                    sheet.put_once(1, n as usize, fps, &text);
                }
            }
        }
        for card in &self.card {
            let (left, right) = (CARD[0], CARD[1]);
            let top = H * card.y;
            let bottom = card.row(card.rows.len()) - CARD_ROW / 2.0 + CARD_EDGE / 2.0;
            let panel = format!(
                "{{\\an7\\pos(0,0)\\shad0\\bord4\\1c&H140C08&\\1a&H28&\\3c&H3C7896&\\fad(120,120)\\p1}}\
                 m {left:.0} {top:.0} l {right:.0} {top:.0} {right:.0} {bottom:.0} {left:.0} {bottom:.0}{{\\p0}}"
            );
            sheet.put(2, card.at, card.until, &panel);
        }
        sheet.0
    }

    /// The flashes, the words, and what the cards say.
    pub fn over(&self) -> String {
        let mut sheet = Sheet::new(&self.font);
        for cut in self.cut.iter().filter(|c| c.flash) {
            let flash = format!(
                "{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&HFFFFFF&\\fad(0,170)\\p1}}\
                 m 0 0 l {W} 0 l {W} {H} l 0 {H}{{\\p0}}"
            );
            sheet.put(0, cut.at, cut.at + 0.2, &flash);
        }
        for card in &self.card {
            let mut text = |after: f64,
                            an: u32,
                            x: f64,
                            y: f64,
                            size: f64,
                            colour: &str,
                            text: &str| {
                let text = format!(
                    "{{\\an{an}\\pos({x:.0},{y:.0})\\fs{size}\\bord3\\shad2\\fad(120,120)\\1c&H{}&}}{}",
                    bgr(colour),
                    plain(text)
                );
                sheet.put(1, card.at + after, card.until, &text);
            };
            if !card.title.is_empty() {
                let y = H * card.y + CARD_TITLE / 2.0;
                text(0.0, 5, W / 2.0, y, 64.0, "FFD100", &card.title);
            }
            for (i, row) in card.rows.iter().enumerate() {
                let y = card.row(i);
                let icon = row.icon.as_ref().map_or(0.0, |_| CARD_ICON + CARD_EDGE);
                let x = CARD[0] + CARD_EDGE + icon;
                text(row.after, 4, x, y, 50.0, &row.colour, &row.text);
                if !row.note.is_empty() {
                    text(
                        row.after,
                        6,
                        CARD[1] - CARD_EDGE,
                        y,
                        50.0,
                        "FFFFFF",
                        &row.note,
                    );
                }
            }
        }
        let spoken = self.spoken();
        for line in self.line.iter().chain(&spoken) {
            line.put(&mut sheet);
        }
        for t in &self.title {
            let text = format!(
                "{{\\pos({:.0},{:.0})\\fs{:.0}\\1c&H{}&\\fscx125\\fscy125\
                 \\t(0,120,\\fscx100\\fscy100)}}{}",
                W / 2.0,
                H * t.y,
                t.size,
                bgr(&t.colour),
                plain(&t.text)
            );
            sheet.put(2, t.at, t.until, &text);
        }
        sheet.0
    }

    /// What is said, as lines of words that light up: a new line for a new sentence, and before one
    /// gets too long to take in at a glance.
    fn spoken(&self) -> Vec<Line> {
        const LONG: usize = 24;
        const STAYS: f64 = 0.7;
        let mut out: Vec<Line> = Vec::new();
        for s in &self.say {
            let mut words: Vec<(String, f64)> = Vec::new();
            let mut done = |words: &mut Vec<(String, f64)>, until: f64| {
                out.push(Line {
                    words: std::mem::take(words),
                    until,
                    size: s.size,
                    y: s.y,
                    colour: s.colour.clone(),
                });
            };
            for (i, (word, at)) in s.words.iter().enumerate() {
                words.push((word.clone(), s.at + at));
                let long: usize = words.iter().map(|(w, _)| w.chars().count() + 1).sum();
                match s.words.get(i + 1) {
                    None => done(&mut words, s.at + at + STAYS),
                    Some((next, then)) => {
                        let ended = word.ends_with(['.', '?', '!', '…']);
                        if ended || long + next.chars().count() > LONG {
                            // A line does not wait through a long pause.
                            done(&mut words, s.at + then.min(at + 2.0 * STAYS));
                        }
                    }
                }
            }
        }
        // Whoever speaks next takes the space.
        for i in 1..out.len() {
            let next = out[i].words[0].1;
            if out[i - 1].until > next && out[i - 1].words.last().is_some_and(|w| w.1 < next) {
                out[i - 1].until = next;
            }
        }
        out
    }
}

impl Line {
    /// The line once for each of its words, with that word lit.
    fn put(&self, sheet: &mut Sheet) {
        let lit = format!(
            "{{\\r\\1c&H{}&\\fscx122\\fscy122\\t(0,140,\\fscx104\\fscy104)",
            bgr(&self.colour)
        );
        for (i, (_, at)) in self.words.iter().enumerate() {
            let until = self.words.get(i + 1).map_or(self.until, |(_, at)| *at);
            let mut text = format!(
                "{{\\pos({:.0},{:.0})\\fs{:.0}}}",
                W / 2.0,
                H * self.y,
                self.size
            );
            for (j, (word, _)) in self.words.iter().enumerate() {
                // The word being sung is lit and jumps; those to come wait in grey.
                text.push_str(match j.cmp(&i) {
                    std::cmp::Ordering::Less => "{\\r\\1c&HFFFFFF&",
                    std::cmp::Ordering::Equal => &lit,
                    std::cmp::Ordering::Greater => "{\\r\\1c&HFFFFFF&\\1a&H70&\\3a&H70&",
                });
                let _ = write!(text, "\\fs{:.0}}}{}", self.size, plain(word));
                if j + 1 < self.words.len() && !word.ends_with("\\N") {
                    text.push(' ');
                }
            }
            sheet.put(1, *at, until, &text);
        }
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

#[cfg(test)]
mod tests {
    use super::*;
    use crate::edit::tests::{EDIT, TALK};
    use wenilla_take::Frame;

    #[test]
    fn words_light_up_one_at_a_time() {
        let s = Edit::parse(EDIT).unwrap().over();
        assert!(s.contains("Dialogue: 1,0:00:00.50,0:00:01.25,"), "{s}");
        assert!(s.contains("Dialogue: 1,0:00:01.25,0:00:02.00,"), "{s}");
        assert!(s.contains("Dialogue: 0,0:00:01.01,0:00:01.21,"), "{s}");
        // Colours are blue first here, and a brace in the text is no command.
        assert!(s.contains("&H0080FF&"), "{s}");
        assert!(s.trim_end().ends_with("}40"), "{s}");
        assert_eq!(clock(3661.239), "1:01:01.24");
    }

    #[test]
    fn speech_is_written_a_sentence_at_a_time() {
        let edit = Edit::parse(&format!("{EDIT}{TALK}")).unwrap();
        let lines = edit.spoken();
        assert_eq!(lines.len(), 2);
        assert_eq!(lines[0].words, [("One.".to_string(), 0.9)]);
        assert!((lines[0].until - 1.4).abs() < 1e-9 && (lines[1].until - 2.4).abs() < 1e-9);
        assert!(edit.over().contains("&H6E9CC7&"));
    }

    const GUIDE: &str = r#"
        [[pin]]
        at = 0.5
        until = 1.5
        text = "ADA"
        who = "Ada"
        up = 2.0
        [[zone]]
        at = 0.0
        until = 0.5
        place = [10.0, 0.0, -2.0]
        radius = 3.0
        arc = 90.0
        [[card]]
        at = 1.0
        until = 2.0
        y = 0.1
        title = "LOOT"
        rows = [{ icon = "a.png", text = "Sword", note = "8%" }, { text = "Shield", after = 0.5 }]
    "#;

    /// A camera at the origin that looks north, at Ada ten yards off.
    fn track(frames: usize) -> Track {
        let frame = Frame {
            ahead: [1.0, 0.0, 0.0],
            right: [0.0, -1.0, 0.0],
            up: [0.0, 0.0, 1.0],
            fov: 90.0,
            places: vec![Some([10.0, 0.0, -2.0, 0.0])],
            ..Default::default()
        };
        Track {
            names: vec!["Ada".into()],
            frames: vec![frame; frames],
        }
    }

    #[test]
    fn a_pin_and_a_zone_are_drawn_where_the_camera_sees_them() {
        let edit = Edit::parse(&format!("{EDIT}{GUIDE}")).unwrap();
        // The cuts share the pin between them, and only it needs a unit's place.
        assert_eq!(edit.watched(0.0, 0.4), Vec::<String>::new());
        assert_eq!(edit.watched(0.0, 1.0), ["Ada"]);
        let sheet = edit.under(&[track(61), track(119)], 60);
        let count = |what: &str| sheet.lines().filter(|l| l.contains(what)).count();
        assert_eq!((count("ADA"), count("\\p4")), (60, 30));
        assert!(sheet.contains("\\pos(540.0,960.0)"), "{sheet}");
    }

    #[test]
    fn a_wedge_opens_to_the_front_and_a_ring_has_a_hole() {
        let mut zone = Edit::parse(&format!("{EDIT}{GUIDE}"))
            .unwrap()
            .zone
            .remove(0);
        let shape = zone.outlines([0.0, 0.0, 0.0, 90.0], 1.0);
        assert_eq!(shape.len(), 1);
        // Facing west, all of it is to the west.
        assert!(shape[0].iter().all(|p| p[1] >= -1e-4), "{shape:?}");
        (zone.arc, zone.inner) = (360.0, 1.0);
        assert_eq!(zone.outlines([0.0; 4], 1.0).len(), 2);
    }

    #[test]
    fn a_trail_reaches_its_end_as_it_grows() {
        let trail = Trail {
            at: 0.0,
            until: 1.0,
            places: vec![[0.0; 3], [10.0, 0.0, 0.0], [10.0, 10.0, 0.0]],
            width: 1.0,
            grow: 1.0,
            colour: lit(),
        };
        let far = |part: f32, axis: usize| {
            let all = trail.outlines(part).remove(0);
            all.iter().map(|p| p[axis]).fold(f32::MIN, f32::max)
        };
        // Its head is three widths long.
        assert!((far(0.25, 0) - 8.0).abs() < 0.01, "{}", far(0.25, 0));
        assert!((far(1.0, 1) - 13.0).abs() < 0.01, "{}", far(1.0, 1));
        assert!(far(0.0, 0).is_finite());
    }

    #[test]
    fn a_card_lists_its_rows_with_their_icons() {
        let edit = Edit::parse(&format!("{EDIT}{GUIDE}")).unwrap();
        let shown = edit.pictures_shown();
        assert_eq!(shown.len(), 1);
        assert!(shown[0].laid(3, 0, 0.5).starts_with("[3:v]scale=44:"));
        let over = edit.over();
        assert!(
            over.contains("Dialogue: 1,0:00:01.50,0:00:02.00,"),
            "{over}"
        );
        assert!(over.contains("}8%"), "{over}");
    }
}
