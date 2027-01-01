import test from 'node:test';
import assert from 'node:assert/strict';
import { statSync } from 'node:fs';
import * as THREE from 'three';
import { groundDetail, Meadow } from '../lib/three/meadow.js';
import { Ways, ditches } from '../lib/three/ways.js';
import { tree, growing, yearOf, inSeason } from '../lib/three/trees.js';
import { SCENARIOS } from '../lib/game/data.js';
import { Fields, seasonOf, PASTURE, WHEAT, STUBBLE, ROOTS, HAY, YOUNG } from '../lib/three/fields.js';

test('the grain of the ground lights as much as it darkens, and repeats without a seam', () => {
  const n = 128, d = groundDetail(n); assert.equal(d.length, n * n * 4);
  for (let c = 0; c < 4; c++) {
    let sum = 0, step = 0, seam = 0; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const v = d[(y * n + x) * 4 + c]; sum += v; const gap = Math.abs(v - d[(y * n + (x + 1) % n) * 4 + c]); if (x === n - 1) seam += gap / n; else step += gap / (n * (n - 1)); }
    assert.ok(Math.abs(sum / (n * n) - 128) < 4, 'channel ' + c); assert.ok(seam < step * 1.6 + 2, `channel ${c}: ${seam} at the seam, ${step} elsewhere`);
  }
});
test('a street is paved along its houses, with pavements beside it, and what stands on the ground shades it', () => {
  const w = new Ways({ x0: 0, z0: 0, w: 40, h: 40 }, true); w.oblong(1, 20, 20, Math.PI / 4, 12, 1.6);
  const along = (k, off = 0) => w.read(20 + (k + off) * Math.SQRT1_2, 20 + (off - k) * Math.SQRT1_2, 1);
  assert.ok(along(0) >= 0.8 && along(4) >= 0.8, 'the roadway'); assert.ok(along(0, 0.8) > 0.2 && along(0, 0.8) < 0.8, 'the pavement'); assert.equal(along(0, 3), 0); assert.equal(along(8), 0);
  w.under(10, 10, 2, 0.5); assert.ok(w.read(10, 10, 3) > w.read(11, 10, 3)); assert.equal(w.read(13, 10, 3), 0);
});
test('the sheet of leaves is there and stays light to load', () => assert.ok(statSync(new URL('../public/scenery/leaves.webp', import.meta.url)).size < 1.3e6));
const box = { x0: 0, z0: 0, w: 160, h: 120 }, all = () => 1;
test('the farmland is the same every time, with every crop of the season in it and balks between the fields', () => {
  const a = new Fields(box, { season: 'harvest' }), b = new Fields(box, { season: 'harvest' }), D = a.texture(all).image.data, E = b.texture(all).image.data; assert.deepEqual(D, E);
  const seen = {}; let edge = 0; for (let o = 0; o < D.length; o += 4) { seen[D[o] / 40] = (seen[D[o] / 40] || 0) + 1; if (D[o + 2] < 60) edge++; } for (const k of [PASTURE, WHEAT, STUBBLE, ROOTS, HAY]) assert.ok(seen[k] > D.length / 4 * 0.02, 'crop ' + k); assert.ok(!seen[YOUNG]);
  assert.ok(edge / (D.length / 4) > 0.03 && edge / (D.length / 4) < 0.35, 'share of balks ' + edge / (D.length / 4));
});
test('nothing is sown where there is no room, and what stands at a point is what the ground shows there', () => {
  const f = new Fields(box, { season: 'early' }); f.texture((x) => (x < 80 ? 0 : 1)); for (let i = 0; i < 400; i++) { const x = (i * 37.7) % 160, z = (i * 17.3) % 120, k = f.crop(x, z); if (x < 79) assert.equal(k, PASTURE); else if (k !== PASTURE) { const q = f.at(x, z); if (q.edge > 0.8) assert.equal(k, q.type); } }
  assert.equal(f.crop(-5, 3), PASTURE);
});
test('what grows goes by the month', () => { for (const [d, s] of [['12 July 1943', 'harvest'], ['6 June 1944', 'early'], ['10 May 1940', 'spring'], ['17 September 1944', 'autumn'], ['16 December 1944', 'autumn'], ['30 January 1943', 'autumn']]) assert.equal(seasonOf(d), s, d); });
test('grass near the camera: only what stands is drawn, and it stays right while the camera moves about', () => {
  const grows = (x, z) => (Math.floor(x / 5) + Math.floor(z / 7)) % 3 !== 0, m = new Meadow({ picture: null, at: new THREE.Vector4(), where: (x, z) => (grows(x, z) ? [0, 1] : null), count: 900 }), M = m.mesh.instanceMatrix.array;
  for (const [x, z] of [[20, 20], [24, 21], [60, 5], [61, 40], [20, 20]]) {
    m.update(x, z, 10); let want = 0; for (let i = 0; i < 900; i++) if (grows(m.at[i * 2], m.at[i * 2 + 1])) { want++; const s = m.slot[i]; assert.equal(m.own[s], i); assert.ok(Math.abs(M[s * 16 + 12] - m.at[i * 2]) < 1e-4 && Math.abs(M[s * 16 + 14] - m.at[i * 2 + 1]) < 1e-4); } else assert.equal(m.slot[i], -1);
    assert.equal(m.mesh.count, want); assert.ok(want > 300 && want < 900);
  }
});
test('the woods follow the date of a battle', () => {
  const at = (id) => yearOf(SCENARIOS[id].sun, SCENARIOS[id].style, !!SCENARIOS[id].snow);
  for (const [id, want] of [['prokhorovka', ''], ['omaha', ''], ['overloon', 'gold'], ['vyazma', 'gold'], ['goch', 'bare'], ['kvam', 'bare'], ['sedan', 'fresh'], ['bastogne', 'winter'], ['alamein', ''], ['cassino', '']]) assert.equal(at(id), want, id);
  for (const id of Object.keys(SCENARIOS)) { const sc = SCENARIOS[id], list = inSeason(growing({ snow: !!sc.snow, style: sc.style, lat: sc.sun.lat }), at(id)); assert.ok(Math.abs(list.reduce((s, k) => s + k[1], 0) - 1) < 1e-9 && list.every((k) => /^#[0-9a-f]{6}$/.test(k[2]) && /^#[0-9a-f]{6}$/.test(k[3])), id); }
  assert.notDeepEqual(tree('oak', 0, false, 'far', true).attributes.uv.array, tree('oak', 0, false, 'far').attributes.uv.array); assert.deepEqual(tree('spruce', 0, false, 'far', true).attributes.position.array, tree('spruce', 0, false, 'far').attributes.position.array);
});
test('the banks of an anti-tank ditch lie on the land, face up and leave roads free', () => {
  const land = (x, z) => 0.1 * x + 0.05 * z, P = ditches([[[0, 0], [4, 1]]], land, () => true).attributes.position; let top = 0;
  for (let i = 0; i < P.count; i++) { const h = P.getY(i) - land(P.getX(i), P.getZ(i)); assert.ok(h > -0.2 && h < 0.5, String(h)); top = Math.max(top, h); } assert.ok(top > 0.15);
  let up = 0; for (let i = 0; i < P.count; i += 3) { const [a, b, c] = [0, 1, 2].map((k) => new THREE.Vector3().fromBufferAttribute(P, i + k)); if (b.sub(a).cross(c.sub(a)).y > 0) up++; } assert.equal(up, P.count / 3);
  const Q = ditches([[[0, 0], [4, 1]]], land, () => false).attributes.position; for (let i = 0; i < Q.count; i++) assert.ok(Q.getY(i) - land(Q.getX(i), Q.getZ(i)) < 0.001); assert.equal(ditches([], land, () => true), null);
});
