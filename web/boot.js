// boot.js — the pre-login loading experience, shared by the dev page (web/index.html) and the
// realm page (crates/wenilla-realm/templates/play.html).
//
// Why this exists: the client cannot show its own boot. Everything a fresh tab waits on — the
// 15 MB (brotli) wasm download, instantiation, and the first update's catalog pile (~100+
// synchronous XHR chain reads in ONE rAF task, the "unresponsive tab" window) — happens before
// the first frame the app could draw. So the page owns a DOM overlay, and it does two jobs:
//
//   1. SHOW what is happening: the wasm download with its size over a moving bar, a
//      "game data N/M" line for the prefetch, then "Starting…" states driven by the client's
//      own `window.__wenilla_progress(stage)` calls (benilla-app/src/webprogress.rs) until
//      "ready" — the first glue screen — fades the overlay out. The download is not counted
//      byte by byte: that takes a script-made Response, and the browser keeps compiled code
//      only for the one fetch() gave (see compileWasm).
//   2. SHRINK the unresponsive window: `/data/*` is served immutable (max-age=1y), and a sync
//      XHR is served from the HTTP cache when the same URL was fetch()ed first (verified live:
//      transferSize 0, deliveryType "cache"). So the overlay prefetches the boot read-set — a
//      checked-in manifest (boot-manifest.json) captured from a traced boot — with a small
//      fetch pool, in parallel with the wasm download. The catalog pile then costs parse, not
//      ~100 serial network round trips. Every miss (drift, missing manifest) degrades to
//      exactly today's behavior, and a warm-cache visitor flies through all of it: progress is
//      measured, never scripted.
//
// Page contract: `const w = await boot(init); bind(w.memory);` — bind must stay immediately
// after (the Lua WASI shims need the module's linear memory). Query switches: `?boottrace=1`
// arms window.__wenilla_boottrace and skips the prefetch (a manifest-capture boot must show the
// true read order); `?noprefetch=1` skips the prefetch only (the A/B lever).

const READY_TIMEOUT_MS = 20000;
const PREFETCH_CONCURRENCY = 8;
const ICON_CONCURRENCY = 2;

export async function boot(init, opts = {}) {
  const q = new URLSearchParams(location.search);
  const ui = createBootUi();
  if (q.get('boottrace') === '1') window.__wenilla_boottrace = [];
  const skipPrefetch = q.get('boottrace') === '1' || q.get('noprefetch') === '1';
  installProgressHook(ui, skipPrefetch);

  const prefetch = skipPrefetch
    ? Promise.resolve()
    : prefetchManifest('./boot-manifest.json', (done, total) => ui.setData(done, total)).catch(
        () => ui.setData(0, 0)
      );

  // Compile immediately: merely fetching a Response leaves its body backpressured until
  // someone consumes it. Instantiation must still wait for the cache warmup because the
  // game's Startup performs synchronous reads of the prefetched catalogs.
  const wasm = compileWasm(new URL('./wenilla_bg.wasm', import.meta.url), ui);
  let w;
  try {
    // Attach rejection handlers to both operations now, including while prefetch is pending.
    const [module] = await Promise.all([wasm, prefetch]);
    w = await init({ module_or_path: module });
  } catch (e) {
    ui.fail('The client failed to start: ' + (e && e.message ? e.message : e));
    throw e;
  }
  // init() resolved = module instantiated and the plugin graph built; the heavy catalog frame
  // is still ahead. From here the client drives the stages; the timeout is the drift backstop
  // (an old bundle without webprogress under a new page must not strand the overlay).
  ui.setStage('Starting…');
  ui.armTimeout(opts.readyTimeoutMs ?? READY_TIMEOUT_MS);
  return w;
}

