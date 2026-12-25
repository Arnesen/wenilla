//! The film's clock and camera.
//!
//! A film runs through five stages. The world is entered; the take plays quickly up to just before
//! the shot, unseen; the clock then stands still until everything around the camera has loaded;
//! it runs up to the shot at film speed, so nothing is caught mid-fade; and it rolls.
//!
//! While it rolls, a picture is drawn as often as the shot has `samples`, each time a moment later
//! within the open shutter and from another spot on the lens. `frames` takes the mean, which is
//! what a real exposure is: moving things smear, things out of focus blur, and edges are smooth.

use std::time::Duration;

use benilla_assets::coords::{bevy_to_wow, wow_to_bevy};
use benilla_world::dev_state::DebugState;
use benilla_world::schedule::WorldStage;
use benilla_world::terrain_stream::WorldLoadProgress;
use benilla_world::view::{world_fovy, FovZoom, WorldCamera};
use bevy::camera::SubCameraView;
use bevy::platform::time::Instant;
use bevy::prelude::*;
use bevy::time::{Real, TimeUpdateStrategy};
use wenilla_take::{bearing, Frame, Shot, Track};

use super::replay::Replay;
use super::{Format, StudioPlugin};
use crate::client_state::ClientState;
use crate::net::{GuidIndex, NetEvents};

/// A frame's worth of film time before the shot's run-up: long, since nobody sees it, and still
/// under the quarter second bevy's game clock takes in one step.
const SKIP_STEP: f64 = 0.1;
/// Film seconds played at film speed before the first picture.
const RUN_UP: f64 = 3.0;
/// The world must have read as loaded for this many frames, and the clock have stood for this long
/// by the wall, before the run-up: models and textures arrive after the ground they stand on.
const LOADED_FRAMES: u32 = 60;
const LOADED_WALL: Duration = Duration::from_secs(6);
/// A world that has not loaded by now will not.
const LOAD_LIMIT: Duration = Duration::from_secs(180);

#[derive(Debug, Clone, Copy, PartialEq)]
enum Stage {
    Enter,
    Skip,
    Load { since: Instant, ready: u32 },
    RunUp,
    Roll,
    Done,
}

#[derive(Resource)]
pub(super) struct Film {
    stage: Stage,
    shot: Shot,
    /// The take's second the shot starts at.
    from: f64,
    /// The take's second it is now.
    now: f64,
    frame: f64,
    replay: Replay,
    /// The world's events go in here, where the socket's thread would put them.
    wire: crossbeam_channel::Sender<benilla_protocol::SessionEvent>,
    known: Vec<benilla_protocol::SessionEvent>,
    /// The number of the picture this frame draws, while the camera rolls, and which of its
    /// samples.
    pub(super) picture: Option<(u32, u32)>,
    /// Frames drawn since the camera rolled.
    drawn: u32,
    /// The shot's acts still to come, soonest first. A spell that takes time is here twice: with
    /// the time it takes, and as it goes off.
    acts: std::collections::VecDeque<(f64, wenilla_take::Act)>,
    /// Where each subject was last seen, for one that leaves view.
    seen: std::collections::HashMap<String, [f32; 3]>,
    minute: Option<u32>,
    /// Where everything was in each picture so far.
    pub(super) track: Track,
}

impl Film {
    /// How many pictures the shot has.
    pub(super) fn pictures(&self) -> u32 {
        (self.shot.seconds / self.frame).round().max(1.0) as u32
    }

    /// Whether every picture has been drawn.
    pub(super) fn done(&self) -> bool {
        self.stage == Stage::Done
    }

    /// The scene's time from the drawing `sample` of a picture to the next: the samples share the
    /// time the shutter is open, and the last one waits for the next picture.
    fn step(&self, sample: u32) -> f64 {
        let picture = self.frame * self.shot.speed;
        let between = picture * self.shot.shutter / f64::from(self.shot.samples);
        if sample + 1 < self.shot.samples {
            between
        } else {
            picture - between * f64::from(self.shot.samples - 1)
        }
    }

    pub(super) fn shot(&self) -> &Shot {
        &self.shot
    }

    /// Seconds into the shot; below zero before it.
    pub(super) fn shot_time(&self) -> f64 {
        (self.now - self.from) / self.shot.speed
    }

