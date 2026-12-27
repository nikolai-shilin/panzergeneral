// The airfields: a marked runway with a hangar, tents and a windsock behind each side's map edge, where aircraft refit (see airBase() in
// engine.js), and a sign with an aircraft over it that stays readable from far away. Airfields named on the map are drawn too, without a sign.
import * as THREE from 'three';
import { center, hexAt, BOARD } from './land.js';
import { TYPES } from '../game/data.js';
import { solid, box, tube, lod } from './build.js';
import { finish, slab, wall, move } from './buildings.js';
import { work } from './details.js';
import { clad, SHEET, PLANKS, PLASTER } from './scenery.js';
import { ICONS } from '../play/symbols.js';

export const STRIP = [9.5, 1.55]; // half its length and half its width, in map units
export const flies = (sc, side) => [...sc.units[side].map((u) => u[0]), ...sc.pool[side]].some((id) => TYPES[id]?.mc === 'air');

// [{ x, z, c, s, side }]: middle, direction, whose. dry: is it over open sea?
export function fieldSites(L, m, sc, onRoad) {
  const out = [], bad = { t: 5, f: 2.5, w: 9, s: 9, r: 7, m: 4, b: 4, g: 1.5, e: 3 };
  for (const side of ['A', 'G']) {
    if (!flies(sc, side)) continue; const e = sc.edge[side], flat = e === 'n' || e === 's', long = flat ? BOARD[0] : BOARD[1], n = long > 330 ? 3 : long > 170 ? 2 : 1, deep = e === 'n' || e === 'w' ? 10 : (flat ? BOARD[1] : BOARD[0]) - 10;
    for (let i = 0; i < n; i++) { let best = null; const a = long * i / n + STRIP[0] + 3, b = long * (i + 1) / n - STRIP[0] - 3; for (let p = a; p <= Math.max(a, b); p += 2) { let cost = Math.abs(p - (a + b) / 2) * 0.012; const x = flat ? p : deep, z = flat ? deep : p, y0 = L.ground(x, z); for (let k = -5; k <= 5; k++) for (const q of [-2.4, 0, 2.4]) { const u = x + (flat ? k * 2 : q), v = z + (flat ? q : k * 2), h = hexAt(u, v); cost += (h ? bad[m.t(...h)] || 0 : 0) * (q ? 0.35 : 1) + Math.abs(L.ground(u, v) - y0) * 0.5 + (q || !onRoad(u, v, 0.8) ? 0 : 0.8) + (L.sea && L.ground(u, v) < 0.1 ? 9 : 0) + (L.bank && L.bank.at(u, v) > -0.3 ? 7 : 0); } if (!best || cost < best.cost) best = { x, z, cost }; }
      out.push({ x: best.x, z: best.z, c: flat ? 1 : 0, s: flat ? 0 : 1, side, sea: best.cost > 75, back: e === 'n' || e === 'w' ? -1 : 1, flat }); }
  }
  for (const [k, name] of Object.entries(sc.names)) if (/airfield/i.test(name) && out.length < 6) { const [x, z] = center(...k.split(',').map(Number)); out.push({ x, z, c: Math.cos(0.4), s: Math.sin(0.4), side: null, back: -1, flat: true }); }
  return out.slice(0, 6);
}

