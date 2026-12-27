// Soldiers: ryc-regatta's posed figure (tools/figures/bake.mjs) in the uniform of each army, with helmets, packs and weapons made here.
import * as THREE from 'three';
import { solid, box, tube, join, lod, DARK, STEEL, WOOD } from './build.js';

const DRESS = { // jacket, trousers, boots, helmet, pack
  SU: { summer: ['#8a7d52', '#7c7049', '#2e2620', '#4c5636', '#6f6540'], snow: ['#d9dde0', '#cfd4d8', '#3b342e', '#4c5636', '#6f6540'] },
  US: { summer: ['#8b7f5b', '#6a5e41', '#6b4a2e', '#4d5233', '#77704e'], snow: ['#5d5a41', '#5a5038', '#3d3026', '#4d5233', '#6d674a'] },
  DE: { summer: ['#69715c', '#666a61', '#26221f', '#4d5548', '#5d5a45'], snow: ['#6f746e', '#62665f', '#26221f', '#d5dade', '#5d5a45'] },
  PL: { summer: ['#8f8a5c', '#878255', '#2e2620', '#5b6040', '#6f6540'], snow: ['#8f8a5c', '#878255', '#2e2620', '#5b6040', '#6f6540'] },
  FR: { summer: ['#94815a', '#8a7850', '#4a3524', '#5e6148', '#7d7150'], snow: ['#7d7357', '#756a4d', '#4a3524', '#5e6148', '#7d7150'] },
  GB: { summer: ['#7f7049', '#786a44', '#2b2622', '#5b5b3c', '#9a8c62'], snow: ['#6d6246', '#695d40', '#2b2622', '#5b5b3c', '#9a8c62'], desert: ['#b09a6c', '#a8936a', '#3a2f26', '#a8946a', '#a89a70'] },
  IT: { summer: ['#7d8066', '#767a62', '#2e2620', '#5f6448', '#75704f'], desert: ['#ab9568', '#a38e63', '#4a3a2a', '#a08c62', '#8a7f5a'] },
  RD: { summer: ['#6f7048', '#786a44', '#2b2622', '#59603c', '#8d8258'], desert: ['#94865a', '#a8936a', '#3a2f26', '#8f845a', '#a08f68'] }, // British airborne: smock and rimless helmet
  FJ: { summer: ['#6d7658', '#6a6d62', '#26221f', '#5b6350', '#5d5a45'], desert: ['#a4906a', '#8d8262', '#2b2622', '#98875f', '#7d7350'] }, // paratroopers: smock and rimless helmet
  FI: { summer: ['#7b7f7c', '#747874', '#2a241f', '#5a615a', '#6b6a58'], snow: ['#e1e4e6', '#d9dde0', '#2f2a25', '#d5dade', '#8c8a7a'] },
  VS: { summer: ['#5c5348', '#4a4844', '#2b2521', '#4d5548', '#5d5a45'] }, // the Volkssturm came in their own coats
};
DRESS.DE.desert = ['#a2946a', '#998b63', '#4a3a2a', '#98875f', '#857a56'];
const KIN = { RD: 'GB', FJ: 'DE', VS: 'DE', FI: 'DE' }, dressOf = (nat, season) => DRESS[nat][season] || DRESS[nat].summer; // KIN: whose belts, boots and weapons they have
const WEB = { SU: { belt: '#54402a', strap: '#5f5638', leg: '#1f1a16', high: true }, US: { belt: '#8d8358', strap: '#857b52', leg: '#8a8260' }, DE: { belt: '#1f1c19', strap: '#1f1c19', leg: '#1e1a17', high: true }, PL: { belt: '#5b4029', strap: '#5b4029', leg: '#7a7550' }, FR: { belt: '#6b4a2c', strap: '#6b4a2c', leg: '#80704a', high: true }, IT: { belt: '#6d6a48', strap: '#6d6a48', leg: '#6f6a50' }, GB: { belt: '#a3966a', strap: '#a3966a', leg: '#a3966a' } }; // belt, straps, and jackboots or canvas leggings
const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
// the number in the name goes up when the format changes, so that a browser never pairs an old file with new code
let crew = null; // the figures, once loaded, for the crews that ride in the models
export async function loadFigures(url = './models/figures-2.json') { return useFigures(await (await fetch(url)).json()); }
export function useFigures(F) {
  for (const L of Object.values(F.levels)) {
    L.rest = new Int16Array(b64(L.rest).buffer); L.index = new Uint16Array(b64(L.index).buffer); L.region = b64(L.region); L.shade = b64(L.shade);
    for (const p of Object.values(L.poses)) { p.p = new Int16Array(b64(p.p).buffer); p.n = new Int8Array(b64(p.n).buffer); }
  }
  return (crew = F);
}
// the part of a figure that lies inside some half spaces of the unposed body, lifted off by so much: a belt, a strap, a boot
function wrap(F, L, G, parts, cuts, lift, col) {
  const out = [], nor = [], R = L.rest, ok = new Set(parts.map((p) => F.regions.indexOf(p)));
  const get = (i) => { const v = []; for (let k = 0; k < 3; k++) v.push(R[i * 3 + k] / 10000); for (let k = 0; k < 3; k++) v.push(G.p[i * 3 + k] / 10000); for (let k = 0; k < 3; k++) v.push(G.n[i * 3 + k] / 127); return v; };
  for (let t = 0; t < L.index.length; t += 3) {
    if (!ok.has(L.region[L.index[t]])) continue; let poly = [get(L.index[t]), get(L.index[t + 1]), get(L.index[t + 2])];
    for (const f of cuts) { const next = []; for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], u = f(...a), v = f(...b); if (u >= 0) next.push(a); if (u * v < 0) { const k = u / (u - v); next.push(a.map((q, j) => q + (b[j] - q) * k)); } } poly = next; if (poly.length < 3) break; }
    for (let i = 1; i < poly.length - 1; i++) for (const v of [poly[0], poly[i], poly[i + 1]]) { out.push(v[3] + v[6] * lift, v[4] + v[7] * lift, v[5] + v[8] * lift); nor.push(v[6], v[7], v[8]); }
  }
  if (!out.length) return null; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(out, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); return cloth(solid(g, col, true));
}
const cloth = (g) => { g.attributes.paint.array.fill(8); return g; };
// where a point of the unposed coat has gone, and which way it faces there: a frame to hang a pouch or a bottle on
function spot(F, L, G, x, y, z) {
  const R = L.rest, near = (a, b, c) => { let best = 9, at = 0; for (let i = 0; i < L.n; i++) { const r = F.regions[L.region[i]]; if (r !== 'jacket' && r !== 'accent') continue; const d = (R[i * 3] / 10000 - a) ** 2 + (R[i * 3 + 1] / 10000 - b) ** 2 + (R[i * 3 + 2] / 10000 - c) ** 2; if (d < best) { best = d; at = i; } } return at; };
  const i = near(x, y, z), j = near(x, y + 0.16, z), v = (a, q, s) => new THREE.Vector3(a[q * 3], a[q * 3 + 1], a[q * 3 + 2]).divideScalar(s), out = v(G.n, i, 127).normalize(), up = v(G.p, j, 10000).sub(v(G.p, i, 10000)); up.addScaledVector(out, -up.dot(out)).normalize();
  return new THREE.Matrix4().makeBasis(out, up, new THREE.Vector3().crossVectors(out, up)).setPosition(v(G.p, i, 10000));
}
const band = (lo, hi) => [(x, y) => y - lo, (x, y) => hi - y];
function webbing(F, L, G, nat, pose, pack) {
  const W = WEB[nat], kit = [], torso = ['jacket', 'accent', 'tape'], on = (x, y, z, ...g) => { const m = spot(F, L, G, x, y, z); for (const q of g) kit.push(cloth(q.applyMatrix4(m))); };
  kit.push(wrap(F, L, G, torso, [...band(0.085, 0.13), (x, y, z) => 0.17 - Math.abs(z)], 0.012, W.belt));
  for (const s of [-1, 1]) kit.push(wrap(F, L, G, torso, [(x, y) => y - 0.13, (x, y, z) => 0.018 - Math.abs(z * s - 0.075 - Math.max(0, y - 0.13) * 0.09), (x, y) => 0.6 - y], 0.01, W.strap));
  kit.push(wrap(F, L, G, ['trousers', 'boot', 'tape'], [(x, y) => (W.high ? -0.5 : -0.56) - y, (x, y) => y + 0.86], W.high ? 0.012 : 0.008, W.leg));
  kit.push(wrap(F, L, G, ['skin'], [(x) => x - 0.028, (x) => 0.044 - x, (x, y) => y - 0.57, (x, y) => 0.72 - y], 0.004, '#4d3f2c')); // chin strap
  // pouches either side of the buckle, a bottle and a bag behind
  const pouch = nat === 'DE' ? '#24201c' : W.belt; for (const s of [-1, 1]) for (const k of nat === 'SU' ? [0.09] : [0.055, 0.105, 0.145]) on(0.11, 0.1, s * k, box(0.045, nat === 'SU' ? 0.09 : 0.075, nat === 'SU' ? 0.1 : 0.044, 0.03, -0.012, 0, pouch), box(0.012, 0.03, nat === 'SU' ? 0.1 : 0.044, 0.056, 0.012, 0, pouch));
  on(0.13, 0.108, 0, box(0.008, 0.045, 0.055, 0.016, 0, 0, '#7e7a6c'));
  if (pose !== 'sit' && pose !== 'prone') { on(-0.09, 0.05, 0.13, tube('y', 0.055, 0.17, 0.05, -0.05, 0, nat === 'DE' ? '#5b4a35' : '#6a6846', 0.05, 9), tube('y', 0.022, 0.04, 0.05, 0.05, 0, DARK, 0.02, 7)); on(-0.09, 0.02, -0.12, box(0.07, 0.2, 0.2, 0.04, -0.06, 0, pack), box(0.012, 0.09, 0.205, 0.08, 0.0, 0, pack)); }
  return kit;
}
function helmet(nat, col) {
  const prof = nat === 'FJ' || nat === 'RD' ? [[0, 0.158], [0.06, 0.151], [0.104, 0.118], [0.127, 0.06], [0.134, 0.0], [0.139, -0.03]] : nat === 'IT' ? [[0, 0.17], [0.06, 0.158], [0.102, 0.12], [0.125, 0.06], [0.134, 0.0], [0.15, -0.035]] : nat === 'DE' || nat === 'VS' ? [[0, 0.155], [0.06, 0.15], [0.105, 0.115], [0.126, 0.06], [0.13, 0.005], [0.155, -0.035]] : nat === 'US' ? [[0, 0.165], [0.06, 0.155], [0.105, 0.12], [0.128, 0.06], [0.133, 0.0], [0.15, -0.015]] : nat === 'GB' ? [[0, 0.15], [0.06, 0.143], [0.105, 0.112], [0.128, 0.072], [0.17, 0.045], [0.205, 0.03]] : [[0, 0.16], [0.06, 0.15], [0.103, 0.115], [0.124, 0.06], [0.13, 0.0], [0.146, -0.022]];
  const g = solid(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)).reverse(), 18).scale(1.12, 1, 0.98), col, true), P = g.attributes.position;
  if (nat === 'DE' || nat === 'VS') for (let i = 0; i < P.count; i++) if (P.getY(i) < 0.01 && P.getX(i) < 0.03) P.setY(i, P.getY(i) - 0.045); // the skirt over ears and neck
  if (nat === 'FR') return join([g, box(0.2, 0.035, 0.022, -0.01, 0.158, 0, col), box(0.012, 0.05, 0.045, 0.138, 0.055, 0, '#8d865f')]).translate(0.005, 0.715, 0); // the crest and badge
  return g.translate(0.005, 0.715, 0);
}
// weapons lie along x with the grip at 0
const rifle = (nat) => [box(0.36, 0.1, 0.045, -0.19, -0.03, 0, WOOD, 0.16), box(0.52, 0.055, 0.045, 0.22, 0.03, 0, WOOD), tube('x', 0.013, 0.32, 0.62, 0.045, 0, DARK, 0.011, 6), box(0.16, 0.05, 0.035, 0.05, 0.065, 0, STEEL), ...(nat === 'SU' ? [box(0.3, 0.012, 0.012, 0.9, 0.045, 0, STEEL)] : [])];
const smg = (nat) => [box(0.28, 0.09, 0.04, -0.2, -0.02, 0, nat === 'DE' ? DARK : WOOD, 0.14), box(0.24, 0.06, 0.05, 0.08, 0.03, 0, DARK), tube('x', 0.02, 0.26, 0.32, 0.035, 0, DARK, 0.02, 7), nat === 'SU' ? tube('z', 0.075, 0.05, 0.14, -0.05, 0, DARK, 0.075, 12) : box(0.04, 0.22, 0.03, 0.14, -0.1, 0, DARK)];
const mgun = () => [box(0.32, 0.1, 0.05, -0.22, 0, 0, DARK), box(0.42, 0.09, 0.07, 0.14, 0.03, 0, STEEL), tube('x', 0.032, 0.55, 0.6, 0.04, 0, DARK, 0.03, 8), box(0.02, 0.32, 0.02, 0.72, -0.1, 0.09, DARK), box(0.02, 0.32, 0.02, 0.72, -0.1, -0.09, DARK), box(0.05, 0.1, 0.2, 0.12, -0.04, -0.14, '#8a7434')];

