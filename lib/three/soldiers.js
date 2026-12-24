// Soldiers: ryc-regatta's posed figure (tools/figures/bake.mjs) in the uniform of each army, with helmets, packs and weapons made here.
import * as THREE from 'three';
import { solid, box, tube, join, DARK, STEEL, WOOD } from './build.js';

const DRESS = { // jacket, trousers, boots, helmet, pack
  SU: { summer: ['#8a7d52', '#7c7049', '#2e2620', '#4c5636', '#6f6540'], snow: ['#d9dde0', '#cfd4d8', '#3b342e', '#4c5636', '#6f6540'] },
  US: { summer: ['#8b7f5b', '#6a5e41', '#6b4a2e', '#4d5233', '#77704e'], snow: ['#5d5a41', '#5a5038', '#3d3026', '#4d5233', '#6d674a'] },
  DE: { summer: ['#69715c', '#666a61', '#26221f', '#4d5548', '#5d5a45'], snow: ['#6f746e', '#62665f', '#26221f', '#d5dade', '#5d5a45'] },
};
const b64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
export async function loadFigures(url = './models/figures.json') {
  const F = await (await fetch(url)).json();
  for (const L of Object.values(F.levels)) {
    L.index = new Uint16Array(b64(L.index).buffer); L.region = b64(L.region); L.shade = b64(L.shade);
    for (const p of Object.values(L.poses)) { p.p = new Int16Array(b64(p.p).buffer); p.n = new Int8Array(b64(p.n).buffer); }
  }
  return F;
}
function helmet(nat, col) {
  const prof = nat === 'DE' ? [[0, 0.155], [0.06, 0.15], [0.105, 0.115], [0.126, 0.06], [0.13, 0.005], [0.155, -0.035]] : nat === 'US' ? [[0, 0.165], [0.06, 0.155], [0.105, 0.12], [0.128, 0.06], [0.133, 0.0], [0.15, -0.015]] : [[0, 0.16], [0.06, 0.15], [0.103, 0.115], [0.124, 0.06], [0.13, 0.0], [0.146, -0.022]];
  const g = solid(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)).reverse(), 18).scale(1.12, 1, 0.98), col, true), P = g.attributes.position;
  if (nat === 'DE') for (let i = 0; i < P.count; i++) if (P.getY(i) < 0.01 && P.getX(i) < 0.03) P.setY(i, P.getY(i) - 0.045); // the skirt over ears and neck
  return g.translate(0.005, 0.715, 0);
}
// weapons lie along x with the grip at 0
const rifle = (nat) => [box(0.36, 0.1, 0.045, -0.19, -0.03, 0, WOOD, 0.16), box(0.52, 0.055, 0.045, 0.22, 0.03, 0, WOOD), tube('x', 0.013, 0.32, 0.62, 0.045, 0, DARK, 0.011, 6), box(0.16, 0.05, 0.035, 0.05, 0.065, 0, STEEL), ...(nat === 'SU' ? [box(0.3, 0.012, 0.012, 0.9, 0.045, 0, STEEL)] : [])];
const smg = (nat) => [box(0.28, 0.09, 0.04, -0.2, -0.02, 0, nat === 'DE' ? DARK : WOOD, 0.14), box(0.24, 0.06, 0.05, 0.08, 0.03, 0, DARK), tube('x', 0.02, 0.26, 0.32, 0.035, 0, DARK, 0.02, 7), nat === 'SU' ? tube('z', 0.075, 0.05, 0.14, -0.05, 0, DARK, 0.075, 12) : box(0.04, 0.22, 0.03, 0.14, -0.1, 0, DARK)];
const mgun = () => [box(0.32, 0.1, 0.05, -0.22, 0, 0, DARK), box(0.42, 0.09, 0.07, 0.14, 0.03, 0, STEEL), tube('x', 0.032, 0.55, 0.6, 0.04, 0, DARK, 0.03, 8), box(0.02, 0.32, 0.02, 0.72, -0.1, 0.09, DARK), box(0.02, 0.32, 0.02, 0.72, -0.1, -0.09, DARK), box(0.05, 0.1, 0.2, 0.12, -0.04, -0.14, '#8a7434')];

const cache = {};
export function soldier(F, nat, season, pose, level = 'far', arm = 'rifle') {
  const id = [nat, season === 'snow' ? 'snow' : 'summer', pose, level, arm].join(); if (cache[id]) return cache[id];
  const L = F.levels[level], G = L.poses[pose], M = F.poses[pose], [jacket, trousers, boots, metal, pack] = DRESS[nat][season === 'snow' ? 'snow' : 'summer'], n = L.n;
  const tone = { jacket, trousers, cap: metal, boot: boots, sole: '#1d1a17', hand: '#b98c6c', skin: '#c39a78', lens: '#c39a78', dark: '#3a332c', tape: boots, accent: jacket }, cols = F.regions.map((r) => new THREE.Color(tone[r]));
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3), mid = [0, 0, 0]; let m = 0;
  for (let i = 0; i < n; i++) {
    for (let k = 0; k < 3; k++) { P[i * 3 + k] = G.p[i * 3 + k] / 10000; N[i * 3 + k] = G.n[i * 3 + k] / 127; }
    const c = cols[L.region[i]], s = L.shade[i] / 127.5; C.set([c.r * s, c.g * s, c.b * s], i * 3); if (F.regions[L.region[i]] === 'jacket') { m++; for (let k = 0; k < 3; k++) mid[k] += P[i * 3 + k]; }
  }
  const body = new THREE.BufferGeometry(); body.setAttribute('position', new THREE.BufferAttribute(P, 3)); body.setAttribute('normal', new THREE.BufferAttribute(N, 3)); body.setAttribute('color', new THREE.BufferAttribute(C, 3)); body.setIndex(new THREE.BufferAttribute(L.index, 1));
  const flat = body.toNonIndexed(); flat.setAttribute('paint', new THREE.BufferAttribute(new Float32Array(flat.attributes.position.count), 1));
  const kit = [helmet(nat, metal).applyMatrix4(new THREE.Matrix4().fromArray(M.head))], [x, y, z] = mid.map((v) => v / m);
  kit.push(...(pose === 'prone' ? [box(0.3, 0.12, 0.28, x - 0.05, y + 0.17, z, pack)] : [box(0.13, 0.32, 0.28, x - 0.19, y + 0.03, z, pack), box(0.09, 0.15, 0.13, x - 0.14, y - 0.24, z + 0.13, pack)]));
  if (!M.empty) {
    const a = new THREE.Vector3(...M.grip), d = new THREE.Vector3(...M.fore).sub(a).normalize(), q = new THREE.Matrix4().compose(a, new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), d), new THREE.Vector3(1, 1, 1));
    for (const g of arm === 'smg' ? smg(nat) : arm === 'mg' ? mgun() : rifle(nat)) kit.push(g.applyMatrix4(q));
  }
  return (cache[id] = join([flat, ...kit]));
}