    /// Have an act arrive as if the realm had sent it.
    fn perform(&self, act: &wenilla_take::Act) {
        use benilla_protocol::messages::{AttackerState, ObjectFields};
        use benilla_protocol::SessionEvent;
        /// `UNIT_FIELD_BYTES_1`, whose low byte is the stand state.
        const FIELD_UNIT_BYTES_1: u16 = 138;
        /// `UNIT_FIELD_BYTES_2`, whose low byte is what is in hand.
        const FIELD_UNIT_BYTES_2: u16 = 164;
        const TARGET_FLAG_UNIT: u16 = 2;
        let Some(who) = self.guid(&act.who) else {
            warn!("studio: {} is not here to act", act.who);
            return;
        };
        let target = act.toward.as_deref().and_then(|name| self.guid(name));
        let field = |index, value| SessionEvent::ObjectValues {
            guid: who,
            fields: ObjectFields::from_pairs(&[(index, value)]),
        };
        let ev = if let Some(emote_id) = act.emote {
            SessionEvent::Emote {
                guid: who,
                emote_id,
            }
        } else if let Some(state) = act.stand {
            field(FIELD_UNIT_BYTES_1, u32::from(state))
        } else if let Some(draw) = act.draw {
            field(FIELD_UNIT_BYTES_2, u32::from(draw))
        } else if let Some(victim) = &act.strike {
            let Some(victim) = self.guid(victim) else {
                warn!("studio: {victim} is not here to be struck");
                return;
            };
            SessionEvent::AttackerState(AttackerState {
                attacker: who,
                victim,
                // A plain swing that lands.
                hit_info: 2,
                damage: 1,
                victim_state: 1,
                absorb: 0,
                resist: 0,
                blocked: 0,
                melee_spell_id: 0,
                school: 0,
            })
        } else if let Some(spell_id) = act.cast {
            if act.takes > 0.0 {
                SessionEvent::SpellStart {
                    caster: who,
                    spell_id,
                    cast_flags: 2,
                    cast_time_ms: (act.takes * self.shot.speed * 1000.0) as u32,
                    target,
                    ammo_display_id: None,
                }
            } else {
                SessionEvent::SpellGo {
                    caster: who,
                    spell_id,
                    cast_flags: 0,
                    hits: vec![target.unwrap_or(who)],
                    misses: Vec::new(),
                    target,
                    go_target: None,
                    target_mask: target.map_or(0, |_| TARGET_FLAG_UNIT),
                    source: None,
                    dest: None,
                    ammo_display_id: None,
                    item_caster: None,
                    unit_caster: who,
                }
            }
        } else {
            return;
        };
        let _ = self.wire.send(ev);
    }

    /// The first unit that goes by `name`.
    pub(super) fn guid(&self, name: &str) -> Option<u64> {
        self.replay.cast.find(name).first().copied()
    }

    /// Where a subject of the shot is, or was last seen.
    pub(super) fn place(&self, name: &str) -> Option<[f32; 3]> {
        self.seen.get(name).copied()
    }
}

pub(super) fn build(app: &mut App, plugin: &StudioPlugin) {
    let mut shot = plugin.shot.clone();
    let mark = shot.mark.as_deref().map_or(0.0, |name| {
        plugin.take.mark(name).unwrap_or_else(|| {
            error!("studio: the take has no mark `{name}`; counting from its start");
            0.0
        })
    });
    let from = mark + shot.from;
    let (mut replay, known) = Replay::new(&plugin.take, from, &shot.hide, shot.tabards);
    match super::guest::arrive(&shot) {
        Ok(guests) => replay.invite(guests),
        Err(e) => error!("studio: a guest is missing: {e:#}"),
    }
    let still = super::guest::places(&shot);
    shot.path.extend(still);
    let (wire, events) = crossbeam_channel::unbounded();
    crate::film_clock::set(Duration::ZERO);
    let mut acts: Vec<(f64, wenilla_take::Act)> = Vec::new();
    for act in &shot.act {
        acts.push((act.at, act.clone()));
        if act.takes > 0.0 {
            let going = wenilla_take::Act {
                takes: 0.0,
                ..act.clone()
            };
            acts.push((act.at + act.takes, going));
        }
    }
    acts.sort_by(|a, b| a.0.total_cmp(&b.0));
    super::direct::build(app);
    app.insert_resource(NetEvents::from_take(events))
        .insert_resource(TimeUpdateStrategy::ManualDuration(Duration::ZERO))
        // No names float over anyone's head.
        .insert_resource(crate::nameplates::NameConfig {
            player: false,
            npc: false,
            own: false,
            player_guild: false,
            player_pvp_title: false,
        })
        .insert_resource(Film {
            stage: Stage::Enter,
            from,
            now: replay.begins(),
            frame: 1.0 / f64::from(plugin.format.fps),
            minute: shot.minute.or(plugin.minute),
            track: Track {
                names: shot.watch.clone(),
                frames: Vec::new(),
            },
            shot,
            replay,
            wire,
            known,
            picture: None,
            drawn: 0,
            acts: acts.into(),
            seen: Default::default(),
        })
        .add_systems(Update, run_clock.before(WorldStage::Net))
        .add_systems(Update, aim.in_set(WorldStage::Present));
}

