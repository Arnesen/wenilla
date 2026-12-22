//! The browser's lane for a world body's composite. The task pool there is the page's own event
//! loop, so [`super::work`] spawned as it is blocks the page for a dozen synchronous requests per
//! look, and a crowd's looks run back to back before the browser can paint.
//!
//! Here a look's files are fetched together with `fetch`, the page running meanwhile, and the
//! composite itself (decodes and blits, no requests) waits for a turn; a frame grants one. The
//! chain is locked only to name the URLs, never across an await.
//!
//! The fetched files go through a small cache that looks share. The forced lane still composites
//! on the spot, but reads that cache first ([`read`]).

use std::collections::HashMap;
use std::sync::{Arc, Weak};

use anyhow::Context;
use benilla_formats::{blp_bytes_to_mip_chain, BlpMipChain, CompositePlan};

#[cfg(target_arch = "wasm32")]
use {
    super::{
        AsyncComputeTaskPool, BodyAtlas, Chain, LockRecover, Mutex, SkinComposites, SkinKey,
        SkinSections, Task,
    },
    std::cell::RefCell,
    std::future::Future,
    std::pin::Pin,
    std::task::Poll,
    wasm_bindgen::{JsCast, JsValue},
    wasm_bindgen_futures::JsFuture,
};

/// What the shared cache may hold, in file bytes (a base skin is about 90 KB, a layer less).
#[cfg(target_arch = "wasm32")]
const CACHE_BYTES: usize = 8 * 1024 * 1024;

#[cfg(target_arch = "wasm32")]
thread_local! {
    static CACHE: RefCell<FileCache> = RefCell::new(FileCache::new(CACHE_BYTES));
    /// Requests under way by [`file_key`], so looks arriving together share one per file.
    static IN_FLIGHT: RefCell<HashMap<String, js_sys::Promise>> = RefCell::new(HashMap::new());
    static TURNS: Turns = Turns::default();
}

/// The bytes one look composites from, by [`file_key`]. A file that is absent did not read.
type Files = HashMap<String, Arc<[u8]>>;

/// A chain name as the archives compare it: no case, and `/` is `\`.
fn file_key(path: &str) -> String {
    path.replace('/', "\\").to_ascii_lowercase()
}

/// File bytes by [`file_key`], the least recently used dropped past `cap` bytes.
struct FileCache {
    cap: usize,
    held: usize,
    clock: u64,
    files: HashMap<String, (Arc<[u8]>, u64)>,
}

impl FileCache {
    fn new(cap: usize) -> Self {
        Self {
            cap,
            held: 0,
            clock: 0,
            files: HashMap::new(),
        }
    }

    fn get(&mut self, key: &str) -> Option<Arc<[u8]>> {
        let (bytes, used) = self.files.get_mut(key)?;
        self.clock += 1;
        *used = self.clock;
        Some(bytes.clone())
    }

    fn keep(&mut self, key: String, bytes: Arc<[u8]>) {
        self.clock += 1;
        self.held += bytes.len();
        if let Some((old, _)) = self.files.insert(key, (bytes, self.clock)) {
            self.held -= old.len();
        }
        // A few hundred files at most, so a scan is cheaper than keeping them in order.
        while self.held > self.cap {
            let oldest = self
                .files
                .iter()
                .min_by_key(|(_, (_, used))| *used)
                .map(|(key, _)| key.clone());
            let Some((old, _)) = oldest.and_then(|key| self.files.remove(&key)) else {
                break;
            };
            self.held -= old.len();
        }
    }
}

/// The composites' turns: a frame grants one, and a turn nobody took does not add up.
#[derive(Clone)]
struct Turns {
    grant: async_channel::Sender<()>,
    take: async_channel::Receiver<()>,
}

impl Default for Turns {
    fn default() -> Self {
        let (grant, take) = async_channel::bounded(1);
        Self { grant, take }
    }
}

impl Turns {
    fn grant(&self) {
        // Full means a turn is already on offer.
        let _ = self.grant.try_send(());
    }

    async fn take(&self) {
        // Never closed: `self` holds the sender.
        let _ = self.take.recv().await;
    }
}

/// Run `plan` over `files` alone. [`CompositePlan::run`] keeps its rules: the first candidate that
/// decodes wins, a layer with none is skipped, and a base skin that does not read is no atlas.
fn composite(plan: &CompositePlan, files: &Files) -> Option<BlpMipChain> {
    plan.run(|path| {
        let bytes = files
            .get(&file_key(path))
            .with_context(|| format!("reading texture '{path}'"))?;
        blp_bytes_to_mip_chain(bytes).with_context(|| format!("decoding texture '{path}'"))
    })
    .inspect_err(|e| bevy::log::warn!("body skin composite failed: {e:#}"))
    .ok()
}

