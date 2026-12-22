//! The flush with a per-frame budget. A tile's cells come due together and a city is one region
//! of up to 838k vertices, so baking all that is due at once is a long frame, most of all in the
//! browser, where this shares the only thread. A bake stops between items when the time is up and
//! goes on next frame; the region publishes once, whole, so it looks the same as an unpaced bake.

use std::cmp::Reverse;
use std::time::Duration;

use bevy::platform::time::Instant;
use bevy::prelude::*;

use super::{bake_due, bake_items, census_declines, finish_bake, remap_fader_items, BakeBuf};
use crate::static_gx::{GxCell, GxItem, StaticGx, MAX_DIRTY_FRAMES};

/// What the bakes may take of one frame.
const BAKE_BUDGET: Duration = Duration::from_micros(2500);

/// A bake of this many vertices ends the frame's flush: its mesh is interleaved and uploaded
/// whole in the same frame, which this budget does not see.
const LARGE_PUBLISH: u32 = 32_768;

/// A region's bake so far, over the first `items` of its item list.
pub(in crate::static_gx) struct PartialBake {
    buf: BakeBuf,
    items: usize,
}

#[derive(Clone, Copy, Debug, PartialEq)]
enum Region {
    Cell((i32, i32)),
    Wmo(Entity),
    Prop(Entity),
}

/// `bake::flush_static_gx` within [`BAKE_BUDGET`]. A load (an unpaced focus, or
/// [`StaticGx::flush_now`]) is behind a cover that waits for these regions, so it bakes unbounded.
pub(in crate::static_gx) fn flush_static_gx(
    mut gx: ResMut<StaticGx>,
    mut meshes: ResMut<Assets<Mesh>>,
    focus: Option<Res<crate::terrain_stream::ViewFocus>>,
) {
    let _t = crate::static_gx::gx_perf_guard(0);
    gx.frame = gx.frame.wrapping_add(1);
    let frame = gx.frame;
    census_declines(&mut gx, frame);
    let now = std::mem::take(&mut gx.flush_now);
    let whole = now || !focus.is_some_and(|f| f.paced);
    let deadline = Instant::now() + BAKE_BUDGET;
    flush_due(&mut gx, &mut meshes, now, whole, || {
        whole || Instant::now() < deadline
    });
}

/// Bake due regions until `more` says stop, at least one item: the holes (never published) and
/// the overdue first, then a bake already begun, then the longest dirty.
fn flush_due(
    gx: &mut StaticGx,
    meshes: &mut Assets<Mesh>,
    now: bool,
    whole: bool,
    mut more: impl FnMut() -> bool,
) {
    let frame = gx.frame;
    let StaticGx {
        cells,
        wmos,
        props,
        world,
        ..
    } = gx;
    let mut due = Vec::new();
    let mut want = |region: Region, state: &GxCell, published: bool| {
        // A bake begun was due then, and goes on whatever has arrived since.
        if state.partial.is_none() && !bake_due(state, published, frame, now) {
            return;
        }
        let age = frame.wrapping_sub(state.dirty_since);
        let can_wait = published && age < MAX_DIRTY_FRAMES;
        due.push(((can_wait, state.partial.is_none(), Reverse(age)), region));
    };
    for (&cell, state) in cells.iter() {
        want(Region::Cell(cell), state, world.cells.contains_key(&cell));
    }
    for (&e, state) in wmos.iter() {
        want(Region::Wmo(e), state, world.wmos.contains_key(&e));
    }
    for (&e, state) in props.iter() {
        want(Region::Prop(e), state, world.props.contains_key(&e));
    }
    due.sort_by_key(|&(rank, _)| rank);
    for (i, (_, region)) in due.into_iter().enumerate() {
        if i > 0 && !more() {
            break;
        }
        let state = match region {
            Region::Cell(cell) => cells.get_mut(&cell),
            Region::Wmo(e) => wmos.get_mut(&e),
            Region::Prop(e) => props.get_mut(&e),
        };
        let Some(state) = state else {
            continue;
        };
        if state.items.is_empty() {
            state.dirty = false;
            match region {
                Region::Cell(cell) => world.cells.remove(&cell),
                Region::Wmo(e) => world.wmos.remove(&e),
                Region::Prop(e) => world.props.remove(&e),
            };
            continue;
        }
        let Some(buf) = advance(state, region, frame, whole, &mut more) else {
            break; // out of time
        };
        let mut baked = finish_bake(buf, meshes);
        let vertices = baked.draws.last().map_or(0, |d| d.vertex_range.end);
        debug!(
            "static-gx: {region:?} baked — {} item(s), {} group(s), {vertices} vert(s)",
            baked.draws.len(),
            baked.groups.len(),
        );
        match region {
            Region::Cell(cell) => {
                // Only now: until this publish the kill bits index the previous bake's order.
                remap_fader_items(state);
                world.cells.insert(cell, std::sync::Arc::new(baked));
            }
            Region::Wmo(e) => {
                world.wmos.insert(e, std::sync::Arc::new(baked));
            }
            Region::Prop(e) => {
                baked.sets = state.sets.clone();
                world.props.insert(e, std::sync::Arc::new(baked));
            }
        }
        if !whole && vertices >= LARGE_PUBLISH {
            break;
        }
    }
}

