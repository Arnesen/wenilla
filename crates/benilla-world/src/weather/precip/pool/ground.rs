//! The ground height cache without its whole-cache clears. Dropping every cell each time the
//! camera climbed 8 yd or the map outgrew its bound re-cast the whole rain footprint, some 17,000
//! rays, within a second. Here far cells are swept at most once a frame, and a cell whose answer
//! may have changed keeps its old height until a per-frame ray budget reaches it.

use avian3d::prelude::{SpatialQuery, SpatialQueryFilter};
use bevy::platform::collections::HashMap;
use bevy::prelude::*;

use crate::collision::ColliderEpoch;
use crate::view::WorldCamera;

use super::{CELL, MISS_DEPTH};

/// Rays a frame may spend on refreshing cells that already have an answer. New cells are not
/// budgeted: without a height a drop has nowhere to land.
const REFRESH_RAYS: u32 = 96;
/// A cell cast from a plane farther than this from the asking one is refreshed: the ray start
/// decides which roofs it sees. The cleared cache served answers up to 16 yd apart, and the rain
/// and snow planes are 7.5 yd apart, so 12 keeps the two kinds from refreshing each other's cells.
const STORY: f32 = 12.0;
/// Past this the old answer is not worth serving (a fall, a teleport): cast now, budget or not.
const STORY_MAX: f32 = 32.0;
/// Near the eye a cell is refreshed after this much camera travel, about what the whole-cache
/// clear came to at full rain: a transport's deck moves without any collider being attached.
const NEAR: f32 = 30.0;
const NEAR_TRAVEL: f32 = 24.0;
/// Cells above which the far ones are swept, well over the footprint of a full storm.
const SWEEP_CELLS: usize = 40_000;
/// Growth allowed after a sweep that freed little, so that it does not run every frame.
const SWEEP_GROWTH: usize = 10_000;
/// Planar radius a sweep keeps: the rain box's corner (92 yd), its wind lead and its drift.
/// Too small would only cost rays, never a different answer.
const SWEEP_KEEP: f32 = 160.0;
/// Collider changes are gathered this long before the cells are declared old: they stream in
/// for seconds on end, and each round re-casts the footprint once.
const COLLIDER_ROUND_S: f32 = 6.0;
/// A collider attached more recently than this may not be in the physics tree yet.
const COLLIDER_SETTLE_S: f32 = 0.25;

#[derive(Clone, Copy)]
struct Ground {
    y: f32,
    /// The height the ray started from.
    cast_y: f32,
    /// [`HeightCache::travel`] at the cast.
    travel: f32,
    /// [`HeightCache::round`] at the cast.
    round: u32,
}

/// A lazy cache of the weather ground oracle (`0x67c760` → `0x6b7070`), the max of terrain and
/// the chunk's WMO and doodad hits, so drops land on roofs: one downward ray per cell.
#[derive(Resource, Default)]
pub(in crate::weather::precip) struct HeightCache {
    cells: HashMap<(i32, i32), Ground>,
    eye: Vec3,
    /// Planar yards the camera has moved.
    travel: f32,
    /// Bumped when the world's colliders have changed.
    round: u32,
    /// Rays left this frame for refreshes.
    rays: u32,
    /// Raised by a sweep that freed little; never under [`SWEEP_CELLS`].
    sweep_at: usize,
    epoch: u64,
    /// Seconds since the first collider change not yet covered by a round.
    changed_for: Option<f32>,
    /// Seconds since the last collider change.
    quiet_for: f32,
}

impl HeightCache {
    pub(in crate::weather::precip) fn ground_y(
        &mut self,
        x: f32,
        z: f32,
        cast_from_y: f32,
        spatial: &SpatialQuery,
        filter: &SpatialQueryFilter,
    ) -> f32 {
        self.lookup(x, z, cast_from_y, |from| {
            spatial
                .cast_ray(from, Dir3::NEG_Y, MISS_DEPTH + 50.0, true, filter)
                .map(|hit| hit.distance)
        })
    }