/// [`composite`] on this look's turn. `look` is dead once nobody waits for the look any more; a
/// dead look passes its turn on, so it costs the living ones no frame.
async fn composite_in_turn(
    plan: &CompositePlan,
    files: &Files,
    turns: &Turns,
    look: &Weak<()>,
) -> Option<BlpMipChain> {
    if look.strong_count() == 0 {
        return None;
    }
    turns.take().await;
    if look.strong_count() == 0 {
        turns.grant();
        return None;
    }
    composite(plan, files)
}

/// A look's composite under way. A page's task outlives its dropped [`Task`], so dropping this
/// also tells the task that nobody waits.
#[cfg(target_arch = "wasm32")]
pub(super) struct Running {
    task: Task<Option<BlpMipChain>>,
    _look: Arc<()>,
}

#[cfg(target_arch = "wasm32")]
impl Future for Running {
    type Output = Option<BlpMipChain>;

    fn poll(mut self: Pin<&mut Self>, cx: &mut std::task::Context<'_>) -> Poll<Self::Output> {
        Pin::new(&mut self.task).poll(cx)
    }
}

#[cfg(target_arch = "wasm32")]
impl SkinComposites {
    /// The page's half of [`SkinComposites::request`].
    pub(super) fn request_web(
        &mut self,
        key: SkinKey,
        sections: &SkinSections,
        plan: impl FnOnce() -> Option<CompositePlan>,
    ) -> BodyAtlas {
        if let Some(done) = self.done.fetch(&key) {
            return BodyAtlas::Ready(done);
        }
        if self.running.contains_key(&key) {
            return BodyAtlas::Pending;
        }
        let Some(plan) = plan() else {
            self.done.insert(key, None);
            return BodyAtlas::Ready(None);
        };
        self.running
            .insert(key, spawn(plan, sections.chain.clone()));
        BodyAtlas::Pending
    }
}

/// Let one waiting composite run: once a frame.
#[cfg(target_arch = "wasm32")]
pub(super) fn grant_turn() {
    TURNS.with(Turns::grant);
}

#[cfg(target_arch = "wasm32")]
fn spawn(plan: CompositePlan, chain: Arc<Mutex<Chain>>) -> Running {
    let look = Arc::new(());
    let watch = Arc::downgrade(&look);
    let task = AsyncComputeTaskPool::get().spawn(async move {
        let files = gather(&plan, &chain).await;
        let turns = TURNS.with(Turns::clone);
        composite_in_turn(&plan, &files, &turns, &watch).await
    });
    Running { task, _look: look }
}

/// Every file `plan` may read that the chain holds: from the cache, or fetched, all at once. The
/// look keeps its own references, so nothing the cache drops meanwhile is missing.
#[cfg(target_arch = "wasm32")]
async fn gather(plan: &CompositePlan, chain: &Mutex<Chain>) -> Files {
    let mut files = Files::new();
    let mut loads = Vec::new();
    {
        let chain = chain.lock_recover();
        for path in plan.paths() {
            let key = file_key(path);
            if let Some(bytes) = cached(&key) {
                files.insert(key, bytes);
            } else if let Some(url) = chain.url_for_name(&path.replace('/', "\\")) {
                // A `JsFuture` made here, not at its await, so a failure is never unhandled.
                let load = JsFuture::from(request(&key, url));
                loads.push((key, load));
            }
        }
    }
    for (key, load) in loads {
        let body = load.await;
        IN_FLIGHT.with(|requests| requests.borrow_mut().remove(&key));
        // As a failed read: this file is skipped, whatever the reason.
        let Ok(body) = body else { continue };
        let bytes =
            cached(&key).unwrap_or_else(|| keep(&key, js_sys::Uint8Array::new(&body).to_vec()));
        files.insert(key, bytes);
    }
    files
}

/// The request for `url`, joined if one is under way.
#[cfg(target_arch = "wasm32")]
fn request(key: &str, url: String) -> js_sys::Promise {
    IN_FLIGHT.with(|requests| {
        requests
            .borrow_mut()
            .entry(key.to_owned())
            .or_insert_with(|| wasm_bindgen_futures::future_to_promise(fetch(url)))
            .clone()
    })
}

/// `GET` one file, as an `ArrayBuffer`.
#[cfg(target_arch = "wasm32")]
async fn fetch(url: String) -> Result<JsValue, JsValue> {
    let window = web_sys::window().ok_or(JsValue::NULL)?;
    let response: web_sys::Response = JsFuture::from(window.fetch_with_str(&url))
        .await?
        .dyn_into()?;
    if response.status() != 200 {
        return Err(JsValue::from_str("not served"));
    }
    JsFuture::from(response.array_buffer()?).await
}

