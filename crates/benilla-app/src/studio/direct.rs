//! What a shot has the actors do beyond what the take recorded: heads that turn, mouths that
//! move with a voice, a body carried through the air, and the lamps the scene is lit with.

use benilla_assets::coords::wow_to_bevy;
use benilla_assets::{AnimClip, ModelAnimations};
use benilla_world::lighting::{
    LightingConsumeSet, LightingResolveSet, WorldPointLight, WowLighting,
};
use benilla_world::rig_anim::{PosePost, RigPose};
use benilla_world::schedule::WorldStage;
use bevy::prelude::*;
use wenilla_take::{bearing, Gait, Light, Place};

use super::film::Film;
use crate::creature_anim::move_flags::{FALLING, FALLING_FAR, FORWARD};
use crate::net::{GuidIndex, ObjectStore, RemoteMotion};

/// How far a neck turns, degrees; what is asked beyond it is not done.
const NECK_TURN: f32 = 75.0;
const NECK_TILT: f32 = 35.0;
/// The spine's part of a turn of the head.
const SPINE_SHARE: f32 = 0.3;
/// The part of the way a head has left to go after a second, and the jaw's reach in degrees.
const NECK_LAG: f32 = 0.004;
const JAW_REACH: f32 = 24.0;
/// A body turns over about its middle, yards above its feet.
const MIDDLE: f32 = 1.0;

/// A floor is looked for this far above a place, yards, and twice as far below it.
const FLOOR_REACH: f32 = 3.0;

/// The `AnimationData.dbc` row of standing about.
const STAND: u16 = 0;

pub(super) fn build(app: &mut App) {
    app.add_systems(Update, (carry, light).chain().after(WorldStage::Net))
        // Before the animations are chosen, so that a new body's first is not a fidget either.
        .add_systems(
            Update,
            settle
                .after(WorldStage::Net)
                .before(crate::vm_pass::VmPass::End),
        )
        .add_systems(
            Update,
            expose.after(LightingResolveSet).before(LightingConsumeSet),
        )
        .add_systems(PostUpdate, act.in_set(PosePost));
}

/// The spine, head and jaw bones of a player model by race and gender, as `benilla-extract
/// m2bones` lists them (key bones 4, 6 and 7).
fn face_bones(race: u8, gender: u8) -> Option<[usize; 3]> {
    Some(match (race, gender) {
        (1, 0) => [20, 64, 77],
        (1, 1) => [21, 63, 76],
        (2, 0) => [23, 65, 80],
        (2, 1) => [23, 69, 83],
        (3, 0) => [25, 68, 86],
        (3, 1) => [24, 64, 82],
        (4, 0) => [21, 63, 77],
        (4, 1) => [23, 69, 84],
        (5, 0) => [23, 65, 83],
        (5, 1) => [23, 65, 85],
        (6, 0) => [23, 71, 87],
        (6, 1) => [24, 71, 90],
        (7, _) => [21, 61, 74],
        (8, 0) => [26, 72, 82],
        (8, 1) => [26, 66, 80],
        _ => return None,
    })
}

/// The names of those whose face the shot moves.
fn faces(shot: &wenilla_take::Shot) -> Vec<&str> {
    let mut names: Vec<&str> = Vec::new();
    let talkers = shot.talk.iter().map(|t| t.who.as_str());
    for name in talkers.chain(shot.gaze.iter().map(|g| g.who.as_str())) {
        if !names.contains(&name) {
            names.push(name);
        }
    }
    names
}

/// Whoever the shot directs does not fidget: a stretch or a look around comes at random, and
/// takes them out of a close picture.
fn settle(film: Res<Film>, index: Res<GuidIndex>, mut units: Query<&mut ModelAnimations>) {
    for name in faces(film.shot()) {
        let Some(&entity) = film.guid(name).and_then(|g| index.0.get(&g)) else {
            continue;
        };
        let Ok(mut anims) = units.get_mut(entity) else {
            continue;
        };
        let fidgets = |c: &AnimClip| c.anim_id == STAND && c.variation_next.is_some();
        if anims.clips.iter().any(fidgets) {
            for clip in anims.clips.iter_mut().filter(|c| fidgets(c)) {
                clip.variation_next = None;
            }
        }
    }
}

