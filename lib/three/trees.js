// Trees, bushes and reeds. A tree is a trunk with limbs, and on them many small cards that each show a spray of leaves, a bough or a
// tuft of needles. Every kind is built twice: 'near' for looking closely, 'far' with a few larger cards for the rest of the map.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { solid } from './build.js';

const rng = (seed) => { let s = seed >>> 0 || 1; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
const V = (x, y, z) => new THREE.Vector3(x, y, z), mix = THREE.MathUtils.lerp, step = THREE.MathUtils.smoothstep, UP = V(0, 1, 0);

// ---- one picture of eight parts, almost grey: each tree gives it its colour
const CELL = 256, COLS = 4, ROWS = 2, W = CELL * COLS, H = CELL * ROWS;
const LEAVES = 0, SMALL = 1, BOUGH = 2, TUFT = 3, TWIGS = 4, BARK = 5, FROND = 6, REED = 7;
let sheet = null;
export function leaves() {
  if (sheet) return sheet; const D = new Uint8Array(W * H * 4), R = rng(7); let cell = 0;
  const put = (x, y, v, warm = 0) => { x = Math.round(x); y = Math.round(y); if (x < 3 || y < 3 || x > CELL - 4 || y > CELL - 4) return; const o = (((cell >> 2) * CELL + y) * W + (cell % 4) * CELL + x) * 4, q = (k) => Math.max(0, Math.min(255, v * k)); D[o] = q(1 + warm); D[o + 1] = q(1); D[o + 2] = q(1 - warm * 1.4); D[o + 3] = 255; };
  // a leaf from its stalk outwards, one half lit
  const leaf = (x, y, a, l, w, v, warm) => { const c = Math.cos(a), s = Math.sin(a); for (let i = 0; i <= l; i += 0.7) { const e = w * Math.sin(Math.PI * (i / l) ** 0.8); for (let j = -e; j <= e; j += 0.7) put(x + i * c - j * s, y + i * s + j * c, v * (Math.abs(j) < 0.6 ? 1.1 : j > 0 ? 1.03 : 0.84), warm); } };
  const line = (x0, y0, x1, y1, w, v, warm = 0) => { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 1.5); for (let i = 0; i <= n; i++) for (let k = -w; k <= w; k += 0.7) for (let q = -w; q <= w; q += 0.7) put(x0 + (x1 - x0) * i / n + k, y0 + (y1 - y0) * i / n + q, v, warm); };
  // the clear parts have the colour of leaves, so that no dark rim shows when the picture is made smaller
  for (let i = 0; i < W * H; i++) D.set([150, 150, 145, 0], i * 4);
  // a branch from the bottom to the top with leafy twigs to both sides, the upper leaves lighter; ragged at its edge
  const branch = (twigs, reach, l, w) => { const all = []; for (let i = 0; i < twigs; i++) { const f = i / twigs, x = 128 + Math.sin(f * 5) * 9, y = 14 + f * 205, a = (i % 2 ? 0.95 : Math.PI - 0.95) + (R() - 0.5) * 0.5, far = reach * Math.sin(Math.PI * Math.min(1, 0.2 + f * 0.86)) ** 0.7 * (0.62 + 0.5 * R()) + 14, x1 = x + Math.cos(a) * far, y1 = y + Math.sin(a) * far * 0.75; line(x, y, x1, y1, 0.8, 72, 0.1); for (let t = 0.12; t <= 1.02; t += l * 0.4 / far) for (const s of [-1, 1]) all.push([x + (x1 - x) * t, y + (y1 - y) * t, a + s * (0.5 + R() * 0.7), l * (0.75 + R() * 0.5), w * (0.8 + R() * 0.4), 92 + 80 * R(), (R() - 0.4) * 0.2]); } line(128, 6, 128, 200, 1.6, 78, 0.1); all.sort((p, q) => p[5] - q[5]); for (const q of all) leaf(...q); };
  cell = LEAVES; branch(22, 112, 12, 5.4);
  cell = SMALL; branch(24, 94, 8.5, 3.6);
  // a fir bough: needles on side shoots that point to the tip
  cell = BOUGH; { const shoot = (x0, y0, x1, y1, l, v) => { const d = Math.hypot(x1 - x0, y1 - y0), a = Math.atan2(y1 - y0, x1 - x0); line(x0, y0, x1, y1, 0.7, v * 0.6, 0.15); for (let t = 0; t <= 1.03; t += 2.3 / d) for (const s of [-1, 1]) { const q = a + s * (0.75 + R() * 0.35), n = l * (0.75 + R() * 0.5) * Math.min(1, 1.35 - t * 0.8); line(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, x0 + (x1 - x0) * t + Math.cos(q) * n, y0 + (y1 - y0) * t + Math.sin(q) * n, 0.35, v * (s > 0 ? 1 : 0.84) + R() * 55); } };
    for (let i = 0, y = 12; y < 226; y += 10.5, i++) for (const s of [-1, 1]) { const far = (1 - y / 262) ** 0.8 * 112 * (0.66 + 0.5 * R()) + 6, a = Math.PI / 2 - s * (0.95 + 0.2 * R()), v = 92 + R() * 55, x1 = 128 + Math.cos(a) * far, y1 = y + Math.sin(a) * far; shoot(128, y, x1, y1, 9, v); if (far > 45) for (const t of [0.4, 0.68]) for (const e of [-1, 1]) shoot(128 + (x1 - 128) * t, y + (y1 - y) * t, 128 + (x1 - 128) * t + Math.cos(a + e * 0.6) * far * 0.3, y + (y1 - y) * t + Math.sin(a + e * 0.6) * far * 0.3, 7, v); } shoot(128, 4, 128, 244, 10, 100); }
  // pine needles, in brushes at the ends of twigs
  cell = TUFT; for (let i = 0; i < 46; i++) { const a = R() * 6.283, d = Math.sqrt(R()) * 86, x = 128 + Math.cos(a) * d, y = 128 + Math.sin(a) * d, v = 85 + 60 * (i / 46); line(128 + (x - 128) * 0.3, 128 + (y - 128) * 0.3, x, y, 0.8, 62, 0.15); for (let k = 0; k < 30; k++) { const q = a + (R() - 0.5) * 3.6, l = 15 + R() * 17; line(x, y, x + Math.cos(q) * l, y + Math.sin(q) * l, 0.45, v + R() * 75); } }
  cell = TWIGS; { const twig = (x, y, a, l, w) => { const x1 = x + Math.cos(a) * l, y1 = y + Math.sin(a) * l; line(x, y, x1, y1, w, 120 + R() * 70); if (l > 13) for (const s of [-1, 1, 0]) if (s || R() < 0.75) twig(x + (x1 - x) * (s ? 0.5 + R() * 0.45 : 1), y + (y1 - y) * (s ? 0.5 + R() * 0.45 : 1), a + s * (0.35 + R() * 0.4), l * (0.6 + R() * 0.18), Math.max(0.3, w * 0.62)); }; twig(128, 4, Math.PI / 2, 88, 1.8); }
  cell = BARK; for (let y = 0; y < CELL; y++) for (let x = 0; x < CELL; x++) { const o = ((CELL + y) * W + (cell % 4) * CELL + x) * 4, v = 190 + 60 * Math.sin(x * 0.4 + Math.sin(y * 0.05) * 3) * R(); D.set([v, v, v, 255], o); }
  cell = FROND; for (let y = 6; y < 248; y += 2.6) { const far = Math.sin(Math.PI * Math.min(1, 0.12 + y / 262)) ** 0.6 * 62; for (const s of [-1, 1]) line(128, y, 128 + s * far * (0.9 + 0.2 * R()), y + far * 0.75, 0.9, 110 + R() * 95); } line(128, 4, 128, 250, 1.8, 165, 0.1);
  cell = REED; for (let i = 0; i < 105; i++) { const x = 20 + R() * 216, l = 110 + R() * 125, lean = (R() - 0.5) * 50, v = 95 + R() * 115; for (let t = 0; t < 1; t += 0.02) line(x + lean * t * t, 4 + l * t, x + lean * (t + 0.02) ** 2, 4 + l * (t + 0.02), 1.9 * (1 - t * 0.8), v * (0.7 + 0.4 * t), 0.08); }
  const t = sheet = new THREE.DataTexture(D, W, H, THREE.RGBAFormat); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 4; t.needsUpdate = true;
  return t;
}
// Thin parts fade from a picture as it gets smaller, and crowns with them: this makes up for it. For the fragment shader, after the map is read.
export const THICKEN = `{ vec2 q = vMapUv * vec2(${W}.0, ${H}.0), a = dFdx(q), b = dFdy(q); diffuseColor.a *= 1.0 + (vMapUv.y > 0.5 && vMapUv.x < 0.25 ? 0.1 : 0.27) * clamp(0.5 * log2(max(dot(a, a), dot(b, b)) + 1e-6), 0.0, 5.0); }`;

