//! What keeps a UI rebuild cheap between frames: the pooled mesh write that leaves the 3D world's
//! change probes alone, the pan gate's rounding allowance, and the vertex buffers lent back to
//! the next rebuild.

use bevy::prelude::*;

use super::{Run, StoredRun};

/// Rewrite a pooled batch mesh in place and announce it to the render world by hand.
///
/// `Assets::insert` queues its event in the store, and flushing that queue is what arms bevy's
/// `AssetChanged<Mesh3d>` filters, which then hash every `Mesh3d` row in the world. The render
/// extraction reads only the message, so the message alone still uploads the new vertices. The
/// caller re-inserts the batch's `Mesh2d`, whose `Changed` drives the 2D bounds and
/// specialization.
pub(super) fn rewrite_mesh(
    meshes: &mut Assets<Mesh>,
    events: &mut MessageWriter<AssetEvent<Mesh>>,
    id: AssetId<Mesh>,
    mesh: Mesh,
) {
    match meshes.get_mut_untracked(id) {
        Some(slot) => {
            *slot = mesh;
            events.write(AssetEvent::Modified { id });
        }
        None => {
            let _ = meshes.insert(id, mesh);
        }
    }
}

/// How far a vertex may sit from its base plus the run's pan, in px: an eighth-bit subpixel, the
/// finest step the rasterizer resolves. A minimap tile's far edge is `left + size` rounded in f32,
/// so its corners never move by exactly one delta. Measured against the stored base each time, so
/// it cannot add up.
const PAN_SLACK: f32 = 1.0 / 256.0;

/// Whether `new` is `base` moved by `d`, to within [`PAN_SLACK`].
pub(super) fn panned_by(base: [f32; 3], new: [f32; 3], d: Vec2) -> bool {
    (new[0] - (base[0] + d.x)).abs() <= PAN_SLACK
        && (new[1] - (base[1] + d.y)).abs() <= PAN_SLACK
        && new[2] == base[2]
}

/// Emptied vertex buffers by run slot, lent to the next rebuild's run in the same slot, which is
/// nearly always the same size.
#[derive(Default)]
pub(super) struct SpareRuns(Vec<Buffers>);

#[derive(Default)]
struct Buffers {
    positions: Vec<[f32; 3]>,
    uvs: Vec<[f32; 2]>,
    colors: Vec<[f32; 4]>,
    indices: Vec<u32>,
}

impl SpareRuns {
    /// Give a fresh, still empty `run` the buffers slot `slot` last gave back.
    pub(super) fn lend(&mut self, slot: usize, run: &mut Run) {
        let Some(b) = self.0.get_mut(slot).map(std::mem::take) else {
            return;
        };
        run.positions = b.positions;
        run.uvs = b.uvs;
        run.colors = b.colors;
        run.indices = b.indices;
    }

    /// Take back the buffers of a run slot `slot` no longer holds.
    pub(super) fn keep(&mut self, slot: usize, old: StoredRun) {
        if self.0.len() <= slot {
            self.0.resize_with(slot + 1, Buffers::default);
        }
        self.0[slot] = Buffers {
            positions: emptied(old.positions),
            uvs: emptied(old.uvs),
            colors: emptied(old.colors),
            indices: emptied(old.indices),
        };
    }
}

/// `v` emptied, or dropped when it is far larger than what it last held: slots shift as runs come
/// and go, and otherwise each would grow to the largest run that ever passed through it.
fn emptied<T>(mut v: Vec<T>) -> Vec<T> {
    if v.capacity() > 4 * v.len() + 64 {
        return Vec::new();
    }
    v.clear();
    v
}

#[cfg(test)]
mod tests {
    use bevy::asset::RenderAssetUsages;
    use bevy::mesh::VertexAttributeValues;
    use bevy::render::render_resource::{Extent3d, TextureDimension, TextureFormat};
    use bevy::window::PrimaryWindow;

    use super::super::{
        rebuild_ui_mesh, UiMeshCost, UiQuad, UiQuadBatch, UiQuadMaterial, UiQuads, UiWhiteTexture,
    };
    use super::*;

    /// How often the 3D world's mesh filter matched, summed over frames.
    #[derive(Resource, Default)]
    struct Probed(usize);

