//! The browser's ADT waterline. A native tile gives each MCNK liquid layer its own collider, built
//! where it spawns; on a page's one thread an ocean tile's 256 of them are a visible stall, so
//! there the tile's layers are welded into a few trimeshes that build in the streamer's queue.
//! Only the camera's waterline ray meets them, and it reads a distance, never an entity.

use bevy::prelude::*;

use crate::collision::liquid_layers;
use crate::terrain_stream::{build_collider_task, PendingCollider};
use benilla_assets::coords::wow_to_bevy;
use benilla_formats::LiquidMesh;

/// A weld closes once it holds this many triangles, so a tile of open sea is four builds, not one
/// long one.
const WELD_TRIANGLES: usize = 8192;

/// Spawns the waterline of `layers` onto `entities`, to despawn with the tile.
pub(super) fn spawn(commands: &mut Commands, layers: &[&LiquidMesh], entities: &mut Vec<Entity>) {
    for (verts, tris) in weld(layers, WELD_TRIANGLES) {
        entities.push(
            commands
                .spawn(PendingCollider::new(
                    build_collider_task(verts, tris),
                    Some(liquid_layers()),
                    true,
                ))
                .id(),
        );
    }
}

/// The layers' wet-cell triangles in order, in world space (MCLQ positions are absolute), closed
/// into a new mesh after the layer that brings one to `close_at` triangles.
fn weld(layers: &[&LiquidMesh], close_at: usize) -> Vec<(Vec<Vec3>, Vec<[u32; 3]>)> {
    let mut welds = Vec::new();
    let (mut verts, mut tris): (Vec<Vec3>, Vec<[u32; 3]>) = (Vec::new(), Vec::new());
    for lq in layers {
        let wet = lq.indices.as_chunks::<3>().0;
        if wet.is_empty() {
            continue; // every cell is dry
        }
        let base = verts.len() as u32;
        verts.extend(lq.positions.iter().map(|p| wow_to_bevy(*p)));
        tris.extend(wet.iter().map(|t| [base + t[0], base + t[1], base + t[2]]));
        if tris.len() >= close_at {
            welds.push((std::mem::take(&mut verts), std::mem::take(&mut tris)));
        }
    }
    if !tris.is_empty() {
        welds.push((verts, tris));
    }
    welds
}

#[cfg(test)]
mod tests {
    use super::super::liquid_collider;
    use super::*;
    use benilla_formats::LiquidKind;
    use bevy::app::TaskPoolPlugin;
    use bevy::ecs::system::RunSystemOnce;

    /// A 9×9 sheet at `x` with its first `wet` cells wet.
    fn layer(x: f32, wet: u32) -> LiquidMesh {
        let mut positions = Vec::new();
        for r in 0..9u32 {
            for c in 0..9u32 {
                positions.push([x + c as f32 * 4.17, r as f32 * 4.17, (c % 3) as f32 * 0.1]);
            }
        }
        LiquidMesh {
            grid: [9, 9],
            wet: (0..64).map(|i| i < wet).collect(),
            shared: vec![false; 64],
            uvs: vec![[0.0; 2]; positions.len()],
            depths: vec![1.0; positions.len()],
            positions,
            indices: (0..wet)
                .flat_map(|cell| {
                    let i = cell / 8 * 9 + cell % 8;
                    [i, i + 1, i + 9, i + 1, i + 10, i + 9]
                })
                .collect(),
            sound_nibble: 0,
            material_id: None,
            kind: LiquidKind::Ocean,
        }
    }

    fn sheets() -> Vec<LiquidMesh> {
        [64, 0, 1, 33, 64, 0, 7, 64, 0]
            .into_iter()
            .enumerate()
            .map(|(i, wet)| layer(i as f32 * 33.3, wet))
            .collect()
    }

    /// The welds hold exactly the triangles the per-layer colliders hold, in order.
    #[test]
    fn the_welds_are_exactly_the_layers_triangles() {
        let sheets = sheets();
        let layers: Vec<&LiquidMesh> = sheets.iter().collect();
        let each: Vec<[Vec3; 3]> = layers
            .iter()
            .filter_map(|lq| liquid_collider(lq))
            .flat_map(|c| {
                let mesh = c.shape().as_trimesh().expect("a trimesh");
                mesh.triangles()
                    .map(|t| [t.a, t.b, t.c])
                    .collect::<Vec<_>>()
            })
            .collect();
        for (close_at, n) in [(1, 6), (100, 3), (WELD_TRIANGLES, 1)] {
            let welds = weld(&layers, close_at);
            assert_eq!(welds.len(), n, "closing at {close_at}");
            let welded: Vec<[Vec3; 3]> = welds
                .iter()
                .flat_map(|(verts, tris)| tris.iter().map(|t| t.map(|v| verts[v as usize])))
                .collect();
            assert_eq!(welded, each, "closing at {close_at}");
        }
    }

    /// The weld is the tile's to despawn, and a dry tile queues nothing.
    #[test]
    fn a_wet_tile_owns_one_queued_weld_and_a_dry_one_none() {
        let mut app = App::new();
        app.add_plugins(TaskPoolPlugin::default());
        for (tile, n) in [(sheets(), 1), (vec![layer(0.0, 0)], 0)] {
            let owned = app
                .world_mut()
                .run_system_once(move |mut commands: Commands| {
                    let mut entities = Vec::new();
                    spawn(
                        &mut commands,
                        &tile.iter().collect::<Vec<_>>(),
                        &mut entities,
                    );
                    entities
                })
                .unwrap();
            assert_eq!(owned.len(), n);
            for e in owned {
                assert!(app.world().entity(e).contains::<PendingCollider>());
            }
        }
    }
}
