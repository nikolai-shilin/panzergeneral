// What stands on the land: trees whose crowns are made of small cards of leaves, and the houses, barns and churches of each region.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { solid, box, tube, join } from './build.js';

const rng = (seed) => { let s = seed >>> 0 || 1; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
export const scale = (g, s) => { g.scale(s, s, s); return g; };

// ---- one picture with four parts: a spray of leaves, a fir bough, bare twigs, and plain white for bark. Grey, tinted by each tree.
const CELL = 256, SIZE = CELL * 2; let sheet = null;
export function leaves() {
  if (sheet) return sheet; const D = new Uint8Array(SIZE * SIZE * 4), R = rng(7);
  const put = (cx, cy, x, y, v, a = 255) => { x = Math.round(x); y = Math.round(y); if (x < 3 || y < 3 || x > CELL - 4 || y > CELL - 4) return; const o = ((cy * CELL + y) * SIZE + cx * CELL + x) * 4; D[o] = D[o + 1] = D[o + 2] = Math.max(0, Math.min(255, v)); D[o + 3] = a; };
  const leaf = (cx, cy, x, y, a, l, w, v) => { const c = Math.cos(a), s = Math.sin(a); for (let i = -l; i <= l; i += 0.7) for (let j = -w; j <= w; j += 0.7) if ((i / l) ** 2 + Math.abs(j / w) ** 1.5 < 1) put(cx, cy, x + i * c - j * s, y + i * s + j * c, v * (Math.abs(j) < 0.8 ? 1.12 : j > 0 ? 1 : 0.86)); };
  const line = (cx, cy, x0, y0, x1, y1, w, v) => { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 1.5); for (let i = 0; i <= n; i++) for (let k = -w; k <= w; k += 0.7) for (let q = -w; q <= w; q += 0.7) put(cx, cy, x0 + (x1 - x0) * i / n + k, y0 + (y1 - y0) * i / n + q, v); };
  // clear parts keep the colour of leaves, so that no dark rim shows when the picture is made smaller
  for (let i = 0; i < SIZE * SIZE; i++) { const v = i % SIZE < CELL ? 150 : 140; D.set([v, v, v, 0], i * 4); }
  for (let i = 0; i < 430; i++) { const k = i / 430, a = R() * 6.283, d = Math.sqrt(R()) * (118 - 26 * Math.sin(a * 5 + 1) ** 2 * R()); leaf(0, 0, 128 + Math.cos(a) * d, 128 + Math.sin(a) * d, R() * 6.283, 8 + R() * 6, 4 + R() * 3, 78 + 120 * k + 45 * R()); }
  // a bough from its foot at the bottom to its tip at the top, needles on side shoots
  for (let y = 6; y < 246; y += 5) { const w = (1 - y / 262) ** 0.8 * 112 * (0.8 + 0.3 * R()) + 6; for (const s of [-1, 1]) { const x1 = 128 + s * w, y1 = Math.min(250, y + w * 0.45), v = 95 + R() * 80; line(1, 0, 128, y, x1, y1, 1, v * 0.6); for (let t = 0; t < 1; t += 0.035) { const x = 128 + (x1 - 128) * t, yy = y + (y1 - y) * t, l = 9 + R() * 5; line(1, 0, x, yy, x + s * l * 0.5, yy + l, 0.7, v + R() * 60); line(1, 0, x, yy, x + s * l, yy - l * 0.35, 0.7, v * 0.85 + R() * 50); } } }
  const twig = (x, y, a, l, w) => { const x1 = x + Math.cos(a) * l, y1 = y + Math.sin(a) * l; line(0, 1, x, y, x1, y1, w, 120 + R() * 70); if (l > 17) for (const s of [-1, 1, 0]) if (s || R() < 0.7) twig(x + (x1 - x) * (s ? 0.55 + R() * 0.4 : 1), y + (y1 - y) * (s ? 0.55 + R() * 0.4 : 1), a + s * (0.35 + R() * 0.35), l * (0.6 + R() * 0.16), Math.max(0.3, w * 0.62)); };
  twig(128, 4, Math.PI / 2, 88, 1.8); for (let y = 0; y < CELL; y++) for (let x = 0; x < CELL; x++) { const o = ((CELL + y) * SIZE + CELL + x) * 4, v = 215 + 40 * Math.sin(x * 0.4 + Math.sin(y * 0.05) * 3) * R(); D.set([v, v, v, 255], o); }
  const t = sheet = new THREE.DataTexture(D, SIZE, SIZE, THREE.RGBAFormat); t.colorSpace = THREE.SRGBColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = 4; t.needsUpdate = true;
  return t;
}
const done = (P, N, C, U) => { const g = new THREE.BufferGeometry(); for (const [k, a, n] of [['position', P, 3], ['normal', N, 3], ['color', C, 3], ['uv', U, 2]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, n)); return g; };
const bark = (g, col) => { const q = solid(g, col, true); q.deleteAttribute('paint'); q.setAttribute('uv', new THREE.Float32BufferAttribute(Array.from({ length: q.attributes.position.count }, (_, i) => [0.7 + (i % 3) * 0.05, 0.7 + (i % 2) * 0.1]).flat(), 2)); return q; };
// a card with its middle (or, for boughs, its foot) at c, spanned by u and v; light falls on it as on the crown round 'mid'
function card(o, cell, c, u, v, mid, shade, foot = false) {
  const [cx, cy] = cell, q = [[-1, foot ? 0 : -1], [1, foot ? 0 : -1], [1, 1], [-1, 1]].map(([a, b]) => c.clone().addScaledVector(u, a).addScaledVector(v, b * (foot ? 2 : 1)));
  for (const i of [0, 1, 2, 0, 2, 3]) { const p = q[i], n = p.clone().sub(mid); n.y = n.y * 1.1 + 0.8; n.normalize(); o.P.push(p.x, p.y, p.z); o.N.push(n.x, n.y, n.z); const s = shade(p); o.C.push(...(Array.isArray(s) ? s : [s, s, s])); o.U.push((cx + (i === 0 || i === 3 ? 0.012 : 0.988)) / 2, (cy + (i < 2 ? 0.012 : 0.988)) / 2); }
}
const V = (x, y, z) => new THREE.Vector3(x, y, z), mix = THREE.MathUtils.lerp, step = THREE.MathUtils.smoothstep;
export function tree(kind, v, snow) {
  const R = rng(31 + v * 101 + kind.length * 7), o = { P: [], N: [], C: [], U: [] }, parts = [], limb = (r0, r1, a, b, col = '#8a7a6a') => { const d = b.clone().sub(a), l = d.length(); parts.push(bark(new THREE.CylinderGeometry(r1, r0, l, 5, 1, true).translate(0, l / 2, 0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize())).translate(a.x, a.y, a.z), col)); };
  const spin = (n, a) => { const u = V(0, 1, 0).cross(n); if (u.lengthSq() < 0.01) u.set(1, 0, 0); u.normalize().applyAxisAngle(n, a); return [u, n.clone().cross(u)]; };
  // leaves on the outside of a lumpy crown, darker low down and inside
  const crown = (mid, rx, ry, n, size) => { for (let i = 0; i < n; i++) { const y = 1 - (i + 0.5) / n * 1.78, a = i * 2.39996 + R() * 0.5, h = Math.sqrt(Math.max(0, 1 - y * y)), k = 0.62 + 0.3 * R(), n0 = V(Math.cos(a) * h, y, Math.sin(a) * h), c = V(n0.x * rx * k, n0.y * ry * k, n0.z * rx * k).add(mid), f = n0.clone().add(V(R() - 0.5, R() - 0.2, R() - 0.5).multiplyScalar(1.1)).normalize(), [u, w] = spin(f, R() * 6.28), s = size * (0.8 + 0.4 * R()), tone = 0.86 + 0.34 * R(); card(o, [0, 0], c, u.multiplyScalar(s), w.multiplyScalar(s), mid, (p) => (0.55 + 1.0 * step((p.y - mid.y) / ry, -1.1, 1.0)) * tone); } };
  if (kind === 'conifer') {
    const h = 11.5 + R() * 3.5, w = 2.7 + R() * 0.7, tiers = 11; limb(0.26, 0.04, V(0, 0, 0), V(0, h * 0.96, 0)); const mid = V(0, h * 0.35, 0);
    for (let t = 0; t < tiers; t++) { const f = t / (tiers - 1), y = mix(1.5, h * 0.9, f), r = w * (1 - f) ** 0.85 + 0.45, n = f < 0.75 ? 5 : 3; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + t * 0.9 + R() * 0.4, l = r * (0.85 + 0.3 * R()), d = V(Math.cos(a), -0.34 + f * 0.7, Math.sin(a)).normalize(), side = V(-Math.sin(a), 0, Math.cos(a)), tone = 0.7 + 0.45 * R(), white = snow && R() < 0.75; card(o, [1, 0], V(0, y, 0), side.applyAxisAngle(d, (i % 2 ? 1 : -1) * (0.35 + 0.35 * R())).multiplyScalar(l * 0.56), d.multiplyScalar(l * 0.5), mid, (p) => { const out = Math.hypot(p.x, p.z) / r, s = (0.42 + 0.6 * out) * tone * (0.75 + 0.4 * f), q = white ? 11 * step(out, 0.3, 0.95) * (0.5 + 0.5 * f + 0.3 * tone) : 0; return [s + q, s + q * 1.03, s + q * 1.12]; }, true); } }
    for (const a of [0, 1.57]) card(o, [1, 0], V(0, h * 0.72, 0), V(Math.cos(a) * w * 0.3, 0, Math.sin(a) * w * 0.3), V(0, h * 0.145, 0), mid, () => 0.95, true);
  } else if (kind === 'shrub') { crown(V(0, 0.9, 0), 1.9 + R() * 0.5, 1.2, 9, 1.05); crown(V(1.2 - R() * 2.4, 0.7, 0.7), 1.4, 1.0, 5, 0.9); }
  else { // a broadleaf: trunk, a few limbs, and two or three masses of leaves; in winter twigs in their place
    const h = 5.6 + R() * 0.8; limb(0.42, 0.26, V(0, 0, 0), V(R() * 0.4, h * 0.6, 0), snow ? '#6f655c' : '#7d6d5c');
    const tops = [V(0, h + 1.2, 0), V(2.1 - R() * 0.8, h - 0.1, 0.9 - R() * 1.8), V(-1.9 + R() * 0.8, h + 0.3, R() * 2.4 - 1.2), V(0.4 - R(), h - 0.2, 2.0 * (v % 2 ? 1 : -1))];
    tops.forEach((p, i) => { limb(0.24, 0.07, V(0, h * 0.5 + i * 0.12, 0), p, snow ? '#6f655c' : '#7d6d5c');
      if (!snow) crown(p, (i ? 2.3 : 2.9) + R() * 0.5, (i ? 1.8 : 2.5) + R() * 0.4, i ? 11 : 17, 1.45);
      else for (let k = 0; k < 5; k++) { const a = k * 1.257 + R(), d = V(Math.cos(a) * 0.75, 0.9, Math.sin(a) * 0.75).normalize(), side = d.clone().cross(V(R() - 0.5, 0.2, R() - 0.5)).normalize(), l = 1.7 + R() * 0.6, s = 0.75 + R() * 0.4; card(o, [0, 1], V(0, h * 0.5 + i * 0.12, 0).lerp(p, 0.55 + k * 0.1), side.multiplyScalar(l), d.multiplyScalar(l), V(0, h, 0), () => [s, s, s * 1.03], true); } });
  }
  const m = mergeGeometries([done(o.P, o.N, o.C, o.U), ...parts]); m.computeBoundingSphere(); return m;
}