    /// The rebuild with no renderer, and an `AssetChanged<Mesh3d>` probe after the event flush.
    fn app() -> App {
        let mut app = App::new();
        app.add_plugins((MinimalPlugins, bevy::asset::AssetPlugin::default()))
            .init_asset::<Mesh>()
            .init_asset::<UiQuadMaterial>()
            .init_asset::<Image>()
            .init_resource::<UiQuads>()
            .init_resource::<UiMeshCost>()
            .init_resource::<Probed>()
            .insert_resource(crate::ui_script::UiCostWanted(true))
            .insert_resource(UiWhiteTexture(Handle::default()))
            .add_systems(Update, rebuild_ui_mesh)
            .add_systems(
                Last,
                |hit: Query<(), AssetChanged<Mesh3d>>, mut n: ResMut<Probed>| {
                    n.0 += hit.iter().count();
                },
            );
        app.world_mut().spawn((Window::default(), PrimaryWindow));
        app
    }

    fn quad(x: f32, y: f32, size: f32) -> UiQuad {
        UiQuad {
            rect: Rect::new(x, y, x + size, y + size),
            ..default()
        }
    }

    fn draw(app: &mut App, quads: Vec<UiQuad>) {
        let mut q = app.world_mut().resource_mut::<UiQuads>();
        q.quads = quads;
        q.dirty = true;
        app.update();
    }

    fn rewrites(app: &App) -> usize {
        app.world().resource::<UiMeshCost>().rewrites
    }

    /// Every batch's vertices where they draw, pan applied, bottom batch first.
    fn drawn(app: &mut App) -> Vec<Vec<[f32; 2]>> {
        let mut batches = app
            .world_mut()
            .query_filtered::<(&Mesh2d, &Transform), With<UiQuadBatch>>();
        let world = app.world();
        let mut rows: Vec<_> = batches.iter(world).collect();
        rows.sort_by(|a, b| a.1.translation.z.total_cmp(&b.1.translation.z));
        let meshes = world.resource::<Assets<Mesh>>();
        rows.into_iter()
            .map(|(mesh, at)| {
                let Some(VertexAttributeValues::Float32x3(p)) = meshes
                    .get(&mesh.0)
                    .and_then(|m| m.attribute(Mesh::ATTRIBUTE_POSITION))
                else {
                    panic!("a batch has float positions");
                };
                p.iter()
                    .map(|p| [p[0] + at.translation.x, p[1] + at.translation.y])
                    .collect()
            })
            .collect()
    }

    /// The rewrite reaches the render world's reader with the new vertices, and no `Mesh3d` filter
    /// wakes, even for a row holding that very mesh. A tracked write is the control.
    #[test]
    fn a_rewrite_is_announced_without_arming_the_3d_filters() {
        let mut app = app();
        draw(&mut app, vec![quad(0.0, 0.0, 64.0)]);
        let batch = app
            .world_mut()
            .query_filtered::<&Mesh2d, With<UiQuadBatch>>()
            .single(app.world())
            .expect("one batch")
            .0
            .clone();
        app.world_mut().spawn(Mesh3d(batch.clone()));
        app.update();
        app.world_mut().resource_mut::<Probed>().0 = 0;
        let mut cursor = app
            .world()
            .resource::<Messages<AssetEvent<Mesh>>>()
            .get_cursor_current();

        draw(&mut app, vec![quad(0.0, 0.0, 32.0)]);
        assert_eq!(rewrites(&app), 1, "a new size is a new mesh");
        let heard: Vec<_> = cursor
            .read(app.world().resource::<Messages<AssetEvent<Mesh>>>())
            .copied()
            .collect();
        assert_eq!(heard, [AssetEvent::Modified { id: batch.id() }]);
        assert_eq!(app.world().resource::<Probed>().0, 0);
        let width = |p: &[[f32; 2]]| p[1][0] - p[0][0];
        assert_eq!(width(&drawn(&mut app)[0]), 32.0);

        app.world_mut()
            .resource_mut::<Assets<Mesh>>()
            .get_mut(&batch)
            .expect("the pooled mesh");
        app.update();
        assert_eq!(app.world().resource::<Probed>().0, 1, "the control");
    }

