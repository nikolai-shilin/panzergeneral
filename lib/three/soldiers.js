// Soldiers: ryc-regatta's figure (tools/figures/bake.mjs), bent by poses.js, in the uniform of each army, with helmets and packs made
// here and weapons from arms.js.
import * as THREE from 'three';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { solid, box, tube, join, lod, tags, seat, DARK } from './build.js';
import { bend, close, POSES, skin, grip, J } from './poses.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { baked, bind, carries, manOf, rig, plain as sheeted } from './baked.js';
import { finish } from './finish.js';
import { weapon, grenade } from './arms.js';

const DRESS = { // jacket, trousers, boots, helmet, pack
  SU: { summer: ['#82764f', '#756a47', '#2e2620', '#464932', '#6f6540'], snow: ['#d9dde0', '#cfd4d8', '#3b342e', '#464932', '#6f6540'] },
  US: { summer: ['#7a7154', '#5f5640', '#5a4029', '#474830', '#6b6549'], snow: ['#5d5a41', '#5a5038', '#3d3026', '#4d5233', '#6d674a'] },
  DE: { summer: ['#5f6656', '#5e615a', '#26221f', '#474e44', '#5d5a45'], snow: ['#6f746e', '#62665f', '#26221f', '#d5dade', '#5d5a45'] },
  PL: { summer: ['#8f8a5c', '#878255', '#2e2620', '#53573b', '#6f6540'], snow: ['#8f8a5c', '#878255', '#2e2620', '#53573b', '#6f6540'] },
  FR: { summer: ['#94815a', '#8a7850', '#4a3524', '#5e6148', '#7d7150'], snow: ['#7d7357', '#756a4d', '#4a3524', '#5e6148', '#7d7150'] },
  GB: { summer: ['#7f7049', '#786a44', '#2b2622', '#5b5b3c', '#9a8c62'], snow: ['#6d6246', '#695d40', '#2b2622', '#5b5b3c', '#9a8c62'], desert: ['#b09a6c', '#a8936a', '#3a2f26', '#a8946a', '#a89a70'] },
  IT: { summer: ['#7d8066', '#767a62', '#2e2620', '#5f6448', '#75704f'], desert: ['#ab9568', '#a38e63', '#4a3a2a', '#a08c62', '#8a7f5a'] },
  RD: { summer: ['#6f7048', '#786a44', '#2b2622', '#59603c', '#8d8258'], desert: ['#94865a', '#a8936a', '#3a2f26', '#8f845a', '#a08f68'] }, // British airborne: smock and rimless helmet
  FJ: { summer: ['#6d7658', '#6a6d62', '#26221f', '#5b6350', '#5d5a45'], desert: ['#a4906a', '#8d8262', '#2b2622', '#98875f', '#7d7350'] }, // paratroopers: smock and rimless helmet
  FI: { summer: ['#7b7f7c', '#747874', '#2a241f', '#5a615a', '#6b6a58'], snow: ['#e1e4e6', '#d9dde0', '#2f2a25', '#d5dade', '#8c8a7a'] },
  GR: { summer: ['#7f7354', '#786c4e', '#33281f', '#5c5a40', '#7a6c4a'], snow: ['#746a50', '#6d6349', '#33281f', '#5c5a40', '#7a6c4a'] },
  YU: { summer: ['#76725f', '#6e6a57', '#2e2620', '#56594a', '#6f6540'], snow: ['#6c6a5b', '#646253', '#2e2620', '#56594a', '#6f6540'] },
  YP: { summer: ['#6b685a', '#6f6850', '#2e2620', '#626052', '#6b6040'], snow: ['#5f5c50', '#625c48', '#2e2620', '#5a584b', '#6b6040'] }, // the Partisans: captured jackets, their own cap with the star
  CS: { summer: ['#827c57', '#7a7552', '#2e2620', '#4f5439', '#6f6540'], snow: ['#757054', '#6c684e', '#2e2620', '#4f5439', '#6f6540'] },
  VS: { summer: ['#5c5348', '#4a4844', '#2b2521', '#4d5548', '#5d5a45'] }, // the Volkssturm came in their own coats
};
DRESS.DE.desert = ['#a2946a', '#998b63', '#4a3a2a', '#98875f', '#857a56'];
// tank crews: overalls or black jackets, and what they wore on their heads
Object.assign(DRESS, { T_SU: { summer: ['#3f454a', '#3b4146', '#26221f', '#25262a', '#54402a'] }, T_DE: { summer: ['#25262a', '#28292d', '#1c1a18', '#222327', '#1f1c19'], desert: ['#a2946a', '#998b63', '#4a3a2a', '#98875f', '#857a56'] }, T_US: { summer: ['#8d7f58', '#7d7150', '#5a4029', '#4a3a28', '#77704e'] }, T_GB: { summer: ['#7f7049', '#786a44', '#2b2622', '#1f2024', '#9a8c62'], desert: ['#b09a6c', '#a8936a', '#3a2f26', '#1f2024', '#a89a70'] }, T_FR: { summer: ['#4b3a2a', '#6d6146', '#2e2620', '#4a4632', '#6b4a2c'] }, T_PL: { summer: ['#2b2826', '#6d6847', '#26221f', '#26262a', '#5b4029'] }, T_IT: { summer: ['#3b4a58', '#3b4a58', '#26221f', '#2a2623', '#5a4a34'] } });
export const crewDress = (nat) => (DRESS['T_' + nat] ? 'T_' + nat : nat);
const KIN = { RD: 'GB', FJ: 'DE', VS: 'DE', FI: 'DE', GR: 'IT', YU: 'FR', YP: 'IT', CS: 'SU', T_SU: 'SU', T_DE: 'DE', T_US: 'US', T_GB: 'GB', T_FR: 'FR', T_PL: 'PL', T_IT: 'IT' }, dressOf = (nat, season) => DRESS[nat][season] || DRESS[nat].summer; // KIN: whose belts, boots and weapons they have
const WEB = { SU: { belt: '#54402a', strap: '#5f5638', leg: '#1f1a16', high: true }, US: { belt: '#8d8358', strap: '#857b52', leg: '#8a8260' }, DE: { belt: '#1f1c19', strap: '#1f1c19', leg: '#1e1a17', high: true }, PL: { belt: '#5b4029', strap: '#5b4029', leg: '#7a7550' }, FR: { belt: '#6b4a2c', strap: '#6b4a2c', leg: '#80704a', high: true }, IT: { belt: '#6d6a48', strap: '#6d6a48', leg: '#6f6a50' }, FI: { belt: '#5b4a35', strap: '#5b4a35', leg: '#241f1b', high: true }, GB: { belt: '#a3966a', strap: '#a3966a', leg: '#a3966a' } }; // belt, straps, and jackboots or canvas leggings
const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
// the number in the name goes up when the format changes, so that a browser never pairs an old file with new code
let crew = null; // the figures, once loaded, for the crews that ride in the models
export async function loadFigures(url = './models/figures-3.json') { return useFigures(await (await fetch(url)).json()); }
export function useFigures(F) {
  for (const L of Object.values(F.levels)) {
    L.rest = new Int16Array(b64(L.rest).buffer); L.normal = new Int8Array(b64(L.normal).buffer); L.index = new Uint16Array(b64(L.index).buffer); for (const k of ['region', 'shade', 'bone', 'weight']) L[k] = b64(L[k]); close(L);
  }
  return (crew = F);
}
// the part of a figure that lies inside some half spaces of the unposed body, lifted off by so much: a belt, a strap, a boot
function wrap(F, L, G, parts, cuts, lift, col, wall = false) { // wall: closed at its edges, for things as thick as they look
  const out = [], nor = [], R = L.rest, ok = new Set(parts.map((p) => F.regions.indexOf(p)));
  const get = (i) => { const v = []; for (let k = 0; k < 3; k++) v.push(R[i * 3 + k] / 10000); for (let k = 0; k < 3; k++) v.push(G.p[i * 3 + k]); for (let k = 0; k < 3; k++) v.push(G.n[i * 3 + k]); return v; };
  for (let t = 0; t < L.index.length; t += 3) {
    if (!ok.has(L.region[L.index[t]])) continue; let poly = [get(L.index[t]), get(L.index[t + 1]), get(L.index[t + 2])];
    for (const f of cuts) { const next = []; for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], u = f(...a), v = f(...b); if (u >= 0) next.push(a); if (u * v < 0) { const k = u / (u - v); next.push(a.map((q, j) => q + (b[j] - q) * k)); } } poly = next; if (poly.length < 3) break; }
    const put = (v, up) => { out.push(v[3] + v[6] * up, v[4] + v[7] * up, v[5] + v[8] * up); };
    if (wall) for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length]; if (!cuts.some((f) => Math.abs(f(...a)) < 1e-6 && Math.abs(f(...b)) < 1e-6)) continue; const A = [a[3] + a[6] * lift, a[4] + a[7] * lift, a[5] + a[8] * lift], n = new THREE.Vector3(b[3] - a[3], b[4] - a[4], b[5] - a[5]).cross(new THREE.Vector3(a[6], a[7], a[8])).normalize(); for (const [v, up] of [[a, lift], [a, -0.004], [b, lift], [b, lift], [a, -0.004], [b, -0.004]]) { put(v, up); nor.push(n.x, n.y, n.z); } }
    for (let i = 1; i < poly.length - 1; i++) for (const v of [poly[0], poly[i], poly[i + 1]]) { const up = typeof lift === 'function' ? lift(v[0], v[1], v[2]) : lift; put(v, up); nor.push(v[6], v[7], v[8]); }
  }
  if (!out.length) return null; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(out, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); return cloth(solid(g, col, true));
}
const cloth = (g) => { if (g) g.attributes.paint.array.fill(8); return g; }, skinny = (g) => { g.attributes.paint.array.fill(12); return g; }; // 12: skin
// where a point of the unposed coat has gone, and which way it faces there: a frame to hang a pouch or a bottle on
function spot(F, L, G, x, y, z) {
  const R = L.rest, near = (a, b, c) => { const key = a + ',' + b + ',' + c; L.near ||= {}; if (key in L.near) return L.near[key]; let best = 9, at = 0; for (let i = 0; i < L.n; i++) { const r = F.regions[L.region[i]]; if (r !== 'jacket' && r !== 'accent') continue; const d = (R[i * 3] / 10000 - a) ** 2 + (R[i * 3 + 1] / 10000 - b) ** 2 + (R[i * 3 + 2] / 10000 - c) ** 2; if (d < best) { best = d; at = i; } } return (L.near[key] = at); };
  const i = near(x, y, z), j = near(x, y + 0.16, z), v = (a, q, s) => new THREE.Vector3(a[q * 3], a[q * 3 + 1], a[q * 3 + 2]).divideScalar(s), out = v(G.n, i, 1).normalize(), up = v(G.p, j, 1).sub(v(G.p, i, 1)); up.addScaledVector(out, -up.dot(out)).normalize();
  return new THREE.Matrix4().makeBasis(out, up, new THREE.Vector3().crossVectors(out, up)).setPosition(v(G.p, i, 1));
}
const band = (lo, hi) => [(x, y) => y - lo, (x, y) => hi - y];
// a patch of the coat between two heights, w wide to each side of the direction a (0 in front, turning to the side s)
const patch = (a, s, lo, hi, w) => { const c = Math.cos(a), k = Math.sin(a) * s; return [...band(lo, hi), (x, y, z) => x * c + z * k - 0.02, (x, y, z) => w - (z * c - x * k), (x, y, z) => w + (z * c - x * k)]; };
function webbing(F, L, G, nat, pose, pack, level) {
  const W = WEB[nat], kit = [], torso = ['jacket', 'accent', 'tape'], on = (x, y, z, ...g) => { const m = spot(F, L, G, x, y, z); for (const q of g) kit.push(cloth(q.applyMatrix4(m))); };
  kit.push(wrap(F, L, G, torso, [...band(0.085, 0.13), (x, y, z) => 0.17 - Math.abs(z)], 0.012, W.belt));
  for (const s of [-1, 1]) kit.push(wrap(F, L, G, torso, [(x, y) => y - 0.13, (x, y, z) => 0.018 - Math.abs(z * s - 0.075 - Math.max(0, y - 0.13) * 0.09), (x, y) => 0.56 - y], 0.0165, W.strap, level === 'near'));
  kit.push(wrap(F, L, G, ['trousers', 'boot', 'tape'], [(x, y) => (W.high ? -0.5 : -0.56) - y, (x, y) => y + (W.high ? 0.86 : 0.785)], W.high ? 0.012 : 0.008, W.leg));
  kit.push(wrap(F, L, G, ['skin'], [(x) => x - 0.028, (x) => 0.044 - x, (x, y) => y - 0.57, (x, y) => 0.72 - y], 0.004, '#4d3f2c')); // chin strap
  // pouches along the belt, each army's own: closed boxes that follow the body, with a flap and a stud
  const pouch = nat === 'DE' ? '#24201c' : W.belt, lid = `#${new THREE.Color(pouch).multiplyScalar(0.86).getHexString()}`, set = nat === 'US' ? [0.3, 0.55, 0.8, 1.06, 1.32] : nat === 'SU' ? [0.62] : nat === 'GB' ? [0.62] : [0.42, 0.68, 0.95], wide = nat === 'SU' ? 0.045 : nat === 'GB' ? 0.05 : nat === 'US' ? 0.016 : 0.019, deep = nat === 'GB' ? 0.034 : nat === 'US' ? 0.018 : 0.028, [lo, hi] = nat === 'GB' ? [0.075, 0.21] : nat === 'US' ? [0.07, 0.142] : [0.065, 0.138];
  for (const s of [-1, 1]) for (const a of set) kit.push(wrap(F, L, G, torso, patch(a, s, lo, hi, wide), deep, pouch, true), level === 'near' && wrap(F, L, G, torso, patch(a, s, hi - 0.03, hi + 0.004, wide + 0.002), deep + 0.004, lid, true));
  on(0.13, 0.108, 0, box(0.008, 0.045, 0.055, 0.016, 0, 0, '#7e7a6c'));
  if (pose !== 'sit') { on(-0.09, 0.05, 0.13, tube('y', 0.055, 0.17, 0.05, -0.05, 0, nat === 'DE' ? '#5b4a35' : '#6a6846', 0.05, 9), tube('y', 0.022, 0.04, 0.05, 0.05, 0, DARK, 0.02, 7)); on(-0.09, 0.02, -0.12, box(0.07, 0.2, 0.2, 0.04, -0.06, 0, pack), box(0.012, 0.09, 0.205, 0.08, 0.0, 0, pack)); }
  return kit.filter(Boolean);
}
// a pressed helmet: a dome over an oval rim whose height and flare change on the way round. a: 0 in front, pi behind
function shell(top, rx, rz, rim, flare, col, brow = 0.02) {
  const n = lod.far ? 12 : 26, up = lod.far ? 3 : 7, p = [], ring = [], tri = (a, b, c) => p.push(...a, ...b, ...c);
  for (let k = 0; k <= up + 1; k++) ring.push(Array.from({ length: n }, (_, i) => { const a = i / n * 6.2832, f = flare(a), low = rim(a), c = Math.cos(a), s = Math.sin(a); if (k > up) return [c * (rx + f), low, s * (rz + f)]; const t = Math.min(1, k / up) * Math.PI / 2, r = Math.sin(t) ** 0.88, y = brow + (top - brow) * Math.cos(t); return k === up ? [c * rx, low + (brow - low) * 0.35, s * rz] : [c * rx * r, y, s * rz * r]; }));
  for (let k = 0; k <= up; k++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, [a, b, c, d] = [ring[k][i], ring[k][j], ring[k + 1][i], ring[k + 1][j]]; if (k) tri(a, b, c); tri(b, d, c); }
  const last = ring[up + 1]; for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = last[i], b = last[j], w = ([x, y, z]) => [x * 0.86, y + 0.012, z * 0.84]; tri(a, b, w(a)); tri(b, w(b), w(a)); } // the lining, seen from below
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); const out = solid(toCreasedNormals(g, 1.0), col, true); if (lod.far) return out;
  const inside = new THREE.SphereGeometry(1, 14, 6, 0, 6.2832, 0, Math.PI / 2).scale(-rx * 0.94, top * 0.9, rz * 0.94); return join([out, solid(inside.translate(0, Math.min(0, rim(1.5)) * 0.4, 0), '#2a241d')]);
}
const off = (a) => Math.abs(a > Math.PI ? a - 6.2832 : a), ease = (x, a, b) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
function helmet(who, col) {
  const cloth2 = (g) => { g.attributes.paint.array.fill(8); return g; };
  if (who === 'T_SU') return join([cloth2(shell(0.122, 0.128, 0.112, (a) => -0.02 - 0.1 * ease(off(a), 0.7, 1.4), () => 0.004, col)), ...[-0.055, 0, 0.055].map((z) => cloth2(solid(new THREE.TorusGeometry(0.118, 0.014, 5, 14, Math.PI).scale(1, 1, 1).translate(0, 0.012, z), col, true))), cloth2(solid(new THREE.TorusGeometry(0.108, 0.016, 5, 12, Math.PI).rotateY(Math.PI / 2).translate(0.045, 0.0, 0), col, true))]).translate(0.0, 0.7, 0); // padded, with ribs
  if (who === 'T_DE') return join([cloth2(shell(0.1, 0.112, 0.092, (a) => 0.01 - 0.012 * ease(off(a), 1, 2.4), () => 0.003, col, 0.05)), cloth2(box(0.012, 0.012, 0.012, 0.106, 0.045, 0, '#b9b4a4'))]).translate(-0.004, 0.715, 0); // the side cap
  if (who === 'YP') return join([cloth2(shell(0.1, 0.112, 0.094, (a) => 0.008 - 0.01 * ease(off(a), 1, 2.4), () => 0.003, col, 0.05)), cloth2(box(0.01, 0.024, 0.024, 0.108, 0.045, 0, '#a3271e'))]).translate(-0.004, 0.715, 0); // the cap with its red star
  if (who === 'T_GB') return cloth2(shell(0.085, 0.115, 0.11, () => 0.012, (a) => 0.012 * Math.sin(a), col, 0.05)).rotateX(0.16).translate(-0.008, 0.715, 0.01); // a beret pulled down on one side
  if (who === 'T_US') return join([shell(0.125, 0.13, 0.112, (a) => 0.0 - 0.06 * ease(off(a), 0.9, 1.5), () => 0.002, col), ...[-1, 1].map((s) => tube('z', 0.034, 0.02, 0.0, -0.03, s * 0.115, '#2b2520', 0.03, 9)), box(0.03, 0.045, 0.15, 0.13, 0.03, 0, '#3a352e')]).translate(0, 0.7, 0); // leather, with goggles
  if (who === 'T_FR' || who === 'T_IT' || who === 'T_PL') return join([shell(0.126, 0.134, 0.116, (a) => -0.005 - 0.055 * ease(off(a), 0.9, 1.5), () => 0.004, col), cloth2(solid(new THREE.TorusGeometry(0.128, 0.015, 6, 16, 2.6).rotateX(-Math.PI / 2).rotateY(-1.3 + Math.PI / 2 - 0.27).scale(1, 1, 0.9).translate(0.004, 0.012, 0), col, true))]).translate(0, 0.7, 0); // a padded roll over the brow
  const side = (a, x) => ease(off(a), x, x + 0.55);
  const g = who === 'FJ' ? shell(0.128, 0.14, 0.122, (a) => -0.012 - 0.03 * side(a, 0.9), () => 0.004, col) : who === 'RD' ? shell(0.13, 0.142, 0.126, () => -0.012, () => 0.002, col)
    : who === 'DE' || who === 'VS' || who === 'FI' ? shell(0.126, 0.138, 0.12, (a) => -0.002 - 0.052 * side(a, 0.75), (a) => 0.02 - 0.012 * side(a, 0.5) + 0.018 * side(a, 1.7), col, 0.03)
    : who === 'US' ? shell(0.136, 0.142, 0.124, (a) => -0.012 - 0.014 * side(a, 0.9), (a) => 0.016 - 0.012 * side(a, 0.6) + 0.006 * side(a, 2.2), col)
    : who === 'GB' ? shell(0.088, 0.128, 0.114, () => 0.012, (a) => 0.058 + 0.004 * Math.cos(2 * a), col, 0.034).rotateZ(-0.05)
    : who === 'IT' || who === 'GR' ? shell(0.132, 0.14, 0.122, (a) => -0.014 - 0.03 * side(a, 0.8), (a) => 0.012 - 0.004 * side(a, 1), col) : who === 'FR' || who === 'YU' ? shell(0.122, 0.13, 0.112, () => 0.0, (a) => 0.026 - 0.014 * Math.sin(a) ** 2, col)
    : who === 'PL' ? shell(0.134, 0.142, 0.124, (a) => -0.012 - 0.03 * side(a, 0.8), () => 0.006, col) : shell(0.132, 0.14, 0.121, (a) => -0.01 - 0.026 * side(a, 0.75), (a) => 0.012 - 0.006 * side(a, 0.6), col);
  if (who === 'FR' || who === 'YU') return join([g, box(0.21, 0.026, 0.02, -0.012, 0.128, 0, col), box(0.012, 0.045, 0.04, 0.128, 0.05, 0, '#8d865f')]).translate(0.004, 0.71, 0); // the crest and badge
  return g.translate(0.004, 0.708, 0);
}
// how the cloth hangs: the body is a man in tight clothes, and this lets them out, with folds at the knee, the elbow and the waist
function loose(L, G, nat, tight) {
  const key = 'loose:' + nat + tight; if (G[key]) return G[key]; const R = L.rest, P = G.p.slice(), wide = nat === 'SU' ? 0.045 : nat === 'IT' ? 0.035 : 0;
  for (let i = 0; i < L.n; i++) {
    const r = REGION[L.region[i]], x = R[i * 3] / 10000, y = R[i * 3 + 1] / 10000, z = R[i * 3 + 2] / 10000; let d = 0;
    if (r === 'trousers') { const leg = Math.max(0, Math.min(1, (0.0 - y) / 0.12)), fold = Math.sin(y * 62 + x * 21 + z * 13) * Math.sin(y * 23 + z * 40); d = 0.008 + leg * (0.012 + 0.016 * Math.exp(-(((y + 0.5) / 0.16) ** 2)) + 0.006 * fold); if (wide && y > -0.36) d += wide * Math.sin(Math.max(0, Math.min(1, (0.02 - y) / 0.38)) * Math.PI) * Math.max(0, Math.sign(z) * G.n[i * 3 + 2]); }
    else if (r === 'jacket' || r === 'tape' || r === 'accent') { const arm2 = Math.abs(z) > 0.2, fold = Math.sin(y * 48 + z * 34) * Math.sin(y * 19 - x * 45 + z * 9); d = y > 0.51 && Math.abs(z) < 0.1 ? -0.012 : arm2 ? 0.01 + 0.005 * fold : 0.01 + 0.006 * fold + 0.012 * Math.exp(-(((y - 0.16) / 0.05) ** 2)); }
    if (tight) d *= 0.6; for (let k = 0; k < 3; k++) P[i * 3 + k] += G.n[i * 3 + k] * d;
  }
  return (G[key] = { p: P, n: G.n });
}
const HAIR = new THREE.Color('#3d2f22'), STUBBLE = new THREE.Color('#7d6653'), BLOOD = new THREE.Color('#a45f4b');
const REGION = ['jacket', 'trousers', 'cap', 'boot', 'sole', 'hand', 'skin', 'lens', 'dark', 'tape', 'accent'];
// how far down the coat comes, by army and season: a tunic to the hip, a short blouse, or a greatcoat to the knee
const hem = (who, season) => (who === 'FR' ? -0.34 : who === 'FJ' || who === 'RD' ? -0.2 : who === 'DE' || who === 'VS' ? (season === 'snow' ? -0.36 : -0.13) : who === 'US' ? (season === 'snow' ? -0.34 : -0.03) : who === 'GB' ? (season === 'snow' ? -0.12 : 0) : who.startsWith('T_') ? 0 : -0.14);
const STOCK = { DE: '#4d331f', SU: '#5c3a21', US: '#46301f', GB: '#5a3e26', FR: '#4f3621', IT: '#573b25', PL: '#5b3e27' };
// what he has in his hands: his weapon along the line between his fists, a shell, a grenade
function held(who, nat, arm, M) {
  const kit = [];
  if (!M.empty && arm !== 'none') {
    const q = grip(M);
    for (const g of weapon(KIN[who] && who !== 'FI' ? nat : who, arm)) kit.push(g.applyMatrix4(q));
  }
  if (arm === 'shell') { const m = M.grip.clone().add(M.fore).multiplyScalar(0.5); kit.push(tube('z', 0.05, 0.42, m.x + 0.06, m.y + 0.03, m.z, '#a08a4a', 0.05, 9), tube('z', 0.045, 0.2, m.x + 0.06, m.y + 0.03, m.z + 0.31, '#4f5338', 0.012, 9)); }
  if (arm === 'bomb') kit.push(...grenade(nat).map((g) => g.translate(M.grip.x + 0.03, M.grip.y + 0.05, M.grip.z)));
  return kit;
}
// ---- the men made in Blender (baked.js)
const LIKE = { GR: 'IT', YU: 'FR', CS: 'SU' }; // armies whose men are cut like another's, in their own colours
export const blend = (who) => 's_' + (LIKE[who] || who).toLowerCase();
const armOf = (who, arm) => (carries(blend(who), arm) ? arm : carries(blend(who), 'rifle') && 'rifle');
function colours(who, season) { const nat = KIN[who] || who, [jacket, trousers, boot, helmet, pack] = dressOf(who, season), W = WEB[nat], dim = (k) => new THREE.Color(jacket).multiplyScalar(k); return { jacket, trousers, boot, helmet, pack, belt: W.belt, strap: W.strap, leg: W.leg, shirt: nat === 'US' ? '#7a7152' : dim(0.9), flap: who === 'DE' && season !== 'desert' ? '#3d4a40' : who.startsWith('T_') ? jacket : dim(0.8), stock: STOCK[nat] || '#5a3e26' }; }
// one shape for all his poses: the graphics card bends it (rig() in baked.js)
export function rigged(who, season, level, arm) { return rig(blend(who), level, colours(who, season), arm !== 'none' && arm !== 'shell' && armOf(who, arm), arm === 'shell' && SHELL()); }
const SHELL = () => finish(join([tube('z', 0.05, 0.42, 0, 0, 0, '#a08a4a', 0.05, 9), tube('z', 0.045, 0.2, 0, 0, 0.31, '#4f5338', 0.012, 9)]), { ground: false, detail: 9 });
const cache = new Map(); // the last few made: neighbours in a movement share a pose, the rest need not be kept twice
// level: 'near' and 'far' as baked; 'mid' is the lighter body in full kit, for passengers
export function soldier(F, who, season, pose, level = 'far', arm = 'rifle', load = true, ours = baked(blend(who))) { // ours: whether to use the man from Blender
  const nat = KIN[who] || who, id = [who, season === 'snow' || season === 'desert' ? season : 'summer', pose, level, arm, load, !!ours].join(); if (cache.has(id)) return cache.get(id);
  if (ours) {
    const M = POSES[pose], was = lod.far, inHand = !M.empty && arm !== 'none' && armOf(who, arm); lod.far = level !== 'near';
    const body = manOf(blend(who), level === 'near' ? 'near' : 'far', bind(skin(M), J), colours(who, season), load, inHand, inHand && grip(M)), kit = inHand || M.empty ? held(who, nat, inHand ? 'none' : arm, M) : held(who, nat, arm, M);
    lod.far = was; const made = kit.length ? mergeGeometries([body, sheeted(finish(join(kit), { ground: false, detail: 9 }))]) : body; made.computeBoundingSphere(); cache.set(id, made); if (cache.size > 40) cache.delete(cache.keys().next().value); return made;
  }
  const L = F.levels[level === 'mid' ? 'far' : level], was = lod.far; lod.far = level !== 'near'; const G = loose(L, bend(L, pose), nat, season === 'desert'), M = POSES[pose], [jacket, trousers, boots, metal, pack] = dressOf(who, season), n = L.n, R = L.rest, crewman = who.startsWith('T_'), shirt = new THREE.Color(nat === 'GB' ? jacket : nat === 'US' ? '#7a7152' : crewman && nat === 'DE' ? '#6f7370' : nat === 'DE' ? '#5a5f55' : '#7d7550'), neck = new THREE.Color('#b98a69'), under = new THREE.Color(jacket).multiplyScalar(0.62);
  const tone = { jacket, trousers, cap: metal, boot: boots, sole: '#1d1a17', hand: '#b58667', skin: '#bd9071', lens: '#bd9071', dark: '#3a332c', tape: jacket, accent: jacket }, cols = F.regions.map((r) => new THREE.Color(tone[r]));
  const C = new Float32Array(n * 3), bare = new Uint8Array(n);
  for (let i = 0; i < n; i++) {
    const x = R[i * 3] / 10000, y = R[i * 3 + 1] / 10000, z = R[i * 3 + 2] / 10000, r = F.regions[L.region[i]]; let c = cols[L.region[i]], s = L.shade[i] / 127.5;
    if (r === 'jacket' || r === 'accent') { const open = x > 0.02 && y > 0.4 && Math.abs(z) < 0.012 + (y - 0.4) * 0.26; if (y > 0.545 && Math.abs(z) < 0.1) { if (open) { c = neck; bare[i] = 1; } } else if (open && nat !== 'SU') c = shirt; else if (x > 0.05 && Math.abs(z) < 0.007) c = under; }
    if (r === 'skin' && y > 0.56) { // hair, a shaven chin, lips, a little blood in the nose, cheeks and ears
      if (y > 0.735 || (x < 0.0 && y > 0.655) || (x < 0.022 && y > 0.7)) { c = HAIR; s = Math.min(s, 1); }
      else { c = c.clone(); const chin = Math.max(0, Math.min(1, (0.642 - y) / 0.02)) * Math.max(0, Math.min(1, (x + 0.01) / 0.03)), lips = x > 0.082 && Math.abs(z) < 0.021 && y > 0.608 && y < 0.6235 ? 1 : 0, red = (x > 0.092 && y > 0.638 && y < 0.665) || Math.abs(z) > 0.066 ? 1 : x > 0.05 && Math.abs(Math.abs(z) - 0.04) < 0.014 && Math.abs(y - 0.65) < 0.016 ? 0.6 : 0; c.lerp(STUBBLE, chin * 0.42); c.lerp(BLOOD, red * 0.3 + lips * 0.5); }
    }
    C.set([c.r * s, c.g * s, c.b * s], i * 3);
  }
  const body = new THREE.BufferGeometry(); body.setAttribute('position', new THREE.BufferAttribute(G.p, 3)); body.setAttribute('normal', new THREE.BufferAttribute(G.n, 3)); body.setAttribute('color', new THREE.BufferAttribute(C, 3)); body.setIndex(new THREE.BufferAttribute(L.index, 1));
  const plain = body.toNonIndexed(), count = plain.attributes.position.count, tint = plain.attributes.color.array;
  for (let t = 0; t < L.index.length; t += 3) { const v = [0, 1, 2], b = v.map((k) => bare[L.index[t + k]]), k = b[0] + b[1] + b[2]; if (k === 1 || k === 2) for (const j of v) if (b[j]) tint.set([cols[0].r, cols[0].g, cols[0].b], (t + j) * 3); } // a collar has an edge
  plain.setAttribute('paint', new THREE.BufferAttribute(Float32Array.from({ length: count }, (_, i) => (/skin|hand|lens/.test(F.regions[L.region[L.index[i]]]) ? 12 : 8)), 1)); plain.setAttribute('move', new THREE.BufferAttribute(new Float32Array(count * 4), 4));
  const kit = [helmet(who, metal).applyMatrix4(skin(M)[3])], low = hem(who, season), short = level === 'far';
  if (low < 0) kit.push(wrap(F, L, G, ['trousers'], [(x, y) => 0.07 - y, (x, y) => y - low, (x, y, z) => (low < -0.2 ? 0.02 + Math.abs(z) - Math.max(0, x) * 0.6 * Math.min(1, -y * 4) : 1)], (x, y) => 0.006 + (0.07 - y) * (low < -0.2 ? 0.1 : 0.11), jacket)); // the skirt of the coat, open in front if it is long
  if (!crewman) {
    if (short) { const on = (x, y, z, ...g) => { const m = spot(F, L, G, x, y, z); for (const q of g) kit.push(cloth(q.applyMatrix4(m))); }; on(0.11, 0.1, 0, box(0.03, 0.045, 0.24, 0, 0, 0, WEB[nat].belt)); if (load) { on(-0.14, 0.36, 0, box(0.13, 0.3, 0.28, 0.06, 0, 0, pack)); on(-0.09, 0.02, -0.12, box(0.09, 0.18, 0.18, 0.04, -0.04, 0, pack)); } }
    else { kit.push(...webbing(F, L, G, nat, pose, pack, level)); const back = spot(F, L, G, -0.14, 0.36, 0), roll = nat === 'DE' ? '#5b6150' : nat === 'SU' ? '#7a7358' : '#6d6748', bag = nat === 'SU' // a sack closed at the neck; others a square pack with a rolled blanket
      ? [cloth(solid(new THREE.SphereGeometry(0.15, 10, 8).scale(0.6, 1.15, 0.95).translate(0.075, -0.03, 0), pack, true)), cloth(solid(new THREE.SphereGeometry(0.045, 7, 5).translate(0.09, 0.15, 0), pack, true)), ...[-0.08, 0.08].map((z) => box(0.006, 0.02, 0.02, 0.15, 0.02, z, '#3f3524'))]
      : [cloth(box(0.11, 0.28, 0.27, 0.065, 0, 0, pack)), cloth(box(0.02, 0.13, 0.275, 0.125, 0.08, 0, pack)), cloth(tube('z', 0.045, 0.3, 0.06, 0.17, 0, roll, 0.045, 9)), ...[-1, 1].map((s) => cloth(tube('y', 0.045, 0.24, 0.06, 0.02, s * 0.16, roll, 0.045, 8))), ...[-0.08, 0.08].map((z) => box(0.006, 0.3, 0.02, 0.137, 0.02, z, '#3f3524'))]; if (load) kit.push(...bag.map((g) => g.applyMatrix4(back))); }
  }
  if (!short) { // collar, pockets with their flaps, shoulder straps
    const on = (x, y, z, ...g) => { const m = spot(F, L, G, x, y, z); for (const q of g) kit.push(cloth(q.applyMatrix4(m))); }, dark = `#${new THREE.Color(jacket).multiplyScalar(0.82).getHexString()}`, flap = nat === 'DE' && !crewman ? '#3c4a40' : dark;
    const top = ['jacket', 'accent', 'tape'], sew = (cuts, lift, col, wall = true) => kit.push(wrap(F, L, G, top, cuts, lift, col, wall && level === 'near'));
    for (const s of [-1, 1]) {
      sew([(x) => x - 0.01, (x, y) => 0.556 - y, (x, y, z) => y - 0.5 + Math.max(0, z * s) * 0.35, (x, y, z) => z * s - 0.012 - (0.55 - y) * 0.42, (x, y, z) => 0.092 - z * s], 0.011, flap); // the collar lies open
      sew([(x) => x - 0.02, ...band(0.262, 0.366), (x, y, z) => 0.041 - Math.abs(z * s - 0.098)], 0.008, jacket); sew([(x) => x - 0.02, ...band(0.338, 0.372), (x, y, z) => 0.044 - Math.abs(z * s - 0.098)], 0.012, dark); // breast pocket and flap
      sew([(x) => 0.022 - Math.abs(x + 0.005), (x, y, z) => z * s - 0.085, (x, y, z) => 0.2 - z * s, (x, y) => y - 0.46], 0.007, dark, false); // shoulder strap
      sew([(x, y, z) => z * s - 0.23, ...band(0.02, 0.055)], 0.009, dark); // cuffs
    }
    sew([(x) => x - 0.04, (x, y) => y - 0.02, (x, y) => 0.5 - y, (x, y, z) => 0.012 - Math.abs(z - 0.006)], 0.006, jacket, true); // the buttoned edge
    if (nat !== 'US' && level === 'near') for (const y of [0.17, 0.25, 0.33, 0.41]) on(0.13, y, 0.004, tube('x', 0.0075, 0.006, 0.01, 0, 0, '#77705a', 0.006, 5));
    // eyes, lids and brows: small, but without them a face is a mask
    const H = skin(M)[3], face = (g) => kit.push(g.applyMatrix4(H));
    for (const s of [-1, 1]) {
      face(skinny(solid(new THREE.SphereGeometry(0.0112, 10, 7).translate(0.0705, 0.686, s * 0.0315), '#96897a', true))); face(solid(new THREE.SphereGeometry(0.0062, 8, 6).scale(0.5, 1, 1).translate(0.0803, 0.6858, s * 0.0318), '#2c241c', true));
      face(skinny(solid(new THREE.SphereGeometry(0.0127, 10, 5, 0, 6.2832, 0, 1.4).rotateZ(-0.42).translate(0.0705, 0.6872, s * 0.0315), '#a87c5e', true))); face(solid(new THREE.BoxGeometry(0.006, 0.0045, 0.025).rotateX(-s * 0.12).rotateY(-s * 0.3).translate(0.0855, 0.7045, s * 0.032), '#4a3727'));
    }
    if (nat === 'DE' && !crewman && who !== 'VS') on(-0.1, 0.0, 0.0, tube('z', 0.05, 0.24, 0.05, -0.06, 0.02, '#5f6656', 0.05, 10)); // the ribbed gas mask case
  }
  kit.push(...held(who, nat, arm, M));
  lod.far = was; const made = join([plain, ...kit]); cache.set(id, made); if (cache.size > 40) cache.delete(cache.keys().next().value); return made;
}
// a man of a vehicle's crew, his head at x, y, z. What lies below 'rim' is hidden by the vehicle and left out. From far off,
// and before the figures have loaded, a few plain shapes do.
// the same man on his way from one pose to the next: every point also knows where it is going (mark() in build.js). What does not
// change from pose to pose, colour and paint, is stored once
const stepId = (who, season, from, to, level, arm, load) => [who, season === 'snow' || season === 'desert' ? season : 'summer', from, to, level, arm, load].join(), steps = {}, skins = {};
export function soldierTo(F, who, season, from, to, level, arm, load = true) {
  const id = stepId(who, season, from, to, level, arm, load); if (steps[id]) return steps[id];
  const a = soldier(F, who, season, from, level, arm, load), b = soldier(F, who, season, to, level, arm, load), g = new THREE.BufferGeometry(), A = a.attributes.position.array, B = b.attributes.position.array, n = A.length / 3, m = new Float32Array(n * 4), N = new Int8Array(n * 4), Q = a.attributes.normal.array;
  for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) { N[i * 4 + k] = Math.round(Q[i * 3 + k] * 127); if (A.length === B.length) m[i * 4 + k] = B[i * 3 + k] - A[i * 3 + k]; } m[i * 4 + 3] = -3; }
  const same = skins[stepId(who, season, '', '', level, arm, load) + n] ||= [a.attributes.color, a.attributes.paint];
  g.setAttribute('position', a.attributes.position); g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); g.setAttribute('color', same[0]); g.setAttribute('paint', same[1]); g.setAttribute('move', new THREE.BufferAttribute(m, 4)); g.boundingSphere = a.boundingSphere; return (steps[id] = g);
}
export const madeSoldier = (who, season, from, to, level, arm, load = true) => stepId(who, season, from, to, level, arm, load) in steps;
const HEAD = { hatch: [0.05, 1.58], scan: [0.05, 1.6], duck: [0.1, 1.62], ride: [0.08, 1.56], sit: [0.07, 1.25], wait: [0.02, 1.6], serve: [0.1, 1.57], crew: [0.2, 1.17], stand: [0.05, 1.57] };
export const placed = (nat, x, y, z, pose) => [nat, pose, 'none', x - HEAD[pose][0], y - HEAD[pose][1], z, 0]; // the same as a place, see seats.js
export function man(nat, x, y, z, { pose = 'sit', yaw = 0, rim = -9, arm = 'none', load = false, level = 'mid', coat = null } = {}) {
  const c = Math.cos(yaw), s = Math.sin(yaw), [hx, hy] = HEAD[pose], [jacket, , , tin] = DRESS[nat].summer;
  if (tags.on && !coat) return seat([nat, pose, arm], new THREE.Matrix4().set(c, 0, s, x - hx * c, 0, 1, 0, y - hy, -s, 0, c, z + hx * s, 0, 0, 0, 1)); // for Blender: his place only, he is a model of his own
  if (!crew || lod.far) return [solid(new THREE.SphereGeometry(0.15, 8, 5).scale(1.1, 0.85, 1).translate(x, y + 0.06, z), tin, true), solid(new THREE.SphereGeometry(0.1, 6, 4).translate(x + 0.02 * c, y - 0.05, z - 0.02 * s), '#a9836a', true), solid(new THREE.CylinderGeometry(0.17, 0.24, 0.5, 7).translate(x, y - 0.38, z), coat || jacket, true)].map(cloth);
  const g = soldier(crew, nat, 'summer', pose, level, arm, load, null), A = ['position', 'normal', 'color', 'paint', 'move'].map((k) => [k, g.attributes[k].array, g.attributes[k].itemSize]), P = A[0][1], keep = [], dy = y - hy;
  for (let i = 0; i < P.length; i += 9) if (Math.max(P[i + 1], P[i + 4], P[i + 7]) + dy > rim) keep.push(i / 9);
  const out = new THREE.BufferGeometry(), was = coat && new THREE.Color(jacket), q = coat && new THREE.Color(coat);
  for (const [k, a, n] of A) { const b = new Float32Array(keep.length * n * 3); keep.forEach((t, j) => b.set(a.subarray(t * n * 3, (t + 1) * n * 3), j * n * 3)); out.setAttribute(k, new THREE.BufferAttribute(b, n)); }
  if (coat) { const C = out.attributes.color.array; for (let i = 0; i < C.length; i += 3) { const k = C[i] / was.r; if (Math.abs(C[i + 1] / was.g - k) + Math.abs(C[i + 2] / was.b - k) < 0.02) C.set([q.r * k, q.g * k, q.b * k], i); } }
  return [out.applyMatrix4(new THREE.Matrix4().set(c, 0, s, x - hx * c, 0, 1, 0, dy, -s, 0, c, z + hx * s, 0, 0, 0, 1))];
}
export const figuresReady = () => crew;
