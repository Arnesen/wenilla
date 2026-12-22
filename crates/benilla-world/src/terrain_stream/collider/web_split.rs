//! The browser's trimesh pieces. A page builds colliders on its one thread, and `web_budget` can
//! only stop between builds, so a city or a terrain tile built whole is one long frame. Each is
//! cut here into several static trimeshes, every one an entity of its own (never a compound: the
//! movement and decal consumers downcast to a trimesh). The pieces' triangles, in order, are
//! exactly the whole mesh's, vertices bit for bit. Native builds off-thread and keeps one mesh.

use benilla_formats::{ChunkMesh, CollisionMesh};
use bevy::prelude::*;

use super::{placement_collider_data, terrain_collider_data};
#[cfg(any(target_arch = "wasm32", test))]
use benilla_assets::coords::wow_to_bevy;

/// One trimesh's vertices and triangles, in world space.
pub(in crate::terrain_stream) type Trimesh = (Vec<Vec3>, Vec<[u32; 3]>);

/// The most triangles a map object's piece holds.
#[cfg(any(target_arch = "wasm32", test))]
const PIECE_TRIANGLES: usize = 8192;

/// The chunks to a terrain piece: a quarter tile, at most 16,384 triangles. Not finer, as every
/// ground decal tests every piece's box.
#[cfg(any(target_arch = "wasm32", test))]
const PIECE_CHUNKS: usize = 64;

/// [`placement_collider_data`] for a map object, in pieces; empty where that is `None`.
pub(in crate::terrain_stream) fn map_object_collider_pieces(
    hull: Option<&CollisionMesh>,
    transform: &Transform,
) -> Vec<Trimesh> {
    #[cfg(target_arch = "wasm32")]
    return split_hull(hull, transform, PIECE_TRIANGLES);
    #[cfg(not(target_arch = "wasm32"))]
    placement_collider_data(hull, transform)
        .into_iter()
        .collect()
}

/// [`terrain_collider_data`] in pieces; empty where that is `None`.
pub(in crate::terrain_stream) fn terrain_collider_pieces(chunks: &[ChunkMesh]) -> Vec<Trimesh> {
    #[cfg(target_arch = "wasm32")]
    return split_terrain(chunks);
    #[cfg(not(target_arch = "wasm32"))]
    terrain_collider_data(chunks).into_iter().collect()
}

#[cfg(any(target_arch = "wasm32", test))]
fn split_terrain(chunks: &[ChunkMesh]) -> Vec<Trimesh> {
    chunks
        .chunks(PIECE_CHUNKS)
        .filter_map(terrain_collider_data)
        .collect()
}

/// Cuts a hull into even runs of at most `max_triangles`, each with only the vertices it uses. The
/// loader lists the groups one after another, so a run is a compact part of the building.
#[cfg(any(target_arch = "wasm32", test))]
fn split_hull(
    hull: Option<&CollisionMesh>,
    transform: &Transform,
    max_triangles: usize,
) -> Vec<Trimesh> {
    let Some(hull) = hull else {
        return Vec::new();
    };
    let all: &[[u32; 3]] = hull.indices.as_chunks::<3>().0;
    if all.len() <= max_triangles {
        return placement_collider_data(Some(hull), transform)
            .into_iter()
            .collect();
    }
    let run = all.len().div_ceil(all.len().div_ceil(max_triangles));
    // Each hull vertex's index in the piece being cut, `UNUSED` when it has none; `used` lists the
    // entries to clear for the next piece.
    const UNUSED: u32 = u32::MAX;
    let mut slots = vec![UNUSED; hull.positions.len()];
    let mut used: Vec<u32> = Vec::new();
    let mut pieces = Vec::with_capacity(all.len().div_ceil(run));
    for part in all.chunks(run) {
        let mut tris: Vec<[u32; 3]> = Vec::with_capacity(part.len());
        for tri in part {
            let mut piece_tri = [0u32; 3];
            for (out, &v) in piece_tri.iter_mut().zip(tri) {
                let slot = &mut slots[v as usize];
                if *slot == UNUSED {
                    *slot = used.len() as u32;
                    used.push(v);
                }
                *out = *slot;
            }
            tris.push(piece_tri);
        }
        let verts: Vec<Vec3> = used
            .iter()
            .map(|&v| transform.transform_point(wow_to_bevy(hull.positions[v as usize])))
            .collect();
        for v in used.drain(..) {
            slots[v as usize] = UNUSED;
        }
        pieces.push((verts, tris));
    }
    pieces
}

