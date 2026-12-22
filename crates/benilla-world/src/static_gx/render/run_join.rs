//! Joins a region's runs at draw time. A run ends at every group, because the portal walk admits
//! per group, but neighbours are often admitted together, and each draw is a call out of wasm that
//! the browser validates again. Same indices, same order, same state, fewer calls.

use super::{GxRun, GxSel};

/// The draws for the runs `sel` admits (all of them for a cell, `None`): runs on one bind group
/// and pipeline whose index ranges touch come as one. A run left out breaks the range. A joined
/// draw has no key of its own, its runs being admitted already.
pub(super) fn joined<'a>(
    runs: &'a [GxRun],
    sel: Option<&'a GxSel>,
) -> impl Iterator<Item = GxRun> + 'a {
    let mut admitted = runs.iter().filter(move |r| admits(sel, r)).peekable();
    std::iter::from_fn(move || {
        let first = admitted.next()?;
        let mut draw = GxRun {
            slot: first.slot,
            cutout: first.cutout,
            two_sided: first.two_sided,
            index_range: first.index_range.clone(),
            group: None,
        };
        while let Some(next) = admitted.next_if(|r| continues(&draw, r)) {
            draw.index_range.end = next.index_range.end;
        }
        Some(draw)
    })
}

/// The node's own admission: a run without a key always draws.
fn admits(sel: Option<&GxSel>, run: &GxRun) -> bool {
    match (sel, run.group) {
        (Some(sel), Some(group)) => sel.drawn.get(usize::from(group)).copied().unwrap_or(false),
        _ => true,
    }
}

fn continues(draw: &GxRun, run: &GxRun) -> bool {
    draw.slot == run.slot
        && draw.cutout == run.cutout
        && draw.two_sided == run.two_sided
        && draw.index_range.end == run.index_range.start
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::ops::Range;

    fn run(slot: usize, cutout: bool, index_range: Range<u32>, group: Option<u16>) -> GxRun {
        GxRun {
            slot,
            cutout,
            two_sided: false,
            index_range,
            group,
        }
    }

    fn sel(drawn: &[bool]) -> GxSel {
        GxSel {
            drawn: drawn.to_vec(),
            fog: Vec::new(),
        }
    }

    /// Every index drawn, in order, with the state it is drawn under.
    fn stream(draws: impl Iterator<Item = GxRun>) -> Vec<(u32, usize, bool, bool)> {
        draws
            .flat_map(|d| {
                let (slot, cutout, two_sided) = (d.slot, d.cutout, d.two_sided);
                d.index_range.map(move |i| (i, slot, cutout, two_sided))
            })
            .collect()
    }

    #[test]
    fn joined_runs_draw_the_same_indices_in_the_same_order() {
        let runs = [
            run(0, false, 0..3, Some(0)),
            run(0, false, 3..9, Some(1)),
            run(0, false, 9..12, Some(2)),
            run(0, false, 12..15, Some(0)),
            run(1, false, 15..18, Some(0)), // another bind group
            run(1, true, 18..21, Some(1)),  // another pipeline
            run(1, true, 24..27, Some(1)),  // a killed item between
            run(1, true, 27..30, Some(7)),  // past the selection: not drawn
        ];
        for bits in 0u8..8 {
            let s = sel(&[bits & 1 != 0, bits & 2 != 0, bits & 4 != 0]);
            let one_by_one = runs
                .iter()
                .filter(|r| admits(Some(&s), r))
                .map(|r| run(r.slot, r.cutout, r.index_range.clone(), r.group));
            assert_eq!(
                stream(joined(&runs, Some(&s))),
                stream(one_by_one),
                "selection {bits:03b}"
            );
        }
        let ranges =
            |s: Option<&GxSel>| joined(&runs, s).map(|d| d.index_range).collect::<Vec<_>>();
        assert_eq!(
            ranges(Some(&sel(&[true; 3]))),
            [0..15, 15..18, 18..21, 24..27]
        );
        assert_eq!(
            ranges(Some(&sel(&[true, false, true]))),
            [0..3, 9..15, 15..18],
            "a rejected group splits the range"
        );
        assert_eq!(ranges(None), [0..15, 15..18, 18..21, 24..30]);
        assert!(ranges(Some(&sel(&[]))).is_empty());
    }
}
