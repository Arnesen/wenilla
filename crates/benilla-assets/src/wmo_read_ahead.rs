//! wenilla: a WMO's group files, fetched ahead of the loader in the browser build.
//!
//! The loader reads `<stem>_000.wmo`, parses it, reads `_001`, and so on. On disk a read is
//! nothing; in a page each is an HTTP round trip, and Stormwind has 306 of them: some 12 s of
//! waiting at 40 ms before the city stands. Here the next few are always under way, and the loader
//! still takes them one by one in order, so what it builds is the same.

use std::cell::RefCell;
use std::collections::VecDeque;
use std::future::Future;
use std::pin::Pin;
use std::rc::Rc;
use std::task::{Context, Poll, Waker};

/// Groups under way or waiting to be parsed at any time. A window and not the whole building: a
/// city is 20 to 40 MB, and other loads share the connections (six per origin over HTTP/1.1).
const AHEAD: usize = 6;

struct Slot<T> {
    value: Option<T>,
    waker: Option<Waker>,
}

/// The answer to one started read. (Not Bevy's `Task`, whose web form loses its waker.)
struct InFlight<T>(Rc<RefCell<Slot<T>>>);

/// The other end of an [`InFlight`].
struct Answer<T>(Rc<RefCell<Slot<T>>>);

fn in_flight<T>() -> (Answer<T>, InFlight<T>) {
    let slot = Rc::new(RefCell::new(Slot {
        value: None,
        waker: None,
    }));
    (Answer(slot.clone()), InFlight(slot))
}

impl<T> Answer<T> {
    fn give(self, value: T) {
        let waker = {
            let mut slot = self.0.borrow_mut();
            slot.value = Some(value);
            slot.waker.take()
        };
        if let Some(waker) = waker {
            waker.wake();
        }
    }
}

impl<T> InFlight<T> {
    fn is_ready(&self) -> bool {
        self.0.borrow().value.is_some()
    }
}

impl<T> Future for InFlight<T> {
    type Output = T;

    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<T> {
        let mut slot = self.0.borrow_mut();
        match slot.value.take() {
            Some(value) => Poll::Ready(value),
            None => {
                slot.waker = Some(cx.waker().clone());
                Poll::Pending
            }
        }
    }
}

/// Reads `0..count` taken in order, with up to [`AHEAD`] started.
struct Window<T> {
    started: VecDeque<InFlight<T>>,
    next: u32,
    count: u32,
}

impl<T> Window<T> {
    fn new(count: u32) -> Self {
        Self {
            started: VecDeque::with_capacity(AHEAD),
            next: 0,
            count,
        }
    }

    /// The next read in order, after starting as many as the window has room for. `None` past the
    /// last.
    fn take(&mut self, mut start: impl FnMut(u32) -> InFlight<T>) -> Option<InFlight<T>> {
        while self.started.len() < AHEAD && self.next < self.count {
            self.started.push_back(start(self.next));
            self.next += 1;
        }
        self.started.pop_front()
    }
}

/// The group files of the WMO whose root is `<stem>.wmo`.
#[cfg(target_arch = "wasm32")]
pub(crate) struct GroupFiles {
    stem: String,
    window: Window<Option<Vec<u8>>>,
}

#[cfg(target_arch = "wasm32")]
impl GroupFiles {
    pub(crate) fn new(stem: &str, count: u32) -> Self {
        Self {
            stem: stem.to_string(),
            window: Window::new(count),
        }
    }

    /// The next group's bytes; `None` where the file is missing or unreadable, which the loader
    /// skips. Called once per group.
    pub(crate) async fn next_group(&mut self) -> Option<Vec<u8>> {
        let stem = &self.stem;
        let file = self.window.take(|gi| fetch_group(stem, gi))?;
        if file.is_ready() {
            // Groups already here would otherwise be parsed back to back in one long task: an
            // await that is ready does not return to the browser.
            next_task().await;
        }
        file.await
    }
}