// ---- houses by region: timber and whitewash, Norman stone, Ardennes stone under snow. Each face knows what it is made of
// (skin: metres along, metres up, material), and the shader lays its stones, logs, tiles or thatch.
const STONE = 1, TILE = 2, LOGS = 3, PLASTER = 4, THATCH = 5, SNOW = 6, WINDOW = 7, PLANKS = 8;
export const WALLS = { key: 'houses', vsHead: 'attribute vec3 skin; varying vec3 vSkin;', vs: 'vSkin = skin;', fsHead: `varying vec3 vSkin; float hh(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
float nn(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(hh(i), hh(i + vec2(1, 0)), f.x), mix(hh(i + vec2(0, 1)), hh(i + vec2(1, 1)), f.x), f.y); }`,
  fs: /* glsl */ `{ int k = int(vSkin.z + 0.5); vec2 p = vSkin.xy; float px = max(fwidth(p.x), fwidth(p.y)), fineK = 1.0 - smoothstep(0.1, 0.45, px); vec3 t = vec3(1.0);
    if (k == 1) { float row = floor(p.y / 0.36), w = 0.55 + 0.25 * hh(vec2(row, 3.0)); vec2 c = vec2(floor(p.x / w + row * 0.47), row), f = vec2(fract(p.x / w + row * 0.47) * w, fract(p.y / 0.36) * 0.36), e = min(f, vec2(w, 0.36) - f); float joint = 1.0 - smoothstep(0.02, 0.05 + px, min(e.x, e.y)); t = vec3(0.74 + 0.46 * hh(c)) * mix(vec3(1.0), vec3(1.06, 0.98, 0.86), hh(c + 9.0)); t = mix(t, vec3(0.62, 0.6, 0.56), joint * 0.75); t = mix(vec3(0.94), t, fineK); }
    if (k == 2) { float row = floor(p.y / 0.34); vec2 c = vec2(floor(p.x / 0.3 + mod(row, 2.0) * 0.5), row); float down = fract(p.y / 0.34), side = abs(fract(p.x / 0.3 + mod(row, 2.0) * 0.5) - 0.5); t = vec3(0.72 + 0.5 * hh(c)) * (1.0 - 0.5 * smoothstep(0.72, 1.0, down)) * (1.0 - 0.3 * smoothstep(0.42, 0.5, side)); t = mix(vec3(0.88), t, fineK); t = mix(t, t * vec3(0.72, 0.86, 0.55), smoothstep(0.55, 0.8, nn(p * 0.6))); }
    if (k == 3) { float f = fract(p.y / 0.3), a = abs(f - 0.5) * 2.0; t = vec3(1.12 - 0.62 * a * a * a) * (0.8 + 0.35 * hh(vec2(floor(p.y / 0.3), 1.0))) * (0.85 + 0.3 * nn(vec2(p.x * 1.2, p.y * 14.0))); t = mix(vec3(0.85), t, fineK); }
    if (k == 4) { t = vec3(0.86 + 0.2 * nn(p * 1.3) + 0.08 * nn(p * 7.0)); t = mix(t, vec3(0.72, 0.42, 0.3) * (0.8 + 0.4 * hh(floor(vec2(p.x / 0.3 + mod(floor(p.y / 0.14), 2.0) * 0.5, p.y / 0.14)))), smoothstep(0.74, 0.78, nn(p * 0.55 + 4.0)) * 0.9); }
    if (k == 5) { t = vec3(0.68 + 0.5 * nn(vec2(p.x * 9.0, p.y * 0.9)) * mix(0.8, 1.0, fineK)) * (1.0 - 0.22 * smoothstep(0.8, 1.0, fract(p.y / 1.1 + 0.12 * nn(vec2(p.x * 2.0, 0.0))))); t *= mix(vec3(1.0), vec3(0.74, 0.84, 0.6), smoothstep(0.5, 0.8, nn(p * 0.5 + 2.0))); }
    if (k == 6) { float bare = smoothstep(0.7, 0.88, nn(p * vec2(0.4, 1.5)) * 0.8 + nn(p * 3.0) * 0.2); t = vec3(0.93 + 0.1 * nn(p * 2.0)); float tile = 0.75 + 0.5 * hh(floor(p / vec2(0.3, 0.34))); t = mix(t, vec3(0.26, 0.27, 0.3) * tile, bare); }
    if (k == 7) { vec2 q = abs(p); float frame = max(step(0.4, q.x), step(0.42, q.y)), bar = max(1.0 - step(0.05, q.x), 1.0 - step(0.035, abs(q.y - 0.14))); t = mix(vec3(0.05, 0.06, 0.075) + 0.2 * smoothstep(0.2, 0.9, nn(vW.xz * 1.7 + p * 1.2)), vec3(1.0), max(frame, bar)); }
    if (k == 8) { float a = abs(fract(p.x / 0.24) - 0.5) * 2.0; t = vec3(0.72 + 0.45 * hh(vec2(floor(p.x / 0.24), 5.0))) * (1.0 - 0.6 * smoothstep(0.86, 1.0, a) * fineK) * (0.85 + 0.3 * nn(vec2(p.x * 12.0, p.y * 1.1))); }
    if (k == 1 || k == 3 || k == 4 || k == 8) { t *= mix(vec3(0.62, 0.56, 0.48), vec3(1.0), smoothstep(-0.2, 1.3 + 0.7 * nn(vec2(p.x * 1.6, 0.0)), p.y)); t *= 1.0 - 0.22 * smoothstep(0.55, 0.85, nn(vec2(p.x * 2.6, p.y * 0.25))); }
    diffuseColor.rgb *= t; }` };
