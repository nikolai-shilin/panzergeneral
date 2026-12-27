// The main menu: every battle and campaign has its maps, and the maps can be drawn at any size.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { ATLAS } from '../lib/game/atlas.js';
import { CAMPAIGNS, MENU, SCENARIOS } from '../lib/game/data.js';
import { STRIPS } from '../lib/game/strips.js';
import { layout, sheetOf, small } from '../lib/play/atlas.js';
import { overlay, sizeOf } from '../lib/play/preview.js';
import { BOARD, GRID } from '../lib/three/land.js';

globalThis.Path2D ??= class { constructor() { return new Proxy(this, { get: () => () => {} }); } }; globalThis.document ??= { documentElement: {}, body: {} }; globalThis.getComputedStyle ??= () => ({ getPropertyValue: () => 'x', fontFamily: 'x' }); // Node has no canvas and no page
const file = (f) => existsSync(new URL(`../public/${f}`, import.meta.url)), SIZES = [[690, 764], [410, 550], [340, 285], [790, 215]];
const within = (x, y, [x0, y0, w, h]) => x >= x0 - 1 && x <= x0 + w + 1 && y >= y0 - 1 && y <= y0 + h + 1;

test('every battle is on the map of Europe and has its staff map, large and small', () => {
  for (const b of Object.keys(SCENARIOS)) { assert.ok(ATLAS.all.at[b], `${b} on the map`); assert.ok(file(`sheets/${b}.webp`) && file(`sheets/${b}-s.webp`), `${b} staff map`); assert.ok(Array.isArray(STRIPS[b]), `${b} airfields`); }
});

test('every campaign of the menu has its map, and battles lie on it', () => {
  assert.ok(file('atlas/all.webp'));
  for (const id of MENU) { assert.ok(file(`atlas/${id}-s.webp`), id); CAMPAIGNS[id].chapters.forEach((c, n) => { const s = sheetOf(id, n); assert.ok(s && file(`theatre/${s}.webp`), `${id}: ${c.season}`); assert.equal(layout(s, 690, 764, { id, chapter: n }).nodes.length, c.battles.length, `${id}: ${c.season}`); }); assert.ok(small(id, 104, 70).d, id); }
});

test('the maps fit windows of all sizes: signs and the chosen battle stay inside', () => {
  for (const [W, H] of SIZES) {
    for (const id of MENU) for (const r of [layout('all', W, H, { id, all: true }), ...CAMPAIGNS[id].chapters.map((_, chapter) => layout(sheetOf(id, chapter), W, H, { id, chapter }))]) {
      assert.ok(r.R.every(Number.isFinite) && Math.abs(r.R[2] / r.R[3] - W / H) < 0.02, `${id} ${W}x${H}`);
      for (const s of r.signs) assert.ok(within(s.x, s.y, r.R), `${id} ${W}x${H}: ${s.text}`);
    }
    for (const pin of Object.keys(SCENARIOS)) { const r = layout('all', W, H, { pins: [pin], pin, all: true }); assert.ok(within(...ATLAS.all.at[pin], r.R), `${pin} ${W}x${H}`); assert.ok(r.signs.some((s) => s.on), `${pin} is named`); }
  }
});

test('a preview is drawn without disturbing the battle on show', () => {
  const g = new Proxy({}, { get: (t, k) => (k in t ? t[k] : k === 'measureText' ? () => ({ width: 10 }) : () => {}), set: (t, k, v) => { t[k] = v; return true; } }), was = JSON.stringify([BOARD, GRID]);
  for (const b of ['stalingrad', 'omaha', 'bastogne']) for (const side of ['A', 'G']) { assert.ok(sizeOf(b) > 0.2); overlay(g, b, side, 640, 640 * sizeOf(b), true, []); assert.equal(JSON.stringify([BOARD, GRID]), was); }
});
