// Every vehicle, gun, aircraft and ship must build in both its fine and its plain version, whole and of sensible size.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { MODELS, model } from '../lib/three/models.js';
import { figuresReady, soldier, useFigures } from '../lib/three/soldiers.js';
import { BAKED, useBaked } from '../lib/three/baked.js';
import { gunzipSync } from 'node:zlib';

useFigures(JSON.parse(fs.readFileSync(new URL('../public/models/figures-3.json', import.meta.url)))); // crews are part of the models

for (const id of Object.keys(MODELS)) test(`model ${id}`, () => {
  const fine = model(id), plain = model(id, true), count = (g) => (g ? (g.index || g.attributes.position).count / 3 : 0), tris = (m) => count(m.body) + count(m.turret);
  assert.ok(tris(plain) < tris(fine), 'the plain version is lighter'); assert.ok(tris(fine) < (id === 'u_dd' ? 75000 : 55000) && tris(plain) < (id === 'u_dd' ? 14000 : 12000), `${tris(fine)}, ${tris(plain)}`);
  for (const m of [fine, plain]) for (const g of [m.body, m.turret].filter(Boolean)) for (const k of ['position', 'normal', 'color', 'paint']) assert.ok(g.attributes[k].array.every(Number.isFinite), k);
  if (fine.turret) assert.equal(fine.pivot.length, 3); assert.equal(fine.muzzle.length, 3);
});

test('every soldier from Blender can be drawn with and without a weapon, as in the unit panel and on vehicles', () => {
  for (const id of [...BAKED].filter((i) => i.startsWith('s_'))) {
    const b = gunzipSync(fs.readFileSync(new URL(`../public/models/${id}.bin`, import.meta.url))); useBaked(id, new Uint8Array(b).buffer); const who = id.slice(2).toUpperCase();
    for (const [pose, arm] of [['stand', 'rifle'], ['rest', 'smg'], ['serve', 'none'], ['hatch', 'none']]) for (const level of ['near', 'far']) { const g = soldier(figuresReady(), who, 'summer', pose, level, arm); assert.ok(g.attributes.position.count > 500, `${who} ${pose} ${level}`); }
  }
});

test('every aircraft has its own size on the map: at a vehicle\'s scale its wings would cover the next hexes', async () => {
  const { SMALL } = await import('../lib/three/pieces.js'), { TYPES } = await import('../lib/game/data.js');
  for (const id of Object.keys(MODELS).filter((k) => TYPES[k]?.mc === 'air')) assert.ok(SMALL[id] < 0.62, id);
});