    /// The grid cell owning an XZ position.
    pub(in crate::weather::precip) fn key(x: f32, z: f32) -> (i32, i32) {
        ((x / CELL).floor() as i32, (z / CELL).floor() as i32)
    }

    fn centre(key: (i32, i32)) -> Vec2 {
        Vec2::new((key.0 as f32 + 0.5) * CELL, (key.1 as f32 + 0.5) * CELL)
    }

    /// [`Self::ground_y`] over any downward cast, which returns the distance to its hit.
    fn lookup(
        &mut self,
        x: f32,
        z: f32,
        cast_from_y: f32,
        cast: impl FnOnce(Vec3) -> Option<f32>,
    ) -> f32 {
        let key = Self::key(x, z);
        if let Some(cell) = self.cells.get(&key).copied() {
            let story = (cell.cast_y - cast_from_y).abs();
            if story <= STORY_MAX {
                let old = story > STORY
                    || cell.round != self.round
                    || (self.travel - cell.travel > NEAR_TRAVEL && self.planar(key) <= NEAR);
                if !old || self.rays == 0 {
                    return cell.y;
                }
                self.rays -= 1;
            }
        }
        let at = Self::centre(key);
        let y = cast(Vec3::new(at.x, cast_from_y, at.y))
            .map_or(cast_from_y - MISS_DEPTH, |distance| cast_from_y - distance);
        self.cells.insert(
            key,
            Ground {
                y,
                cast_y: cast_from_y,
                travel: self.travel,
                round: self.round,
            },
        );
        y
    }

    /// Planar distance from the eye to a cell.
    fn planar(&self, key: (i32, i32)) -> f32 {
        Self::centre(key).distance(self.eye.xz())
    }

    /// Opens a frame: refills the ray budget, follows the camera and the colliders, and sweeps the
    /// far cells once the map has outgrown its bound.
    fn begin_frame(&mut self, eye: Vec3, epoch: u64, dt: f32) {
        self.rays = REFRESH_RAYS;
        self.travel += self.eye.xz().distance(eye.xz());
        self.eye = eye;

        if epoch != self.epoch {
            self.epoch = epoch;
            self.quiet_for = 0.0;
            if self.changed_for.is_none() {
                self.changed_for = Some(0.0);
            }
        }
        self.quiet_for += dt;
        if let Some(waited) = self.changed_for {
            let waited = waited + dt;
            self.changed_for = if waited < COLLIDER_ROUND_S {
                Some(waited)
            } else {
                self.round = self.round.wrapping_add(1);
                // A change this fresh may be missed by the round it lands in: give it another.
                (self.quiet_for < COLLIDER_SETTLE_S).then_some(0.0)
            };
        }

        if self.cells.len() > self.sweep_at.max(SWEEP_CELLS) {
            let at = eye.xz();
            self.cells.retain(|key, _| {
                Self::centre(*key).distance_squared(at) <= SWEEP_KEEP * SWEEP_KEEP
            });
            self.sweep_at = self.cells.len() + SWEEP_GROWTH;
        }
    }
}

/// Runs [`HeightCache::begin_frame`] ahead of the frame's precip simulation.
pub(in crate::weather::precip) fn begin_ground_frame(
    time: Res<Time>,
    cam: Query<&GlobalTransform, With<WorldCamera>>,
    epoch: Option<Res<ColliderEpoch>>,
    mut heights: ResMut<HeightCache>,
) {
    let Ok(cam) = cam.single() else { return };
    let epoch = epoch.map_or(0, |e| e.get());
    heights.begin_frame(cam.translation(), epoch, time.delta_secs());
}

#[cfg(test)]
mod tests {
    use super::*;

    const DT: f32 = 1.0 / 60.0;

