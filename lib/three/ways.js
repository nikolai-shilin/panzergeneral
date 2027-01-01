// Roads, railways and trodden ground. Roads are a picture of the distance to the nearest road, which the ground shader turns into
// ruts, cobbles and verges, so that their edges stay sharp from close by. Railways are laid as an embankment with sleepers and rails.
import * as THREE from 'three';
import { solid, join } from './build.js';
import { clad, METRE, TRACK, STEEL, EARTH } from './scenery.js';
import { finish } from './buildings.js';

const FAR = 3; // map units to 255 in the first channel
// first channel: how far to a road; second: how much of the ground is paved (over 0.8 the carriageway, below it the pavement beside it); third: how trodden
// it is; fourth: how much of the sky is hidden there, under trees and along walls
export class Ways {
  constructor(n, fine) { this.n = n; this.k = Math.min(fine ? 7 : 4, 2048 / n.w); this.w = Math.round(n.w * this.k); this.h = Math.round(n.h * this.k); this.d = new Uint8Array(this.w * this.h * 4); for (let o = 0; o < this.d.length; o += 4) this.d[o] = 255; this.texture = new THREE.DataTexture(this.d, this.w, this.h); this.texture.magFilter = THREE.LinearFilter; this.texture.minFilter = THREE.LinearMipmapLinearFilter; this.texture.generateMipmaps = true; this.texture.anisotropy = 4; this.texture.needsUpdate = true; }
  each(x0, z0, x1, z1, f) { const { n, k, w, h } = this, a = Math.max(0, Math.floor((x0 - n.x0) * k)), b = Math.min(w - 1, Math.ceil((x1 - n.x0) * k)), c = Math.max(0, Math.floor((z0 - n.z0) * k)), e = Math.min(h - 1, Math.ceil((z1 - n.z0) * k)); for (let j = c; j <= e; j++) for (let i = a; i <= b; i++) f((j * w + i) * 4, n.x0 + (i + 0.5) / k, n.z0 + (j + 0.5) / k); }
  road(pts, half = 0) { for (let i = 1; i < pts.length; i++) { const [a, b] = pts[i - 1], [c, d] = pts[i], l2 = (c - a) ** 2 + (d - b) ** 2; if (!l2) continue; const R = 1.6; this.each(Math.min(a, c) - R, Math.min(b, d) - R, Math.max(a, c) + R, Math.max(b, d) + R, (o, x, z) => { const t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l2)), v = Math.max(0, Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) + half) / FAR * 255; if (v < this.d[o]) this.d[o] = v; }); } }
  // a soft round patch: channel 1 paved, 2 trodden
  patch(ch, x, z, r, most = 1) { this.each(x - r, z - r, x + r, z + r, (o, a, b) => { const f = 1 - Math.hypot(a - x, b - z) / r; if (f > 0) this.d[o + ch] = Math.max(this.d[o + ch], Math.min(1, f * 2) * most * 255); }); }
  // an oblong, w by d, turned like the houses: ch 1 a piece of street with a pavement along both long sides, 3 the shade round a building
  oblong(ch, x, z, turn, w, d, most = 1, soft = 0.5) { const c = Math.cos(turn), s = Math.sin(turn), R = Math.hypot(w, d) / 2 + soft; this.each(x - R, z - R, x + R, z + R, (o, a, b) => { const u = Math.abs((a - x) * c - (b - z) * s) - w / 2, v = Math.abs((a - x) * s + (b - z) * c), q = v - d / 2; let f; if (ch === 1) { f = Math.min(1, 0.4 - Math.max(u, q) * 1.9); } else { const out = Math.hypot(Math.max(0, u), Math.max(0, q)); if (out > soft) return; f = (1 - out / soft) ** 1.5 * most; } if (f * 255 > this.d[o + ch]) this.d[o + ch] = f * 255; }); }
  // the shade under a tree: deepest at the trunk
  under(x, z, r, most) { this.each(x - r, z - r, x + r, z + r, (o, a, b) => { const f = 1 - ((a - x) ** 2 + (b - z) ** 2) / (r * r); if (f > 0) { const v = this.d[o + 3] / 255, k = f * most; this.d[o + 3] = Math.max(v, k, 1 - (1 - v) * (1 - k * 0.45)) * 255; } }); }
  read(x, z, ch) { const { n, k, w, h } = this, i = Math.floor((x - n.x0) * k), j = Math.floor((z - n.z0) * k); return i < 0 || j < 0 || i >= w || j >= h ? 0 : this.d[(j * w + i) * 4 + ch] / 255; }
  done() { this.texture.needsUpdate = true; }
}

