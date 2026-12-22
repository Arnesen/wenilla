//! Lets the model shaders stop their light search early. Every vertex walks the packed table for
//! the three lights nearest its anchor, and in a town nearly all of it is out of range. The table
//! runs nearest the camera first, so once a light is farther from the camera than the anchor is by
//! more than any light's range, neither it nor any later one can reach the anchor.
//!
//! A light's colour row holds in `.w` its camera distance less that range, and the count row the
//! camera in `.yzw`. An off-world blob leaves both zero, and no anchor is nearer than 0, so its
//! search never stops early.

use bevy::prelude::*;

/// Yards kept in hand for the shader's rounding, far above an f32's at world coordinates.
const MARGIN: f32 = 0.5;

/// Write the camera and each light's reach beside `pts`, the packed lights as `build_light_data`
/// has them: `(camera distance², position, range, rgb)`, nearest first.
pub(super) fn stamp(
    count_row: &mut [f32; 4],
    points: &mut [[f32; 4]],
    cam: Vec3,
    pts: &[(f32, Vec3, f32, [f32; 3])],
) {
    // No lights, no camera: the blob is not extracted again for a camera nothing reads.
    if pts.is_empty() {
        return;
    }
    count_row[1..].copy_from_slice(&cam.to_array());
    let widest = pts.iter().map(|p| p.2).fold(0.0, f32::max);
    for (i, (d2, ..)) in pts.iter().enumerate() {
        points[2 * i + 1][3] = d2.sqrt() - widest - MARGIN;
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// `point_light_sum`'s search, with the lights it looked at: the shader's loop line for line.
    fn search(count_row: [f32; 4], points: &[[f32; 4]], anchor: Vec3) -> ([usize; 3], usize) {
        let row = |i: usize| Vec4::from_array(points[i]);
        let [count, x, y, z] = count_row;
        let cam_dist = anchor.distance(Vec3::new(x, y, z));
        let mut sel = [usize::MAX; 3];
        let mut sd = [1e30f32; 3];
        let mut seen = 0;
        for i in 0..count as usize {
            seen += 1;
            let d2 = (row(2 * i).truncate() - anchor).length_squared();
            if d2 > row(2 * i).w * row(2 * i).w {
                if row(2 * i + 1).w > cam_dist {
                    break;
                }
                continue;
            }
            if d2 < sd[0] {
                (sd[2], sel[2]) = (sd[1], sel[1]);
                (sd[1], sel[1]) = (sd[0], sel[0]);
                (sd[0], sel[0]) = (d2, i);
            } else if d2 < sd[1] {
                (sd[2], sel[2]) = (sd[1], sel[1]);
                (sd[1], sel[1]) = (d2, i);
            } else if d2 < sd[2] {
                (sd[2], sel[2]) = (d2, i);
            }
        }
        (sel, seen)
    }

    /// Stamped, the search picks the same lights in the same slots as over the plain table.
    #[test]
    fn the_early_stop_picks_the_same_lights() {
        let mut seed = 0x2545_f491_4f6c_dd1du64;
        let mut rnd = |span: f32| {
            seed ^= seed << 13;
            seed ^= seed >> 7;
            seed ^= seed << 17;
            ((seed >> 40) as f32 / (1u64 << 24) as f32 - 0.5) * 2.0 * span
        };
        let cam = Vec3::new(-8_832.0, 97.0, 629.0);
        let mut pts: Vec<(f32, Vec3, f32, [f32; 3])> = (0..200)
            .map(|i| {
                let p = cam + Vec3::new(rnd(170.0), rnd(20.0), rnd(170.0));
                let range = if i % 5 == 0 { 20.0 } else { 48.0 };
                (p.distance_squared(cam), p, range, [1.0; 3])
            })
            .collect();
        pts.sort_by(|a, b| a.0.total_cmp(&b.0));
        let mut plain = vec![[0.0f32; 4]; 2 * pts.len()];
        for (i, (_, p, range, rgb)) in pts.iter().enumerate() {
            plain[2 * i] = [p.x, p.y, p.z, *range];
            plain[2 * i + 1] = [rgb[0], rgb[1], rgb[2], 0.0];
        }
        let count_row = [pts.len() as f32, 0.0, 0.0, 0.0];
        let (mut stamped_row, mut stamped) = (count_row, plain.clone());
        stamp(&mut stamped_row, &mut stamped, cam, &pts);
        let (mut walked, mut whole) = (0, 0);
        for _ in 0..2_000 {
            let anchor = cam + Vec3::new(rnd(400.0), rnd(40.0), rnd(400.0));
            let (want, all) = search(count_row, &plain, anchor);
            let (got, seen) = search(stamped_row, &stamped, anchor);
            assert_eq!(got, want, "at {anchor}");
            assert_eq!(all, pts.len(), "an unstamped table is walked whole");
            walked += seen;
            whole += all;
        }
        assert!(walked < whole, "the stop never fired");
    }

    #[test]
    fn an_empty_table_leaves_the_row_alone() {
        let mut row = [0.0; 4];
        stamp(&mut row, &mut [], Vec3::ONE, &[]);
        assert_eq!(row, [0.0; 4]);
    }

    /// The two shaders that read the stamp hold one copy of the search each.
    #[test]
    fn the_shaders_mirror_one_search() {
        fn body(src: &str) -> &str {
            let from = src.find("fn point_light_sum(").expect("the light search");
            let len = src[from..].find("\n}").expect("its end");
            &src[from..from + len]
        }
        let gx = include_str!("../../shaders/static_gx.wgsl");
        let model = include_str!("../../../../benilla-assets/src/shaders/wow_model.wgsl");
        assert_eq!(body(gx), body(model));
        assert!(body(gx).contains("if (wow_light.points[2u * i + 1u].w > cam_dist) {"));
    }
}