    /// The highest of `surfaces` at or under the ray's start.
    fn cast_onto(from: Vec3, surfaces: &[f32]) -> Option<f32> {
        surfaces
            .iter()
            .map(|y| from.y - y)
            .filter(|d| (0.0..=MISS_DEPTH + 50.0).contains(d))
            .min_by(f32::total_cmp)
    }

    fn hills(x: f32, z: f32) -> f32 {
        (x * 0.05).sin() * 6.0 + (z * 0.03).cos() * 9.0
    }

    /// Asks for every cell of a square around the eye; returns the rays it took.
    fn ask_square(
        cache: &mut HeightCache,
        eye: Vec3,
        half: f32,
        plane: f32,
        surfaces: &[f32],
    ) -> u32 {
        let mut casts = 0;
        let ((x0, z0), (x1, z1)) = (
            HeightCache::key(eye.x - half, eye.z - half),
            HeightCache::key(eye.x + half, eye.z + half),
        );
        for kx in x0..=x1 {
            for kz in z0..=z1 {
                let at = HeightCache::centre((kx, kz));
                cache.lookup(at.x, at.y, plane, |from| {
                    casts += 1;
                    cast_onto(from, surfaces)
                });
            }
        }
        casts
    }

    /// Over open ground the ray start does not matter, so every answer must equal a fresh cast,
    /// whatever was swept, refreshed or served old.
    #[test]
    fn open_ground_always_matches_a_fresh_cast() {
        let mut cache = HeightCache::default();
        let mut rng = 0x9E37_79B9_u32;
        for i in 0..1500 {
            // Half a mile along a climb.
            let eye = Vec3::new(i as f32 * 0.6, 20.0 + i as f32 * 0.05, 0.0);
            cache.begin_frame(eye, 0, DT);
            for _ in 0..200 {
                let mut axis = || (crate::weather::precip::rand01(&mut rng) - 0.5) * 130.0;
                let (x, z) = (eye.x + axis(), eye.z + axis());
                let got = cache.lookup(x, z, eye.y + 37.5, |from| {
                    Some(from.y - hills(from.x, from.z))
                });
                let at = HeightCache::centre(HeightCache::key(x, z));
                let want = hills(at.x, at.y);
                assert!((got - want).abs() < 1e-3, "frame {i}: {got} against {want}");
            }
        }
    }

    /// No frame of a run re-casts more than its new cells and the budget.
    #[test]
    fn a_run_never_casts_the_field_again() {
        let mut cache = HeightCache::default();
        let (half, step) = (62.0_f32, 0.5_f32);
        let side = (2.0 * half / CELL) as u32 + 2;
        let first = {
            cache.begin_frame(Vec3::ZERO, 0, DT);
            ask_square(&mut cache, Vec3::ZERO, half, 37.5, &[0.0])
        };
        assert!(first > 14_000);
        for i in 1..120 {
            let eye = Vec3::X * (i as f32 * step);
            cache.begin_frame(eye, 0, DT);
            let casts = ask_square(&mut cache, eye, half, 37.5, &[0.0]);
            assert!(casts <= side + REFRESH_RAYS, "frame {i}: {casts} rays");
        }
        // Standing still costs nothing once the cells near the eye are refreshed.
        let eye = Vec3::X * (119.0 * step);
        let mut casts = 0;
        for _ in 0..60 {
            cache.begin_frame(eye, 0, DT);
            casts = ask_square(&mut cache, eye, half, 37.5, &[0.0]);
        }
        assert_eq!(casts, 0);
    }