const cache = {};
// level: 'near' and 'far' as baked; 'mid' is the lighter body in full kit, for passengers
export function soldier(F, who, season, pose, level = 'far', arm = 'rifle', load = true) {
  const nat = KIN[who] || who, id = [who, season === 'snow' || season === 'desert' ? season : 'summer', pose, level, arm, load].join(); if (cache[id]) return cache[id];
  const L = F.levels[level === 'mid' ? 'far' : level], G = L.poses[pose], M = F.poses[pose], [jacket, trousers, boots, metal, pack] = dressOf(who, season), n = L.n;
  const tone = { jacket, trousers, cap: metal, boot: boots, sole: '#1d1a17', hand: '#b98c6c', skin: '#c39a78', lens: '#c39a78', dark: '#3a332c', tape: jacket, accent: jacket }, cols = F.regions.map((r) => new THREE.Color(tone[r]));
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3), mid = [0, 0, 0]; let m = 0;
  for (let i = 0; i < n; i++) {
    for (let k = 0; k < 3; k++) { P[i * 3 + k] = G.p[i * 3 + k] / 10000; N[i * 3 + k] = G.n[i * 3 + k] / 127; }
    const c = cols[L.region[i]], s = L.shade[i] / 127.5; C.set([c.r * s, c.g * s, c.b * s], i * 3); if (F.regions[L.region[i]] === 'jacket') { m++; for (let k = 0; k < 3; k++) mid[k] += P[i * 3 + k]; }
  }
  const body = new THREE.BufferGeometry(); body.setAttribute('position', new THREE.BufferAttribute(P, 3)); body.setAttribute('normal', new THREE.BufferAttribute(N, 3)); body.setAttribute('color', new THREE.BufferAttribute(C, 3)); body.setIndex(new THREE.BufferAttribute(L.index, 1));
  const flat = body.toNonIndexed(); flat.setAttribute('paint', new THREE.BufferAttribute(new Float32Array(flat.attributes.position.count).fill(8), 1));
  const kit = [helmet(who, metal).applyMatrix4(new THREE.Matrix4().fromArray(M.head))], [x, y, z] = mid.map((v) => v / m);
  if (level !== 'far') { kit.push(...webbing(F, L, G, nat, pose, pack)); const back = spot(F, L, G, -0.14, 0.36, 0), bag = [cloth(box(0.12, 0.3, 0.27, 0.07, 0, 0, pack)), cloth(box(0.02, 0.13, 0.275, 0.135, 0.09, 0, pack)), cloth(tube('z', 0.055, 0.34, 0.07, 0.185, 0, nat === 'DE' ? '#5b6150' : '#6d6748', 0.055, 9)), ...[-0.08, 0.08].map((z) => box(0.006, 0.34, 0.02, 0.148, 0.02, z, '#3f3524'))]; if (load) kit.push(...bag.map((g) => g.applyMatrix4(back))); }
  else if (load) kit.push(...(pose === 'prone' ? [box(0.3, 0.12, 0.28, x - 0.05, y + 0.17, z, pack)] : [box(0.13, 0.32, 0.28, x - 0.19, y + 0.03, z, pack), box(0.09, 0.15, 0.13, x - 0.14, y - 0.24, z + 0.13, pack)]));
  if (!M.empty && arm !== 'none') {
    const a = new THREE.Vector3(...M.grip), d = new THREE.Vector3(...M.fore).sub(a).normalize(), q = new THREE.Matrix4().compose(a, new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), d), new THREE.Vector3(1, 1, 1));
    for (const g of arm === 'smg' ? smg(nat) : arm === 'mg' ? mgun() : rifle(nat)) kit.push(g.applyMatrix4(q));
  }
  return (cache[id] = join([flat, ...kit]));
}
// a man of a vehicle's crew, his head at x, y, z. What lies below 'rim' is hidden by the vehicle and left out. From far off,
// and before the figures have loaded, a few plain shapes do.
const HEAD = { sit: [0.07, 1.25], wait: [0.02, 1.6], serve: [0.1, 1.57], crew: [0.2, 1.17], stand: [0.05, 1.57] };
export function man(nat, x, y, z, { pose = 'sit', yaw = 0, rim = -9, arm = 'none', load = false, level = 'near', coat = null } = {}) {
  const c = Math.cos(yaw), s = Math.sin(yaw), [hx, hy] = HEAD[pose], [jacket, , , tin] = DRESS[nat].summer;
  if (!crew || lod.far) return [solid(new THREE.SphereGeometry(0.15, 8, 5).scale(1.1, 0.85, 1).translate(x, y + 0.06, z), tin, true), solid(new THREE.SphereGeometry(0.1, 6, 4).translate(x + 0.02 * c, y - 0.05, z - 0.02 * s), '#a9836a', true), solid(new THREE.CylinderGeometry(0.17, 0.24, 0.5, 7).translate(x, y - 0.38, z), coat || jacket, true)].map(cloth);
  const g = soldier(crew, nat, 'summer', pose, level, arm, load), A = ['position', 'normal', 'color', 'paint'].map((k) => [k, g.attributes[k].array, g.attributes[k].itemSize]), P = A[0][1], keep = [], dy = y - hy;
  for (let i = 0; i < P.length; i += 9) if (Math.max(P[i + 1], P[i + 4], P[i + 7]) + dy > rim) keep.push(i / 9);
  const out = new THREE.BufferGeometry(), was = coat && new THREE.Color(jacket), q = coat && new THREE.Color(coat);
  for (const [k, a, n] of A) { const b = new Float32Array(keep.length * n * 3); keep.forEach((t, j) => b.set(a.subarray(t * n * 3, (t + 1) * n * 3), j * n * 3)); out.setAttribute(k, new THREE.BufferAttribute(b, n)); }
  if (coat) { const C = out.attributes.color.array; for (let i = 0; i < C.length; i += 3) { const k = C[i] / was.r; if (Math.abs(C[i + 1] / was.g - k) + Math.abs(C[i + 2] / was.b - k) < 0.02) C.set([q.r * k, q.g * k, q.b * k], i); } }
  return [out.applyMatrix4(new THREE.Matrix4().set(c, 0, s, x - hx * c, 0, 1, 0, dy, -s, 0, c, z + hx * s, 0, 0, 0, 1))];
}
export const figuresReady = () => crew;