#[cfg(target_arch = "wasm32")]
fn cached(key: &str) -> Option<Arc<[u8]>> {
    CACHE.with(|cache| cache.borrow_mut().get(key))
}

#[cfg(target_arch = "wasm32")]
fn keep(key: &str, bytes: Vec<u8>) -> Arc<[u8]> {
    let bytes: Arc<[u8]> = bytes.into();
    CACHE.with(|cache| cache.borrow_mut().keep(key.to_owned(), bytes.clone()));
    bytes
}

/// The forced lane's read: the cache, else the chain's blocking request, kept for the next look.
#[cfg(target_arch = "wasm32")]
pub(super) fn read(chain: &Mutex<Chain>, name: &str) -> anyhow::Result<Arc<[u8]>> {
    let key = file_key(name);
    if let Some(bytes) = cached(&key) {
        return Ok(bytes);
    }
    let bytes = chain.lock_recover().read(name)?;
    Ok(keep(&key, bytes))
}

#[cfg(test)]
mod tests {
    use super::{
        blp_bytes_to_mip_chain, composite, composite_in_turn, file_key, CompositePlan, FileCache,
        Files, Turns,
    };
    use anyhow::Context as _;
    use std::future::Future;
    use std::pin::Pin;
    use std::sync::atomic::{AtomicBool, Ordering};
    use std::sync::Arc;
    use std::task::{Context, Poll, Wake, Waker};

    /// A palette BLP2 with no mips, every texel the opaque grey `v`.
    fn blp(w: u32, h: u32, v: u8) -> Vec<u8> {
        let mut b = vec![0u8; 148 + 1024];
        b[0..4].copy_from_slice(b"BLP2");
        b[4..8].copy_from_slice(&1u32.to_le_bytes());
        b[8] = 1;
        b[12..16].copy_from_slice(&w.to_le_bytes());
        b[16..20].copy_from_slice(&h.to_le_bytes());
        b[20..24].copy_from_slice(&(148u32 + 1024).to_le_bytes());
        b[84..88].copy_from_slice(&(w * h).to_le_bytes());
        b[148..151].fill(v);
        b.resize(148 + 1024 + (w * h) as usize, 0);
        b
    }

    fn files(list: &[(&str, Vec<u8>)]) -> Files {
        list.iter()
            .map(|(path, bytes)| (file_key(path), bytes.clone().into()))
            .collect()
    }

    fn base_only() -> (CompositePlan, Files) {
        let plan = CompositePlan::from_layers("base.blp", Vec::new());
        (plan, files(&[("base.blp", blp(8, 8, 9))]))
    }

    /// The atlas is the one the reading lane makes from the same files: a candidate that does not
    /// decode falls through to the next, the first that does wins, and a layer with none is
    /// skipped.
    #[test]
    fn fetched_files_make_the_atlas_a_read_makes() {
        let names = |list: &[&str]| list.iter().map(|s| s.to_string()).collect::<Vec<_>>();
        let plan = CompositePlan::from_layers(
            "Character\\Base.blp",
            vec![
                (names(&["a_U.blp", "a_M.blp"]), (0, 0, 4, 4)),
                (names(&["b_U.blp", "b_M.blp"]), (4, 0, 4, 4)),
                (names(&["c_U.blp", "c_M.blp"]), (0, 4, 4, 4)),
                (names(&["Dir/D_U.blp"]), (4, 4, 4, 4)),
            ],
        );
        let files = files(&[
            ("character\\base.blp", blp(8, 8, 10)),
            ("a_U.blp", b"no texture".to_vec()),
            ("a_M.blp", blp(4, 4, 20)),
            ("b_U.blp", blp(4, 4, 30)),
            ("b_M.blp", blp(4, 4, 40)),
            ("c_M.blp", b"no texture".to_vec()),
            ("dir\\d_u.blp", blp(4, 4, 50)),
        ]);
        let read = plan
            .run(|path| {
                let bytes = files.get(&file_key(path)).context("absent")?;
                blp_bytes_to_mip_chain(bytes)
            })
            .expect("the base reads");
        let atlas = composite(&plan, &files).expect("the base is there");
        assert_eq!((atlas.width, atlas.height), (read.width, read.height));
        assert_eq!(atlas.mips, read.mips);

        let texel = |x: usize, y: usize| atlas.mips[0][(y * 8 + x) * 4];
        assert_eq!(texel(0, 0), 20, "the second candidate, the first broken");
        assert_eq!(texel(4, 0), 30, "the first candidate that decodes");
        assert_eq!(texel(0, 4), 10, "no candidate decodes: the base shows");
        assert_eq!(texel(4, 4), 50, "a name finds its file in either spelling");
    }

