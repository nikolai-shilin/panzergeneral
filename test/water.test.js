import test from 'node:test';
import assert from 'node:assert/strict';
import { joinRivers, bankMap, RIVER } from '../lib/three/water.js';
import { tree, growing, pickTree } from '../lib/three/trees.js';

const all = () => true, none = () => false;
test('a loose end of a river is led on to the next river, lake or sea', () => {
  const main = [[0, 0], [50, 0], [100, 0]], side = [[50, 40], [50, 8]], [, b] = joinRivers([main, side], none, all);
  assert.deepEqual(b.at(-1), [50, 0]); assert.deepEqual(b.open, [true, false]);
  const [c] = joinRivers([[[0, 0], [30, 0]]], (x) => x > 40, all); assert.ok(c.at(-1)[0] > 40);
  assert.equal(joinRivers([[[0, 0], [5, 0]]], none, all).length, 0, 'a scrap on its own is left out');
});
test('the bank map is above zero in the water and below it on land', () => {
  const river = Object.assign([[0, 0, 20], [80, 0, 20]], { open: [false, false] }), m = bankMap({ x0: 0, z0: 0, w: 80, h: 60 }, (x, z) => (z > 45 ? 1 : 0), [river]);
  assert.ok(m.at(40, 20) > RIVER * 0.4); assert.ok(m.at(40, 26) < -1); assert.ok(m.at(40, 55) > 3); assert.ok(Math.abs(m.at(40, 45)) < 0.6);
});
test('every tree that grows somewhere can be built, and is plainer from afar', () => {
  for (const c of [{ snow: true }, { style: 'desert' }, { style: 'italy' }, { style: 'omaha', lat: 49 }, { style: 'prokhorovka', lat: 51 }, { style: 'prokhorovka', lat: 60 }]) {
    const list = growing(c); assert.ok(Math.abs(list.reduce((s, k) => s + k[1], 0) - 1) < 1e-9); assert.equal(pickTree(list, 0.999), list.at(-1));
    for (const [k] of list) assert.ok(tree(k, 0, !!c.snow, 'far').attributes.position.count < tree(k, 0, !!c.snow, 'near').attributes.position.count * 0.6, k);
  }
});
