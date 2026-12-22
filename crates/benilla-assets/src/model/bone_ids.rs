//! Bone target ids from a table. An id is a formatted name and a blake3 hash, and a character model
//! asks for one per keyed bone of each of its 140 sequences.

use std::sync::OnceLock;

use bevy::animation::AnimationTargetId;
use bevy::prelude::Name;

/// Character skeletons run to some 140 bones; a bone past the table is hashed on each call.
const TABLED: usize = 256;

fn hashed(bone: u16) -> AnimationTargetId {
    AnimationTargetId::from_name(&Name::new(format!("benilla_bone_{bone}")))
}

/// [`super::bone_target_id`] from the table, which the first call fills.
pub(super) fn tabled(bone: u16) -> AnimationTargetId {
    static IDS: OnceLock<[AnimationTargetId; TABLED]> = OnceLock::new();
    IDS.get_or_init(|| std::array::from_fn(|b| hashed(b as u16)))
        .get(usize::from(bone))
        .copied()
        .unwrap_or_else(|| hashed(bone))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_table_holds_the_hashed_ids() {
        // Both sides of the table's end, and the last bone index there is.
        for bone in (0..600).chain([u16::MAX]) {
            assert_eq!(tabled(bone), hashed(bone), "bone {bone}");
        }
    }
}
