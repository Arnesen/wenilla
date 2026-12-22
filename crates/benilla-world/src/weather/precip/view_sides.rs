//! The off-screen test for the precip push. The spawn boxes are centred on the eye, so most drops
//! are beside or behind the camera; skipping them before the billboard math saves the push, the
//! stream copies, the upload and the vertex work. Draw only: the simulation needs every drop.

use bevy::prelude::*;

/// The four lateral planes of the world camera, built from this frame's pose and projection
/// (the `Frustum` component may still be last frame's when the push runs).
#[derive(Clone, Copy)]
pub(super) struct ViewSides {
    eye: Vec3,
    /// Inward unit normal in world axes, and the plane's offset at the eye.
    sides: [(Vec3, f32); 4],
}

impl ViewSides {
    /// Admits everything.
    #[cfg(test)]
    pub(super) const OPEN: Self = Self {
        eye: Vec3::ZERO,
        sides: [(Vec3::ZERO, 0.0); 4],
    };

    pub(super) fn of(cam: &GlobalTransform, proj: &Projection) -> Self {
        let clip = proj.get_clip_from_view();
        let (x, y, w) = (clip.row(0), clip.row(1), clip.row(3));
        let right = cam.right().as_vec3();
        let up = cam.up().as_vec3();
        let back = -cam.forward().as_vec3();
        // A point is inside when `-w <= x <= w` and `-w <= y <= w` in clip space.
        let sides = [w + x, w - x, w + y, w - y].map(|p| {
            let n = p.truncate();
            let len = n.length();
            if !len.is_normal() {
                return (Vec3::ZERO, 0.0); // a degenerate projection culls nothing
            }
            let n = n / len;
            (right * n.x + up * n.y + back * n.z, p.w / len)
        });
        Self {
            eye: cam.translation(),
            sides,
        }
    }

    /// Can any part of a sphere at world `at` be on screen?
    pub(super) fn sees(&self, at: Vec3, radius: f32) -> bool {
        self.sees_offset(at - self.eye, radius)
    }

    /// [`Self::sees`] for a point already relative to the eye. Upstream's platform keeps its own
    /// path, where every drop is pushed.
    pub(super) fn sees_offset(&self, offset: Vec3, radius: f32) -> bool {
        cfg!(target_os = "macos") || self.sides.iter().all(|(n, d)| n.dot(offset) + d >= -radius)
    }
}

#[cfg(all(test, not(target_os = "macos")))]
mod tests {
    use super::super::pool::{Drop, Patter};
    use super::super::render::{push_flakes, push_patters, push_streaks, FlakeView};
    use super::super::{rand01, SNOW_PX_REF_HEIGHT};
    use super::*;
    use crate::particles::buffer::EffectVertex;

    const FOVY: f32 = 0.77;
    const ASPECT: f32 = 16.0 / 9.0;

    fn cameras() -> Vec<GlobalTransform> {
        let eye = Vec3::new(120.0, 40.0, -310.0);
        [
            Vec3::new(1.0, 0.0, 0.2),
            Vec3::new(-0.3, 0.9, 0.4),
            Vec3::new(0.1, -0.8, -1.0),
        ]
        .map(|dir| GlobalTransform::from(Transform::from_translation(eye).looking_to(dir, Vec3::Y)))
        .to_vec()
    }

    fn projection() -> Projection {
        Projection::Perspective(PerspectiveProjection {
            fov: FOVY,
            aspect_ratio: ASPECT,
            ..default()
        })
    }

    /// Eye-relative points to clip space.
    fn clip_from_offset(cam: &GlobalTransform) -> Mat4 {
        projection().get_clip_from_view() * Mat4::from_quat(cam.rotation().inverse())
    }

    /// Is every point beyond one same side of the screen, so that nothing can rasterise?
    fn off_screen(clip: &Mat4, offsets: &[Vec3]) -> bool {
        let at: Vec<Vec4> = offsets.iter().map(|p| *clip * p.extend(1.0)).collect();
        at.iter().all(|c| c.x > c.w)
            || at.iter().all(|c| c.x < -c.w)
            || at.iter().all(|c| c.y > c.w)
            || at.iter().all(|c| c.y < -c.w)
    }

    fn scatter(rng: &mut u32, half: f32) -> Vec3 {
        let mut axis = || (rand01(rng) - 0.5) * 2.0 * half;
        Vec3::new(axis(), axis() * 0.6, axis())
    }

    fn positions(verts: &[EffectVertex]) -> Vec<[f32; 3]> {
        verts.iter().map(|v| v.pos).collect()
    }