// the ground's side of it. Leaves in 'way' how much of a place is road. Needs gN, gF, eye, uSnowK and uDry of the ground shader.
export const WAYS_GLSL = /* glsl */ `
uniform sampler2D uWays; uniform vec4 uStrips[6]; uniform vec4 uStripSize; float way = 0.0;
vec2 cobble(vec2 p) { vec2 g = p * vec2(11.0, 14.0); g.x += mod(floor(g.y), 2.0) * 0.5; vec2 c = floor(g), f = abs(fract(g) - 0.5); return vec2(fract(sin(dot(c, vec2(12.9, 78.2))) * 43758.5), smoothstep(0.36, 0.5, max(f.x, f.y))); }
// det: the picture of grass, clods, stones and ripples (meadow.js), 0.5 in the middle
vec3 waysOn(vec3 c, vec3 xz, vec2 uv, vec3 gN, vec3 gF, float gB, float eye, float cold, float dry, vec4 det) {
  vec4 w = texture2D(uWays, uv); float d = w.r * ${FAR.toFixed(1)}, px = max(fwidth(d), 0.015), fine = 1.0 - smoothstep(38.0, 95.0, eye), rag = (gF.r - 0.5) * 0.07 + (gN.g - 0.5) * 0.12, grit = 0.62 + 0.76 * mix(0.5, det.b, fine), clods = 0.6 + 0.8 * mix(0.5, det.g, fine);
  vec3 earth = mix(mix(vec3(0.44, 0.315, 0.18), vec3(0.6, 0.44, 0.25), dry), vec3(0.5, 0.515, 0.54), cold), grey = mix(vec3(0.3, 0.27, 0.225), vec3(0.56, 0.57, 0.58), cold);
  c = mix(c, mix(vec3(0.115, 0.1, 0.045), vec3(0.55, 0.6, 0.68), cold) * (0.6 + 0.8 * det.g), smoothstep(0.35, 0.9, w.a + (gN.r - 0.5) * 0.3) * mix(0.62, 0.3, max(cold, dry))); // old leaves and moss under the trees
  float trod = smoothstep(0.22, 0.75, w.b + (gN.r - 0.5) * 0.45 + (gF.g - 0.5) * 0.14 + (det.g - 0.5) * 0.3 * fine); c = mix(c, earth * mix(clods, grit, 0.35), trod * 0.78);
  // streets of setts with a kerb and a slabbed pavement
  vec2 stones = cobble(xz.xz); float near = (1.0 - 0.7 * cold) * (1.0 - smoothstep(18.0, 48.0, eye)); vec3 setts = grey * mix(1.0, (0.8 + 0.4 * stones.x) * (1.0 - 0.45 * stones.y), near) * (0.86 + 0.28 * gN.g);
  vec2 q = abs(fract(vec2(xz.x * 0.949 - xz.z * 0.315, xz.x * 0.315 + xz.z * 0.949) * 5.0) - 0.5); vec3 slabs = mix(vec3(0.36, 0.33, 0.275), vec3(0.62, 0.64, 0.66), cold) * (0.9 + 0.2 * gN.b) * (1.0 - 0.3 * smoothstep(0.44, 0.49, max(q.x, q.y)) * near);
  float g = w.g, gp = max(fwidth(g), 0.02), street = smoothstep(0.8 - gp, 0.8 + gp, g), paved = smoothstep(0.4 - gp, 0.4 + gp, g), kerb = (1.0 - smoothstep(0.0, 0.05 + gp, abs(g - 0.8))) * paved; vec3 paving = mix(slabs, setts, street) * (1.0 + 0.28 * kerb * fine) * (1.0 - 0.18 * smoothstep(0.55, 0.8, gN.r)); paving = mix(paving, earth * grit * 0.8, smoothstep(0.62, 0.8, gN.b * 0.7 + gF.r * 0.3) * 0.5);
  float verge = 1.0 - smoothstep(0.42, 0.95, d + rag); c = mix(c, mix(c * vec3(0.8, 0.84, 0.68), earth * clods, 0.35), verge * 0.75 * (1.0 - paved)); c = mix(c, paving, paved);
  way = 1.0 - smoothstep(0.45 - px, 0.45 + px + 0.05, d + rag * (1.0 - 0.8 * paved) + (det.r - 0.5) * 0.09 * fine); float rut = smoothstep(0.11, 0.02, abs(d - 0.23 + (gN.r - 0.5) * 0.05)), mid = 1.0 - smoothstep(0.04, 0.14, d + rag * 0.4);
  vec3 track = earth * mix(grit, clods, 0.4) * (0.95 + 0.16 * (gN.r - 0.5)); track *= 1.0 - 0.26 * rut * mix(0.6, 1.0, fine); track = mix(track, mix(c * 0.92, track * 1.18, max(cold, dry)), mid * (1.0 - rut) * mix(0.35, 0.6, fine) * smoothstep(0.3, 0.55, gN.g));
  c = mix(c, mix(track, paving, paved), way); return c * (1.0 - mix(0.5, 0.36, cold) * smoothstep(0.0, 1.0, w.a) * (1.0 - 0.4 * way));
}
// the runways: worn earth, sand or packed snow, a pale outline, and the wheel marks down the middle. uStrips: middle and direction; uStripSize: half length, half width
vec3 stripsOn(vec3 c, vec3 xz, vec3 gN, vec3 gF, float eye, float cold, float dry) {
  for (int i = 0; i < 6; i++) { vec4 s = uStrips[i]; if (s.z == 0.0 && s.w == 0.0) continue; vec2 q = xz.xz - s.xy; q = abs(vec2(dot(q, s.zw), dot(q, vec2(-s.w, s.z)))); vec2 h = uStripSize.xy; float o = max(q.x - h.x, q.y - h.y), px = max(fwidth(o), 0.02); if (o > 1.0) continue; float on = 1.0 - smoothstep(-px, px, o + (gN.r - 0.5) * 0.06);
    vec3 lane = mix(mix(vec3(0.42, 0.4, 0.29), vec3(0.58, 0.49, 0.35), dry), vec3(0.62, 0.66, 0.7), cold) * (0.88 + 0.24 * gF.g) * (0.94 + 0.12 * step(0.5, fract(q.y * 1.1))); lane *= 0.9 + 0.2 * fract(sin(dot(floor(vec2(dot(xz.xz - s.xy, s.zw), dot(xz.xz - s.xy, vec2(-s.w, s.z))) * vec2(1.0, 1.3)), vec2(12.9, 78.2))) * 43758.5); // slabs, some laid later than others
    lane = mix(lane, lane * vec3(0.72, 0.66, 0.6), smoothstep(0.75, 0.2, q.y) * (0.45 + 0.3 * gN.g)); lane = mix(lane, c * 0.9, smoothstep(0.58, 0.72, gF.r * 0.5 + gN.b * 0.5) * smoothstep(0.2, 1.2, q.y) * 0.6); // grass and dirt come through
    c = mix(c, lane, on * 0.92); float edge = 1.0 - smoothstep(0.07 + px * 0.5, 0.09 + px, abs(o + 0.2)), dash = step(0.35, fract((q.x + q.y) * 0.5)), mid = (1.0 - smoothstep(0.05 + px * 0.5, 0.07 + px, q.y)) * step(0.5, fract(q.x * 0.55 + 0.25)) * step(q.x, h.x - 1.9), sill = step(h.x - 1.5, q.x) * step(q.x, h.x - 0.5) * step(0.45, fract(q.y * 1.6)) * step(q.y, h.y - 0.45);
    c = mix(c, mix(vec3(0.76, 0.75, 0.7), vec3(0.16, 0.17, 0.18), cold), max(edge * dash, max(mid, sill)) * (0.35 + 0.6 * smoothstep(0.3, 0.55, gF.g * 0.6 + gN.r * 0.4))); way = max(way, on); } return c;
}`;