/// Take the frame's step of film time, hand the world what arrived in it, and choose the next step.
fn run_clock(
    mut commands: Commands,
    mut film: ResMut<Film>,
    real: Res<Time<Real>>,
    state: Res<State<ClientState>>,
    mut next: ResMut<NextState<ClientState>>,
    progress: Res<WorldLoadProgress>,
    mut strategy: ResMut<TimeUpdateStrategy>,
    mut debug: ResMut<DebugState>,
    mut clear: ResMut<ClearColor>,
    mut began: Local<f64>,
) {
    let film = &mut *film;
    let run_up = (film.from - RUN_UP).max(film.replay.begins());
    match film.stage {
        Stage::Enter => {
            if *state.get() != ClientState::InWorld {
                // The map is named here, since start-up names one of its own.
                commands.insert_resource(benilla_world::world_map::CurrentMap(film.replay.map));
                next.set(ClientState::InWorld);
                return;
            }
            *began = film.now;
            for ev in film.known.drain(..) {
                let _ = film.wire.send(ev);
            }
            info!(
                "studio: map {}, from second {:.2} of the take",
                film.replay.map, film.now
            );
            film.stage = Stage::Skip;
        }
        Stage::Load { since, ready } => {
            let loaded = progress.is_ready() && progress.presentable();
            let ready = if loaded { ready + 1 } else { 0 };
            film.stage = Stage::Load { since, ready };
            if ready >= LOADED_FRAMES && since.elapsed() >= LOADED_WALL {
                info!("studio: loaded in {:.1} s", since.elapsed().as_secs_f32());
                film.stage = Stage::RunUp;
            } else if since.elapsed() >= LOAD_LIMIT {
                warn!("studio: the world never finished loading; filming what there is");
                film.stage = Stage::RunUp;
            }
        }
        _ => {}
    }
    film.now += real.delta_secs_f64();
    if film.stage == Stage::Skip && film.now >= run_up - 1e-6 {
        film.stage = Stage::Load {
            since: Instant::now(),
            ready: 0,
        };
    }
    if film.stage == Stage::RunUp && film.now >= film.from - 1e-5 {
        info!(
            "studio: rolling from second {:.2}, {} pictures",
            film.now,
            film.pictures()
        );
        film.stage = Stage::Roll;
    }
    if film.stage == Stage::Roll {
        let samples = film.shot.samples;
        let picture = film.drawn / samples;
        film.picture = (picture < film.pictures()).then_some((picture, film.drawn % samples));
        film.drawn += 1;
        if film.picture.is_none() {
            film.stage = Stage::Done;
        }
    }
    if matches!(film.stage, Stage::RunUp | Stage::Roll) {
        let t = film.shot_time();
        while let Some((_, act)) = film.acts.pop_front_if(|(at, _)| *at <= t) {
            film.perform(&act);
        }
    }
    crate::film_clock::set(Duration::from_secs_f64((film.now - *began).max(0.0)));
    for ev in film.replay.until(film.now) {
        if !(film.shot.quiet && is_a_performance(&ev)) {
            let _ = film.wire.send(ev);
        }
    }
    if let Some([r, g, b]) = film.shot.backdrop {
        debug.lighting.disable_sky_dome = true;
        clear.0 = Color::linear_rgb(r, g, b);
    }
    if let Some(minute) = film.minute {
        debug.lighting.follow_server_time = false;
        debug.lighting.manual_minute = minute;
    }
    let step = match film.stage {
        Stage::Skip => SKIP_STEP.min(run_up - film.now).max(0.0),
        Stage::RunUp => film.frame.min(film.from - film.now).max(1e-6),
        Stage::Roll => film.step(film.picture.map_or(0, |(_, sample)| sample)),
        Stage::Enter | Stage::Load { .. } | Stage::Done => 0.0,
    };
    *strategy = TimeUpdateStrategy::ManualDuration(Duration::from_secs_f64(step));
}