// ---- building
const pack = (o) => { const g = new THREE.BufferGeometry(); for (const [k, a, n] of [['position', o.P, 3], ['normal', o.N, 3], ['color', o.C, 3], ['uv', o.U, 2]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); return g; };
function limb(r0, r1, a, b, col, seg) {
  const d = b.clone().sub(a), l = d.length(), q = solid(new THREE.CylinderGeometry(r1, r0, l, seg, 1, true).translate(0, l / 2, 0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP, d.normalize())).translate(a.x, a.y, a.z), col, true);
  q.deleteAttribute('paint'); q.setAttribute('uv', new THREE.Float32BufferAttribute(Array.from({ length: q.attributes.position.count }, (_, i) => [(BARK % 4 + 0.3 + (i % 3) * 0.2) / COLS, ((BARK >> 2) + 0.3 + (i % 2) * 0.4) / ROWS]).flat(), 2)); return q;
}
// a card with its middle (or, with foot, its lower end) at c, spanned by u and v. bend: which way light falls on it at a point
function card(o, cell, c, u, v, bend, shade, foot = false) {
  const q = [[-1, foot ? 0 : -1], [1, foot ? 0 : -1], [1, 1], [-1, 1]].map(([a, b]) => c.clone().addScaledVector(u, a).addScaledVector(v, b * (foot ? 2 : 1)));
  for (const i of [0, 1, 2, 0, 2, 3]) { const p = q[i], n = bend(p), s = shade(p); o.P.push(p.x, p.y, p.z); o.N.push(n.x, n.y, n.z); o.C.push(...(Array.isArray(s) ? s : [s, s, s])); o.U.push((cell % 4 + (i === 0 || i === 3 ? 0.012 : 0.988)) / COLS, ((cell >> 2) + (i < 2 ? 0.012 : 0.988)) / ROWS); }
}

