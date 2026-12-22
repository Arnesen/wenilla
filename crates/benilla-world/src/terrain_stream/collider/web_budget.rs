//! Wenilla's browser construction budget. A coroutine yield is not a browser frame yield:
//! pending builds wake only when the Stream schedule grants another frame's budget.
//! Keep the original trimesh shape: movement/backface and decal consumers downcast to it.
//! A single build is still indivisible, so `web_split` cuts the large ones first; what stays
//! oversized is logged here.

use std::cell::RefCell;
use std::collections::VecDeque;
use std::rc::{Rc, Weak};
use std::task::{Poll, Waker};
use std::time::Duration;

use crate::terrain_stream::{ViewFocus, WorldLoadProgress};

/// Build time per frame in a settled world.
const BUILD_BUDGET: Duration = Duration::from_millis(2);
/// The same while the loading cover or the settle hold waits for the colliders: a smooth frame is
/// worth nothing there, and a city's hundred-odd pieces would each cost a whole frame.
const COVERED_BUDGET: Duration = Duration::from_millis(32);
type Waiter = Rc<RefCell<Option<Waker>>>;

#[cfg(target_arch = "wasm32")]
pub(super) fn build(
    verts: Vec<bevy::prelude::Vec3>,
    tris: Vec<[u32; 3]>,
) -> bevy::tasks::Task<avian3d::prelude::Collider> {
    super::AsyncComputeTaskPool::get().spawn(async move {
        wait_turn().await;
        let started = bevy::platform::time::Instant::now();
        let triangles = tris.len();
        let collider = avian3d::prelude::Collider::trimesh(verts, tris);
        let elapsed = started.elapsed();
        finish_build(elapsed);
        if elapsed > Duration::from_millis(8) {
            bevy::log::warn!(
                triangles,
                ms = elapsed.as_secs_f64() * 1000.0,
                "browser collider build exceeded 8 ms; geometry retained for one-sided collision"
            );
        }
        collider
    })
}

/// This frame's budget. An unpaced focus is behind the cover or the hold, but for a cinematic's,
/// which is unpaced throughout and in view once its load is complete.
fn frame_budget(focus: Option<&ViewFocus>, progress: Option<&WorldLoadProgress>) -> Duration {
    let covered =
        focus.is_some_and(|f| !f.paced && (!f.cinematic || progress.is_some_and(|p| !p.complete)));
    if covered {
        COVERED_BUDGET
    } else {
        BUILD_BUDGET
    }
}

struct Budget {
    limit: Duration,
    spent: Duration,
    queue: VecDeque<Weak<RefCell<Option<Waker>>>>,
}

impl Default for Budget {
    fn default() -> Self {
        Self {
            limit: BUILD_BUDGET,
            spent: BUILD_BUDGET,
            queue: VecDeque::new(),
        }
    }
}

impl Budget {
    fn first(&mut self) -> Option<Waiter> {
        loop {
            let first = self.queue.front()?;
            if let Some(waiter) = first.upgrade() {
                return Some(waiter);
            }
            self.queue.pop_front(); // dropped Task: never retain its geometry or waker
        }
    }

    fn poll(&mut self, waiter: &Waiter, waker: &Waker) -> Poll<()> {
        *waiter.borrow_mut() = Some(waker.clone());
        if self.spent < self.limit && self.first().is_some_and(|first| Rc::ptr_eq(&first, waiter)) {
            self.queue.pop_front();
            Poll::Ready(())
        } else {
            Poll::Pending
        }
    }

    fn wake(&mut self) -> Option<Waker> {
        if self.spent >= self.limit {
            return None;
        }
        self.first().and_then(|waiter| waiter.borrow_mut().take())
    }
}

#[cfg(target_arch = "wasm32")]
thread_local! { static BUDGET: RefCell<Budget> = RefCell::new(Budget::default()); }

#[cfg(target_arch = "wasm32")]
pub(super) fn begin_frame(world: &bevy::prelude::World) {
    let limit = frame_budget(world.get_resource(), world.get_resource());
    let wake = BUDGET.with(|budget| {
        let mut budget = budget.borrow_mut();
        budget.limit = limit;
        budget.spent = Duration::ZERO;
        budget.wake()
    });
    if let Some(wake) = wake {
        wake.wake();
    }
}