    /// Pushes each item through the open and the culled path. The culled stream must be the open
    /// one minus whole primitives, each of them off screen. Returns (kept, total).
    fn check(
        count: usize,
        clip: &Mat4,
        eye: Vec3,
        mut push: impl FnMut(&mut Vec<EffectVertex>, usize, bool),
    ) -> (usize, usize) {
        let (mut kept, mut total) = (0, 0);
        for i in 0..count {
            let (mut open, mut culled) = (Vec::new(), Vec::new());
            push(&mut open, i, false);
            push(&mut culled, i, true);
            if open.is_empty() {
                assert!(culled.is_empty());
                continue;
            }
            total += 1;
            if culled.is_empty() {
                let offsets: Vec<Vec3> = open.iter().map(|v| Vec3::from(v.pos) - eye).collect();
                assert!(off_screen(clip, &offsets), "item {i} was on screen");
            } else {
                kept += 1;
                assert_eq!(positions(&open), positions(&culled));
            }
        }
        (kept, total)
    }

    #[test]
    fn only_off_screen_streaks_are_dropped() {
        let mut rng = 0x1234_5678_u32;
        let tilt = Quat::from_axis_angle(Vec3::Z, 0.7);
        for cam in cameras() {
            let eye = cam.translation();
            let drops: Vec<Drop> = (0..4000)
                .map(|_| Drop {
                    pos: eye + scatter(&mut rng, 65.0),
                    vel: Vec3::new(5.0, -30.0, 7.0),
                    land_y: -1000.0,
                    cell: (0, 0),
                    age: 0.0,
                })
                .collect();
            let sides = ViewSides::of(&cam, &projection());
            let (kept, total) = check(drops.len(), &clip_from_offset(&cam), eye, |out, i, cull| {
                let sides = if cull { sides } else { ViewSides::OPEN };
                push_streaks(out, &drops[i..=i], tilt, eye, &sides);
            });
            assert_eq!(total, drops.len());
            assert!(
                kept > 0 && kept * 2 < total,
                "kept {kept} of {total}: a view this narrow should drop most of the box"
            );
        }
    }

    #[test]
    fn only_off_screen_patters_are_dropped() {
        let mut rng = 0x9E37_79B9_u32;
        for cam in cameras() {
            let eye = cam.translation();
            // Close in, so that many splashes straddle the screen edge.
            let patters: Vec<Patter> = (0..4000)
                .map(|_| Patter {
                    pos: eye + scatter(&mut rng, 4.0),
                    age: 0.1,
                    variant: 1,
                })
                .collect();
            let sides = ViewSides::of(&cam, &projection());
            let (right, up) = (cam.right().as_vec3(), cam.up().as_vec3());
            let (kept, total) = check(
                patters.len(),
                &clip_from_offset(&cam),
                eye,
                |out, i, cull| {
                    let sides = if cull { sides } else { ViewSides::OPEN };
                    push_patters(out, &patters[i..=i], right, up, &sides);
                },
            );
            assert!(kept > 0 && kept < total);
        }
    }

    #[test]
    fn only_off_screen_flakes_are_dropped() {
        let mut rng = 0x0BAD_CAFE_u32;
        for cam in cameras() {
            let eye = cam.translation();
            let flakes: Vec<Drop> = (0..4000)
                .map(|_| Drop {
                    pos: eye + scatter(&mut rng, 45.0),
                    vel: Vec3::NEG_Y,
                    land_y: -1000.0,
                    cell: (0, 0),
                    age: 2.0,
                })
                .collect();
            let view = |sides: ViewSides| FlakeView {
                eye,
                forward: cam.forward().as_vec3(),
                right: cam.right().as_vec3(),
                up: cam.up().as_vec3(),
                world_per_px: (FOVY * 0.5).tan() / SNOW_PX_REF_HEIGHT,
                sides,
            };
            let culling = view(ViewSides::of(&cam, &projection()));
            let open = view(ViewSides::OPEN);
            // Flake vertices are already eye-relative, hence the zero eye.
            let (kept, total) = check(
                flakes.len(),
                &clip_from_offset(&cam),
                Vec3::ZERO,
                |out, i, cull| {
                    let view = if cull { &culling } else { &open };
                    push_flakes(out, &flakes[i..=i], &[], view);
                },
            );
            assert!(kept > 0 && kept < total);
        }
    }

    /// The fallback camera's other projection: planes that do not pass through the eye.
    #[test]
    fn an_orthographic_view_keeps_its_own_box() {
        let cam = GlobalTransform::from(Transform::from_xyz(10.0, 0.0, 0.0));
        let mut ortho = OrthographicProjection::default_3d();
        ortho.area = Rect::new(-8.0, -4.0, 8.0, 4.0);
        let sides = ViewSides::of(&cam, &Projection::Orthographic(ortho));
        assert!(sides.sees(Vec3::new(17.0, 0.0, -20.0), 0.1));
        assert!(sides.sees(Vec3::new(18.5, 0.0, -20.0), 1.0));
        assert!(!sides.sees(Vec3::new(19.5, 0.0, -20.0), 1.0));
        assert!(!sides.sees(Vec3::new(10.0, 6.0, -20.0), 1.0));
    }
}
