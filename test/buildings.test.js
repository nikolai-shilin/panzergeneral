import test from 'node:test';
import assert from 'node:assert/strict';
import { KITS, TOWNS, LANDMARKS, house, church, townHouse, ruin, landmark, fenceOf } from '../lib/three/buildings.js';
import { DETAILS, WORKS, FENCES, detail, work } from '../lib/three/details.js';
import { countryOf, TOWN_OF, ruined, placeKind } from '../lib/three/country.js';
import { APRON, fieldSites, flies, part } from '../lib/three/airfields.js';
import { BOARD, setBoard } from '../lib/three/land.js';
import { lod } from '../lib/three/build.js';
import { SCENARIOS } from '../lib/game/data.js';
import { getMap, refits } from '../lib/game/engine.js';

// every shape close by and far away: whole numbers of triangles, nothing broken, light enough
function sound(name, make, most, far) {
  const near = make(); let plain; lod.far = true; try { plain = make(); } finally { lod.far = false; }
  for (const g of [near, plain]) { const P = g.attributes.position; assert.ok(P.count > 0 && P.count % 3 === 0, name); assert.equal(g.attributes.skin.count, P.count, name); for (const k of ['position', 'normal', 'color', 'skin']) assert.ok(g.attributes[k].array.every(Number.isFinite), `${name}: ${k}`); }
  const [a, b] = [near, plain].map((g) => g.attributes.position.count / 3); assert.ok(a <= most, `${name}: ${a} triangles`); assert.ok(b <= Math.min(Math.max(a, 300), far), `${name}: ${b} triangles far away`);
}

test('houses, barns, churches and ruins of every country hold together and are light from afar', () => {
  for (const k of KITS) { for (const v of [0, 1, 2, 3, 4, 'barn']) sound(`${k} ${v}`, () => house(k, v), 3200, 420); for (const big of [false, true]) sound(`${k} church`, () => church(k, { big }), 7000, 1800); for (const v of [0, 1, 2]) sound(`${k} ruin ${v}`, () => ruin(k, v), 3000, 900); assert.ok(FENCES.includes(fenceOf(k)), k); }
  for (const k of TOWNS) { for (let v = 0; v < 6; v++) sound(`${k} town house ${v}`, () => townHouse(k, v), 3200, 500); for (const v of [0, 1, 2]) sound(`${k} town ruin ${v}`, () => ruin(k, v), 3000, 900); }
});
test('landmarks, yards, field works and airfield buildings hold together', () => {
  for (const k of Object.keys(LANDMARKS)) sound(k, () => landmark(k), 9000, 4000);
  for (const k of Object.keys(DETAILS)) sound(k, () => detail(k), 3500, 1500); for (const k of Object.keys(WORKS)) sound(k, () => work(k), 3500, 1500);
  for (const k of new Set(APRON.map((a) => a[0]))) sound(k, () => part(k), 3500, 1500);
});
test('every battle has a country with houses, and its named places can be built', () => {
  for (const [id, sc] of Object.entries(SCENARIOS)) {
    const c = countryOf(id); assert.ok(KITS.includes(c), `${id}: ${c}`); assert.ok(c === 'desert' || TOWNS.includes(TOWN_OF[c]), id); assert.ok(ruined(id) >= 0 && ruined(id) < 1, id);
    for (const n of Object.values(sc.names)) { const k = placeKind(n, c); assert.ok(!k || k[0] === 'airfield' || LANDMARKS[k[0]], `${id}: ${n}`); }
  }
});
test('whoever flies has an airfield, and it lies where aircraft refit', () => {
  const L = { ground: () => 1 };
  for (const [id, sc] of Object.entries(SCENARIOS)) {
    const m = getMap(id); setBoard(m.w, m.h); const all = fieldSites(L, m, sc, () => false);
    for (const side of ['A', 'G']) {
      const own = all.filter((f) => f.side === side); assert.equal(own.length > 0, flies(sc, side), `${id} ${side}`);
      for (const f of own) { const y = Math.round(f.z / (10 * Math.sqrt(3) / 2) - 0.667), x = Math.round(f.x / 10 - (y & 1) / 2 - 0.5); assert.ok(f.x > 0 && f.z > 0 && f.x < BOARD[0] && f.z < BOARD[1], id); assert.ok(refits({ scn: id }, side, Math.max(0, Math.min(m.w - 1, x)), Math.max(0, Math.min(m.h - 1, y))), `${id} ${side} ${x},${y}`); }
    }
  }
});
