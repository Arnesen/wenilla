import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';

const source = (await readFile(new URL('../boot.js', import.meta.url), 'utf8'))
  .replaceAll('import.meta.url', JSON.stringify(new URL('../boot.js', import.meta.url).href));
const { boot, iconWorker } = await import('data:text/javascript;base64,' + Buffer.from(source).toString('base64'));
const wasmBytes = new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0]);
const deferred = () => {
  let resolve;
  const promise = new Promise(r => { resolve = r; });
  return { promise, resolve };
};

function setup(t, fetch, more = {}) {
  const children = new Map();
  const element = () => ({
    style: {}, classList: { add() {} }, remove() {},
    querySelector(selector) {
      if (!children.has(selector)) children.set(selector, element());
      return children.get(selector);
    },
  });
  for (const [key, value] of Object.entries({
    fetch, location: { search: '' }, window: {},
    document: { createElement: element, body: { appendChild() {} } },
    setTimeout: () => 0, clearTimeout: () => {}, ...more,
  })) {
    const descriptor = Object.getOwnPropertyDescriptor(globalThis, key);
    Object.defineProperty(globalThis, key, { configurable: true, writable: true, value });
    t.after(() => descriptor ? Object.defineProperty(globalThis, key, descriptor) : delete globalThis[key]);
  }
  return children;
}

for (const mime of ['application/wasm', 'application/octet-stream', 'application/wasm; charset=utf-8']) {
  test(`compilation overlaps prefetch and init waits (${mime})`, async t => {
    const manifest = deferred();
    const compiled = deferred();
    const original = WebAssembly[mime === 'application/wasm' ? 'compileStreaming' : 'compile'];
    const method = mime === 'application/wasm' ? 'compileStreaming' : 'compile';
    t.mock.method(WebAssembly, method, async input => {
      const module = await original.call(WebAssembly, input);
      compiled.resolve();
      return module;
    });
    setup(t, async url => String(url).endsWith('boot-manifest.json') ? manifest.promise :
      new Response(wasmBytes, { headers: { 'content-type': mime } }));
    let started = false;
    const result = boot(async ({ module_or_path }) => {
      started = true;
      assert.ok(module_or_path instanceof WebAssembly.Module);
      return { memory: 'bound by caller' };
    });
    await compiled.promise;
    assert.equal(started, false);
    manifest.resolve(new Response(JSON.stringify({ names: [] })));
    assert.deepEqual(await result, { memory: 'bound by caller' });
  });
}

test('download failure is reported while prefetch is still pending', async t => {
  const manifest = deferred();
  const children = setup(t, async url => String(url).endsWith('boot-manifest.json') ? manifest.promise :
    new Response('unavailable', { status: 503 }));
  await assert.rejects(boot(() => assert.fail('must not initialize')), /HTTP 503/);
  assert.match(children.get('.stage').textContent, /client failed to start.*HTTP 503/);
  manifest.resolve(new Response('{}'));
});

test('missing manifest degrades to ordinary startup', async t => {
  setup(t, async url => String(url).endsWith('boot-manifest.json') ? new Response('', { status: 404 }) :
    new Response(wasmBytes, { headers: { 'content-type': 'application/wasm' } }));
  assert.equal(await boot(async () => 'started'), 'started');
});

test('invalid wasm reports compilation failure and never starts the client', async t => {
  const children = setup(t, async url => String(url).endsWith('boot-manifest.json') ? new Response('{}') :
    new Response('invalid', { headers: { 'content-type': 'application/wasm' } }));
  await assert.rejects(boot(() => assert.fail('must not initialize')), WebAssembly.CompileError);
  assert.match(children.get('.stage').textContent, /client failed to start/);
});