#[cfg(test)]
mod tests {
    use super::super::{attach_inner_colliders, PendingCollider};
    use super::*;
    use crate::terrain_stream::residency::{publish_terrain_residency, TerrainResidency};
    use crate::terrain_stream::weld::HullWelds;
    use crate::terrain_stream::{despawn_tile_owned, Placements, TerrainStreamer, TileState};
    use avian3d::prelude::{Collider, RigidBody};
    use bevy::ecs::system::RunSystemOnce;

    /// A trimesh's triangles by their corners' bits, in order.
    fn corners((verts, tris): &Trimesh) -> Vec<[[u32; 3]; 3]> {
        tris.iter()
            .map(|t| t.map(|v| verts[v as usize].to_array().map(f32::to_bits)))
            .collect()
    }

    fn joined(pieces: &[Trimesh]) -> Vec<[[u32; 3]; 3]> {
        pieces.iter().flat_map(corners).collect()
    }

    /// `groups` bumpy 12×12-quad sheets, 288 triangles each, laid side by side along x as a
    /// building's groups are: vertices contiguous per group, and one that no triangle uses.
    fn building(groups: u32) -> CollisionMesh {
        let mut mesh = CollisionMesh::default();
        for g in 0..groups {
            let base = mesh.positions.len() as u32;
            for r in 0..13u32 {
                for c in 0..13u32 {
                    mesh.positions.push([
                        (g * 12 + c) as f32 * 1.1,
                        r as f32 * 1.3,
                        ((r * 7 + c * 3 + g) % 5) as f32 * 0.37,
                    ]);
                }
            }
            mesh.positions.push([-500.0; 3]);
            for r in 0..12u32 {
                for c in 0..12u32 {
                    let i = base + r * 13 + c;
                    mesh.indices
                        .extend([i, i + 1, i + 13, i + 1, i + 14, i + 13]);
                }
            }
        }
        mesh
    }

    fn placed() -> Transform {
        Transform::from_xyz(-8913.7, 81.3, 554.1).with_rotation(Quat::from_rotation_y(0.73))
    }

    /// The pieces together are the whole mesh: every triangle once, in order, bit for bit.
    #[test]
    fn a_buildings_pieces_are_exactly_its_triangles() {
        let hull = building(9);
        let whole = placement_collider_data(Some(&hull), &placed()).unwrap();
        let total = whole.1.len();
        assert_eq!(total, 9 * 288);
        for max in [1, 7, 100, 288, 1000, total - 1, total, PIECE_TRIANGLES] {
            let pieces = split_hull(Some(&hull), &placed(), max);
            assert_eq!(pieces.len(), total.div_ceil(max), "max {max}");
            assert!(pieces.iter().all(|p| !p.1.is_empty() && p.1.len() <= max));
            assert!(joined(&pieces) == corners(&whole), "max {max}");
        }
    }

    /// A piece carries no vertex its triangles do not use, however the file scatters them.
    #[test]
    fn a_piece_of_scattered_triangles_keeps_them_and_only_their_vertices() {
        let mut hull = building(4);
        // Far-apart triangles beside each other, and one whose corners coincide.
        let tris: Vec<[u32; 3]> = hull.indices.as_chunks::<3>().0.to_vec();
        let n = tris.len();
        hull.indices = (0..n).flat_map(|i| tris[(i * 517) % n]).collect();
        hull.indices.extend([5, 5, 6]);
        let whole = placement_collider_data(Some(&hull), &placed()).unwrap();
        let pieces = split_hull(Some(&hull), &placed(), 50);
        assert!(joined(&pieces) == corners(&whole));
        for (verts, tris) in &pieces {
            let mut seen = vec![false; verts.len()];
            for v in tris.iter().flatten() {
                seen[*v as usize] = true;
            }
            assert!(seen.iter().all(|s| *s), "an unused vertex");
        }
    }