// say what a part is made of; faces are measured along x or z, and up the wall or the slope
function clad(g, kind) {
  const P = g.attributes.position, N = g.attributes.normal, S = new Float32Array(P.count * 3);
  for (let i = 0; i < P.count; i++) { const nx = Math.abs(N.getX(i)), ny = Math.abs(N.getY(i)), x = P.getX(i), y = P.getY(i), z = P.getZ(i), roof = kind === TILE || kind === THATCH || kind === SNOW; S[i * 3] = roof ? x : nx > 0.7 ? z : x; S[i * 3 + 1] = roof ? (ny > 0.95 ? z : y / Math.max(0.35, Math.sqrt(1 - ny * ny))) : ny > 0.7 ? z : y; S[i * 3 + 2] = kind; }
  g.setAttribute('skin', new THREE.BufferAttribute(S, 3)); return g;
}
const window_ = (w, h, x, y, z, s, trim) => { const g = solid(new THREE.PlaneGeometry(w, h).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z + s * 0.09), trim), S = new Float32Array(18), P = g.attributes.position; for (let i = 0; i < 6; i++) S.set([(P.getX(i) - x) / w, (P.getY(i) - y) / h, WINDOW], i * 3); g.setAttribute('skin', new THREE.BufferAttribute(S, 3)); return [g, box(w + 0.3, 0.12, 0.26, x, y - h / 2 - 0.05, z + s * 0.08, trim), box(w + 0.3, 0.16, 0.18, x, y + h / 2 + 0.06, z + s * 0.04, trim)]; };
const build = (list) => join(list.flat(4).map((g) => (g.attributes.skin ? g : clad(g, 0))));
const LOOKS = {
  prokhorovka: { walls: [['#d3cbb6', PLASTER], ['#86694a', LOGS], ['#c9bfa6', PLASTER], ['#8f7250', LOGS], ['#8d7a5e', PLANKS]], roofs: [['#93805a', THATCH], ['#6b655a', PLANKS], ['#9a865c', THATCH], ['#7a5a48', TILE], ['#8a7853', THATCH]], trim: '#6d8895', h: 2.6, pitch: 2.1 },
  omaha: { walls: [['#b9ab8e', STONE], ['#c4b89d', STONE], ['#a99c82', STONE], ['#c9bda4', PLASTER], ['#9f9279', STONE]], roofs: [['#5b6068', TILE], ['#8d5e48', TILE], ['#50555c', TILE], ['#646a70', TILE], ['#7d5643', TILE]], trim: '#d9d4c4', h: 4.6, pitch: 2.9 },
  bastogne: { walls: [['#9c958a', STONE], ['#c0b9ab', PLASTER], ['#8a8479', STONE], ['#aba08c', STONE], ['#7d6c5a', PLANKS]], roofs: Array(5).fill(['#e2e8ef', SNOW]), trim: '#8b847c', h: 4.8, pitch: 3.0 },
  italy: { walls: [['#c9ab7c', PLASTER], ['#cbbb9b', PLASTER], ['#b98f6b', PLASTER], ['#b5a68a', STONE], ['#a89a80', STONE]], roofs: [['#94705a', TILE], ['#8a6754', TILE], ['#9a765c', TILE], ['#8d6a56', TILE], ['#836452', TILE]], trim: '#d6ccb6', h: 5.2, pitch: 1.5 },
  city: { walls: [['#a59a86', PLASTER], ['#8f8474', PLASTER], ['#a08a78', PLASTER], ['#978d7d', PLASTER], ['#8a8072', STONE]], roofs: [['#5f5650', TILE], ['#6e4f43', TILE], ['#57534f', TILE], ['#65493f', TILE], ['#5a5550', TILE]], trim: '#b8ad99', h: 9.6, pitch: 1.6 },
  desert: { walls: [['#c8b08a', PLASTER], ['#d6c7a8', PLASTER], ['#bda27a', PLASTER], ['#cdb793', PLASTER], ['#b89c76', PLASTER]], trim: '#8d7a5c' } };