/// Start group `gi`'s fetch, from the URL [`crate::MpqAssetReader`] reads the same file at.
#[cfg(target_arch = "wasm32")]
fn fetch_group(stem: &str, gi: u32) -> InFlight<Option<Vec<u8>>> {
    let url = format!(
        "{}/{}",
        benilla_formats::web::data_base(),
        benilla_formats::web::encode_name(&format!("{stem}_{gi:03}.wmo"))
    );
    let (answer, file) = in_flight();
    wasm_bindgen_futures::spawn_local(async move {
        answer.give(crate::wasm_fetch(&url).await.ok());
    });
    file
}

/// Let the browser run something else (a frame, input) and come back. A hidden tab has no frames
/// to protect and its timers are held to one a second, so there it returns at once; at most a
/// window of groups then runs together.
#[cfg(target_arch = "wasm32")]
async fn next_task() {
    let Some(window) = web_sys::window() else {
        return;
    };
    let hidden = js_sys::Reflect::get(&window, &"document".into())
        .and_then(|document| js_sys::Reflect::get(&document, &"hidden".into()))
        .is_ok_and(|hidden| hidden.is_truthy());
    if hidden {
        return;
    }
    let promise = js_sys::Promise::new(&mut |resolve, _| {
        let _ = window.set_timeout_with_callback_and_timeout_and_arguments_0(&resolve, 0);
    });
    let _ = wasm_bindgen_futures::JsFuture::from(promise).await;
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::atomic::{AtomicUsize, Ordering};
    use std::sync::Arc;
    use std::task::Wake;

    #[derive(Default)]
    struct Wakes(AtomicUsize);

    impl Wake for Wakes {
        fn wake(self: Arc<Self>) {
            self.0.fetch_add(1, Ordering::Relaxed);
        }
    }

    fn poll<T>(file: &mut InFlight<T>, wakes: &Arc<Wakes>) -> Poll<T> {
        let waker = Waker::from(wakes.clone());
        Pin::new(file).poll(&mut Context::from_waker(&waker))
    }

    #[test]
    fn a_window_reads_every_group_once_in_order_and_never_too_many() {
        for count in [0, 1, 5, 6, 7, 40] {
            let mut window = Window::new(count);
            let mut answers = VecDeque::new();
            let mut started = Vec::new();
            let mut taken = Vec::new();
            let wakes = Arc::new(Wakes::default());
            while let Some(mut file) = window.take(|gi| {
                started.push(gi);
                let (answer, file) = in_flight();
                answers.push_back((gi, answer));
                file
            }) {
                assert!(answers.len() <= AHEAD, "{} under way", answers.len());
                // Whatever finishes first, the loader gets the group it is at.
                let (gi, answer): (u32, Answer<u32>) = answers.pop_front().expect("one per take");
                answer.give(gi);
                let Poll::Ready(gi) = poll(&mut file, &wakes) else {
                    panic!("answered, so ready");
                };
                taken.push(gi);
            }
            let all: Vec<u32> = (0..count).collect();
            assert_eq!(started, all);
            assert_eq!(taken, all);
        }
    }

    #[test]
    fn an_answer_wakes_the_reader_that_waits_for_it() {
        let wakes = Arc::new(Wakes::default());
        let (answer, mut file) = in_flight();
        assert!(!file.is_ready());
        assert!(poll(&mut file, &wakes).is_pending());
        assert_eq!(wakes.0.load(Ordering::Relaxed), 0);
        answer.give("bytes");
        assert_eq!(wakes.0.load(Ordering::Relaxed), 1);
        assert!(file.is_ready());
        assert_eq!(poll(&mut file, &wakes), Poll::Ready("bytes"));
    }

    #[test]
    fn a_reader_that_left_costs_the_answer_nothing() {
        let (answer, file) = in_flight();
        drop(file);
        answer.give(1);
    }
}
