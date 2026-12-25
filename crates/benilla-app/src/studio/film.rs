//! The film's clock and camera.
//!
//! A film runs through five stages. The world is entered; the take plays quickly up to just before
//! the shot, unseen; the clock then stands still until everything around the camera has loaded;
//! it runs up to the shot at film speed, so nothing is caught mid-fade; and it rolls.

use std::time::Duration;

use benilla_assets::coords::{bevy_to_wow, wow_to_bevy};
use benilla_world::dev_state::DebugState;
use benilla_world::schedule::WorldStage;
use benilla_world::terrain_stream::WorldLoadProgress;
use benilla_world::view::{world_fovy, FovZoom, WorldCamera};
use bevy::platform::time::Instant;
use bevy::prelude::*;
use bevy::time::{Real, TimeUpdateStrategy};
use wenilla_take::Shot;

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
    /// The number of the picture this frame draws, while the camera rolls.
    pub(super) picture: Option<u32>,
    /// Where each subject was last seen, for one that leaves view.
    seen: std::collections::HashMap<String, [f32; 3]>,
    minute: Option<u32>,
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

    /// The scene's time between two pictures: less than a picture lasts in slow motion.
    fn step(&self) -> f64 {
        self.frame * self.shot.speed
    }
}

pub(super) fn build(app: &mut App, plugin: &StudioPlugin) {
    let shot = plugin.shot.clone();
    let mark = shot.mark.as_deref().map_or(0.0, |name| {
        plugin.take.mark(name).unwrap_or_else(|| {
            error!("studio: the take has no mark `{name}`; counting from its start");
            0.0
        })
    });
    let from = mark + shot.from;
    let (replay, known) = Replay::new(&plugin.take, from, &shot.hide);
    let (wire, events) = crossbeam_channel::unbounded();
    crate::film_clock::set(Duration::ZERO);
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
            shot,
            replay,
            wire,
            known,
            picture: None,
            seen: Default::default(),
            minute: plugin.minute,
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
    if film.stage == Stage::RunUp && film.now >= film.from - film.step() * 0.5 {
        info!("studio: rolling, {} pictures", film.pictures());
        film.stage = Stage::Roll;
    }
    if film.stage == Stage::Roll {
        let picture = ((film.now - film.from) / film.step()).round().max(0.0) as u32;
        film.picture = (picture < film.pictures()).then_some(picture);
        if film.picture.is_none() {
            film.stage = Stage::Done;
        }
    }
    crate::film_clock::set(Duration::from_secs_f64((film.now - *began).max(0.0)));
    for ev in film.replay.until(film.now) {
        let _ = film.wire.send(ev);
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
        Stage::Roll => film.step(),
        Stage::Enter | Stage::Load { .. } | Stage::Done => 0.0,
    };
    *strategy = TimeUpdateStrategy::ManualDuration(Duration::from_secs_f64(step));
}

/// Put the camera where the shot has it now.
fn aim(
    mut film: ResMut<Film>,
    format: Res<Format>,
    index: Res<GuidIndex>,
    units: Query<&Transform, Without<WorldCamera>>,
    mut camera: Query<&mut Transform, With<WorldCamera>>,
    mut zoom: ResMut<FovZoom>,
) {
    let film = &mut *film;
    for name in film.shot.subjects() {
        let at = film
            .replay
            .cast
            .find(name)
            .into_iter()
            .find_map(|guid| units.get(*index.0.get(&guid)?).ok());
        if let Some(at) = at {
            film.seen
                .insert(name.to_string(), bevy_to_wow(at.translation));
        }
    }
    let t = ((film.now - film.from) / film.shot.speed).max(0.0);
    let Some(pose) = film.shot.pose(t, |name| film.seen.get(name).copied()) else {
        return;
    };
    let (eye, look) = (wow_to_bevy(pose.eye), wow_to_bevy(pose.look));
    for mut at in &mut camera {
        *at = Transform::from_translation(eye).looking_at(look, Vec3::Y);
    }
    let aspect = format.width as f32 / format.height as f32;
    zoom.0 = pose.fov.to_radians() / world_fovy(aspect);
}