/// The attachment at a model's mouth, which `Ada's head` in a shot stands for.
const MOUTH: u16 = 17;
/// The part of the way to a head the camera has left after a second: it follows as a person
/// would, not nailed to every nod.
const HEAD_LAG: f32 = 0.02;

/// Put the camera where the shot has it now.
fn aim(
    mut film: ResMut<Film>,
    format: Res<Format>,
    index: Res<GuidIndex>,
    units: Query<&Transform, Without<WorldCamera>>,
    mut camera: Query<(&mut Transform, &mut Camera), With<WorldCamera>>,
    mut zoom: ResMut<FovZoom>,
    points: crate::entities::AttachPoints,
    time: Res<Time>,
) {
    let film = &mut *film;
    let follow = 1.0 - HEAD_LAG.powf(time.delta_secs());
    for subject in film.shot.subjects() {
        let of_head = subject.strip_suffix("'s head");
        let name = of_head.unwrap_or(subject);
        let at = film.replay.cast.find(name).into_iter().find_map(|guid| {
            let entity = *index.0.get(&guid)?;
            Some((entity, units.get(entity).ok()?.translation))
        });
        let Some((entity, mut at)) = at else {
            continue;
        };
        if of_head.is_some() {
            at = points.point(entity, MOUTH, at);
            if let Some(&last) = film.seen.get(subject) {
                at = wow_to_bevy(last).lerp(at, follow);
            }
        }
        film.seen.insert(subject.to_string(), bevy_to_wow(at));
    }
    let t = film.shot_time().max(0.0);
    let Some(pose) = film.shot.pose(t, |name| film.seen.get(name).copied()) else {
        return;
    };
    let (eye, look) = (wow_to_bevy(pose.eye), wow_to_bevy(pose.look));
    let aspect = format.width as f32 / format.height as f32;
    zoom.0 = pose.fov.to_radians() / world_fovy(aspect);
    let mut stand = Transform::from_translation(eye).looking_at(look, Vec3::Y);
    let [lean, nod, yaw] = hand(t + film.from, film.shot.shake);
    stand.rotate_local(Quat::from_euler(
        EulerRot::YXZ,
        yaw,
        nod,
        lean - pose.roll.to_radians(),
    ));
    if let Some((_, 0)) = film.picture {
        let axis = |a: Dir3| bevy_to_wow(*a);
        let places = film.shot.watch.iter().map(|name| {
            let guid = film.replay.cast.find(name).first().copied()?;
            let at = units.get(*index.0.get(&guid)?).ok()?;
            let ahead = bevy_to_wow(at.rotation * wow_to_bevy([1.0, 0.0, 0.0]));
            let [x, y, z] = bevy_to_wow(at.translation);
            Some([x, y, z, bearing([0.0; 3], ahead)])
        });
        let frame = Frame {
            eye: bevy_to_wow(stand.translation),
            ahead: axis(stand.forward()),
            right: axis(stand.right()),
            up: axis(stand.up()),
            fov: pose.fov,
            places: places.collect(),
        };
        film.track.frames.push(frame);
    }
    let size = Vec2::new(format.width as f32, format.height as f32);
    let window = film
        .picture
        .filter(|_| film.shot.samples > 1)
        .map(|(_, sample)| {
            let (grain, lens) = scatter(sample, film.shot.samples);
            let lens = lens * film.shot.aperture;
            stand.translation += stand.right() * lens.x + stand.up() * lens.y;
            // Slides the picture back so that what is in focus stays where it was.
            let pixels = size.y / 2.0 / (pose.fov.to_radians() / 2.0).tan() / pose.focus;
            SubCameraView {
                full_size: size.as_uvec2(),
                offset: grain + Vec2::new(-lens.x, lens.y) * pixels,
                size: size.as_uvec2(),
            }
        });
    for (mut at, mut camera) in &mut camera {
        *at = stand;
        camera.sub_camera_view = window;
    }
}

