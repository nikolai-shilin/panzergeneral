// Every vehicle, gun, aircraft and ship must build in both its fine and its plain version, whole and of sensible size.
import test from 'node:test';
import assert from 'node:assert/strict';
import { MODELS, model } from '../lib/three/models.js';

for (const id of Object.keys(MODELS)) test(`model ${id}`, () => {
  const fine = model(id), plain = model(id, true), tris = (m) => (m.body.attributes.position.count + (m.turret?.attributes.position.count || 0)) / 3;
  assert.ok(tris(plain) < tris(fine), 'the plain version is lighter'); assert.ok(tris(fine) < 50000 && tris(plain) < 12000);
  for (const m of [fine, plain]) for (const g of [m.body, m.turret].filter(Boolean)) for (const k of ['position', 'normal', 'color', 'paint']) assert.ok(g.attributes[k].array.every(Number.isFinite), k);
  if (fine.turret) assert.equal(fine.pivot.length, 3); assert.equal(fine.muzzle.length, 3);
});