/// A face the shot moves.
#[derive(Component, Default)]
struct Face {
    /// Where the head is turned now, degrees left and up of the body's front.
    turn: f32,
    tilt: f32,
    begun: bool,
    /// Per bone, the animation's own rotation and what was last written over it. A bone that still
    /// holds the latter was not posed anew, and turning it again would add up.
    held: [(Quat, Quat); 3],
}

/// Turn the heads and open the mouths of the shot's actors, over whatever they are playing.
fn act(
    mut commands: Commands,
    film: Res<Film>,
    index: Res<GuidIndex>,
    time: Res<Time>,
    mut units: Query<(
        &Transform,
        &ObjectStore,
        &mut RigPose,
        Option<&mut Face>,
        &GlobalTransform,
    )>,
    roots: Query<&GlobalTransform>,
) {
    let shot = film.shot();
    let t = film.shot_time();
    for name in faces(shot) {
        let Some(&entity) = film.guid(name).and_then(|g| index.0.get(&g)) else {
            continue;
        };
        let Ok((at, store, mut rig, face, _)) = units.get_mut(entity) else {
            continue;
        };
        let Some(mut face) = face else {
            commands.entity(entity).insert(Face::default());
            continue;
        };
        let (race, gender) = (store.0.unit_race(), store.0.unit_gender());
        let Some(bones) = face_bones(race.unwrap_or(0), gender.unwrap_or(0)) else {
            continue;
        };
        if bones.iter().any(|&b| b >= rig.locals.len()) {
            continue;
        }
        let gaze = shot
            .gaze
            .iter()
            .rfind(|g| g.who == name && g.at <= t.max(0.0));
        let (turn, tilt) = gaze.map_or((0.0, 0.0), |g| {
            let there = g.toward.as_deref().and_then(|n| film.place(n));
            let there = there.zip(film.place(name)).map_or(0.0, |(to, from)| {
                let front = at.rotation * wow_to_bevy([1.0, 0.0, 0.0]);
                let front = front.x.atan2(front.z).to_degrees() + 180.0;
                wrap(bearing(from, to) - front)
            });
            (
                (there + g.turn).clamp(-NECK_TURN, NECK_TURN),
                g.tilt.clamp(-NECK_TILT, NECK_TILT),
            )
        });
        let left = if face.begun {
            NECK_LAG.powf(time.delta_secs())
        } else {
            0.0
        };
        face.begun = true;
        face.turn = turn + (face.turn - turn) * left;
        face.tilt = tilt + (face.tilt - tilt) * left;
        let open: f32 = shot
            .talk
            .iter()
            .filter(|k| k.who == name)
            .map(|k| k.open(t))
            .fold(0.0, f32::max);
        // A voice moves the head a little too.
        let nod = open * 3.0;

        let root = roots
            .get(rig.joints_root)
            .map_or(at.rotation, |g| g.rotation());
        let up = Vec3::Y;
        let left_of = at.rotation * wow_to_bevy([0.0, 1.0, 0.0]);
        // About a unit's left, a positive turn tips it forward.
        let turned = |yaw: f32, tilt: f32| {
            Quat::from_axis_angle(up, yaw.to_radians())
                * Quat::from_axis_angle(left_of, -tilt.to_radians())
        };
        let world = [
            turned(face.turn * SPINE_SHARE, 0.0),
            turned(face.turn * (1.0 - SPINE_SHARE), face.tilt + nod),
        ];
        for (slot, &bone) in bones.iter().enumerate() {
            let now = rig.locals[bone].rotation;
            let (base, last) = face.held[slot];
            let base = if now == last { base } else { now };
            let out = if slot == 2 {
                let jaw = Quat::from_axis_angle(
                    wow_to_bevy([0.0, 1.0, 0.0]),
                    (open * JAW_REACH).to_radians(),
                );
                base * jaw
            } else {
                let mut g = base;
                let mut b = rig.parents[bone];
                while let Ok(p) = usize::try_from(b) {
                    g = rig.locals[p].rotation * g;
                    b = rig.parents[p];
                }
                let g = root * g;
                base * (g.inverse() * world[slot] * g)
            }
            .normalize();
            face.held[slot] = (base, out);
            if out != now {
                rig.locals[bone].rotation = out;
                rig.pose_dirty = true;
            }
        }
    }
}

