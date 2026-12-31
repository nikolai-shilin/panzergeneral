import test from 'node:test';
import assert from 'node:assert/strict';
import { statSync } from 'node:fs';
import { groundDetail } from '../lib/three/meadow.js';
import { Ways } from '../lib/three/ways.js';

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