#[cfg(target_arch = "wasm32")]
pub(super) async fn wait_turn() {
    let waiter = Rc::new(RefCell::new(None));
    BUDGET.with(|budget| budget.borrow_mut().queue.push_back(Rc::downgrade(&waiter)));
    std::future::poll_fn(|cx| BUDGET.with(|budget| budget.borrow_mut().poll(&waiter, cx.waker())))
        .await;
}

#[cfg(target_arch = "wasm32")]
pub(super) fn finish_build(elapsed: Duration) {
    let wake = BUDGET.with(|budget| {
        let mut budget = budget.borrow_mut();
        budget.spent += elapsed;
        budget.wake()
    });
    if let Some(wake) = wake {
        wake.wake();
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    fn enqueue(budget: &mut Budget) -> Waiter {
        let waiter = Rc::new(RefCell::new(None));
        budget.queue.push_back(Rc::downgrade(&waiter));
        waiter
    }

    #[test]
    fn burst_waits_for_the_next_frame_and_keeps_fifo_order() {
        let mut budget = Budget::default();
        let a = enqueue(&mut budget);
        let b = enqueue(&mut budget);
        assert!(budget.poll(&a, Waker::noop()).is_pending());
        budget.spent = Duration::ZERO;
        assert!(budget.poll(&b, Waker::noop()).is_pending());
        assert!(budget.poll(&a, Waker::noop()).is_ready());
        budget.spent += Duration::from_millis(3); // one oversize job still makes progress
        assert!(budget.wake().is_none());
        assert!(budget.poll(&b, Waker::noop()).is_pending());
        budget.spent = Duration::ZERO;
        assert!(budget.wake().is_some());
        assert!(budget.poll(&b, Waker::noop()).is_ready());
        assert!(budget.queue.is_empty());
    }

    /// Builds run on within a covered frame's budget and stop at a settled one's.
    #[test]
    fn a_covered_frame_builds_past_the_settled_budget() {
        for (limit, built) in [(BUILD_BUDGET, 1), (COVERED_BUDGET, 4)] {
            let mut budget = Budget::default();
            let jobs: Vec<Waiter> = (0..8).map(|_| enqueue(&mut budget)).collect();
            budget.limit = limit;
            budget.spent = Duration::ZERO;
            let ran = jobs
                .iter()
                .take_while(|job| {
                    let ready = budget.poll(job, Waker::noop()).is_ready();
                    budget.spent += Duration::from_millis(8);
                    ready
                })
                .count();
            assert_eq!(ran, built);
        }
    }

    #[test]
    fn only_a_covered_frame_takes_the_larger_budget() {
        let at = [0.0; 3];
        let loading = WorldLoadProgress::default();
        let loaded = WorldLoadProgress {
            complete: true,
            ..Default::default()
        };
        let budget = |focus: ViewFocus, p: &WorldLoadProgress| frame_budget(Some(&focus), Some(p));
        assert_eq!(budget(ViewFocus::body(at, true), &loading), BUILD_BUDGET);
        assert_eq!(budget(ViewFocus::body(at, false), &loaded), COVERED_BUDGET);
        assert_eq!(budget(ViewFocus::entry(0, at), &loading), COVERED_BUDGET);
        // A cinematic is in view once loaded, though its focus never paces.
        let cinematic = ViewFocus::cinematic(at, false);
        assert_eq!(budget(cinematic, &loading), COVERED_BUDGET);
        assert_eq!(budget(cinematic, &loaded), BUILD_BUDGET);
        assert_eq!(frame_budget(None, None), BUILD_BUDGET);
    }

    #[test]
    fn cancelled_job_does_not_block_survivors() {
        let mut budget = Budget::default();
        let cancelled = enqueue(&mut budget);
        let survivor = enqueue(&mut budget);
        drop(cancelled);
        budget.spent = Duration::ZERO;
        assert!(budget.poll(&survivor, Waker::noop()).is_ready());
        assert!(budget.queue.is_empty());
    }
}