// what each kind looks like, in metres. lumps: how many masses of leaves; low: where the crown begins, as a part of the height
const BROAD = {
  oak: { h: 11, w: 5, low: 0.2, lumps: 11, size: 2.3, cell: LEAVES, bark: '#8d7d6b', stem: 0.42 },
  birch: { h: 12.5, w: 2.7, low: 0.26, lumps: 9, size: 1.5, cell: SMALL, bark: '#e6e2d8', stem: 0.2 },
  poplar: { h: 16, w: 1.7, low: 0.1, lumps: 10, size: 1.45, cell: SMALL, bark: '#a29682', stem: 0.3 },
  olive: { h: 5.6, w: 3.2, low: 0.32, lumps: 7, size: 1.5, cell: SMALL, bark: '#998d7c', stem: 0.34 },
  cypress: { h: 12, w: 1.15, low: 0.04, lumps: 9, size: 1.1, cell: SMALL, bark: '#8d7d6b', stem: 0.2 },
  shrub: { h: 2.6, w: 2.1, low: -0.22, lumps: 6, size: 1.15, cell: LEAVES, bark: '#8d7d6b', stem: 0 },
};
function broad(o, parts, K, R, far, bare) {
  const { h, w, low } = K, y0 = h * low, mid = V(0, (y0 + h) / 2, 0), ry = (h - y0) / 2, slim = ry / w > 1.8, top = V((R() - 0.5) * 0.5, h * 0.8, (R() - 0.5) * 0.5), seg = far ? 3 : 6;
  if (K.stem) { const knee = V(top.x * 0.4, h * 0.42, top.z * 0.4 + 0.1); parts.push(limb(K.stem, K.stem * 0.66, V(0, -0.3, 0), knee, K.bark, seg)); if (!far) parts.push(limb(K.stem * 0.66, 0.05, knee, top, K.bark, 5)); }
  for (let i = 0; i < K.lumps; i++) {
    const f = (i + 0.5) / K.lumps, up = 1 - 1.86 * f, a = i * 2.39996 + R() * 0.7, ring = Math.sqrt(Math.max(0, 1 - up * up)) * (up < 0 ? 0.94 : 0.86), out = 0.66 + 0.24 * R(); // round the outside of an egg, from the top down
    const c = V(Math.cos(a) * ring * w * out * 0.8, mid.y + up * ry * 0.76 + (R() - 0.5) * 0.7, Math.sin(a) * ring * w * out * 0.8), r = K.size * (0.8 + 0.4 * R()) * (slim ? 0.72 + 0.42 * Math.sin(Math.PI * Math.min(1, f + 0.12)) : 1), root = V(0, Math.min(h * 0.7, Math.max(y0 * 0.95, c.y - ring * w * 0.65)), 0);
    if (K.stem && !slim && (!far || bare) && ring > 0.3) parts.push(limb(K.stem * 0.36, 0.05, root, c, K.bark, 3));
    if (bare) { const d0 = c.clone().sub(root).normalize(); for (let k = 0; k < (far ? 2 : 5); k++) { const d = d0.clone().add(V((R() - 0.5) * 1.3, 0.35 + R() * 0.4, (R() - 0.5) * 1.3)).normalize(), side = d.clone().cross(V(R() - 0.5, R() - 0.5, R() - 0.5)).normalize(), l = r * (far ? 0.95 : 0.8), s = 0.72 + R() * 0.45; card(o, TWIGS, root.clone().lerp(c, 0.45 + 0.1 * k), side.multiplyScalar(l), d.multiplyScalar(l), () => UP, () => s, true); } continue; }
    const n = far ? 4 : K.size > 2 ? 11 : 8, size = r * (far ? 0.9 : 0.68), lump = 0.88 + 0.24 * R();
    const bend = (p) => p.clone().sub(c).normalize().multiplyScalar(0.8).add(p.clone().sub(mid).divide(V(w, ry, w)).multiplyScalar(0.7)).add(V(0, 0.5, 0)).normalize();
    // dark inside and below, light where the crown meets the sky
    const shade = (p) => { const e = Math.hypot((p.x - mid.x) / w, (p.y - mid.y) / ry, (p.z - mid.z) / w); return lump * (0.44 + 0.42 * step(e, 0.3, 1.05) + 0.46 * step((p.y - c.y) / r, -0.9, 1) + 0.16 * step((p.y - mid.y) / ry, -1, 1)); };
    for (let k = 0; k < n; k++) {
      const y = 1 - (k + 0.5) / n * (far ? 1.5 : 1.75), q = k * 2.39996 + R(), e = Math.sqrt(Math.max(0, 1 - y * y)), d = V(Math.cos(q) * e, y, Math.sin(q) * e), at = c.clone().addScaledVector(d, r * (far ? 0.42 : 0.45 + 0.34 * R()));
      const face = d.clone().add(V(R() - 0.5, R() - 0.25, R() - 0.5).multiplyScalar(far ? 0.5 : 1)).normalize(), u = UP.clone().cross(face); if (u.lengthSq() < 0.01) u.set(1, 0, 0); u.normalize().applyAxisAngle(face, (R() - 0.5) * (far ? 6 : 2.4)); const s = size * (0.82 + 0.4 * R()); card(o, K.cell, at, u.clone().multiplyScalar(s), face.clone().cross(u).multiplyScalar(s), bend, shade);
    }
  }
}
function spruce(o, parts, R, far, snow) {
  const h = 13 + R() * 3, w = 2.5 + R() * 0.5, tiers = far ? 8 : 13; parts.push(limb(0.24, 0.03, V(0, -0.3, 0), V(0, h * 0.97, 0), '#806d5b', far ? 3 : 5));
  for (let t = 0; t < tiers; t++) {
    const f = t / (tiers - 1), y = mix(1.3, h * 0.93, f), r = w * (1 - f) ** 0.8 * (0.88 + 0.24 * R()) + 0.42, n = far ? (f < 0.6 ? 5 : 3) : f < 0.75 ? 6 : 4;
    for (let i = 0; i < n; i++) {
      const a = i / n * 6.283 + t * 1.1 + R() * 0.4, l = r * (0.82 + 0.34 * R()), d = V(Math.cos(a), -0.42 + f * 0.75, Math.sin(a)).normalize(), side = V(-Math.sin(a), 0, Math.cos(a)).applyAxisAngle(d, (R() - 0.5) * 0.9), tone = 0.72 + 0.42 * R(), white = snow && R() < 0.8;
      card(o, BOUGH, V(0, y, 0), side.multiplyScalar(l * (far ? 0.6 : 0.52)), d.multiplyScalar(l * 0.52), (p) => V(p.x / r, 0.75, p.z / r).normalize(), (p) => { const e = Math.hypot(p.x, p.z) / r, s = (0.46 + 0.7 * e) * tone * (0.72 + 0.45 * f), q = white ? 9 * step(e, 0.35, 1.0) * (0.5 + 0.5 * f + 0.3 * tone) : 0; return [s + q * 1.4, s + q * 0.98, s + q * 2]; }, true);
    }
  }
  for (const a of [0, 1.57]) card(o, BOUGH, V(0, h * 0.83, 0), V(Math.cos(a) * w * 0.17, 0, Math.sin(a) * w * 0.17), V(0, h * 0.09, 0), () => V(0.3, 0.9, 0.3).normalize(), () => 1, true);
}
// a bare reddish stem with its needles in flat clouds near the top. flat: the umbrella pine of the south
function pine(o, parts, R, far, snow, flat) {
  const h = flat ? 10.5 : 14 + R() * 2, seg = far ? 3 : 6, lean = V((R() - 0.5) * 1.2, 0, (R() - 0.5) * 1.2), at = (f) => V(lean.x * f * f, h * f, lean.z * f * f); parts.push(limb(0.28, 0.2, V(0, -0.3, 0), at(0.55), '#957b66', seg), limb(0.2, 0.06, at(0.55), at(0.95), '#c08a60', seg));
  const n = flat ? 9 : 10; for (let i = 0; i < n; i++) {
    const f = i / (n - 1), a = i * 2.39996 + R(), e = flat ? (i ? 3.4 * Math.sqrt(f) : 0) : (0.6 + 2.1 * Math.sin(Math.PI * (0.2 + 0.72 * f))) * (0.7 + 0.4 * R()), y = flat ? h * (0.96 - 0.07 * f * f) : mix(h * 0.98, h * 0.5, f), c = at(y / h).add(V(Math.cos(a) * e, 0, Math.sin(a) * e)), r = (flat ? 1.75 : 1.35) * (0.8 + 0.4 * R());
    if (!far) parts.push(limb(0.1, 0.03, at(Math.max(0.35, y / h - (flat ? 0.22 : 0.07))), c, '#a98565', 3)); const m = far ? 3 : 6, tone = 0.85 + 0.3 * R();
    for (let k = 0; k < m; k++) { const q = k * 2.4 + R(), d = V(Math.cos(q) * 0.8, 0.5 * R(), Math.sin(q) * 0.8), s = r * (far ? 1 : 0.68), face = V((R() - 0.5) * 1.3, 1, (R() - 0.5) * 1.3).normalize(), u = V(Math.cos(q), 0, Math.sin(q)).cross(face).normalize(), white = snow && R() < 0.6 ? 6 : 0; card(o, TUFT, c.clone().addScaledVector(d, far ? r * 0.35 : r * 0.62), u.clone().multiplyScalar(s), face.clone().cross(u).multiplyScalar(s), (p) => p.clone().sub(c).multiplyScalar(0.7 / r).add(V(0, 0.8, 0)).normalize(), (p) => { const b = tone * (0.62 + 0.6 * step(p.y - c.y, -0.5 * r, 0.6 * r)), w = white * step(p.y - c.y, -0.1, 0.8); return [b + w * 1.4, b + w * 0.98, b + w * 1.9]; }); }
  }
}
function palm(o, parts, R, far) {
  const h = 9 + R() * 2, b = V((R() - 0.5) * 1.6, h, (R() - 0.5) * 1.6), m = V(b.x * 0.3, h * 0.5, b.z * 0.3); parts.push(limb(0.3, 0.23, V(0, -0.3, 0), m, '#85735c', far ? 3 : 6), limb(0.23, 0.2, m, b, '#85735c', far ? 3 : 6));
  const n = far ? 8 : 20; for (let i = 0; i < n; i++) { const a = i * 2.39996, up = 0.95 - 1.35 * i / n, l = 1.75 + R() * 0.4, d = V(Math.cos(a), up, Math.sin(a)).normalize(), side = V(-Math.sin(a), 0, Math.cos(a)), s = 0.62 + 0.5 * step(up, -0.4, 0.9), light = (p) => V(p.x - b.x, 2.2, p.z - b.z).normalize(), end = b.clone().addScaledVector(d, l * 1.2); card(o, FROND, b, side.clone().multiplyScalar(far ? 0.8 : 0.6), d.clone().multiplyScalar(l * (far ? 1 : 0.62)), light, () => s, true); if (!far) card(o, FROND, end.sub(V(0, 0.05, 0)), side.multiplyScalar(0.5), d.add(V(0, -0.75, 0)).normalize().multiplyScalar(l * 0.55), light, () => s, true); }
}
const reeds = (o, R, far) => { for (let i = 0; i < (far ? 5 : 9); i++) { const a = i * 2.39996, q = V(Math.cos(a), 0, Math.sin(a)), s = 0.75 + R() * 0.4, d = i ? 0.35 + R() * 0.7 : 0; card(o, REED, q.clone().multiplyScalar(d).setY(-0.1), V(-q.z * s, 0, q.x * s), V(q.x * (0.2 + d * 0.35), 0.7 + R() * 0.4, q.z * (0.2 + d * 0.35)), () => UP, (p) => 0.62 + 0.36 * p.y, true); } };
// kind: one of those below; v: which of its shapes; snow: as it stands in winter; level: 'near' or 'far'
export function tree(kind, v = 0, snow = false, level = 'near') {
  const R = rng(31 + v * 101 + kind.length * 7 + kind.charCodeAt(0)), o = { P: [], N: [], C: [], U: [] }, parts = [], far = level === 'far';
  if (kind === 'spruce') spruce(o, parts, R, far, snow); else if (kind === 'pine' || kind === 'stonepine') pine(o, parts, R, far, snow, kind === 'stonepine'); else if (kind === 'palm') palm(o, parts, R, far); else if (kind === 'reed') reeds(o, R, far);
  else { const K = { ...BROAD[kind] }; K.h *= 0.92 + 0.16 * R(); K.w *= 0.92 + 0.16 * R(); broad(o, parts, K, R, far, snow && kind !== 'cypress' && kind !== 'olive'); }
  const m = mergeGeometries([pack(o), ...parts]); m.computeBoundingSphere(); return m;
}