    #[test]
    fn no_hull_and_an_empty_one_have_no_piece() {
        assert!(split_hull(None, &placed(), 8).is_empty());
        assert!(split_hull(Some(&CollisionMesh::default()), &placed(), 8).is_empty());
        assert!(map_object_collider_pieces(None, &placed()).is_empty());
        assert!(terrain_collider_pieces(&[]).is_empty());
        assert!(split_terrain(&[]).is_empty());
    }

    /// Chunk `(ix, iy)`: a bumpy 9×9 grid with `indices` cut to the first `cells` cells.
    fn chunk(ix: u32, iy: u32, cells: u32) -> ChunkMesh {
        const STEP: f32 = benilla_formats::CHUNK_SIZE / 8.0;
        let mut positions = Vec::new();
        for r in 0..9u32 {
            for c in 0..9u32 {
                positions.push([
                    -((iy * 8 + r) as f32) * STEP,
                    -((ix * 8 + c) as f32) * STEP,
                    ((ix * 8 + c + 2 * (iy * 8 + r)) % 7) as f32,
                ]);
            }
        }
        let mut indices = Vec::new();
        for cell in 0..cells {
            let i = (cell / 8) * 9 + cell % 8;
            indices.extend([i, i + 9, i + 1, i + 1, i + 9, i + 10]);
        }
        ChunkMesh {
            positions,
            normals: Vec::new(),
            uvs: Vec::new(),
            indices,
            holes: 0,
            base_texture: None,
            layer_textures: Vec::new(),
            layer_effect_ids: Vec::new(),
            alpha_map: None,
            shadow: None,
            pred_tex: [0; 64],
            no_effect_doodad: [false; 64],
            index_x: ix,
            index_y: iy,
            area_id: 0,
            impassable: false,
            liquids: Vec::new(),
            doodad_uids: Vec::new(),
        }
    }

    /// Holes and all, a tile's pieces are the tile, and a quarter with no ground has no piece.
    #[test]
    fn a_tiles_pieces_are_exactly_its_triangles() {
        let tile: Vec<ChunkMesh> = (0..256)
            .map(|i| match i {
                0..64 => chunk(i % 16, i / 16, 0),
                _ => chunk(i % 16, i / 16, 64 - i % 9),
            })
            .collect();
        let whole = terrain_collider_data(&tile).unwrap();
        let pieces = split_terrain(&tile);
        assert_eq!(pieces.len(), 3, "the first quarter is all hole");
        assert!(joined(&pieces) == corners(&whole));
        // A short tile still loses nothing.
        let pieces = split_terrain(&tile[..150]);
        assert_eq!(pieces.len(), 2);
        assert!(joined(&pieces) == corners(&terrain_collider_data(&tile[..150]).unwrap()));
    }

