import test from 'node:test';
import assert from 'node:assert/strict';
import { outline, trimmed, cutEdge } from '../lib/three/edge.js';
import { center, hexAt } from '../lib/three/land.js';

test('the map is cut along the outer sides of its outermost hexes', () => {
  const w = 7, h = 5, sides = outline(w, h, center), ends = new Map();
  for (const [a, b, c, d, nx, nz] of sides) {
    const x = (a + c) / 2, z = (b + d) / 2; assert.ok(hexAt(x - nx * 0.1, z - nz * 0.1, w, h), 'land on the inside'); assert.equal(hexAt(x + nx * 0.1, z + nz * 0.1, w, h), null, 'nothing outside');
    for (const p of [[a, b], [c, d]]) { const k = p.map((v) => Math.round(v * 100)).join(); ends.set(k, (ends.get(k) || 0) + 1); }
  }
  assert.ok([...ends.values()].every((n) => n === 2), 'one closed line');
});
test('the cut faces outward and up, so that it is never seen through the water from inside', () => {
  const g = cutEdge({ top: () => 1 }, 4, 4, center).geometry, P = g.attributes.position.array, N = g.attributes.normal.array, I = g.index.array;
  for (let i = 0; i < I.length; i += 3) { const [a, b, c] = [0, 1, 2].map((k) => [0, 1, 2].map((q) => P[I[i + k] * 3 + q])), u = b.map((v, q) => v - a[q]), w = c.map((v, q) => v - a[q]); assert.ok([u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]].reduce((s, v, q) => s + v * N[I[i] * 3 + q], 0) > 0); }
});
test('roads and railways end at the cut', () => {
  const on = (x) => x >= 0 && x <= 10, P = trimmed([[-9, 0], [-3, 0], [4, 0], [8, 0], [13, 0], [20, 0]], on);
  assert.equal(P.length, 4); assert.ok(Math.abs(P[0][0]) < 0.01 && Math.abs(P[3][0] - 10) < 0.01); assert.equal(trimmed([[-9, 0], [-3, 0]], on).length, 0);
});
