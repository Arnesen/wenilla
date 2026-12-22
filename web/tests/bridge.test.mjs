import assert from 'node:assert/strict';
import test from 'node:test';

// bridge.js needs just enough page to load; the clock is ours.
let now = 1000;
Object.defineProperty(globalThis, 'performance', { configurable: true, value: { now: () => now } });
globalThis.window = { addEventListener() {} };
globalThis.document = { hidden: false, title: '', addEventListener() {} };

let copy = 0;
/** A fresh copy of the module over a fresh hook, once the automation library is on it. */
async function load(preset = {}) {
  window.__wenilla_bridge = preset;
  const { wenilla } = await import(`../bridge.js?copy=${++copy}`);
  while (!wenilla.auto) await new Promise((r) => setImmediate(r));
  now += 60000; // past anything loading touched
  return { wenilla, hook: window.__wenilla_bridge };
}
const frame = (x = 0, units = []) => ({ self: { pos: [x, 0, 0] }, units, map: { id: 0 } });

test('an idle page, automation library included, does not ask for snapshots', async () => {
  const { wenilla, hook } = await load();
  assert.equal(hook.demand, false);
  hook.onFrame(frame(1));
  assert.equal(hook.demand, false, 'receiving one is not use');
  hook.onEvent('event', { name: 'PLAYER_REGEN_DISABLED', args: [] });
  assert.equal(hook.demand, false);
  // The library's own memory still fills from the idle frames.
  hook.onFrame(frame(1, [{ guid: '0xa', kind: 'unit', name: 'Innkeeper', services: ['vendor'], pos: [1, 2, 3] }]));
  assert.equal(wenilla.auto.npcs.get('0xa').name, 'Innkeeper');
  assert.equal(hook.demand, false);
});

test('reading the state and sending a command each count for five seconds', async () => {
  const { wenilla, hook } = await load();
  hook.onFrame(frame(7));
  assert.equal(wenilla.state.self.pos[0], 7);
  assert.equal(hook.demand, true);
  now += 4999;
  assert.equal(hook.demand, true);
  now += 2;
  assert.equal(hook.demand, false);
  wenilla.fire('JUMP');
  assert.equal(hook.demand, true);
  assert.deepEqual(hook.queue, [{ op: 'fire', cmd: 'JUMP', amount: 1 }]);
  now += 5001;
  assert.equal(hook.demand, false);
});

test('a frame listener counts until it is gone; a passive one never does', async () => {
  const { wenilla, hook } = await load();
  let calls = 0;
  const cb = () => (calls += 1);
  const off = wenilla.on('frame', cb);
  assert.equal(hook.demand, true);
  off();
  assert.equal(hook.demand, false);
  wenilla.on('frame', cb, { passive: true });
  assert.equal(hook.demand, false);
  hook.onFrame(frame());
  assert.equal(calls, 1);
  wenilla.on('frame', cb); // the same callback, now asking for the rate
  assert.equal(hook.demand, true);
  wenilla.off('frame', cb);
  assert.equal(hook.demand, false);
});

test('a chosen rate or a replaced onFrame counts', async () => {
  const a = await load();
  a.wenilla.set({ hz: 60 });
  assert.equal(a.hook.demand, true);
  const b = await load({ hz: 5 });
  assert.equal(b.hook.hz, 5);
  assert.equal(b.hook.demand, true);
  const c = await load();
  c.hook.onFrame = (s) => { c.wenilla.state = s; };
  assert.equal(c.hook.demand, true);
  c.hook.onFrame(frame(3));
  assert.equal(c.wenilla.state.self.pos[0], 3);
});

test('waitFor trusts a live snapshot and waits a frame past an idle one', async () => {
  const { wenilla, hook } = await load();
  const at = (x) => (s) => s.self.pos[0] === x;
  hook.onFrame(frame(1));
  assert.equal(await wenilla.waitFor(at(1), 50), true, 'just arrived');
  now += 900;
  let settled = false;
  const wait = wenilla.waitFor(at(1), 5000).then((ok) => { settled = ok; });
  await new Promise((r) => setImmediate(r));
  assert.equal(settled, false, 'the old snapshot matches and is not believed');
  assert.equal(hook.demand, true);
  hook.onFrame(frame(2));
  hook.onFrame(frame(1));
  await wait;
  assert.equal(settled, true);
});

test('subscribing puts a new array on the hook, which is what the wasm watches', async () => {
  const { wenilla, hook } = await load();
  const before = hook.events;
  wenilla.on('PLAYER_LEVEL_UP', () => {});
  assert.notEqual(hook.events, before);
  assert.ok(hook.events.includes('PLAYER_LEVEL_UP'));
});