/// Put every unit that a path carries where the path has it.
fn carry(
    film: Res<Film>,
    index: Res<GuidIndex>,
    points: benilla_world::world_point::WorldPoint,
    solid: benilla_world::collision::WorldCollision,
    mut units: Query<(&mut Transform, Option<&mut RemoteMotion>)>,
) {
    let t = film.shot_time();
    for path in &film.shot().path {
        let Some(&entity) = film.guid(&path.who).and_then(|g| index.0.get(&g)) else {
            continue;
        };
        let Ok((mut at, motion)) = units.get_mut(entity) else {
            continue;
        };
        let mut place = path.at(t.max(0.0));
        if path.ground {
            let ground = points.terrain_height_under(wow_to_bevy(place.place));
            place.place[2] += ground.unwrap_or(0.0);
        }
        if path.floor {
            let from = wow_to_bevy(place.place) + Vec3::Y * FLOOR_REACH;
            if let Some(hit) = solid.ray_body(from, Dir3::NEG_Y, 3.0 * FLOOR_REACH) {
                place.place[2] += FLOOR_REACH - hit.distance;
            }
        }
        let (spot, turn) = stand(&place);
        at.translation = spot;
        at.rotation = turn;
        if let Some(mut motion) = motion {
            motion.wow_pos = place.place;
            motion.orientation = place.yaw.unwrap_or(0.0).to_radians();
            motion.body = None;
            motion.jump_xy_vel = [0.0; 2];
            motion.pending.clear();
            let ahead = path.at(t.max(0.0) + 0.05).place;
            let pace = (ahead[0] - place.place[0]).hypot(ahead[1] - place.place[1]) / 0.05;
            (motion.flags, motion.speed, motion.vertical_velocity) = match path.how {
                Gait::Stand => (0, 0.0, 0.0),
                Gait::Run if pace < 0.1 => (0, 0.0, 0.0),
                Gait::Run => (FORWARD, pace, 0.0),
                Gait::Fall => (FALLING | FALLING_FAR, 0.0, -1.0),
            };
        }
    }
}

/// A place as a body's transform, turned over about its middle and not its feet.
fn stand(p: &Place) -> (Vec3, Quat) {
    let turn = Quat::from_rotation_y(p.yaw.unwrap_or(0.0).to_radians())
        * Quat::from_axis_angle(wow_to_bevy([0.0, 1.0, 0.0]), -p.pitch.to_radians())
        * Quat::from_axis_angle(wow_to_bevy([1.0, 0.0, 0.0]), p.roll.to_radians());
    let middle = Vec3::Y * MIDDLE;
    (wow_to_bevy(p.place) + middle - turn * middle, turn)
}

/// One of the shot's lamps, by its number.
#[derive(Component)]
struct Lamp(usize);

fn light(
    mut commands: Commands,
    film: Res<Film>,
    mut lamps: Query<(&Lamp, &mut Transform, &mut WorldPointLight)>,
    mut lit: Local<bool>,
) {
    let shot = film.shot();
    if !*lit {
        *lit = true;
        for (i, l) in shot.light.iter().enumerate() {
            commands.spawn((
                Lamp(i),
                Transform::default(),
                Visibility::default(),
                WorldPointLight {
                    color: l.color,
                    intensity: 0.0,
                    range: l.range,
                },
            ));
        }
    }
    let t = film.shot_time() as f32;
    for (lamp, mut at, mut bulb) in &mut lamps {
        let l = &shot.light[lamp.0];
        let Some(place) = lamp_place(l, |name| film.place(name)) else {
            continue;
        };
        at.translation = wow_to_bevy(place);
        // Three swings that never fall in step look like a flame.
        let n = lamp.0 as f32;
        let swing = ((t * 9.1 + n).sin() + (t * 14.3 + 2.0 * n).sin() + (t * 23.7).sin()) / 3.0;
        bulb.intensity = 4.0 * std::f32::consts::PI * (1.0 + l.flicker * swing);
    }
}