/// Take `state`'s bake on, from the start if none is in progress, until it is complete (`Some`)
/// or `more` says stop. Items that arrive meanwhile leave the region dirty for its next bake, as
/// they would after a bake in one frame.
fn advance(
    state: &mut GxCell,
    region: Region,
    frame: u32,
    whole: bool,
    more: &mut impl FnMut() -> bool,
) -> Option<BakeBuf> {
    // The end of a load shows every item, so a bake that misses some starts over.
    let mut partial = state
        .partial
        .take()
        .filter(|p| !whole || p.items == state.items.len())
        .unwrap_or_else(|| {
            sort_items(&mut state.items, region);
            Box::new(PartialBake {
                buf: BakeBuf::for_items(&state.items),
                items: state.items.len(),
            })
        });
    // One step whatever the time, so a frame that starts late still gets on.
    let mut first = true;
    let mut go = || std::mem::take(&mut first) || more();
    bake_items(&mut partial.buf, &state.items[..partial.items], &mut go);
    let done = partial.buf.draws.len() == partial.items && partial.buf.recentre(&mut go);
    if !done {
        state.partial = Some(partial);
        return None;
    }
    let PartialBake { buf, items } = *partial;
    state.dirty = items < state.items.len();
    if state.dirty {
        state.dirty_since = frame;
    }
    Some(buf)
}