// ---- which trees grow where: [kind, share, darkest and lightest colour], and how many shapes there are of the commonest
const SPRUCE = ['#3a5a3a', '#56764a'], PINE = ['#527044', '#7a9458'], OAK = ['#64863a', '#9db052'], BIRCH = ['#7c9a40', '#b0bd60'], POPLAR = ['#618536', '#90a950'];
const GROWS = {
  north: [['spruce', 0.34, ...SPRUCE], ['pine', 0.26, ...PINE], ['birch', 0.26, ...BIRCH], ['oak', 0.14, ...OAK]],
  east: [['oak', 0.6, ...OAK], ['birch', 0.2, ...BIRCH], ['pine', 0.12, ...PINE], ['poplar', 0.08, ...POPLAR]],
  west: [['oak', 0.78, ...OAK], ['poplar', 0.09, ...POPLAR], ['birch', 0.06, ...BIRCH], ['pine', 0.07, ...PINE]],
  south: [['oak', 0.5, '#687f3b', '#9ca256'], ['olive', 0.24, '#7d8a5c', '#a3a87c'], ['stonepine', 0.13, '#43612f', '#638042'], ['cypress', 0.13, '#33492c', '#4a6138']],
  desert: [['palm', 0.55, '#6f7c3e', '#98994f'], ['olive', 0.45, '#74784c', '#96936a']],
  winter: [['spruce', 0.5, '#46573a', '#61724c'], ['pine', 0.18, '#566448', '#738058'], ['oak', 0.2, '#8d7a62', '#b09c82'], ['birch', 0.12, '#9c8b74', '#bfae98']],
};
export const growing = ({ snow, style, lat }) => GROWS[snow ? 'winter' : style === 'desert' ? 'desert' : style === 'italy' ? 'south' : lat > 56 ? 'north' : style === 'omaha' ? 'west' : 'east'];
// neighbours are mostly of one kind: at says, from 0 to 1, which part of the list a place belongs to
export function pickTree(list, at) { let s = 0; for (const k of list) { s += k[1]; if (at < s) return k; } return list[0]; }