    /// Down-rays over a building, seams between the pieces included, meet the same height whether
    /// it stands whole or cut.
    #[test]
    fn a_ray_meets_the_pieces_where_it_met_the_whole() {
        let hull = building(6);
        let at = placed();
        let heights = |pieces: Vec<Trimesh>| -> Vec<Option<f32>> {
            let mut app = App::new();
            app.init_resource::<crate::collision::MoverTraceExclusions>();
            app.add_plugins((
                MinimalPlugins,
                bevy::transform::TransformPlugin,
                bevy::asset::AssetPlugin::default(),
                bevy::scene::ScenePlugin,
                avian3d::prelude::PhysicsPlugins::new(bevy::app::PostUpdate),
            ));
            app.init_asset::<Mesh>();
            for (verts, tris) in pieces {
                app.world_mut().spawn((
                    RigidBody::Static,
                    Collider::trimesh(verts, tris),
                    crate::collision::walk_layers(),
                    Transform::default(),
                ));
            }
            app.update();
            app.world_mut()
                .run_system_once(move |world: crate::collision::WorldCollision| {
                    let mut out = Vec::new();
                    for x in 0..150 {
                        for y in 0..15 {
                            let p = wow_to_bevy([0.21 + x as f32 * 0.52, 0.3 + y as f32, 40.0]);
                            out.push(
                                world
                                    .ray_body(at.transform_point(p), Dir3::NEG_Y, 100.0)
                                    .map(|h| h.distance),
                            );
                        }
                    }
                    out
                })
                .unwrap()
        };
        let whole = heights(vec![placement_collider_data(Some(&hull), &at).unwrap()]);
        assert!(whole.iter().filter(|h| h.is_some()).count() > 1000);
        let cut = heights(split_hull(Some(&hull), &at, 100));
        for (a, b) in whole.iter().zip(&cut) {
            assert_eq!(a.is_some(), b.is_some());
            if let (Some(a), Some(b)) = (a, b) {
                assert!((a - b).abs() < 1e-3, "{a} against {b}");
            }
        }
    }

    fn pending() -> PendingCollider {
        PendingCollider::ready(Collider::sphere(1.0), None, true)
    }

    /// A tile whose root collider is in and whose further pieces are given.
    fn tile_with_ground(root: Entity, ground: Vec<Entity>) -> TileState {
        TileState {
            entity: Some(root),
            ground,
            ..TileState::requested(Default::default())
        }
    }

    /// The mover's gate: no terrain until the last piece is attached.
    #[test]
    fn a_tile_is_not_resident_while_one_of_its_pieces_builds() {
        let mut app = App::new();
        app.add_plugins((MinimalPlugins, bevy::asset::AssetPlugin::default()))
            .init_asset::<benilla_assets::AdtTile>()
            .init_resource::<TerrainResidency>()
            .init_resource::<Placements>()
            .init_resource::<HullWelds>()
            .init_resource::<TerrainStreamer>()
            .add_systems(Update, publish_terrain_residency);
        let root = app.world_mut().spawn_empty().id();
        let ground: Vec<Entity> = (0..3)
            .map(|_| app.world_mut().spawn(pending()).id())
            .collect();
        app.world_mut()
            .resource_mut::<TerrainStreamer>()
            .tiles
            .insert((32, 48), tile_with_ground(root, ground.clone()));
        for piece in ground {
            app.update();
            assert!(!app.world().resource::<TerrainResidency>().tile(32, 48));
            app.world_mut()
                .entity_mut(piece)
                .remove::<PendingCollider>();
        }
        app.update();
        assert!(app.world().resource::<TerrainResidency>().tile(32, 48));
    }

    /// A held inner tile's pieces attach with its root, and leave with the tile.
    #[test]
    fn a_tiles_pieces_attach_and_despawn_with_it() {
        let mut world = World::new();
        let root = world.spawn(pending()).id();
        let ground: Vec<Entity> = (0..3).map(|_| world.spawn(pending()).id()).collect();
        let mut state = TerrainStreamer::default();
        state
            .tiles
            .insert((32, 44), tile_with_ground(root, ground.clone()));
        state.inner = vec![(32, 44)];
        world.insert_resource(state);
        world.run_system_once(attach_inner_colliders).unwrap();
        for &e in ground.iter().chain([&root]) {
            assert!(world.entity(e).contains::<Collider>());
            assert!(world.entity(e).contains::<RigidBody>());
            assert!(!world.entity(e).contains::<PendingCollider>());
        }
        world
            .run_system_once(|mut commands: Commands, state: Res<TerrainStreamer>| {
                despawn_tile_owned(&mut commands, &state.tiles[&(32, 44)]);
            })
            .unwrap();
        for &e in ground.iter().chain([&root]) {
            assert!(world.get_entity(e).is_err());
        }
    }
}