// The earth out of anti-tank ditches, along both sides of every leg [[x, z], [x, z]]: a high bank behind the ditch, a low one before it, both
// lying on the land as it is. ok: may it lie there? A bank runs out where it ends.
export function ditches(legs, ground, ok) {
  const T = []; for (const [[a, b], [c, d]] of legs) {
    const l = Math.hypot(c - a, d - b), n = Math.max(2, Math.round(l / 0.4)), dx = (c - a) / l, dz = (d - b) / l, rows = [];
    for (let i = 0; i <= n; i++) { const x = a + (c - a) * i / n, z = b + (d - b) * i / n, free = ok(x, z), lump = 0.8 + 0.25 * Math.sin(x * 2.3 + z * 3.1) + 0.12 * Math.sin(x * 5.7 - z * 4.3); rows.push([[0.36, -0.04], [0.62, 0.2], [0.95, 0.26], [1.5, -0.05], [-0.36, -0.04], [-0.6, 0.1], [-0.8, 0.11], [-1.15, -0.05]].map(([v, h]) => { const p = x - dz * v, q = z + dx * v; return [p / METRE, (ground(p, q) + (h > 0 && free ? h * lump : Math.min(h, free ? 1 : -0.1))) / METRE, q / METRE]; })); }
    for (let i = 1; i <= n; i++) for (const s of [0, 1, 2, 4, 5, 6]) { const A = rows[i - 1][s], B = rows[i - 1][s + 1], C = rows[i][s], D = rows[i][s + 1]; T.push(...(s < 4 ? [A, B, C, C, B, D] : [A, C, B, B, C, D]).flat()); }
  }
  if (!T.length) return null; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(T, 3)); return finish([clad(solid(g, '#8f7a58'), EARTH)], METRE);
}
// a railway along pts, which are close together; at the bridges it has its own
export function railway(pts, ground, onDeck) {
  const P = [[...pts[0], 0]]; let run = 0; for (let i = 1; i < pts.length; i++) { const [a, b] = pts[i - 1], [c, d] = pts[i], l = Math.hypot(c - a, d - b), k = Math.max(1, Math.round(l / 0.5)); if (!l) continue; for (let j = 1; j <= k; j++) P.push([a + (c - a) * j / k, b + (d - b) * j / k, run + l * j / k]); run += l; }
  const dir = P.map((_, i) => { const a = P[Math.max(0, i - 2)], b = P[Math.min(P.length - 1, i + 2)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; }), high = P.map(([x, z], i) => { const [c, s] = dir[i]; return Math.max(ground(x, z), ground(x - s * 0.45, z + c * 0.45), ground(x + s * 0.45, z - c * 0.45)); });
  const ys = high.map((y, i) => { let s = 0, n = 0; for (let j = Math.max(0, i - 3); j <= Math.min(high.length - 1, i + 3); j++) { s += high[j]; n++; } return Math.max(y, s / n) + 0.05; }), beds = [], rails = [], skin = [];
  const at = (i, v, up) => [P[i][0] - dir[i][1] * v, ys[i] + up, P[i][1] + dir[i][0] * v], quad = (to, i, v0, y0, v1, y1, s) => { const a = at(i - 1, v0, y0), b = at(i - 1, v1, y1), c = at(i, v0, y0), d = at(i, v1, y1); to.push(...a, ...b, ...c, ...c, ...b, ...d); if (s) for (const [k, v] of [[i - 1, v0], [i - 1, v1], [i, v0], [i, v0], [i - 1, v1], [i, v1]]) skin.push(P[k][2] / METRE, v / METRE, TRACK, 99); };
  for (let i = 1; i < P.length; i++) { if (onDeck(P[i][0], P[i][1]) && onDeck(P[i - 1][0], P[i - 1][1])) continue; quad(beds, i, -0.78, -0.46, -0.36, 0, 1); quad(beds, i, -0.36, 0, 0.36, 0, 1); quad(beds, i, 0.36, 0, 0.78, -0.46, 1); for (const v of [-0.17, 0.17]) { quad(rails, i, v - 0.02, 0.045, v + 0.02, 0.045); quad(rails, i, v - 0.026, 0, v - 0.02, 0.045); quad(rails, i, v + 0.02, 0.045, v + 0.026, 0); } }
  if (!beds.length) return null; const geo = (p, col) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(g, col); }, bed = geo(beds, '#ffffff'); bed.setAttribute('skin', new THREE.Float32BufferAttribute(skin, 4)); return join([bed, clad(geo(rails, '#8f8b85'), STEEL)]);
}
// where the poles of a telegraph line stand: every 5 units along a way, off to one side
export function poles(pts, side, step, ok) { const out = []; let run = step / 2; for (let i = 1; i < pts.length; i++) { const [a, b] = pts[i - 1], [c, d] = pts[i], l = Math.hypot(c - a, d - b); if (!l) continue; while (run <= l) { const x = a + (c - a) * run / l - (d - b) / l * side, z = b + (d - b) * run / l + (c - a) / l * side; out.push(ok(x, z) ? [x, z, Math.atan2(-(d - b), c - a)] : null); run += step; } run -= l; } return out; }
export function wires(lines, ground) { // two sagging wires from each pole to the next
  const P = []; for (const line of lines) for (let i = 1; i < line.length; i++) { const p = line[i - 1], q = line[i]; if (!p || !q) continue; const a = ground(p[0], p[1]) + 6.7 * METRE, b = ground(q[0], q[1]) + 6.7 * METRE; for (const s of [-0.72, 0.72]) { const v = s * METRE, dot = (t) => [p[0] + (q[0] - p[0]) * t + Math.sin(p[2]) * v, a + (b - a) * t - 0.55 * t * (1 - t), p[1] + (q[1] - p[1]) * t + Math.cos(p[2]) * v]; for (let k = 0; k < 6; k++) P.push(...dot(k / 6), ...dot((k + 1) / 6)); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); return g;
}
