//! A bake's buffers, apart from the function that fills them, so a bake can stop between items
//! and go on in a later frame.

use bevy::math::DVec3;
use bevy::prelude::*;

use super::{render, GxItem};

/// Vertices recentred between two asks for more time.
const RECENTRE_CHUNK: usize = 8192;

/// One region's vertex streams so far, with one entry in `draws` per item baked.
pub(super) struct BakeBuf {
    /// World positions, f64 until recentred.
    pub(super) positions64: Vec<DVec3>,
    /// The recentred positions, filled by [`Self::recentre`] once every item is in.
    pub(super) positions: Vec<[f32; 3]>,
    pub(super) normals: Vec<[f32; 3]>,
    pub(super) uvs: Vec<[f32; 2]>,
    pub(super) colors: Vec<[f32; 4]>,
    pub(super) words: Vec<u32>,
    pub(super) anchors: Vec<[f32; 3]>,
    pub(super) indices: Vec<u32>,
    pub(super) draws: Vec<render::GxItemDraw>,
    /// World `(min, max)` over every vertex.
    pub(super) bounds: (DVec3, DVec3),
    /// The same per selection key.
    pub(super) group_bounds: Vec<(u16, DVec3, DVec3)>,
}

impl BakeBuf {
    /// Empty buffers sized for `items`: a city region is hundreds of thousands of vertices, and
    /// growing each stream by doubling copies it several times over.
    pub(super) fn for_items(items: &[GxItem]) -> Self {
        let vertices: usize = items.iter().map(|i| i.geometry.positions.len()).sum();
        let indices: usize = items.iter().map(|i| i.geometry.indices.len()).sum();
        Self {
            positions64: Vec::with_capacity(vertices),
            positions: Vec::new(),
            normals: Vec::with_capacity(vertices),
            uvs: Vec::with_capacity(vertices),
            colors: Vec::with_capacity(vertices),
            words: Vec::with_capacity(vertices),
            anchors: Vec::with_capacity(vertices),
            indices: Vec::with_capacity(indices),
            draws: Vec::with_capacity(items.len()),
            bounds: (DVec3::splat(f64::MAX), DVec3::splat(f64::MIN)),
            group_bounds: Vec::new(),
        }
    }

    /// The recentring origin: the f32-rounded centre of the bounds.
    pub(super) fn origin(&self) -> Vec3 {
        ((self.bounds.0 + self.bounds.1) * 0.5).as_vec3()
    }

    /// Recentre the positions until done (`true`) or `more` says stop; the next call goes on. The
    /// subtraction runs in f64, so only the small recentred value is quantized.
    pub(super) fn recentre(&mut self, mut more: impl FnMut() -> bool) -> bool {
        let origin64 = self.origin().as_dvec3();
        let total = self.positions64.len();
        self.positions.reserve_exact(total - self.positions.len());
        while self.positions.len() < total {
            if !more() {
                return false;
            }
            let from = self.positions.len();
            let chunk = &self.positions64[from..total.min(from + RECENTRE_CHUNK)];
            self.positions
                .extend(chunk.iter().map(|w| (*w - origin64).as_vec3().to_array()));
        }
        true
    }
}