const PARTS = {
  hangar: () => { const w = 15, d = 11, h = 3.4, n = lod.far ? 6 : 12, P = Array.from({ length: n + 1 }, (_, i) => { const a = Math.PI * i / n; return [-Math.cos(a) * w / 2, h * 0.5 + Math.sin(a) * 4.6]; }), tri = [], end = []; for (let i = 0; i < n; i++) { const [a, b] = P[i], [c, e] = P[i + 1], z = d / 2; tri.push(a, b, z, c, e, z, c, e, -z, a, b, z, c, e, -z, a, b, -z); for (const s of [1, -1]) end.push(...(s > 0 ? [0, h * 0.5, z, c, e, z, a, b, z] : [0, h * 0.5, -z, a, b, -z, c, e, -z])); } const geo = (p, col, k) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return clad(solid(g, col), k); };
    return [geo(tri, '#6f7566', SHEET), geo(end, '#7b7c6c', PLANKS), [-1, 1].map((s) => wall(0.4, h * 0.5 + 0.05, d, s * (w / 2 - 0.2), 0, '#7b7c6c', PLANKS)), box(10.4, 4.3, 0.16, 0, 2.1, d / 2 + 0.06, '#1d1f1e'), [-1, 1].map((s) => slab(3.6, 4.5, 0.16, s * 4.2, 2.2, d / 2 + 0.2, '#585f52', PLANKS)), box(12, 0.3, 0.4, 0, 4.5, d / 2 + 0.2, '#4c5147')]; },
  tower: () => [wall(5, 3, 4.4, 0, 0, '#d3c9b2', PLASTER), box(5.5, 0.2, 4.9, 0, 3.05, 0, '#6d675d'), slab(2.6, 2.4, 2.6, -0.8, 4.3, 0, '#d3c9b2', PLASTER), box(2.7, 1.1, 2.7, -0.8, 4.6, 0, '#26343b'), box(3.3, 0.2, 3.3, -0.8, 5.6, 0, '#6d675d'), slab(1, 2, 0.1, 1.2, 1, 2.24, '#4f5f58', PLANKS), tube('y', 0.05, 4, 1.6, 5, -1, '#4b4b46', 0.03, 5)],
  sock: () => [tube('y', 0.1, 7, 0, 3.3, 0, '#d9d5c8', 0.07, 7), clad(solid(new THREE.CylinderGeometry(0.55, 0.24, 1.1, 10, 1).rotateZ(Math.PI / 2 - 0.16).translate(0.75, 6.5, 0), '#d8602c', true), 0), clad(solid(new THREE.CylinderGeometry(0.43, 0.3, 0.75, 10, 1).rotateZ(Math.PI / 2 - 0.24).translate(1.6, 6.32, 0), '#efe9da', true), 0), clad(solid(new THREE.CylinderGeometry(0.33, 0.18, 0.75, 10, 1).rotateZ(Math.PI / 2 - 0.36).translate(2.25, 6.08, 0), '#d8602c', true), 0)],
  bowser: () => [box(4.4, 0.3, 1.7, 0, 0.75, 0, '#4a4b3c'), tube('x', 0.85, 2.9, 0.6 - 1.1, 1.65, 0, '#5d6248', 0.85, 12), box(1.3, 1.5, 1.7, 1.7, 1.5, 0, '#5a5f46'), box(0.1, 0.6, 1.4, 2.36, 1.85, 0, '#26343b'), [-1.5, -0.6, 1.6].map((x) => [-1, 1].map((s) => tube('z', 0.42, 0.25, x, 0.42, s * 0.78, '#22211f', 0.42, 10)))],
};
export const part = (k) => (PARTS[k] ? finish(PARTS[k](), k === 'sock' ? 0.36 : k === 'bowser' ? 0.4 : 0.24) : work(k));
// what stands along a runway: [kind, along, across (behind it), turn]
export const APRON = [['hangar', -5.6, 3.3, 0], ['hangar', 5.0, 3.3, 0], ['tower', -0.2, 3.1, 0], ['tent', 2.0, 3.0, 0.2], ['tent', -2.6, 3.1, -0.15], ['drums', 7.9, 2.6, 0.3], ['crates', -8.2, 2.7, -0.2], ['bowser', 7.6, 3.6, 0.1], ['sock', -9.3, 2.2, 0.5], ['sock', 9.3, 2.2, 0.5]];

// The signs: a round-cornered plate in the colour of the side, as on the unit tags, with an aircraft on it.
export class AirSigns {
  constructor(land) {
    this.L = land.L; this.group = new THREE.Group(); this.mats = ['#24507f', '#93322a'].map((col) => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), plate = (r, k) => { g.fillStyle = k; g.beginPath(); g.roundRect(r, r, 128 - 2 * r, 128 - 2 * r, 26 - r); g.fill(); }; plate(2, '#14181b'); plate(7, '#eef0ec'); plate(13, col); g.fillStyle = '#ffffff'; g.translate(17, 16); g.scale(3.92, 3.92); g.fill(new Path2D(ICONS.plane.match(/ d="([^"]+)"/)[1])); const map = new THREE.CanvasTexture(c); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 4; return new THREE.SpriteMaterial({ map, depthTest: false, fog: false, toneMapped: false, transparent: true }); });
    for (const f of land.fields) if (f.side) { const s = new THREE.Sprite(this.mats[0]); s.renderOrder = 5; s.userData = f; this.group.add(s); }
  }
  // as big on the screen from high up as from close by, within reason
  face(d, me) { const k = Math.max(1.5, Math.min(13, d * 0.034)); for (const s of this.group.children) { const f = s.userData; s.material = this.mats[me && f.side !== me ? 1 : 0]; s.scale.set(k, k, 1); s.position.set(f.x, Math.max(0, this.L.ground(f.x, f.z)) + 1.2 + k * 0.62, f.z); } }
  dispose() { for (const m of this.mats) { m.map.dispose(); m.dispose(); } }
}
