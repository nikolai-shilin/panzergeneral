// The farmland: fields with straight edges between narrow balks, each with its own crop and its own direction of the rows. What grows goes by
// the country and the month of the battle. The ground shader draws the fields, and grain, shocks and stubble stand where at() says.
import * as THREE from 'three';

export const PASTURE = 0, WHEAT = 1, STUBBLE = 2, ROOTS = 3, PLOUGHED = 4, HAY = 5, YOUNG = 6; // the numbers the shader knows
// how large a country cuts its land, in map units: one stretch of fields that lie the same way, how wide and how long a field is
const SIZE = { prokhorovka: [54, 11, 22], omaha: [34, 6.5, 11], italy: [30, 5.5, 10] };
// shares of the crops by season; what is left over is pasture
const SEASONS = {
  spring: [[YOUNG, 0.36], [PLOUGHED, 0.16], [HAY, 0.08]], early: [[YOUNG, 0.2], [WHEAT, 0.2], [ROOTS, 0.14], [HAY, 0.16]],
  harvest: [[WHEAT, 0.32], [STUBBLE, 0.22], [ROOTS, 0.13], [HAY, 0.1], [PLOUGHED, 0.03]], autumn: [[STUBBLE, 0.25], [PLOUGHED, 0.17], [ROOTS, 0.13], [YOUNG, 0.1], [HAY, 0.06]],
};
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
export const seasonOf = (date) => { const m = MONTHS.findIndex((n) => date.includes(n)); return m < 2 || m > 8 ? 'autumn' : m < 5 ? 'spring' : m === 5 ? 'early' : m < 8 ? 'harvest' : 'autumn'; };