    #[test]
    fn a_base_skin_that_does_not_read_is_no_atlas() {
        let (plan, _) = base_only();
        assert!(composite(&plan, &Files::new()).is_none());
        let broken = files(&[("base.blp", b"no texture".to_vec())]);
        assert!(composite(&plan, &broken).is_none());
    }

    /// Whether a lane was woken since it was last polled.
    #[derive(Default)]
    struct Woken(AtomicBool);

    impl Wake for Woken {
        fn wake(self: Arc<Self>) {
            self.0.store(true, Ordering::SeqCst);
        }
    }

    impl Woken {
        fn poll<F: Future>(self: &Arc<Self>, lane: &mut Pin<Box<F>>) -> Poll<F::Output> {
            self.0.store(false, Ordering::SeqCst);
            let waker = Waker::from(self.clone());
            lane.as_mut().poll(&mut Context::from_waker(&waker))
        }

        fn is(&self) -> bool {
            self.0.load(Ordering::SeqCst)
        }
    }

    /// A turn wakes one look, the one that asked first, and an unused turn does not add up.
    #[test]
    fn a_frame_runs_one_composite() {
        let (plan, files) = base_only();
        let (turns, look) = (Turns::default(), Arc::new(()));
        let watch = Arc::downgrade(&look);
        let lane = || Box::pin(composite_in_turn(&plan, &files, &turns, &watch));
        let (mut a, mut b, mut c) = (lane(), lane(), lane());
        let (wa, wb, wc) = (
            Arc::new(Woken::default()),
            Arc::new(Woken::default()),
            Arc::new(Woken::default()),
        );
        assert!(wa.poll(&mut a).is_pending());
        assert!(wb.poll(&mut b).is_pending());
        assert!(wc.poll(&mut c).is_pending());

        turns.grant();
        assert_eq!((wa.is(), wb.is(), wc.is()), (true, false, false));
        assert!(matches!(wa.poll(&mut a), Poll::Ready(Some(_))));
        turns.grant();
        turns.grant();
        // The channel may wake the third as well; there is no turn for it.
        assert!(wb.is());
        assert!(matches!(wb.poll(&mut b), Poll::Ready(Some(_))));
        assert!(wc.poll(&mut c).is_pending(), "one a frame");
    }

    /// A look nobody waits for composites nothing and hands its turn to the next.
    #[test]
    fn a_dropped_look_passes_its_turn_on() {
        let (plan, files) = base_only();
        let turns = Turns::default();
        let (gone, kept) = (Arc::new(()), Arc::new(()));
        let (gone_watch, kept_watch) = (Arc::downgrade(&gone), Arc::downgrade(&kept));
        let mut a = Box::pin(composite_in_turn(&plan, &files, &turns, &gone_watch));
        let mut b = Box::pin(composite_in_turn(&plan, &files, &turns, &kept_watch));
        let (wa, wb) = (Arc::new(Woken::default()), Arc::new(Woken::default()));
        assert!(wa.poll(&mut a).is_pending());
        assert!(wb.poll(&mut b).is_pending());
        drop(gone);
        turns.grant();
        assert!(wa.is() && !wb.is());
        assert!(matches!(wa.poll(&mut a), Poll::Ready(None)));
        assert!(wb.is(), "the turn went on in the same frame");
        assert!(matches!(wb.poll(&mut b), Poll::Ready(Some(_))));
        // One already dropped when its files arrive asks for no turn at all.
        let mut late = Box::pin(composite_in_turn(&plan, &files, &turns, &gone_watch));
        assert!(matches!(wa.poll(&mut late), Poll::Ready(None)));
    }

    #[test]
    fn the_cache_drops_the_least_recently_used_file() {
        let bytes = |n: usize| -> Arc<[u8]> { vec![0u8; n].into() };
        let mut cache = FileCache::new(100);
        cache.keep("a".into(), bytes(40));
        cache.keep("b".into(), bytes(40));
        assert!(cache.get("a").is_some());
        cache.keep("c".into(), bytes(40));
        assert!(cache.get("b").is_none(), "a was used after b");
        assert!(cache.get("a").is_some() && cache.get("c").is_some());
        assert_eq!(cache.held, 80);

        cache.keep("a".into(), bytes(10));
        assert_eq!(cache.held, 50, "a file kept again counts once");
        cache.keep("huge".into(), bytes(101));
        assert_eq!(cache.held, 0, "one past the cap is not held");
        assert!(cache.files.is_empty());
    }
}
