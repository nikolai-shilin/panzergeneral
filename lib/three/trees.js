// Trees, bushes and reeds. A tree is a trunk with limbs, and on them many small cards that each show a spray of leaves, a bough or a
// tuft of needles. Every kind is built twice: 'near' for looking closely, 'far' with a few larger cards for the rest of the map.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { solid } from './build.js';

const rng = (seed) => { let s = seed >>> 0 || 1; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
const V = (x, y, z) => new THREE.Vector3(x, y, z), mix = THREE.MathUtils.lerp, step = THREE.MathUtils.smoothstep, UP = V(0, 1, 0);

// ---- one picture of twelve parts, drawn by tools/art/leaves.py. Almost grey: each tree gives it its colour, except the bark and the boughs with snow on them
const COLS = 4, ROWS = 3, W = 2048, H = 1536;
const LEAVES = 0, SMALL = 1, BOUGH = 2, TUFT = 3, TWIGS = 4, BARK = 5, FROND = 6, REED = 7, GRASS = 8, CORN = 9, SNOWBOUGH = 10, SNOWTUFT = 11;
let sheet = null, coming = null;
export function leaves() {
  if (sheet) return sheet;
  const t = sheet = new THREE.Texture(); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 4; return t;
}
export function loadLeaves(base = './scenery/') {
  return (coming ||= (async () => {
    const r = await fetch(`${base}leaves.webp`); if (!r.ok) throw new Error('leaves ' + r.status); const url = URL.createObjectURL(await r.blob());
    try { const i = new Image(); i.src = url; await i.decode(); const t = leaves(); t.image = i; t.needsUpdate = true; } finally { setTimeout(() => URL.revokeObjectURL(url), 5000); }
  })().catch((e) => { coming = null; throw e; }));
}
// Thin parts fade from a picture as it gets smaller, and crowns with them: this makes up for it. For the fragment shader, after the map is read.
export const THICKEN = `{ vec2 q = vMapUv * vec2(${W}.0, ${H}.0), a = dFdx(q), b = dFdy(q), cell = floor(vMapUv * vec2(${COLS}.0, ${ROWS}.0)); float thin = cell.y == 1.0 && cell.x == 0.0 ? 0.0 : cell.y == 0.0 && cell.x < 2.0 ? 0.075 : 0.13; diffuseColor.a *= 1.0 + thin * clamp(0.5 * log2(max(dot(a, a), dot(b, b)) + 1e-6), 0.0, 6.0); }`;
// Bark and snow keep their own colour, whatever the leaves of the tree have. For the vertex shader.
export const OWN = `#if defined(USE_INSTANCING_COLOR)\n{ vec2 cell = floor(uv * vec2(${COLS}.0, ${ROWS}.0)); if ((cell.y == 1.0 && cell.x == 1.0) || (cell.y == 2.0 && cell.x > 1.0)) vColor.rgb = color.rgb; }\n#endif\n`;
// The sun shines through leaves that stand between it and the eye. For the fragment shader, before the light is written out.
export const THROUGH = '{ vec3 to = normalize(vViewPosition), sun = (viewMatrix * vec4(uSunDir, 0.0)).xyz; outgoingLight += diffuseColor.rgb * uSunCol * pow(max(dot(-to, sun), 0.0), 2.0) * 0.9 * (1.0 - uGrey); }';

// ---- building
const pack = (o) => { const g = new THREE.BufferGeometry(); for (const [k, a, n] of [['position', o.P, 3], ['normal', o.N, 3], ['color', o.C, 3], ['uv', o.U, 2]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); return g; };
function limb(r0, r1, a, b, col, seg) {
  const d = b.clone().sub(a), l = d.length(), tube = new THREE.CylinderGeometry(r1, r0, l, seg, 1, true).toNonIndexed(), U = tube.attributes.uv, q = solid(tube.translate(0, l / 2, 0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(UP, d.normalize())).translate(a.x, a.y, a.z), col, true);
  q.deleteAttribute('paint'); q.setAttribute('uv', new THREE.Float32BufferAttribute(Array.from({ length: q.attributes.position.count }, (_, i) => [(BARK % 4 + 0.03 + 0.94 * U.getX(i)) / COLS, ((BARK >> 2) + 0.03 + 0.94 * U.getY(i)) / ROWS]).flat(), 2)); return q;
}
// a card with its middle (or, with foot, its lower end) at c, spanned by u and v. bend: which way light falls on it at a point
function card(o, cell, c, u, v, bend, shade, foot = false) {
  const q = [[-1, foot ? 0 : -1], [1, foot ? 0 : -1], [1, 1], [-1, 1]].map(([a, b]) => c.clone().addScaledVector(u, a).addScaledVector(v, b * (foot ? 2 : 1)));
  for (const i of [0, 1, 2, 0, 2, 3]) { const p = q[i], n = bend(p), s = shade(p); o.P.push(p.x, p.y, p.z); o.N.push(n.x, n.y, n.z); o.C.push(...(Array.isArray(s) ? s : [s, s, s])); o.U.push((cell % 4 + (i === 0 || i === 3 ? 0.012 : 0.988)) / COLS, ((cell >> 2) + (i < 2 ? 0.012 : 0.988)) / ROWS); }
}

// what each kind looks like, in metres. lumps: how many masses of leaves; low: where the crown begins, as a part of the height
const BROAD = {
  oak: { h: 11, w: 5, low: 0.23, lumps: 13, size: 2.25, wild: 0.62, cell: LEAVES, bark: '#8d7d6b', stem: 0.42 },
  birch: { h: 12.5, w: 2.7, low: 0.24, lumps: 11, size: 1.45, wild: 0.55, cell: SMALL, bark: '#e6e2d8', stem: 0.2 },
  poplar: { h: 16, w: 1.7, low: 0.1, lumps: 10, size: 1.45, cell: SMALL, bark: '#a29682', stem: 0.3 },
  olive: { h: 5.6, w: 3.2, low: 0.32, lumps: 8, wild: 0.8, size: 1.5, cell: SMALL, bark: '#998d7c', stem: 0.34 },
  cypress: { h: 12, w: 1.15, low: 0.04, lumps: 9, size: 1.1, cell: SMALL, bark: '#8d7d6b', stem: 0.2 },
  shrub: { h: 2.6, w: 2.1, low: -0.22, lumps: 7, wild: 0.9, size: 1.15, cell: LEAVES, bark: '#8d7d6b', stem: 0 },
};
function broad(o, parts, K, R, far, bare) {
  const { h, w, low } = K, wild = K.wild || 0, side = R() * 6.283, y0 = h * low, mid = V(0, (y0 + h) / 2, 0), ry = (h - y0) / 2, slim = ry / w > 1.8, top = V((R() - 0.5) * 0.5, h * 0.8, (R() - 0.5) * 0.5), seg = far ? 3 : 6;
  if (K.stem) { const knee = V(top.x * 0.4, h * 0.42, top.z * 0.4 + 0.1); parts.push(limb(K.stem, K.stem * 0.66, V(0, -0.3, 0), knee, K.bark, seg)); if (!far) parts.push(limb(K.stem * 0.66, 0.05, knee, top, K.bark, 5)); }
  for (let i = 0; i < K.lumps; i++) {
    const f = (i + 0.5) / K.lumps, up = 1 - 1.86 * f, a = i * 2.39996 + R() * 0.7, ring = Math.sqrt(Math.max(0, 1 - up * up)) * (up < 0 ? 0.94 : 0.86), out = (0.66 + 0.24 * R()) * (1 + wild * (0.3 * Math.cos(a - side) + 0.24 * Math.sin(a * 2 + side) + 0.5 * (R() - 0.5))); // round the outside of an egg, from the top down
    const c = V(Math.cos(a) * ring * w * out * 0.8, mid.y + up * ry * 0.76 + (R() - 0.5) * (0.7 + 2.2 * wild), Math.sin(a) * ring * w * out * 0.8), r = K.size * (0.8 + 0.4 * R()) * (1 + wild * 0.8 * (R() - 0.55)) * (slim ? 0.72 + 0.42 * Math.sin(Math.PI * Math.min(1, f + 0.12)) : 1), lift = wild ? c.y = Math.max(c.y, y0 + r * 0.35) : 0, root = V(0, Math.min(h * 0.7, Math.max(y0 * 0.95, c.y - ring * w * 0.65)), 0);
    if (K.stem && !slim && (!far || bare) && ring > 0.3) parts.push(limb(K.stem * 0.36, 0.05, root, c, K.bark, 3));
    if (bare) { const d0 = c.clone().sub(root).normalize(); for (let k = 0; k < (far ? 2 : 5); k++) { const d = d0.clone().add(V((R() - 0.5) * 1.3, 0.35 + R() * 0.4, (R() - 0.5) * 1.3)).normalize(), side = d.clone().cross(V(R() - 0.5, R() - 0.5, R() - 0.5)).normalize(), l = r * (far ? 0.95 : 0.8) * (slim ? 1.35 : 1), s = 0.72 + R() * 0.45; card(o, TWIGS, root.clone().lerp(c, 0.45 + 0.1 * k), side.multiplyScalar(l), d.multiplyScalar(l), () => UP, () => s, true); } continue; }
    const n = far ? 4 : K.size > 2 ? 11 : 8, size = r * (far ? 0.9 : 0.68), lump = 0.88 + 0.24 * R();
    const bend = (p) => p.clone().sub(c).normalize().multiplyScalar(0.42).add(p.clone().sub(mid).divide(V(w, ry, w)).multiplyScalar(0.7)).add(V(0, 0.5, 0)).normalize();
    // dark inside and below, light where the crown meets the sky
    const shade = (p) => { const e = Math.hypot((p.x - mid.x) / w, (p.y - mid.y) / ry, (p.z - mid.z) / w); return lump * (0.44 + 0.42 * step(e, 0.3, 1.05) + 0.3 * step((p.y - c.y) / r, -0.9, 1) + 0.3 * step((p.y - mid.y) / ry, -1, 1)); };
    for (let k = 0; k < n; k++) {
      const y = 1 - (k + 0.5) / n * (far ? 1.5 : 1.75), q = k * 2.39996 + R(), e = Math.sqrt(Math.max(0, 1 - y * y)), d = V(Math.cos(q) * e, y, Math.sin(q) * e), at = c.clone().addScaledVector(d, r * (far ? 0.42 : 0.45 + 0.34 * R()));
      const face = d.clone().add(V(R() - 0.5, R() - 0.25, R() - 0.5).multiplyScalar(far ? 0.5 : 1)).normalize(), u = UP.clone().cross(face); if (u.lengthSq() < 0.01) u.set(1, 0, 0); u.normalize().applyAxisAngle(face, (R() - 0.5) * (far ? 6 : 2.4)); const s = size * (0.82 + 0.4 * R()); card(o, K.cell, at, u.clone().multiplyScalar(s), face.clone().cross(u).multiplyScalar(s), bend, shade);
    }
  }
}
function spruce(o, parts, R, far, snow) {
  const h = 13 + R() * 3, w = 2.3 + R() * 0.5, tiers = far ? 9 : 15, spin = R() * 6; parts.push(limb(0.24, 0.03, V(0, -0.3, 0), V(0, h * 0.97, 0), '#7d6b5a', far ? 3 : 6));
  for (let t = 0; t < tiers; t++) { // boughs in whorls, each turned on edge a little to one side or the other, so that the tree is as full from the side as from above
    const f = t / (tiers - 1), y = mix(1.1, h * 0.92, f), r = w * (1 - f) ** 0.85 * (0.86 + 0.26 * R()) + 0.36, n = far ? (f < 0.6 ? 5 : 4) : f < 0.7 ? 7 : 5;
    for (let i = 0; i < n; i++) {
      const a = spin + i / n * 6.283 + t * 1.9 + R() * 0.35, l = r * (0.84 + 0.3 * R()), d = V(Math.cos(a), -0.5 + f * 0.85, Math.sin(a)).normalize(), side = V(-Math.sin(a), 0, Math.cos(a)).applyAxisAngle(d, ((i + t) % 2 ? 1 : -1) * (0.35 + R() * 0.55)), tone = 0.74 + 0.4 * R(), white = snow && R() < 0.72;
      card(o, white ? SNOWBOUGH : BOUGH, V(0, y + (R() - 0.5) * 0.3, 0), side.multiplyScalar(l * (far ? 0.72 : 0.6)), d.multiplyScalar(l * 0.55), (p) => V(p.x / r, 0.7, p.z / r).normalize(), (p) => { const e = Math.hypot(p.x, p.z) / r; return (0.42 + 0.72 * e) * tone * (0.7 + 0.45 * f) * (white ? 0.95 : 1); }, true);
    }
  }
  for (const a of [0, 1.57]) card(o, BOUGH, V(0, h * 0.8, 0), V(Math.cos(a) * w * 0.2, 0, Math.sin(a) * w * 0.2), V(0, h * 0.11, 0), () => V(0.3, 0.9, 0.3).normalize(), () => 1, true);
}
// a bare reddish stem with its needles in flat clouds near the top. flat: the umbrella pine of the south
function pine(o, parts, R, far, snow, flat) {
  const h = flat ? 10.5 : 14 + R() * 2, seg = far ? 3 : 6, lean = V((R() - 0.5) * 1.2, 0, (R() - 0.5) * 1.2), at = (f) => V(lean.x * f * f, h * f, lean.z * f * f); parts.push(limb(0.28, 0.2, V(0, -0.3, 0), at(0.55), '#8f7a69', seg), limb(0.2, 0.06, at(0.55), at(0.95), '#c08a60', seg));
  const n = flat ? 9 : 10; for (let i = 0; i < n; i++) {
    const f = i / (n - 1), a = i * 2.39996 + R(), e = flat ? (i ? 3.4 * Math.sqrt(f) : 0) : (0.6 + 2.1 * Math.sin(Math.PI * (0.2 + 0.72 * f))) * (0.7 + 0.4 * R()), y = flat ? h * (0.96 - 0.07 * f * f) : mix(h * 0.98, h * 0.5, f), c = at(y / h).add(V(Math.cos(a) * e, 0, Math.sin(a) * e)), r = (flat ? 1.75 : 1.35) * (0.8 + 0.4 * R());
    if (!far) parts.push(limb(0.1, 0.03, at(Math.max(0.35, y / h - (flat ? 0.22 : 0.07))), c, '#a98565', 3)); const m = far ? 3 : 6, tone = 0.85 + 0.3 * R();
    for (let k = 0; k < m; k++) { const q = k * 2.4 + R(), d = V(Math.cos(q) * 0.8, 0.5 * R(), Math.sin(q) * 0.8), s = r * (far ? 1 : 0.68), face = V((R() - 0.5) * 1.3, 1, (R() - 0.5) * 1.3).normalize(), u = V(Math.cos(q), 0, Math.sin(q)).cross(face).normalize(), white = snow && R() < 0.7; card(o, white ? SNOWTUFT : TUFT, c.clone().addScaledVector(d, far ? r * 0.35 : r * 0.62), u.clone().multiplyScalar(s), face.clone().cross(u).multiplyScalar(s), (p) => p.clone().sub(c).multiplyScalar(0.7 / r).add(V(0, 0.8, 0)).normalize(), (p) => { return tone * (0.62 + 0.6 * step(p.y - c.y, -0.5 * r, 0.6 * r)); }); }
  }
}
function palm(o, parts, R, far) {
  const h = 9 + R() * 2, b = V((R() - 0.5) * 1.6, h, (R() - 0.5) * 1.6), m = V(b.x * 0.3, h * 0.5, b.z * 0.3); parts.push(limb(0.3, 0.23, V(0, -0.3, 0), m, '#85735c', far ? 3 : 6), limb(0.23, 0.2, m, b, '#85735c', far ? 3 : 6));
  const n = far ? 8 : 20; for (let i = 0; i < n; i++) { const a = i * 2.39996, up = 0.95 - 1.35 * i / n, l = 1.75 + R() * 0.4, d = V(Math.cos(a), up, Math.sin(a)).normalize(), side = V(-Math.sin(a), 0, Math.cos(a)), s = 0.62 + 0.5 * step(up, -0.4, 0.9), light = (p) => V(p.x - b.x, 2.2, p.z - b.z).normalize(), end = b.clone().addScaledVector(d, l * 1.2); card(o, FROND, b, side.clone().multiplyScalar(far ? 0.8 : 0.6), d.clone().multiplyScalar(l * (far ? 1 : 0.62)), light, () => s, true); if (!far) card(o, FROND, end.sub(V(0, 0.05, 0)), side.multiplyScalar(0.5), d.add(V(0, -0.75, 0)).normalize().multiplyScalar(l * 0.55), light, () => s, true); }
}
const reeds = (o, R, far) => { for (let i = 0; i < (far ? 5 : 10); i++) { const a = i * 2.39996, q = V(Math.cos(a), 0, Math.sin(a)), s = 0.75 + R() * 0.4, d = i ? 0.3 + R() * 1.5 : 0; card(o, i % 3 ? REED : GRASS, q.clone().multiplyScalar(d).setY(-0.16), V(-q.z * s, 0, q.x * s), V(q.x * (0.24 + d * 0.2), (0.95 - d * 0.3) * (0.7 + R() * 0.5), q.z * (0.24 + d * 0.2)), () => UP, (p) => 1.25 + 0.75 * p.y, true); } };
// a tuft of grass one unit high: three cards across one another, dark at the root. It takes the colour of the ground it stands on (meadow.js)
export function grass() {
  const o = { P: [], N: [], C: [], U: [] }; for (let i = 0; i < 3; i++) { const a = i * 1.05 + 0.3; card(o, GRASS, V(0, 0, 0), V(Math.cos(a) * 0.95, 0, Math.sin(a) * 0.95), V(Math.sin(a) * 0.12, 0.62, -Math.cos(a) * 0.12), () => UP, (p) => (p.y > 0.3 ? 5.4 : 3.5), true); }
  return pack(o);
}
// a piece of a drilled row of grain, one unit high, ears on top. Its colour comes with each place where it stands
export function corn() {
  const o = { P: [], N: [], C: [], U: [] }; for (const [a, w, z] of [[0, 1, -0.34], [0.05, 1, 0.02], [-0.04, 1, 0.36]]) card(o, CORN, V(0, 0, z), V(Math.cos(a) * w, 0, Math.sin(a) * w), V(0, 0.5, z * 0.4 + 0.24), () => UP, (p) => 1.35 + 1.1 * p.y, true);
  return pack(o);
}
// kind: one of those below; v: which of its shapes; snow: as it stands in winter; level: 'near' or 'far'
export function tree(kind, v = 0, snow = false, level = 'near', bare = false) { // bare: without leaves, but no snow
  const R = rng(31 + v * 101 + kind.length * 7 + kind.charCodeAt(0)), o = { P: [], N: [], C: [], U: [] }, parts = [], far = level === 'far';
  if (kind === 'spruce') spruce(o, parts, R, far, snow); else if (kind === 'pine' || kind === 'stonepine') pine(o, parts, R, far, snow, kind === 'stonepine'); else if (kind === 'palm') palm(o, parts, R, far); else if (kind === 'reed') reeds(o, R, far);
  else { const K = { ...BROAD[kind] }; const q = K.wild ? 0.42 : 0.16; K.h *= 1 - q / 2 + q * R(); K.w *= 1 - q / 2 + q * R(); if (bare && !snow && kind !== 'shrub' && kind !== 'poplar') K.lumps = Math.round(K.lumps * 0.6); /* one sees through the twigs: fewer, or a wood costs twice as much to draw */ broad(o, parts, K, R, far, (snow || (bare && kind !== 'shrub')) && kind !== 'cypress' && kind !== 'olive'); }
  const m = mergeGeometries([pack(o), ...parts]); m.computeBoundingSphere(); return m;
}

// ---- which trees grow where: [kind, share, darkest and lightest colour], and how many shapes there are of the commonest
const SPRUCE = ['#3a5a3a', '#56764a'], PINE = ['#5b7a4a', '#86a062'], OAK = ['#64863a', '#9db052'], BIRCH = ['#7c9a40', '#b0bd60'], POPLAR = ['#618536', '#90a950'];
const GROWS = {
  north: [['spruce', 0.34, ...SPRUCE], ['pine', 0.26, ...PINE], ['birch', 0.26, ...BIRCH], ['oak', 0.14, ...OAK]],
  east: [['oak', 0.6, ...OAK], ['birch', 0.2, ...BIRCH], ['pine', 0.12, ...PINE], ['poplar', 0.08, ...POPLAR]],
  west: [['oak', 0.78, ...OAK], ['poplar', 0.09, ...POPLAR], ['birch', 0.06, ...BIRCH], ['pine', 0.07, ...PINE]],
  south: [['oak', 0.5, '#687f3b', '#9ca256'], ['olive', 0.24, '#7d8a5c', '#a3a87c'], ['stonepine', 0.13, '#43612f', '#638042'], ['cypress', 0.13, '#33492c', '#4a6138']],
  desert: [['palm', 0.55, '#6f7c3e', '#98994f'], ['olive', 0.45, '#74784c', '#96936a']],
  winter: [['spruce', 0.5, '#5f7653', '#80956b'], ['pine', 0.18, '#566448', '#738058'], ['oak', 0.2, '#8d7a62', '#b09c82'], ['birch', 0.12, '#9c8b74', '#bfae98']],
};
// what the time of year does to the woods: 'gold' in October, 'bare' from the middle of November to early spring, 'fresh' until the end of May; '' is summer.
// Spring comes later in the north, and in the south winter is short.
export function yearOf({ day, lat }, style, snow) {
  if (snow) return 'winter'; if (style === 'desert') return ''; const south = style === 'italy', late = Math.max(0, lat - 55) * 3;
  return south ? (day > 335 || day < 75 ? 'bare' : day > 290 ? 'gold' : '') : day > 318 - late / 2 || day < 97 + late ? 'bare' : day > 277 - Math.max(0, lat - 48) * 1.5 ? 'gold' : day < 142 + late ? 'fresh' : '';
}
const LEAVES_IN = { gold: { oak: ['#77733a', '#bd9a50'], birch: ['#a89744', '#d6c468'], poplar: ['#99903f', '#cab860'] }, bare: { oak: ['#8f744a', '#b99a68'], birch: ['#a48c68', '#c9b48e'], poplar: ['#9a8256', '#bba274'] }, fresh: { oak: ['#7a9a3e', '#b2c65c'], birch: ['#93b048', '#c6d470'], poplar: ['#7f9f42', '#afc660'] } };
export const inSeason = (list, year) => list.map((k) => (LEAVES_IN[year]?.[k[0]] ? [k[0], k[1], ...LEAVES_IN[year][k[0]]] : k));
// bushes, hedges and reeds are drawn towards this colour, by so much
export const TURNS = { gold: ['#a08a44', 0.4], bare: ['#85765a', 0.62], fresh: ['#9ab84e', 0.25] };
export const growing = ({ snow, style, lat }) => GROWS[snow ? 'winter' : style === 'desert' ? 'desert' : style === 'italy' ? 'south' : lat > 56 ? 'north' : style === 'omaha' ? 'west' : 'east'];
// neighbours are mostly of one kind: at says, from 0 to 1, which part of the list a place belongs to
export function pickTree(list, at) { let s = 0; for (const k of list) { s += k[1]; if (at < s) return k; } return list[0]; }