const hash = (a, b, c = 0) => { let h = Math.imul(a | 0, 374761393) ^ Math.imul(b | 0, 668265263) ^ Math.imul(c | 0, 2147483647 - 1640531527); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
// box: { x0, z0, w, h }; good(x, z): may a field have its middle here
export class Fields {
  constructor(box, { style = 'prokhorovka', season = 'harvest', good = () => true, k = 3 } = {}) {
    const [Q, V, U] = SIZE[style] || SIZE.prokhorovka; Object.assign(this, { box, Q, V, U, good, crops: SEASONS[season], known: new Map(), k: Math.min(k, 2048 / Math.max(box.w, box.h)) });
    this.w = Math.round(box.w * this.k); this.h = Math.round(box.h * this.k);
  }
  // the stretch of land a point belongs to: the nearest of scattered middles, and how far its border is
  stretch(x, z) {
    const { Q } = this, i = Math.floor(x / Q), j = Math.floor(z / Q); let a = 1e9, b = 1e9, A = null, B = null;
    for (let q = -1; q <= 1; q++) for (let p = -1; p <= 1; p++) { const I = i + p, J = j + q, px = (I + 0.15 + 0.7 * hash(I, J, 1)) * Q, pz = (J + 0.15 + 0.7 * hash(I, J, 2)) * Q, d = (px - x) ** 2 + (pz - z) ** 2; if (d < a) { b = a; B = A; a = d; A = [I, J, px, pz]; } else if (d < b) { b = d; B = [I, J, px, pz]; } }
    return [A, (b - a) / (2 * Math.hypot(A[2] - B[2], A[3] - B[3]))];
  }
  // { type, turn: direction of the rows, tone: 0 to 1, edge: how far the balk is }
  at(x, z) {
    const { U, V } = this, [[I, J, px, pz], rim] = this.stretch(x, z), turn = hash(I, J, 3) * Math.PI, c = Math.cos(turn), s = Math.sin(turn), u = (x - px) * c + (z - pz) * s, v = (z - pz) * c - (x - px) * s;
    const cut = (t, L, seed) => { const at = (n) => (n + 0.5 * (hash(n, seed, I * 31 + J) - 0.5)) * L; let n = Math.floor(t / L); if (t < at(n)) n--; else if (t >= at(n + 1)) n++; return [n, at(n), at(n + 1)]; };
    const [n, v0, v1] = cut(v, V, 5), [m, u0, u1] = cut(u, U, 100 + n), id = `${I},${J},${n},${m}`; let f = this.known.get(id);
    if (!f) { const um = (u0 + u1) / 2, vm = (v0 + v1) / 2, mx = px + um * c - vm * s, mz = pz + um * s + vm * c; let pick = hash(I * 7 + n, J * 13 + m, 7), type = PASTURE; if (this.good(mx, mz)) for (const [t, share] of this.crops) { if (pick < share) { type = t; break; } pick -= share; } f = { type, turn, tone: hash(n, m, I * 17 + J), c, s }; this.known.set(id, f); }
    f.edge = Math.min(rim, v - v0, v1 - v, u - u0, u1 - u); return f;
  }
  // which crop stands at a point, away from the balks; PASTURE where there is none
  crop(x, z, off = 0.35) { const i = Math.floor((x - this.box.x0) * this.k), j = Math.floor((z - this.box.z0) * this.k); if (i < 0 || j < 0 || i >= this.w || j >= this.h) return PASTURE; const D = this.tex.image.data, o = (j * this.w + i) * 4; return D[o + 2] < off * 255 ? PASTURE : D[o] / 40; }
  // red: which crop, green: direction of the rows, blue: how far the edge is (to 1 unit), alpha: tone. open(x, z): how much room there is for a field, 0 at the edge of a wood
  texture(open) {
    if (this.tex) return this.tex; const { box, w, h, k } = this, D = new Uint8Array(w * h * 4);
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const x = box.x0 + (i + 0.5) / k, z = box.z0 + (j + 0.5) / k, o = (j * w + i) * 4; const room = open(x, z); if (room <= 0) continue; const f = this.at(x, z); D[o] = f.type * 40; D[o + 1] = f.turn / Math.PI * 255; D[o + 2] = Math.min(1, f.edge, room) * 255; D[o + 3] = f.tone * 255; }
    const t = this.tex = new THREE.DataTexture(D, w, h); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
  }
}
// c: the colour of the ground so far. Colours stay near one another: one country, not a quilt
export const FIELDS_GLSL = /* glsl */ `uniform sampler2D uFields; uniform vec2 uFieldPx; uniform float uFarmed; float crop = 0.0;
vec3 fieldsOn(vec3 c, vec3 xz, vec2 uv, float level, vec3 gN, vec3 gF, float gB, float eye, vec4 det, float cold) {
  vec4 near = texture2D(uFields, (floor(uv / uFieldPx) + 0.5) * uFieldPx), f = texture2D(uFields, uv); int t = int(near.r * 255.0 / 40.0 + 0.5); float px = fwidth(xz.x) + fwidth(xz.z), in1 = smoothstep(0.16, 0.26 + px * 0.5, f.b + (gN.r - 0.5) * 0.06) * level * uFarmed; if (in1 <= 0.0) return c;
  float a = near.g * 3.14159, across = dot(xz.xz, vec2(-sin(a), cos(a))) + (gN.b - 0.5) * 0.06, along = dot(xz.xz, vec2(cos(a), sin(a)));
  // rows of every width fade before they get finer than the pixels of the screen
  #define ROW(n) (sin(across * n) * (1.0 - smoothstep(0.7, 2.2, px * n)))
  if (t == 0) return c; float tone = 0.93 + 0.14 * near.a, deep = 1.0 - smoothstep(0.24, 0.6, f.b); vec3 k = c, land = vec3(0.235, 0.165, 0.092);
  if (t == 1) { k = vec3(0.52, 0.36, 0.1) * (0.9 + 0.1 * ROW(16.0) + 0.3 * (det.r - 0.5) + 0.22 * (gF.g - 0.5) + 0.12 * (gB - 0.5)); k *= 1.0 - 0.2 * deep; bump += (det.r - 0.5) * 0.03 + ROW(16.0) * 0.006; crop = 1.0; } // ripe grain; its edge stands in its own shade
  else if (t == 2) { float band = smoothstep(-0.25, 0.25, sin(across * 2.6)); k = mix(vec3(0.415, 0.3, 0.125), vec3(0.485, 0.36, 0.155), band * (1.0 - smoothstep(0.8, 2.4, px * 2.6))) * (0.94 + 0.13 * ROW(22.0) + 0.2 * (gF.r - 0.5) + 0.16 * (det.g - 0.5)); }
  else if (t == 3) { float r = 0.5 + 0.5 * ROW(9.0), leaf = smoothstep(0.25, 0.6, r + (gF.g - 0.5) * 0.5 + (det.r - 0.5) * 0.4); k = mix(land * 1.15, vec3(0.13, 0.215, 0.05), mix(0.72, leaf, 1.0 - smoothstep(0.7, 2.2, px * 9.0))); bump += leaf * 0.03; }
  else if (t == 4) { k = mix(land, vec3(0.3, 0.215, 0.125), 0.35 + 0.3 * near.a) * (1.0 + 0.24 * ROW(11.0) + 0.07 * ROW(1.6) + 0.45 * (det.g - 0.5) + 0.15 * (gN.g - 0.5)); bump += ROW(11.0) * 0.02 + (det.g - 0.5) * 0.04; }
  else if (t == 5) { float swath = smoothstep(0.35, 0.85, sin(across * 4.2)) * (1.0 - smoothstep(0.8, 2.4, px * 4.2)); k = mix(c * vec3(1.06, 1.04, 0.92), vec3(0.43, 0.355, 0.11), 0.12 + swath * (0.38 + 0.3 * (gF.r - 0.5))); bump += swath * 0.02 * det.r; }
  else { k = mix(vec3(0.17, 0.27, 0.06), c, 0.25) * (0.98 + 0.16 * ROW(13.0) + 0.2 * (det.r - 0.5)); k = mix(k, land * 1.3, 0.16 * (0.5 - 0.5 * ROW(13.0))); }
  if (cold > 0.5) { bump += ROW(9.0) * 0.012; return c * (1.0 + (t == 4 || t == 3 || t == 2 ? 0.05 * ROW(9.0) : 0.0) - 0.03 * float(t == 4)); } // under the snow only the furrows show
  k *= tone; k = mix(k, c, 0.16); // one light over all of it
  return mix(c, k, in1);
}
`;