test('the wasm response reaches the compiler untouched, and its size is shown', async t => {
  const response = new Response(wasmBytes, {
    headers: { 'content-type': 'application/wasm', 'content-length': String(15 * 1024 * 1024) },
  });
  let children;
  const compile = WebAssembly.compileStreaming;
  t.mock.method(WebAssembly, 'compileStreaming', input => {
    // Anything else (a wrapper, a clone) loses Chromium's code cache.
    assert.equal(input, response);
    assert.equal(response.bodyUsed, false);
    assert.match(children.get('.stage').textContent, /Downloading client — 15 MB/);
    return compile.call(WebAssembly, input);
  });
  children = setup(t, async url => String(url).endsWith('boot-manifest.json') ? new Response('{}') : response);
  await boot(async () => 'started');
  assert.equal(WebAssembly.compileStreaming.mock.callCount(), 1);
});

const settle = () => new Promise(r => setImmediate(r));

/** Boot, report "ready", and answer with the Worker the icon warm-up made, if it made one. */
async function readyWorker(t, navigator) {
  const made = [];
  class Worker {
    constructor(url) { this.url = url; this.posted = []; made.push(this); }
    postMessage(m) { this.posted.push(m); }
    terminate() { this.gone = true; }
  }
  const visibility = new Set();
  const element = () => ({ style: {}, remove() {}, classList: { add() {} }, querySelector: element });
  const document = {
    hidden: false, createElement: element, body: { appendChild() {} },
    addEventListener: (_, cb) => visibility.add(cb), removeEventListener: (_, cb) => visibility.delete(cb),
  };
  setup(t, async url => String(url).endsWith('.json') ? new Response('{"names":["a"]}') :
    String(url).startsWith('/data/') ? new Response('x') :
      new Response(wasmBytes, { headers: { 'content-type': 'application/wasm' } }),
  { Worker, navigator, document, location: { search: '', href: 'https://realm.test/play' } });
  await boot(async () => 'started');
  assert.equal(made.length, 0, 'not before the first screen');
  window.__wenilla_progress('ready');
  for (let i = 0; i < 20; i++) await settle();
  return { made, visibility, document };
}

test('the icon warm-up follows the world manifest, tracks visibility and ends its worker', async t => {
  const { made, visibility, document } = await readyWorker(t, {});
  assert.equal(made.length, 1);
  const [worker] = made;
  document.hidden = true;
  for (const cb of visibility) cb();
  assert.deepEqual(worker.posted, [{ hidden: true }]);
  worker.onmessage({ data: 'done' });
  assert.equal(worker.gone, true);
  assert.equal(visibility.size, 0);
});

test('save-data turns the icon warm-up off', async t => {
  const { made } = await readyWorker(t, { connection: { saveData: true } });
  assert.equal(made.length, 0);
});

test('the icon worker asks for the names the client asks for, a few at a time, and pauses', async t => {
  const index = ['Interface\\Icons\\INV_Sword_04.blp', 'interface\\icons\\inv_sword_04.BLP',
    'Interface\\Icons\\Spell One.blp', 'Interface\\Icons\\C.blp', 'Interface\\Icons\\sub\\d.blp',
    'Interface\\Icons\\notes.txt', 'World\\Icons\\e.blp'];
  const asked = [];
  const gates = [];
  const self = {};
  setup(t, async url => {
    if (url.endsWith('__index')) return new Response(JSON.stringify(index));
    asked.push(url);
    const gate = deferred();
    gates.push(gate);
    return gate.promise;
  }, { self });
  // As the worker gets it: from its source alone.
  const run = new Function(`return (${iconWorker})`)();
  const done = run({ base: 'https://realm.test/data/', concurrency: 2, hidden: false });
  await settle(); await settle();
  assert.deepEqual(asked, [
    'https://realm.test/data/interface%5Cicons%5Cinv_sword_04.blp',
    'https://realm.test/data/interface%5Cicons%5Cspell%20one.blp',
  ]);
  self.onmessage({ data: { hidden: true } });
  gates[0].resolve(new Response('x'));
  gates[1].resolve(new Response('', { status: 404 }));
  await settle(); await settle();
  assert.equal(asked.length, 2, 'a hidden tab starts no more');
  self.onmessage({ data: { hidden: false } });
  await settle();
  assert.equal(asked.length, 3);
  gates[2].resolve(new Response('x'));
  await done;
});