/// The item orders of `bake::flush_static_gx`: by (bucket, texture), then for a region by the key
/// it is selected on.
fn sort_items(items: &mut [GxItem], region: Region) {
    let bucket = |i: &GxItem| (u8::from(i.cutout) << 1) | u8::from(i.two_sided);
    match region {
        Region::Cell(_) => items.sort_by_key(|i| (bucket(i), i.texture)),
        Region::Wmo(_) => items.sort_by_key(|i| {
            let group = i.wmo.as_ref().map_or(0, |w| w.group);
            (bucket(i), i.texture, group)
        }),
        Region::Prop(_) => items.sort_by_key(|i| {
            let set = i.prop.as_ref().map_or(0, |p| p.set);
            (bucket(i), i.texture, set)
        }),
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::model_render::ShadeSel;
    use crate::static_gx::testkit::{batch, batch_of, object, tri};
    use crate::static_gx::{render, GxFadeSeed, GxPropBatch, GxWmoBatch, IDLE_FRAMES};
    use benilla_formats::ModelBlend;
    use bevy::ecs::system::RunSystemOnce;
    use std::sync::Arc;

    const E: Entity = Entity::PLACEHOLDER;

    /// A cell with faders, a WMO region and a prop region, their items pushed out of bake order.
    fn scene(textures: &[Handle<Image>]) -> StaticGx {
        let mut gx = StaticGx::default();
        for n in 0..12u16 {
            let f = f32::from(n);
            let g = tri([f, 0.5 * f, 8_900.0 - f]);
            let at = Vec3::new(3.0 + f, 1.0, 5.0 + 0.1 * f);
            let texture = textures.get(usize::from(n * 7 % 4)).cloned();
            let blend = if n % 3 == 0 {
                ModelBlend::AlphaTest
            } else {
                ModelBlend::Opaque
            };
            let placement = object(u32::from(n));
            let mut b = batch_of(&placement, &g, at, texture.clone(), blend);
            if n % 2 == 0 {
                b.fade = Some(GxFadeSeed {
                    radius: 0.4,
                    local_center: Vec3::ZERO,
                    stat_mesh: Handle::default(),
                    aabb: None,
                    cutout: Handle::default(),
                    blend: Handle::default(),
                });
            }
            assert!(gx.divert(b));
            let mut b = batch(&g, at, texture.clone(), blend);
            b.shade = ShadeSel::Matte;
            b.two_sided = n % 4 == 0;
            b.wmo = Some(GxWmoBatch {
                instance: E,
                group: 9 - n % 5,
                interior: n % 2 == 0,
                class: None,
                sidn: Some([n as u8, 2, 3]),
                window: false,
                batch_order: n + 1,
            });
            assert!(gx.divert(b));
            assert!(gx.divert(prop(&g, at, texture, n)));
        }
        gx
    }

    fn prop(
        g: &Arc<benilla_formats::RenderSubmesh>,
        at: Vec3,
        texture: Option<Handle<Image>>,
        n: u16,
    ) -> crate::static_gx::GxBatch<'_> {
        let mut b = batch(g, at, texture, ModelBlend::Opaque);
        b.shade = ShadeSel::Matte;
        b.prop = Some(GxPropBatch {
            instance: E,
            groups: Arc::from([20 - n % 3].as_slice()),
            slot: Some(n),
        });
        b
    }

    /// Everything a published region draws with, in comparable form.
    fn drawn(draw: &render::GxCellDraw, meshes: &Assets<Mesh>) -> impl PartialEq + std::fmt::Debug {
        let mesh = meshes.get(&draw.mesh).expect("a published mesh");
        let items: Vec<_> = draw
            .draws
            .iter()
            .map(|d| {
                (
                    (d.index_range.clone(), d.vertex_range.clone(), d.texture),
                    (d.cutout, d.two_sided, d.group, d.order, d.sidn, d.slot),
                )
            })
            .collect();
        let vec = |v: bevy::math::Vec3A| v.to_array();
        let groups: Vec<_> = draw
            .groups
            .iter()
            .map(|(g, a)| (*g, vec(a.center), vec(a.half_extents)))
            .collect();
        (
            (
                mesh.create_packed_vertex_buffer_data(),
                mesh.indices().cloned(),
            ),
            (draw.origin, vec(draw.aabb.center), items),
            (groups, draw.sets.clone(), draw.killed.clone()),
        )
    }

    fn fader_items(gx: &StaticGx, cell: (i32, i32)) -> Vec<(u32, Vec<u16>)> {
        let faders = gx.cells[&cell].faders.iter();
        let mut v: Vec<_> = faders.map(|(uid, f)| (*uid, f.items.clone())).collect();
        v.sort_unstable();
        v
    }

    /// Baked an item a frame, every region publishes what the one-frame flush publishes.
    #[test]
    fn a_bake_in_slices_equals_the_whole_bake() {
        let images = Assets::<Image>::default();
        let textures: Vec<_> = (0..3).map(|_| images.reserve_handle()).collect();
        let mut world = World::new();
        let mut gx = scene(&textures);
        gx.flush_now();
        world.insert_resource(gx);
        world.init_resource::<Assets<Mesh>>();
        world
            .run_system_once(super::super::flush_static_gx)
            .expect("the one-frame flush runs");
        let (want, want_meshes) = (
            world.resource::<StaticGx>(),
            world.resource::<Assets<Mesh>>(),
        );

        let mut gx = scene(&textures);
        let mut meshes = Assets::<Mesh>::default();
        gx.frame = IDLE_FRAMES;
        let mut frames = 0;
        while gx.undrawn_regions() > 0 {
            flush_due(&mut gx, &mut meshes, false, false, || false);
            gx.frame += 1;
            frames += 1;
            assert!(frames < 1000, "the bakes never end");
        }
        assert!(frames > 36, "an item a frame: {frames} frames");
        assert_eq!(gx.world.cells.len(), 1);
        assert_eq!(want.world.cells.len(), 1);
        assert_eq!(
            drawn(&gx.world.cells[&(0, 0)], &meshes),
            drawn(&want.world.cells[&(0, 0)], want_meshes)
        );
        assert_eq!(
            drawn(&gx.world.wmos[&E], &meshes),
            drawn(&want.world.wmos[&E], want_meshes)
        );
        assert_eq!(
            drawn(&gx.world.props[&E], &meshes),
            drawn(&want.world.props[&E], want_meshes)
        );
        assert_eq!(fader_items(&gx, (0, 0)), fader_items(want, (0, 0)));
        assert!(gx.cells[&(0, 0)].bits_stale);
        assert!(!gx.cells[&(0, 0)].dirty && !gx.wmos[&E].dirty && !gx.props[&E].dirty);
    }

    /// A prop that lands mid-bake waits for the next bake; it neither restarts this one nor is
    /// lost.
    #[test]
    fn an_arrival_mid_bake_leaves_the_region_dirty() {
        let mut gx = StaticGx::default();
        let mut meshes = Assets::<Mesh>::default();
        let g = tri([0.0; 3]);
        for n in 0..4 {
            assert!(gx.divert(prop(&g, Vec3::ONE, None, 4 - n)));
        }
        gx.frame = IDLE_FRAMES;
        flush_due(&mut gx, &mut meshes, false, false, || false);
        assert!(gx.props[&E].partial.is_some());
        assert_eq!(gx.undrawn_regions(), 1, "still a hole");
        assert!(gx.divert(prop(&g, Vec3::ONE, None, 0)));
        for _ in 0..8 {
            gx.frame += 1;
            flush_due(&mut gx, &mut meshes, false, false, || false);
        }
        assert_eq!(gx.world.props[&E].draws.len(), 4);
        assert_eq!(gx.undrawn_regions(), 0);
        assert!(gx.props[&E].dirty && gx.props[&E].partial.is_none());
        // The load end takes all of it, whatever is in progress.
        flush_due(&mut gx, &mut meshes, true, true, || true);
        assert_eq!(gx.world.props[&E].draws.len(), 5);
        assert!(!gx.props[&E].dirty);
    }

    /// The load end drops a bake that misses a later item and bakes the whole region at once.
    #[test]
    fn the_load_end_restarts_an_outgrown_bake() {
        let mut gx = StaticGx::default();
        let mut meshes = Assets::<Mesh>::default();
        let g = tri([0.0; 3]);
        for n in 0..3 {
            assert!(gx.divert(prop(&g, Vec3::ONE, None, n)));
        }
        gx.frame = IDLE_FRAMES;
        flush_due(&mut gx, &mut meshes, false, false, || false);
        assert!(gx.divert(prop(&g, Vec3::ONE, None, 3)));
        flush_due(&mut gx, &mut meshes, true, true, || true);
        assert_eq!(gx.world.props[&E].draws.len(), 4);
        assert!(!gx.props[&E].dirty);
    }

    /// An owner's release moves the item indices, so the cell's bake starts over.
    #[test]
    fn a_release_mid_bake_drops_the_partial() {
        let mut gx = StaticGx::default();
        let mut meshes = Assets::<Mesh>::default();
        let g = tri([0.0; 3]);
        for n in 0..4 {
            let mut b = batch(&g, Vec3::ONE, None, ModelBlend::Opaque);
            b.owner = (n % 2, 0);
            assert!(gx.divert(b));
        }
        gx.frame = IDLE_FRAMES;
        flush_due(&mut gx, &mut meshes, false, false, || false);
        assert!(gx.cells[&(0, 0)].partial.is_some());
        gx.release_owner((1, 0));
        assert!(gx.cells[&(0, 0)].partial.is_none());
        gx.frame += IDLE_FRAMES;
        flush_due(&mut gx, &mut meshes, false, false, || true);
        assert_eq!(gx.world.cells[&(0, 0)].draws.len(), 2);
    }

    /// Out of time, a hole is baked before a published region, and the longest dirty hole first.
    #[test]
    fn holes_go_first_and_the_oldest_of_them() {
        let mut gx = StaticGx::default();
        let mut meshes = Assets::<Mesh>::default();
        let g = tri([0.0; 3]);
        let at = |cell: f32| Vec3::new(cell * crate::static_gx::CELL + 1.0, 0.0, 1.0);
        let arrive = |gx: &mut StaticGx, cell: f32| {
            assert!(gx.divert(batch(&g, at(cell), None, ModelBlend::Opaque)));
        };
        arrive(&mut gx, 0.0);
        flush_due(&mut gx, &mut meshes, true, true, || true);
        arrive(&mut gx, 0.0); // cell 0: published, dirty from frame 0
        gx.frame = 10;
        arrive(&mut gx, 2.0);
        gx.frame = 11;
        arrive(&mut gx, 1.0);
        gx.frame = 200; // all due
        let published = |gx: &StaticGx| {
            let has = |c: i32| gx.world.cells.contains_key(&(c, 0));
            (gx.cells[&(0, 0)].dirty, has(1), has(2))
        };
        let mut step = |gx: &mut StaticGx| {
            // An item and a recentring chunk: one small region a call.
            let mut left = 1;
            flush_due(gx, &mut meshes, false, false, || {
                left -= 1;
                left >= 0
            });
        };
        step(&mut gx);
        assert_eq!(published(&gx), (true, false, true), "the oldest hole");
        step(&mut gx);
        assert_eq!(published(&gx), (true, true, true), "then the other");
        step(&mut gx); // the re-bake holds two items, so it takes two calls
        step(&mut gx);
        assert_eq!(published(&gx), (false, true, true), "then the re-bake");
    }
}
