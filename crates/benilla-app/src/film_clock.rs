//! The clock the world's server-driven paths run on: the machine's, except while the studio films
//! (`crate::studio`), when it is the film's own. A filmed second takes as long to draw as it
//! takes, and a creature walking by the machine's clock would cross the room between two frames.

use bevy::platform::time::Instant;

#[cfg(not(feature = "studio"))]
pub(crate) fn now() -> Instant {
    Instant::now()
}

#[cfg(feature = "studio")]
pub(crate) use film::{now, set};

#[cfg(feature = "studio")]
mod film {
    use super::Instant;
    use std::sync::atomic::{AtomicU64, Ordering};
    use std::sync::OnceLock;
    use std::time::Duration;

    /// The instant film time is counted from; empty until filming starts.
    static START: OnceLock<Instant> = OnceLock::new();
    static ELAPSED_NANOS: AtomicU64 = AtomicU64::new(0);

    pub(crate) fn now() -> Instant {
        START.get().map_or_else(Instant::now, |start| {
            *start + Duration::from_nanos(ELAPSED_NANOS.load(Ordering::Relaxed))
        })
    }

    /// Film time is `elapsed` now, and [`now`] answers with it from the first call on.
    pub(crate) fn set(elapsed: Duration) {
        START.get_or_init(Instant::now);
        let nanos = u64::try_from(elapsed.as_nanos()).unwrap_or(u64::MAX);
        ELAPSED_NANOS.store(nanos, Ordering::Relaxed);
    }
}