    /// Climbing past a roof: the cells turn over within the budget, not all at once.
    #[test]
    fn a_new_story_is_picked_up_under_the_budget() {
        let world = [0.0, 20.0];
        let mut cache = HeightCache::default();
        cache.begin_frame(Vec3::ZERO, 0, DT);
        let cells = ask_square(&mut cache, Vec3::ZERO, 10.0, 15.0, &world);
        let y = |cache: &mut HeightCache, plane| {
            cache.lookup(0.5, 0.5, plane, |from| cast_onto(from, &world))
        };
        assert!(y(&mut cache, 15.0).abs() < 1e-4, "under the roof");
        let mut frames = 0;
        loop {
            cache.begin_frame(Vec3::ZERO, 0, DT);
            let casts = ask_square(&mut cache, Vec3::ZERO, 10.0, 40.0, &world);
            if casts == 0 {
                break;
            }
            assert!(casts <= REFRESH_RAYS);
            frames += 1;
        }
        assert_eq!(frames, cells.div_ceil(REFRESH_RAYS));
        assert!((y(&mut cache, 40.0) - 20.0).abs() < 1e-4, "onto the roof");
    }

    /// A fall or a teleport does not wait for the budget.
    #[test]
    fn a_far_plane_is_cast_at_once() {
        let mut cache = HeightCache::default();
        cache.begin_frame(Vec3::ZERO, 0, DT);
        let cells = ask_square(&mut cache, Vec3::ZERO, 10.0, 100.0, &[0.0, 60.0]);
        assert!(cells > REFRESH_RAYS);
        assert_eq!(
            ask_square(&mut cache, Vec3::ZERO, 10.0, 50.0, &[0.0, 60.0]),
            cells
        );
        let y = cache.lookup(0.5, 0.5, 50.0, |_| None);
        assert!(y.abs() < 1e-4, "the bridge at 60 is overhead now, got {y}");
    }

    /// Cells cached before a building streamed in find it, even for a player standing still.
    #[test]
    fn a_streamed_collider_reaches_cached_cells() {
        let mut cache = HeightCache::default();
        cache.begin_frame(Vec3::ZERO, 0, DT);
        let before = cache.lookup(0.5, 0.5, 40.0, |_| None);
        assert!((before - (40.0 - MISS_DEPTH)).abs() < 1e-4);
        let mut found_at = None;
        for i in 0..600 {
            cache.begin_frame(Vec3::ZERO, 1, DT);
            let y = cache.lookup(0.5, 0.5, 40.0, |from| cast_onto(from, &[12.0]));
            if (y - 12.0).abs() < 1e-4 {
                found_at = Some(i as f32 * DT);
                break;
            }
        }
        let found_at = found_at.expect("the roof was never found");
        assert!((COLLIDER_ROUND_S - found_at).abs() < 0.5, "at {found_at} s");
    }

    /// While colliders keep attaching, rounds stay a [`COLLIDER_ROUND_S`] apart, and the last
    /// change still gets a round of its own.
    #[test]
    fn streaming_colliders_are_gathered_into_rounds() {
        let mut cache = HeightCache::default();
        let frames = (COLLIDER_ROUND_S * 2.5 / DT) as u64;
        for epoch in 1..=frames {
            cache.begin_frame(Vec3::ZERO, epoch, DT);
        }
        assert_eq!(cache.round, 2);
        for _ in 0..frames {
            cache.begin_frame(Vec3::ZERO, frames, DT);
        }
        assert_eq!(cache.round, 3);
        assert_eq!(cache.changed_for, None);
    }

    /// The sweep drops only what is out of reach, and does not run again at once.
    #[test]
    fn the_sweep_keeps_the_footprint() {
        let mut cache = HeightCache::default();
        cache.begin_frame(Vec3::ZERO, 0, DT);
        ask_square(&mut cache, Vec3::ZERO, 110.0, 37.5, &[0.0]);
        assert!(cache.cells.len() > SWEEP_CELLS);
        let eye = Vec3::X * 200.0;
        cache.begin_frame(eye, 0, DT);
        assert!(!cache.cells.is_empty() && cache.cells.len() < SWEEP_CELLS);
        assert!(cache.cells.keys().all(|k| cache.planar(*k) <= SWEEP_KEEP));
        assert!(cache.cells.contains_key(&HeightCache::key(100.0, 0.0)));
        assert!(cache.sweep_at.max(SWEEP_CELLS) > cache.cells.len());
    }
}