    /// A shrinking run count keeps its meshes, so growing back adds none: an `Added` event arms
    /// the same filters.
    #[test]
    fn a_run_count_that_breathes_adds_no_mesh() {
        let mut app = app();
        // The images differ, so each quad is a run.
        let art: Vec<Handle<Image>> = (0..4)
            .map(|_| {
                app.world_mut()
                    .resource_mut::<Assets<Image>>()
                    .add(Image::new_fill(
                        Extent3d::default(),
                        TextureDimension::D2,
                        &[255; 4],
                        TextureFormat::Rgba8Unorm,
                        RenderAssetUsages::default(),
                    ))
            })
            .collect();
        let runs = |n: usize| -> Vec<UiQuad> {
            (0..n)
                .map(|i| UiQuad {
                    texture: Some(art[i].clone()),
                    z_key: i as u128,
                    ..quad(40.0 * i as f32, 0.0, 32.0)
                })
                .collect()
        };
        let ids = |app: &App| -> std::collections::HashSet<AssetId<Mesh>> {
            app.world().resource::<Assets<Mesh>>().ids().collect()
        };
        draw(&mut app, runs(4));
        let first = ids(&app);
        assert_eq!(first.len(), 4);
        for n in [1, 3, 4, 2, 4] {
            draw(&mut app, runs(n));
            assert_eq!(drawn(&mut app).len(), n);
            assert_eq!(ids(&app), first, "{n} runs");
        }
    }

    /// A tile panning over fractional positions, whose far edge rounds on its own, is one mesh
    /// moved by its transform, and draws within the slack of where a fresh build puts it.
    #[test]
    fn a_rounded_pan_moves_the_entity_and_not_the_mesh() {
        let mut app = app();
        let at = |k: u32| quad(1390.37 + k as f32 * 0.137, 61.013 + k as f32 * 0.211, 71.68);
        draw(&mut app, vec![at(0)]);
        for k in 1..200 {
            draw(&mut app, vec![at(k)]);
            assert_eq!(rewrites(&app), 0, "step {k}");
        }
        let panned = drawn(&mut app);
        let mut fresh = self::app();
        draw(&mut fresh, vec![at(199)]);
        for (a, b) in panned[0].iter().zip(&drawn(&mut fresh)[0]) {
            assert!(
                (a[0] - b[0]).abs() <= PAN_SLACK && (a[1] - b[1]).abs() <= PAN_SLACK,
                "{a:?} against {b:?}"
            );
        }
    }

    #[test]
    fn a_resize_past_the_slack_is_no_pan() {
        let base = [100.0, 50.0, 0.0];
        let d = Vec2::new(3.0, -2.0);
        assert!(panned_by(base, [103.0, 48.0, 0.0], d));
        assert!(panned_by(base, [103.001, 47.999, 0.0], d));
        assert!(!panned_by(base, [103.01, 48.0, 0.0], d));
        assert!(!panned_by(base, [103.0, 48.01, 0.0], d));
        assert!(!panned_by(base, [103.0, 48.0, 1.0], d));
    }

    /// Lent buffers carry nothing over: runs that change size and count in their slots draw what a
    /// first build draws.
    #[test]
    fn reused_buffers_draw_what_a_fresh_build_draws() {
        let grid = |n: usize, size: f32| -> Vec<UiQuad> {
            (0..n)
                .map(|i| UiQuad {
                    z_key: i as u128,
                    desaturated: i % 7 == 3,
                    ..quad(8.0 * i as f32, 4.0, size)
                })
                .collect()
        };
        let mut app = app();
        for (n, size) in [
            (40, 6.0),
            (3, 9.0),
            (25, 5.0),
            (25, 5.0),
            (60, 7.0),
            (11, 4.0),
        ] {
            draw(&mut app, grid(n, size));
            let mut fresh = self::app();
            draw(&mut fresh, grid(n, size));
            assert_eq!(drawn(&mut app), drawn(&mut fresh), "{n} quads of {size}");
        }
    }

    #[test]
    fn an_oversized_buffer_is_not_kept() {
        let mut big: Vec<u32> = Vec::with_capacity(10_000);
        big.extend([1, 2, 3]);
        assert_eq!(emptied(big).capacity(), 0);
        let fit: Vec<u32> = (0..500).collect();
        let kept = emptied(fit);
        assert!(kept.is_empty() && kept.capacity() >= 500);
    }
}