// The Response goes to compileStreaming untouched. Chromium stores the optimised code beside the
// HTTP cache entry, and only for a Response that came straight from fetch(): one rebuilt around a
// counting stream compiles too, but every visit then starts over in the baseline tier.
//
// The branch is wasm-bindgen's fallback for servers without the WASM MIME type, chosen before the
// body is consumed (a clone would buffer the whole module, and lose the code cache again).
async function compileWasm(url, ui) {
  ui.setWasmSize(0);
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Client download failed (HTTP ${response.status})`);
  // The bytes on the wire: the compressed size when the host sends .br or .gz.
  ui.setWasmSize(Number(response.headers.get('content-length')) || 0);
  const streams = typeof WebAssembly.compileStreaming === 'function' &&
    response.headers.get('content-type')?.trim().toLowerCase() === 'application/wasm';
  const module = streams
    ? await WebAssembly.compileStreaming(response)
    : await WebAssembly.compile(await response.arrayBuffer());
  ui.setStage('Downloading client — done');
  return module;
}

/// Warm the HTTP cache with a manifest's read-set: fetch the manifest, then a fixed-size pool of
/// full-body fetches. Failures are counted as done and otherwise ignored — a miss just means
/// that file loads the old way. A missing/invalid manifest resolves immediately (line hides).
/// Used twice: the boot set before `init()`, the world-entry set after `ready`.
async function prefetchManifest(manifestUrl, onProgress) {
  const r = await fetch(manifestUrl);
  if (!r.ok) return onProgress(0, 0);
  const manifest = await r.json();
  const names = Array.isArray(manifest && manifest.names) ? manifest.names : [];
  if (!names.length) return onProgress(0, 0);
  let done = 0;
  onProgress(0, names.length);
  const queue = names.slice();
  async function worker() {
    for (;;) {
      const name = queue.shift();
      if (name === undefined) return;
      try {
        const resp = await fetch('/data/' + encodeURIComponent(name));
        if (resp.ok) await resp.arrayBuffer(); // body fully read = body fully cached
      } catch (_) {
        /* offline blip, 404 drift — the sync XHR path will deal with it */
      }
      done += 1;
      onProgress(done, names.length);
    }
  }
  await Promise.all(Array.from({ length: PREFETCH_CONCURRENCY }, worker));
}

/// Warm the HTTP cache with every UI icon. The client reads an icon the first time it draws it,
/// with a request that blocks the frame, and the world manifest holds only one character's. In a
/// Worker, so neither the 5 MB name index it reads (cached by the client's own boot) nor two
/// thousand small responses cost the page's thread anything. It stands still while the tab is
/// hidden and never starts when the player asked the browser to save data.
function warmIcons() {
  if (typeof Worker !== 'function' || navigator.connection?.saveData) return;
  const options = {
    base: new URL('/data/', location.href).href, // a blob: worker has no page to be relative to
    concurrency: ICON_CONCURRENCY,
    hidden: document.hidden,
  };
  const src = `(${iconWorker})(${JSON.stringify(options)}).finally(() => postMessage('done'));`;
  const url = URL.createObjectURL(new Blob([src], { type: 'text/javascript' }));
  const worker = new Worker(url);
  URL.revokeObjectURL(url);
  const onVisibility = () => worker.postMessage({ hidden: document.hidden });
  const end = () => {
    document.removeEventListener('visibilitychange', onVisibility);
    worker.terminate();
  };
  worker.onmessage = end;
  worker.onerror = end;
  document.addEventListener('visibilitychange', onVisibility);
}

/// The Worker's whole body, sent as source: it can use nothing outside itself. Exported for the
/// tests.
export async function iconWorker({ base, concurrency, hidden }) {
  let waiting = [];
  self.onmessage = (e) => {
    hidden = e.data.hidden;
    if (hidden) return;
    for (const go of waiting) go();
    waiting = [];
  };
  const r = await fetch(base + '__index', { priority: 'low' });
  if (!r.ok) return;
  // Lowercase, as the client asks: the index has the archives' own casing, and the HTTP cache is
  // keyed by the exact URL.
  const queue = [...new Set((await r.json())
    .filter((name) => /^interface\\icons\\[^\\]+\.blp$/i.test(name))
    .map((name) => name.toLowerCase()))];
  const one = async () => {
    for (;;) {
      while (hidden) await new Promise((go) => waiting.push(go));
      const name = queue.shift();
      if (name === undefined) return;
      try {
        const resp = await fetch(base + encodeURIComponent(name), { priority: 'low' });
        await resp.arrayBuffer(); // body fully read = body fully cached
      } catch {
        // offline blip: that icon loads the old way
      }
    }
  };
  await Promise.all(Array.from({ length: concurrency }, one));
}

/// `window.__wenilla_progress(stage)` — the client's calls land here (webprogress.rs).
///
/// `ready` also starts the SECOND prefetch: the world-entry read-set. Entering the world used
/// to be one frozen frame of ~200 synchronous sprite reads (184 `Interface\…\*.blp` on the
/// first UI draw, plus a few quest-marker models and zone sounds) — 206 s on a cold 100 ms-RTT
/// cache. That set is location-independent, so `world-manifest.json` (captured the same way
/// as the boot manifest, minus the boot set) is warmed while the player is at the glue screens,
/// with a corner line so it is visible but never in the way. Whatever is still in flight when
/// they click Enter World just loads the old way. The icons follow it, at low priority, into play.
function installProgressHook(ui, skipPrefetch) {
  window.__wenilla_progress = (stage) => {
    if (stage === 'startup') ui.setStage('Loading interface…');
    else if (stage === 'ready') {
      ui.hide();
      if (!skipPrefetch) {
        const corner = createCornerLine();
        prefetchManifest('./world-manifest.json', (done, total) =>
          corner.set(total > 0 && done < total ? `preparing world data — ${done}/${total}` : '')
        )
          .catch(() => {})
          .finally(() => {
            corner.remove();
            warmIcons();
          });
      }
    }
  };
}

/// The unobtrusive bottom-left status line the world prefetch reports on.
function createCornerLine() {
  const el = document.createElement('div');
  el.id = 'wenilla-corner';
  el.style.cssText =
    'position:fixed;left:.6rem;bottom:.5rem;z-index:15;font:12px system-ui,sans-serif;' +
    'color:#888;background:rgba(0,0,0,.55);padding:.2rem .5rem;border-radius:4px;' +
    'pointer-events:none;transition:opacity .4s ease';
  document.body.appendChild(el);
  return {
    set(text) {
      el.textContent = text;
      el.style.opacity = text ? '1' : '0';
    },
    remove() {
      el.style.opacity = '0';
      setTimeout(() => el.remove(), 500);
    },
  };
}

/// The overlay itself. Same dark theme as the pages' own chrome; no dependencies, no images.
function createBootUi() {
  const root = document.createElement('div');
  root.id = 'wenilla-boot';
  root.innerHTML = `
    <style>
      #wenilla-boot { position: fixed; inset: 0; z-index: 20; display: grid; place-items: center;
        background: #000; color: #ccc; font: 15px system-ui, sans-serif;
        transition: opacity .4s ease; }
      #wenilla-boot.gone { opacity: 0; pointer-events: none; }
      #wenilla-boot .box { width: min(420px, 80vw); }
      #wenilla-boot .stage { margin-bottom: .6rem; text-align: center; }
      #wenilla-boot .bar { height: 6px; background: #222; border-radius: 3px; overflow: hidden; }
      #wenilla-boot .bar > i { display: block; height: 100%; width: 0; background: #c9a227;
        border-radius: 3px; }
      #wenilla-boot .bar.pulse > i { width: 30% !important; animation: wboot-slide 1.2s ease-in-out infinite; }
      @keyframes wboot-slide { 0% { margin-left: 0 } 50% { margin-left: 70% } 100% { margin-left: 0 } }
      #wenilla-boot .data { margin-top: .5rem; text-align: center; font-size: 12px; color: #888;
        min-height: 1.2em; }
      #wenilla-boot .err { color: #e07070; text-align: center; }
    </style>
    <div class="box">
      <div class="stage">Loading…</div>
      <div class="bar"><i></i></div>
      <div class="data"></div>
    </div>`;
  document.body.appendChild(root);
  const stageEl = root.querySelector('.stage');
  const barEl = root.querySelector('.bar');
  const dataEl = root.querySelector('.data');
  let gone = false;
  let timeout = 0;
  const mb = (n) => (n / (1024 * 1024)).toFixed(0);
  return {
    setWasmSize(bytes) {
      this.setStage(bytes > 0 ? `Downloading client — ${mb(bytes)} MB` : 'Downloading client…');
    },
    setData(done, total) {
      if (gone) return;
      dataEl.textContent = total > 0 ? `game data — ${done}/${total}` : '';
    },
    setStage(text) {
      if (gone) return;
      stageEl.textContent = text;
      barEl.classList.add('pulse');
    },
    fail(text) {
      clearTimeout(timeout);
      barEl.remove();
      dataEl.remove();
      stageEl.className = 'err';
      stageEl.textContent = text;
    },
    armTimeout(ms) {
      timeout = setTimeout(() => this.hide(), ms);
    },
    hide() {
      if (gone) return;
      gone = true;
      clearTimeout(timeout);
      root.classList.add('gone');
      setTimeout(() => root.remove(), 500);
    },
  };
}
