import test from 'node:test';
import assert from 'node:assert/strict';
import { crossings, eased, lay, bridge } from '../lib/three/bridges.js';

const river = Array.from({ length: 41 }, (_, i) => [i * 2, 1, 40]), bank = (x, z) => (Math.abs(z - 40) < 1.5 ? 0.76 : 1.2 + x * 0.01);

test('a road over a river gets one bridge, as long as the river is wide', () => {
  const all = crossings([{ pts: eased([[30, 10], [30, 30], [30, 50], [30, 70]]) }], [river], 1.5); assert.equal(all.length, 1);
  assert.ok(Math.abs(all[0].x - 30) < 0.1 && Math.abs(all[0].z - 40) < 0.1); assert.ok(all[0].l > 1.5 && all[0].l < 2.2); assert.ok(Math.abs(all[0].c) < 0.05);
});
test('two roads on one line share a bridge, a railway beside them has its own, and a slanting road does not lie along the river', () => {
  const road = eased([[10, 30], [30, 38], [50, 46], [70, 54]]), all = crossings([{ pts: eased([[60, 10], [60, 30], [60, 60]]), rail: true }, { pts: road }, { pts: road }], [river], 1.5);
  assert.deepEqual(all.map((o) => o.rail), [false, true]); assert.ok(all[0].l < 2.6); assert.ok(Math.abs(all[0].s) > 0.7);
});
test('the deck is over the water in the middle and meets the ground at both ends', () => {
  const o = lay(crossings([{ pts: eased([[30, 10], [30, 40], [30, 70]]) }], [river], 1.5)[0], bank);
  assert.ok(o.at(0) > 1.7); for (const k of [-1, 1]) assert.ok(Math.abs(o.at(k * o.reach) - bank(o.x, o.z + 9)) < 0.1);
  for (const kind of ['timber', 'stone', 'steel', 'arch', 'rail']) for (const snow of [false, true]) { const g = bridge(kind, o, { snow }), P = g.attributes.position; assert.ok(P.count / 3 < 5000, `${kind}: ${P.count / 3} triangles`); assert.ok(P.array.every(Number.isFinite)); assert.ok(g.attributes.normal.array.every(Number.isFinite)); }
});