/// How a hand lets the camera stray at second `t`: radians of lean, nod and turn, within `degrees`
/// or so. Slow swings that never line up.
fn hand(t: f64, degrees: f32) -> [f32; 3] {
    let swing = |a: f64, b: f64, c: f64| {
        let s = (t * a).sin() * 0.55 + (t * b + 1.3).sin() * 0.3 + (t * c + 4.1).sin() * 0.15;
        (s as f32 * degrees).to_radians()
    };
    [
        swing(0.9, 2.3, 5.1) * 0.5,
        swing(1.1, 2.9, 6.7),
        swing(0.7, 1.9, 7.3),
    ]
}

/// Sample `i` of `n`: its place within a pixel, from the pixel's middle, and on a lens of radius
/// one. Both cover their area evenly for any `n`, and neither goes along with the order of `i`,
/// which is the order in time.
fn scatter(i: u32, n: u32) -> (Vec2, Vec2) {
    let fraction = |base: u32| {
        let (mut i, mut f, mut out) = (i + 1, 1.0, 0.0);
        while i > 0 {
            f /= base as f32;
            out += f * (i % base) as f32;
            i /= base;
        }
        out
    };
    let grain = Vec2::new(fraction(2), fraction(3)) - 0.5;
    // A step without a common factor with `n` visits every ring of the disc once.
    let step = (n * 5 / 8..).find(|s| gcd(*s, n) == 1).unwrap_or(1);
    let ring = (i * step % n) as f32;
    let radius = ((ring + 0.5) / n as f32).sqrt();
    let turn = ring * 2.399_963_2;
    (grain, Vec2::from_angle(turn) * radius)
}

fn gcd(a: u32, b: u32) -> u32 {
    if b == 0 {
        a.max(1)
    } else {
        gcd(b, a % b)
    }
}

/// Whether an event is something a unit does for a moment, over what it is and where.
fn is_a_performance(ev: &benilla_protocol::SessionEvent) -> bool {
    use benilla_protocol::SessionEvent as E;
    matches!(
        ev,
        E::SpellStart { .. }
            | E::SpellGo { .. }
            | E::SpellChainTargets { .. }
            | E::PlaySpellVisual { .. }
            | E::Emote { .. }
            | E::TextEmote { .. }
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn samples_cover_the_pixel_and_the_lens_evenly() {
        for n in [1, 8, 16, 24, 32, 64] {
            let all: Vec<(Vec2, Vec2)> = (0..n).map(|i| scatter(i, n)).collect();
            assert!(all
                .iter()
                .all(|(g, l)| g.abs().max_element() <= 0.5 && l.length() <= 1.0));
            if n >= 16 {
                let mean =
                    |f: fn(&(Vec2, Vec2)) -> Vec2| all.iter().map(f).sum::<Vec2>() / n as f32;
                assert!(mean(|s| s.0).length() < 0.06, "{n}: {}", mean(|s| s.0));
                assert!(mean(|s| s.1).length() < 0.06, "{n}: {}", mean(|s| s.1));
            }
            let mut rings: Vec<u32> = all
                .iter()
                .map(|(_, l)| (l.length_squared() * n as f32) as u32)
                .collect();
            rings.sort_unstable();
            rings.dedup();
            assert_eq!(rings.len(), n as usize, "every ring once");
        }
    }

    #[test]
    fn a_hand_strays_no_further_than_told() {
        for i in 0..1000 {
            let [lean, nod, turn] = hand(f64::from(i) * 0.05, 1.0);
            let most = lean.abs().max(nod.abs()).max(turn.abs());
            assert!(most <= 1.001f32.to_radians());
        }
        assert_eq!(hand(3.0, 0.0), [0.0; 3]);
    }
}
