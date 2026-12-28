// What crews add to a vehicle: a commander in the open hatch, stowage on the back deck, cut branches. All of it is part of the
// model, but every part carries a code that lets the paint shader leave it out, so that no two vehicles of a unit look the same.
import * as THREE from 'three';
import { solid, tube, PAINT } from './build.js';
import { roll, can, pack, tarp, crate, tin } from './parts.js';
import { man, placed, crewDress } from './soldiers.js';

// codes 1 to 4: one of four side numbers; the rest are the parts below. What is shown travels with each vehicle's tone.
export const CODE = { commander: 5, stowage: 6, foliage: 7 }, SHOW = { commander: 4, stowage: 8, foliage: 16 };
export const flagsOf = (seed, { crew = true, green = true } = {}) => { const h = ((seed * 2654435761) >>> 0) >>> 8; return (h & 3) + (crew && h & 4 ? SHOW.commander : 0) + (h & 24 ? SHOW.stowage : 0) + (green && h & 32 ? SHOW.foliage : 0); };
export const coded = (g, code) => { const a = g.attributes.paint.array; for (let i = 0; i < a.length; i++) a[i] += 16 * code; return g; };

// how high the shape stands at x, z
function topAt(geo, x, z) {
  const P = geo.attributes.position.array; let top = -Infinity;
  for (let i = 0; i < P.length; i += 9) {
    const ax = P[i] - x, az = P[i + 2] - z, bx = P[i + 3] - x, bz = P[i + 5] - z, cx = P[i + 6] - x, cz = P[i + 8] - z, u = bx * cz - bz * cx, v = cx * az - cz * ax, w = ax * bz - az * bx, d = u + v + w;
    if (Math.abs(d) < 1e-9 || u * d < 0 || v * d < 0 || w * d < 0) continue; const y = (u * P[i + 1] + v * P[i + 4] + w * P[i + 7]) / d; if (y > top) top = y;
  }
  return top;
}
function commander(geo, hatches, nat, seats, to, pose = 'hatch') {
  const real = hatches.map(([x, y, z, r, own]) => [x, topAt(geo, x, z), z, r, y, own]).filter(([, top, , r, y]) => r >= 0.2 && Math.abs(top - y) < 0.4); if (!real.length) return [];
  const [x, y, z, r, , own] = real.reduce((a, b) => (b[0] < a[0] - 0.05 || (Math.abs(b[0] - a[0]) <= 0.05 && b[1] > a[1]) ? b : a)); // the hatch furthest back is the commander's
  seats?.push([to, ...placed(crewDress(nat), x + 0.02, y + 0.42, z, pose), true]);
  return [seats ? [] : man(crewDress(nat), x + 0.02, y + 0.42, z, { pose, rim: y + 0.05, level: 'mid' }), own ? [] : [tube('y', r * 0.96, 0.02, x, y + 0.012, z, '#15130f', r * 0.96, 16), tube('x', r * 0.95, 0.035, x - r - 0.05, y + r * 0.92, z, PAINT, r * 0.95, 16)]].flat(3); // own: the model has its own lid, standing open
}
// bedding, a tarpaulin and cans where the back deck is flat enough to hold them
function stowage(geo, nat) {
  geo.computeBoundingBox(); const { min, max } = geo.boundingBox, out = [];
  const flat = (x, l, w, z = 0) => { const h = []; for (const a of [-1, 0, 1]) for (const b of [-1, 0, 1]) h.push(topAt(geo, x + a * l / 2, z + b * w / 2)); const hi = Math.max(...h); return hi - Math.min(...h) < 0.16 ? hi : null; };
  for (const at of [0.45, 0.7, 1.0, 1.3]) { const x = min.x + at, y = flat(x, 0.3, 1.1); if (y !== null && y < max.y + 1) { out.push(tarp(x, y - 0.01, 0.22, 0.34, 0.2, 0.95, { seed: x }), roll(x + 0.3, y + 0.11, 0.1, 1.2, 0.12, 'z', '#6a6349'), pack(x - 0.02, y, -0.45, { yaw: 0.3, seed: 3 }), pack(x + 0.06, y, -0.82, { yaw: -0.2, w: 0.3, col: '#5b5a43', seed: 5 })); break; } }
  for (const s of [-1, 1]) for (const at of [0.6, 0.9, 1.25, 1.6]) { const x = min.x + at, y = flat(x, 0.45, 0.3, s * (max.z - 0.3)); if (y !== null && y > 0.8) { s < 0 ? out.push([0, 0.2, 0.4].map((d) => can(x + d - 0.2, y, -max.z + 0.32, d === 0.2 ? '#484a33' : '#525039', d * 0.1))) : out.push(crate(x, y, max.z - 0.32, 0.58, 0.24, 0.34), ...(nat === 'US' || nat === 'GB' ? [tin(x + 0.5, y, max.z - 0.34, 0.15), tin(x - 0.08, y + 0.26, max.z - 0.33, -0.25)] : [pack(x + 0.02, y + 0.25, max.z - 0.33, { yaw: 1.4, h: 0.22, seed: 9 })])); break; } }
  return out.flat(9).filter(Boolean);
}
// branches tied on: sprays of leaves on stalks, held flat to the plates
function foliage(geo, n, low, rnd) {
  const P = geo.attributes.position.array, area = [], a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), N = new THREE.Vector3(); let sum = 0;
  for (let i = 0; i < P.length; i += 9) { a.fromArray(P, i); b.fromArray(P, i + 3); c.fromArray(P, i + 6); N.crossVectors(b.sub(a), c.sub(a)); const s = N.length() / 2, y = (P[i + 1] + P[i + 4] + P[i + 7]) / 3; N.divideScalar(s * 2 || 1); if (y > low && N.y > -0.1 && s > 0.004) { sum += s; area.push([sum, i]); } }
  const out = [], pos = [], nor = [], col = [], tone = ['#4e5a2b', '#5f6a33', '#3f4b25', '#6d6f3a'].map((q) => new THREE.Color(q)); if (!area.length) return out;
  for (let k = 0; k < n; k++) {
    const t = rnd() * sum, i = (area.find((q) => q[0] >= t) || area[0])[1]; a.fromArray(P, i); b.fromArray(P, i + 3); c.fromArray(P, i + 6); let u = rnd(), v = rnd(); if (u + v > 1) { u = 1 - u; v = 1 - v; }
    N.crossVectors(b.clone().sub(a), c.clone().sub(a)).normalize(); const p = a.clone().addScaledVector(b.sub(a), u).addScaledVector(c.sub(a), v), dir = new THREE.Vector3(-0.5 + rnd() * 0.5, 0.5 + rnd() * 0.7, (rnd() - 0.5) * 1.4); dir.addScaledVector(N, -dir.dot(N) + 0.35).normalize();
    const l = 0.45 + rnd() * 0.45, across = new THREE.Vector3().crossVectors(dir, N).normalize();
    for (let j = 0; j < 22; j++) {
      const f = 0.12 + 0.88 * j / 21, side = (j % 2 ? 1 : -1) * (0.05 + rnd() * 0.17) * (1.15 - f * 0.6), q = p.clone().addScaledVector(dir, f * l).addScaledVector(across, side).addScaledVector(N, 0.03 + rnd() * 0.1), L = dir.clone().multiplyScalar(0.05 + rnd() * 0.05).addScaledVector(across, Math.sign(side) * (0.04 + rnd() * 0.04)), W = new THREE.Vector3().crossVectors(L, N).normalize().multiplyScalar(0.03 + rnd() * 0.022).addScaledVector(N, (rnd() - 0.5) * 0.05);
      const A = q.clone().sub(L), B = q.clone().add(W), C = q.clone().add(L), D = q.clone().sub(W), h = tone[Math.floor(rnd() * 4)], m = 0.75 + rnd() * 0.5, face = N.clone().addScaledVector(dir, 0.3).add(new THREE.Vector3((rnd() - 0.5) * 0.7, 0.35, (rnd() - 0.5) * 0.7)).normalize();
      for (const w of [A, B, C, A, C, D, C, B, A, D, C, A]) { pos.push(w.x, w.y, w.z); nor.push(face.x, face.y, face.z); col.push(h.r * m, h.g * m, h.b * m); }
    }
    const s = tube('y', 0.009, l, 0, l / 2, 0, '#4a3b28', 0.005, 4); s.applyMatrix4(new THREE.Matrix4().makeBasis(across, dir, new THREE.Vector3().crossVectors(across, dir)).setPosition(p.addScaledVector(N, 0.03))); out.push(s);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); const q = solid(g, '#ffffff', true); q.attributes.color.array.set(col); q.attributes.paint.array.fill(8); out.push(q); return out;
}
// m: the finished shape { body, turret }; hatches as the builder set them down. Returns what to add to each.
export function dress(id, m, hatches, nat, { stowage: load = true, seats = null } = {}) { // seats: a list for the commander's place, if he is a model of his own.
  // load: a model from Blender brings its own
  let s = [...id].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 2147483647, 7); const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647, on = { body: [], turret: [] }, add = (to, list, code) => { for (const g of list) on[to].push(coded(g, code)); };
  const pose = ['hatch', 'scan', 'duck'][s % 3]; // no two crews hold themselves alike
  m.body.computeBoundingBox(); const deck = m.body.boundingBox.max.y;
  if (m.turret) { add('turret', commander(m.turret, hatches, nat, seats, 'turret', pose), CODE.commander); add('turret', foliage(m.turret, 9, 0.1, rnd), CODE.foliage); } else add('body', commander(m.body, hatches, nat, seats, 'body', pose), CODE.commander);
  if (load) add('body', stowage(m.body, nat), CODE.stowage); add('body', foliage(m.body, 13, Math.min(1.1, deck * 0.55), rnd), CODE.foliage); return on;
}