function gable(w, d, h, p, [wall, wk], [roof, rk], x = 0, z = 0) { // ridge along x
  const e = 0.4, tri = (s) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(s > 0 ? [w / 2, h, d / 2, w / 2, h, -d / 2, w / 2, h + p, 0] : [-w / 2, h, -d / 2, -w / 2, h, d / 2, -w / 2, h + p, 0], 3)); return clad(solid(g, wall), wk); }, l = Math.hypot(d / 2 + e, p * (1 + 2 * e / d)), a = Math.atan2(p, d / 2), thick = rk === THATCH ? 0.42 : rk === SNOW ? 0.3 : 0.16;
  return [clad(box(w, h + 0.8, d, 0, h / 2 - 0.4, 0, wall), wk), tri(1), tri(-1), ...[-1, 1].map((s) => clad(solid(new THREE.BoxGeometry(w + 2 * e, thick, l).translate(0, thick / 2, l / 2).rotateX(s > 0 ? a : Math.PI - a).translate(0, h + p, 0), roof), rk)), tube('x', thick * 0.6 + 0.06, w + 2 * e, 0, h + p + thick * 0.55, 0, rk === THATCH ? '#7d6c49' : rk === SNOW ? '#e6ebf1' : roof, thick * 0.6 + 0.06, 6),
    ...[-1, 1].flatMap((q) => [-1, 1].map((s) => solid(new THREE.BoxGeometry(0.1, 0.24, l).translate(q * (w / 2 + e + 0.03), 0.0, l / 2).rotateX(s > 0 ? a : Math.PI - a).translate(0, h + p, 0), '#5d5347')))].map((g) => g.translate(x, 0, z));
}
// flat roofs behind a low parapet, small windows, a walled yard
function flat(v) {
  const K = LOOKS.desert, [wall, kind] = K.walls[v], w = [8, 7, 10, 6, 14][v], d = [6, 7, 6, 6, 8][v], h = [3.4, 3.8, 3.2, 5.6, 4][v], g = [], block = (w, h, d, x, z) => { g.push(clad(box(w, h + 0.8, d, x, h / 2 - 0.4, z, wall), kind), box(w - 0.5, 0.06, d - 0.5, x, h + 0.02, z, '#a8926d')); for (const s of [-1, 1]) g.push(clad(box(w, 0.5, 0.28, x, h + 0.22, z + s * (d / 2 - 0.14), wall), kind), clad(box(0.28, 0.5, d, x + s * (w / 2 - 0.14), h + 0.22, z, wall), kind)); };
  block(w, h, d, 0, 0); if (v === 2) block(4.5, 2.7, 4, -w / 2 - 1.8, 1); if (v === 3) block(4.6, 2.9, 5, w / 2 + 2, 0.4);
  for (const s of [-1, 1]) { const n = Math.floor(w / 2.8); for (let i = 0; i < n; i++) for (const y of h > 5 ? [1.9, 4.3] : [2.1]) g.push(box(0.55, 0.8, 0.1, (i - (n - 1) / 2) * 2.7, y, s * (d / 2 + 0.01), '#2c2620')); }
  g.push(clad(box(1.1, 2.1, 0.12, w * 0.12, 1.0, d / 2 + 0.02, '#5b6a63'), PLANKS)); if (v < 3) for (const [a, b, x, z] of [[w, 0.3, 0, d / 2 + 4], [0.3, 4, -w / 2 + 0.15, d / 2 + 2], [0.3, 4, w / 2 - 0.15, d / 2 + 2]]) g.push(clad(box(a, 1.9, b, x, 0.6, z, wall), kind));
  return scale(build(g), 0.155);
}
// the white tomb of a holy man, as at Sidi Rezegh: a cube with a dome
const tomb = () => scale(build([clad(box(6.4, 5, 6.4, 0, 2.1, 0, '#ddd6c4'), PLASTER), box(6.8, 0.4, 6.8, 0, 4.7, 0, '#d2c9b4'), tube('y', 2.7, 0.9, 0, 5.2, 0, '#ddd6c4', 2.7, 16), solid(new THREE.SphereGeometry(2.7, 18, 9, 0, 6.283, 0, 1.571).translate(0, 5.6, 0), '#e2dccb', true), tube('y', 0.08, 1.1, 0, 8.7, 0, '#6b5a35', 0.08, 6), clad(box(1.4, 2.4, 0.12, 0, 1.2, 3.22, '#5b6a63'), PLANKS), ...[-1, 1].flatMap((x) => [-1, 1].map((z) => solid(new THREE.ConeGeometry(0.45, 1, 4).translate(x * 3, 5.3, z * 3), '#d2c9b4')))]), 0.16);
export function house(style, v) {
  if (style === 'desert') return flat(v);
  const K = LOOKS[style], w = [8, 10, 7, 12, 16][v], d = [6, 6.5, 6, 6.5, 8][v], h = K.h * [1, 1, 1.35, 0.9, 1.1][v], wall = K.walls[v], roof = K.roofs[v], g = [gable(w, d, h, K.pitch, wall, roof)], n = Math.floor(w / 2.6), snow = style === 'bastogne';
  const shut = { prokhorovka: '#4f7184', omaha: '#74808a', bastogne: '#5b6b58', italy: '#4f6350', city: '#5d5a50' }[style];
  for (const s of [-1, 1]) for (let i = 0; i < n; i++) { const x = (i - (n - 1) / 2) * 2.5; if (v === 4) continue; for (const y of h > 8 ? [1.6, 4.2, 6.8, h - 1.1].slice(0, h > 9 ? 4 : 3) : h > 4 ? [1.6, h - 1.1] : [1.55]) if (!(i === 1 && s > 0 && y < 2)) { g.push(window_(0.95, 1.2, x, y, s * d / 2, s, K.trim)); if ((i + v) % 3 !== 2) for (const q of [-1, 1]) g.push(clad(box(0.46, 1.25, 0.07, x + q * 0.76, y, s * (d / 2 + 0.05), shut), PLANKS)); } else g.push(clad(box(1.0, 2.1, 0.1, x, 1.05, d / 2 + 0.03, '#5d4a38'), PLANKS), box(1.3, 0.16, 0.2, x, 2.18, d / 2 + 0.05, K.trim), box(1.5, 0.22, 0.7, x, 0.06, d / 2 + 0.35, '#8b857a')); }
  for (const s of [-1, 1]) if (v !== 4) g.push(window_(0.8, 1.0, 0, h > 4 ? h * 0.72 : 1.5, 0, 1, K.trim).map((q) => q.rotateY(s * Math.PI / 2).translate(s * w / 2, 0, 0)));
  if (v === 4) g.push(clad(box(2.8, 2.8, 0.1, 0, 1.4, d / 2 + 0.03, '#5a4836'), PLANKS), box(3.2, 0.25, 0.2, 0, 2.9, d / 2 + 0.05, '#4e4338')); else g.push(clad(box(0.8, 2.0, 0.8, w * 0.3, h + K.pitch + 0.1, 0, style === 'prokhorovka' ? '#8f5a45' : '#857a6d'), STONE), snow ? box(0.95, 0.2, 0.95, w * 0.3, h + K.pitch + 1.15, 0, '#e2e7ee') : box(1.0, 0.16, 1.0, w * 0.3, h + K.pitch + 1.12, 0, '#6f675d'), tube('y', 0.17, 0.45, w * 0.3, h + K.pitch + 1.4, 0, '#8c4e37', 0.14, 8));
  if (v === 3) g.push(gable(5, 5, h * 0.7, K.pitch * 0.7, wall, roof, -w / 2 - 1.5, 1.2)); return scale(build(g), 0.155);
}
export function church(style) {
  if (style === 'desert') return tomb();
  const K = LOOKS[style], tall = style === 'italy' ? 2.4 : 11, ru = style === 'prokhorovka', wall = ru ? ['#e2ddce', PLASTER] : K.walls[0], roof = ru ? ['#587a63', 0] : K.roofs[0], g = [gable(15, 7.5, 6.5, 3.8, wall, roof)], arch = (w, h, x, y, z, s) => { const q = new THREE.Shape(); q.moveTo(-w / 2, -h / 2); q.lineTo(w / 2, -h / 2); q.lineTo(w / 2, h / 2 - w / 2); q.absarc(0, h / 2 - w / 2, w / 2, 0, Math.PI, false); const on = (k, c, o) => solid(new THREE.ShapeGeometry(q, 6).scale(k, 1 + (k - 1) * w / h, 1).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z + s * o), c); return [on(1.35, K.trim, 0.05), on(1, '#262b30', 0.08)]; };
  for (const s of [-1, 1]) for (let i = 0; i < 4; i++) g.push(arch(1.0, 2.9, -5.6 + i * 3.2, 3.6, s * 3.75, s), clad(box(0.5, 5.4, 0.8, -7.2 + i * 3.2, 2.5, s * 3.95, wall[0]), wall[1]));
  g.push(clad(box(4.6, 13, 4.6, 8.4, 6.5, 0, wall[0]), wall[1]), box(5.0, 0.4, 5.0, 8.4, 13, 0, K.trim), box(4.9, 0.25, 4.9, 8.4, 8.6, 0, K.trim), [-1, 1].map((s) => [arch(1.3, 2.3, 8.4, 10.9, s * 2.3, s), arch(1.3, 2.3, 0, 10.9, 2.3, 1).map((q) => q.rotateY(s * Math.PI / 2).translate(8.4, 0, 0))]), arch(1.7, 3.2, 0, 1.6, 2.3, 1).map((q) => q.rotateY(Math.PI / 2).translate(8.4, 0, 0)), tube('x', 0.7, 0.06, 10.72, 7.0, 0, '#e8e2d0', 0.7, 16));
  if (ru) g.push(tube('y', 1.7, 2, 8.4, 14, 0, wall[0], 1.7, 14), solid(new THREE.SphereGeometry(2.1, 18, 12).scale(1, 1.15, 1).translate(8.4, 16.6, 0), '#587a63', true), solid(new THREE.ConeGeometry(0.7, 2.6, 12).translate(8.4, 19.6, 0), '#587a63', true), box(0.12, 1.5, 0.12, 8.4, 21.4, 0, '#b59a4e'), box(0.12, 0.12, 0.8, 8.4, 21.6, 0, '#b59a4e'), tube('y', 1.4, 2.4, -1, 11, 0, wall[0], 1.4, 14), solid(new THREE.SphereGeometry(1.8, 18, 12).translate(-1, 13, 0), '#587a63', true));
  else g.push(clad(solid(new THREE.ConeGeometry(3.4, tall, 4).rotateY(Math.PI / 4).translate(8.4, 13.1 + tall / 2, 0), style === 'omaha' ? '#575c63' : style === 'italy' ? '#8c6853' : '#c9d1db'), style === 'bastogne' ? SNOW : TILE), box(0.12, 1.6, 0.12, 8.4, 13.7 + tall, 0, '#33312e'), box(0.12, 0.12, 0.9, 8.4, 14 + tall, 0, '#33312e'));
  return scale(build(g), 0.135);
}
