// The houses, barns and churches of each region. The trees are in trees.js.
import * as THREE from 'three';
import { solid, box, tube, join } from './build.js';

export const scale = (g, s) => { g.scale(s, s, s); return g; };

// ---- houses by region: timber and whitewash, Norman stone, Ardennes stone under snow. Each face knows what it is made of
// (skin: metres along, metres up, material), and the shader lays its stones, logs, tiles or thatch.
const TILE = 2, PLASTER = 4, THATCH = 5, SNOW = 6, WINDOW = 7;
export const STONE = 1, LOGS = 3, PLANKS = 8, STEEL = 9; // these also for the bridges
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
    if (k == 9) { float rust = smoothstep(0.56, 0.8, nn(p * vec2(0.9, 0.5)) * 0.7 + nn(p * 5.0) * 0.3); vec2 q = abs(fract(p / vec2(0.5, 0.3)) - 0.5) * vec2(0.5, 0.3); t = mix(vec3(0.9 + 0.2 * nn(p * 1.7)), vec3(1.15, 0.72, 0.5), rust * 0.7) * (1.0 + 0.2 * (1.0 - smoothstep(0.03, 0.05, length(q))) * fineK); }
    if (k == 1 || k == 3 || k == 4 || k == 8) { t *= mix(vec3(0.62, 0.56, 0.48), vec3(1.0), smoothstep(-0.2, 1.3 + 0.7 * nn(vec2(p.x * 1.6, 0.0)), p.y)); t *= 1.0 - 0.22 * smoothstep(0.55, 0.85, nn(vec2(p.x * 2.6, p.y * 0.25))); }
    diffuseColor.rgb *= t; }` };
// say what a part is made of; faces are measured along x or z, and up the wall or the slope
export function clad(g, kind) {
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
