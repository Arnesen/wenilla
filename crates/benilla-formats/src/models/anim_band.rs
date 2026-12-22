//! The keys of one sequence's band out of a whole track. A character model holds some 100k keys
//! over 140 sequences, so filtering every key once per sequence costs tens of milliseconds a load.

/// Whether a track's timestamps never step back, which lets [`keys_in_band`] search for the band.
pub(super) fn times_sorted<T>(keys: &[(u32, T)]) -> bool {
    keys.windows(2).all(|w| w[0].0 <= w[1].0)
}

/// The keys with a timestamp in `[start, end]`, in track order. `sorted` is [`times_sorted`] of
/// `keys`; an unsorted track is filtered whole.
pub(super) fn keys_in_band<T: Copy>(
    keys: &[(u32, T)],
    sorted: bool,
    start: u32,
    end: u32,
) -> Vec<(u32, T)> {
    if !sorted {
        return keys
            .iter()
            .copied()
            .filter(|&(ts, _)| ts >= start && ts <= end)
            .collect();
    }
    let lo = keys.partition_point(|&(ts, _)| ts < start);
    let hi = keys.partition_point(|&(ts, _)| ts <= end);
    // An inverted band can put `lo` past `hi`; it holds no key.
    keys.get(lo..hi).unwrap_or_default().to_vec()
}

#[cfg(test)]
mod tests {
    use super::*;

    fn filtered(keys: &[(u32, usize)], start: u32, end: u32) -> Vec<(u32, usize)> {
        keys.iter()
            .copied()
            .filter(|&(ts, _)| ts >= start && ts <= end)
            .collect()
    }

    /// Each key carries its index, so a wrong pick within a run of equal times shows too.
    fn track(times: &[u32]) -> Vec<(u32, usize)> {
        times.iter().enumerate().map(|(i, &t)| (t, i)).collect()
    }

    #[test]
    fn a_sorted_track_slices_to_what_the_filter_keeps() {
        let tracks: [&[u32]; 5] = [
            &[],
            &[5],
            &[5, 5, 5],
            &[0, 0, 3, 3, 3, 7, 9, 9],
            &[2, 4, 6, 8, u32::MAX, u32::MAX],
        ];
        for times in tracks {
            let keys = track(times);
            assert!(times_sorted(&keys), "{times:?}");
            let edges = (0..=10).chain([u32::MAX - 1, u32::MAX]);
            for start in edges.clone() {
                // Inverted bands included.
                for end in edges.clone() {
                    assert_eq!(
                        keys_in_band(&keys, true, start, end),
                        filtered(&keys, start, end),
                        "{times:?} over [{start}, {end}]"
                    );
                }
            }
        }
    }

    #[test]
    fn an_unsorted_track_keeps_the_filter() {
        let keys = track(&[4, 9, 1, 4, 0, 7]);
        assert!(!times_sorted(&keys));
        for start in 0..=10 {
            for end in 0..=10 {
                assert_eq!(
                    keys_in_band(&keys, times_sorted(&keys), start, end),
                    filtered(&keys, start, end),
                    "[{start}, {end}]"
                );
            }
        }
    }
}