/// Brighten or dim the light the world itself has.
fn expose(
    film: Res<Film>,
    mut light: ResMut<WowLighting>,
    // What was last written, and what it was made from: a light that still reads so was not
    // resolved anew, and dimming it again would add up.
    mut held: Local<Option<[[f32; 3]; 4]>>,
) {
    let by = film.shot().exposure;
    if by == 1.0 {
        return;
    }
    let now = [light.ambient, light.diffuse];
    let own = match *held {
        Some([a, d, was_a, was_d]) if now == [a, d] => [was_a, was_d],
        _ => now,
    };
    let [a, d] = own.map(|c| c.map(|v| v * by));
    if now != [a, d] {
        (light.ambient, light.diffuse) = (a, d);
    }
    *held = Some([a, d, own[0], own[1]]);
}

fn lamp_place(l: &Light, place: impl Fn(&str) -> Option<[f32; 3]>) -> Option<[f32; 3]> {
    let base = match l.around.as_deref() {
        Some(name) => place(name)?,
        None => [0.0; 3],
    };
    let turn = match l.toward.as_deref() {
        Some(name) => bearing(base, place(name)?).to_radians(),
        None => 0.0,
    };
    let (sin, cos) = turn.sin_cos();
    let [x, y, z] = l.place;
    Some([
        base[0] + x * cos - y * sin,
        base[1] + x * sin + y * cos,
        base[2] + z,
    ])
}

/// Degrees within half a circle either way.
fn wrap(d: f32) -> f32 {
    (d + 180.0).rem_euclid(360.0) - 180.0
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_body_turns_over_about_its_middle() {
        let place = |pitch| Place {
            at: 0.0,
            place: [1.0, 2.0, 3.0],
            yaw: Some(90.0),
            pitch,
            roll: 0.0,
        };
        let (upright, turn) = stand(&place(0.0));
        assert!((upright - wow_to_bevy([1.0, 2.0, 3.0])).length() < 1e-4);
        // Facing 90 is west, the game's +y.
        let front = turn * wow_to_bevy([1.0, 0.0, 0.0]);
        assert!((front - wow_to_bevy([0.0, 1.0, 0.0])).length() < 1e-4);
        // On its head, the feet are twice the middle's height up, and head back is belly up.
        let (over, _) = stand(&place(180.0));
        assert!((over - upright - Vec3::Y * 2.0 * MIDDLE).length() < 1e-4);
        let belly = stand(&place(90.0)).1 * wow_to_bevy([1.0, 0.0, 0.0]);
        assert!((belly - Vec3::Y).length() < 1e-4, "{belly}");
    }

    #[test]
    fn a_lamp_turns_with_the_one_it_faces() {
        let l = Light {
            around: Some("Ada".into()),
            toward: Some("Bo".into()),
            place: [2.0, 0.0, 1.0],
            color: [1.0; 3],
            range: 5.0,
            flicker: 0.0,
        };
        let who = |n: &str| {
            Some(if n == "Ada" {
                [5.0; 3]
            } else {
                [5.0, 9.0, 5.0]
            })
        };
        let at = lamp_place(&l, who).unwrap();
        assert!((at[0] - 5.0).abs() + (at[1] - 7.0).abs() + (at[2] - 6.0).abs() < 1e-4);
        assert_eq!(lamp_place(&l, |_| None), None);
    }

    #[test]
    fn a_turn_takes_the_short_way() {
        assert_eq!(
            (wrap(350.0), wrap(-190.0), wrap(20.0)),
            (-10.0, 170.0, 20.0)
        );
    }
}
