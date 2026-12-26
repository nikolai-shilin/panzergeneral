// The ground of a battle: real heights and a real satellite picture (tools/terrain), with woods, hedges, villages, roads and
// field works stood on it. The way it is put together follows ryc-regatta's venues (skopea.js): tinted trees in three
// shapes a kind and houses (scenery.js), everything scattered from a fixed seed by what the land cover says.
import * as THREE from 'three';
import { SCENARIOS } from '../game/data.js';
import { getMap, key, unkey } from '../game/engine.js';
import { AIR, weathered } from './sky.js';
import { solid, box, tube, join } from './build.js';
import { tree, leaves, house, church, scale, WALLS } from './scenery.js';

export const HEX = 10, S3 = Math.sqrt(3) / 2;
export const center = (x, y) => [(x + (y & 1) / 2 + 0.5) * HEX, (y * S3 + 0.57735) * HEX];
const extent = (w, h) => [(w + 0.5) * HEX, ((h - 1) * S3 + 1.1547) * HEX];
export const BOARD = extent(22, 14), GRID = [22, 14]; // of the battle on show; battles differ in size
export function setBoard(w, h) { GRID[0] = w; GRID[1] = h; [BOARD[0], BOARD[1]] = extent(w, h); }
export function hexAt(x, z) {
  const px = x / HEX - 0.5, pz = z / HEX - 0.57735, r = pz / S3, q = px - r / 2, s = -q - r; let a = Math.round(q) || 0, b = Math.round(r) || 0; const c = Math.round(s), da = Math.abs(a - q), db = Math.abs(b - r), dc = Math.abs(c - s);
  if (da > db && da > dc) a = -b - c; else if (db > dc) b = -a - c;
  const col = a + (b - (b & 1)) / 2; return col >= 0 && b >= 0 && col < GRID[0] && b < GRID[1] ? [col + 0, b + 0] : null;
}
const RELIEF = { prokhorovka: 4.4, omaha: 2.7, bastogne: 3.2, desert: 5, italy: 2 }; // how much the heights are stretched, by the look of the country
export const SEASON = Object.fromEntries(Object.entries(SCENARIOS).map(([id, sc]) => [id, sc.snow ? 'snow' : sc.style === 'desert' || sc.hot ? 'desert' : sc.sea && sc.style === 'omaha' ? 'sand' : 'summer']));
const TINT = { prokhorovka: [1.16, 1.02, 0.86], omaha: [1.32, 1.26, 1.22], bastogne: [1, 1, 1], normandy: [1.1, 1.06, 0.96], desert: [1.1, 1, 0.84], italy: [1.27, 1.2, 0.94] };
const BIG = new Set(['Bastogne', 'Bastogne station', 'Prokhorovka', 'Saint-Lô', 'Carentan', 'Saint-Vith', 'Houffalize', 'Mortain', 'Belgorod', 'Kharkov', 'Kyiv', 'Priorka', 'Bobruisk', 'Cassino', 'Ortona', 'Catania', 'Küstrin', 'Central Station', 'Red October', 'Tractor Factory', 'Reichstag', 'Alexanderplatz', 'Anhalter Station', 'Moabit', 'Kreuzberg', 'Wedding', 'Charlottenburg', 'Zoo Station']);
export const rng = (seed) => { let s = seed >>> 0 || 1; return () => ((s = (s * 16807) % 2147483647) / 2147483647); };
const bytes = (b) => Uint8Array.from(atob(b), (c) => c.charCodeAt(0));

export async function loadLand(scn, base = './terrain/') {
  const pic = async (n) => { // fetched first, so that the page needs no cross-origin rights to use it as a texture
    const r = await fetch(`${base}${scn}-${n}.jpg`); if (!r.ok) throw new Error('picture ' + r.status); const url = URL.createObjectURL(await r.blob());
    try { const t = await new THREE.TextureLoader().loadAsync(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; } finally { URL.revokeObjectURL(url); }
  };
  const [meta, near, far] = await Promise.all([fetch(`${base}${scn}.json`).then((r) => { if (!r.ok) throw new Error('map ' + r.status); return r.json(); }), pic('near'), pic('far')]);
  const sc = SCENARIOS[scn], L = { scn, sea: sc.sea, style: sc.style, snow: !!sc.snow, picNear: near, picFar: far }, k = HEX / (meta.hexKm * 1000) * (sc.relief ?? RELIEF[sc.style]), [W, H] = extent(sc.map[0].length, sc.map.length);
  for (const p of ['near', 'far']) {
    const m = meta[p], raw = new Uint16Array(bytes(m.height).buffer), y = new Float32Array(raw.length);
    const lift = L.sea ? 0 : -meta.near.lo;
    for (let i = 0; i < y.length; i++) y[i] = (raw[i] * m.step + m.lo + lift) * k;
    L.k = k; L.base = L.sea ? 0 : meta.near.lo; L[p] = { gw: m.gw, gh: m.gh, y, cover: bytes(m.cover), cw: m.cw, ch: m.ch, x0: -m.margin * HEX, z0: -m.margin * HEX, w: W + 2 * m.margin * HEX, h: H + 2 * m.margin * HEX };
  }
  shapeBoard(L); carveRivers(L, sc.rivers); L.decks = [];
  L.ground = (x, z) => { const y = height(L.near, x, z) ?? height(L.far, x, z) ?? 0; for (const d of L.decks) { const u = (x - d.x) * d.c + (z - d.z) * d.s, v = (z - d.z) * d.c - (x - d.x) * d.s; if (Math.abs(u) < d.l && Math.abs(v) < d.w) return Math.max(y, d.y); } return y; };
  L.coverAt = (x, z) => { const n = L.near, i = Math.floor((x - n.x0) / n.w * n.cw), j = Math.floor((z - n.z0) / n.h * n.ch); return i >= 0 && j >= 0 && i < n.cw && j < n.ch ? n.cover[j * n.cw + i] : 0; };
  return L;
}
function height(n, x, z) {
  const u = (x - n.x0) / n.w * (n.gw - 1), v = (z - n.z0) / n.h * (n.gh - 1); if (u < 0 || v < 0 || u >= n.gw - 1 || v >= n.gh - 1) return null;
  const i = u | 0, j = v | 0, a = u - i, b = v - j, o = j * n.gw + i, y = n.y; // on the drawn triangles: split from top left to bottom right
  return a > b ? y[o] + (y[o + 1] - y[o]) * a + (y[o + n.gw + 1] - y[o + 1]) * b : y[o] + (y[o + n.gw] - y[o]) * b + (y[o + n.gw + 1] - y[o + n.gw]) * a;
}
// The tide was far out at the first landings, further than in the picture: the beach hexes are lifted clear of the sea
// and the surf hexes made shoal.
function shapeBoard(L) {
  if (!L.sea) return; const n = L.near, m = getMap(L.scn);
  const sand = [], out = new Float32Array(n.y); for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) sand.push([...center(x, y), m.t(x, y)]);
  L.sand = new Float32Array(n.y.length);
  for (let j = 0; j < n.gh; j++) for (let i = 0; i < n.gw; i++) {
    const x = n.x0 + i / (n.gw - 1) * n.w, z = n.z0 + j / (n.gh - 1) * n.h; let ws = 0, s = 0, e = 0;
    for (const [a, b, t] of sand) { const d2 = (a - x) ** 2 + (b - z) ** 2; if (d2 > 260) continue; const w = Math.exp(-d2 / 34); ws += w; if (t === 'w') s -= 1.5 * w; else if (t === 's') s -= 0.32 * w; else if (t === 'e') { s += 0.3 * w; e += w; } else s += 1.1 * w; }
    const o = j * n.gw + i; if (!ws) continue; const want = s / ws, k = Math.min(1, ws * 1.5);
    if (L.style !== 'omaha' && want > 0.3) out[o] = Math.max(n.y[o], 0.9 * Math.min(1, (want - 0.3) * 2 + 0.3)); else if (L.style !== 'omaha') out[o] = Math.min(n.y[o], want > 0 ? 0.27 - (0.3 - want) * 3 : -0.63 + want); else if (want < 0.75) out[o] = want < 0 ? n.y[o] * (1 - k) + want * k : (n.y[o] > want + 0.7 ? n.y[o] : n.y[o] * (1 - k) + want * k); L.sand[o] = e / ws;
  }
  n.y = out; if (L.style === 'omaha') return;
  // beyond the board: the open sea lies under the water, and plains and lagoons behind the beach stay above it
  const [bw, bh] = extent(m.w, m.h); for (const f of [n, L.far]) { const sea = openSea(f), dry = f === n ? 0.9 : 0.5; for (let j = 0; j < f.gh; j++) for (let i = 0; i < f.gw; i++) { const o = j * f.gw + i; const x = f.x0 + i / (f.gw - 1) * f.w, z = f.z0 + j / (f.gh - 1) * f.h; if (f === n && x > 0 && z > 0 && x < bw && z < bh) continue; f.y[o] = sea[Math.min(f.ch - 1, Math.floor(j / f.gh * f.ch)) * f.cw + Math.min(f.cw - 1, Math.floor(i / f.gw * f.cw))] ? Math.min(f.y[o], -1.5) : Math.max(f.y[o], dry); } }
}

// The largest sheet of water in a picture: the sea, and not the lagoons and rivers.
function openSea({ cover, cw, ch }) {
  const seen = new Uint8Array(cw * ch), wet = (o) => cover[o] === 80 || !cover[o]; let best = [];
  for (let o = 0; o < seen.length; o++) { if (seen[o] || !wet(o)) continue; const all = [o]; seen[o] = 1; for (let q = 0; q < all.length; q++) { const p = all[q], x = p % cw; for (const t of [x ? p - 1 : -1, x < cw - 1 ? p + 1 : -1, p - cw, p + cw]) if (t >= 0 && t < seen.length && !seen[t] && wet(t)) { seen[t] = 1; all.push(t); } } if (all.length > best.length) best = all; }
  seen.fill(0); for (const o of best) seen[o] = 1; return seen;
}

// Rivers run along their real course. The bed is cut a little into the ground and the water laid in it, falling as the land falls.
const RIVER = 1.7; // half the width of the water
function carveRivers(L, rivers) {
  const n = L.near, dx = n.w / (n.gw - 1), dz = n.h / (n.gh - 1), best = new Map(); L.rivers = [];
  for (const line of rivers || []) {
    const P = []; for (let i = 1; i < line.length; i++) { const [a, b] = line[i - 1], [c, d] = line[i], k = Math.max(1, Math.round(Math.hypot(c - a, d - b) / 1.4)); for (let j = 0; j < k; j++) P.push([a + (c - a) * j / k, b + (d - b) * j / k]); } P.push(line[line.length - 1]);
    const low = P.map(([x, z]) => { let y = 1e9; for (let q = 0; q < 8; q++) y = Math.min(y, height(n, x + Math.cos(q * 0.785) * 2.2, z + Math.sin(q * 0.785) * 2.2) ?? 1e9); return y; }); if (P.length < 3) continue;
    const pts = P.map(([x, z], i) => { let s = 0, w = 0; for (let j = Math.max(0, i - 7); j <= Math.min(P.length - 1, i + 7); j++) if (low[j] < 1e8) { s += low[j]; w++; } return [x, w ? s / w - 0.1 : 0, z, w > 0]; }).filter((p) => p[3]); if (pts.length < 3) continue; L.rivers.push(pts);
    for (const [x, y, z] of pts) for (let j = Math.floor((z - 4 - n.z0) / dz); j <= (z + 4 - n.z0) / dz; j++) for (let i = Math.floor((x - 4 - n.x0) / dx); i <= (x + 4 - n.x0) / dx; i++) { if (i < 0 || j < 0 || i >= n.gw || j >= n.gh) continue; const o = j * n.gw + i, d = Math.hypot(n.x0 + i * dx - x, n.z0 + j * dz - z), was = best.get(o); if (d < 4 && (!was || d < was[0])) best.set(o, [d, y]); }
  }
  for (const [o, [d, y]] of best) { const k = 1 - THREE.MathUtils.smoothstep(d, 2, 4); n.y[o] += (y - 0.32 - n.y[o]) * k; }
}

const HEX_GLSL = /* glsl */ `
uniform sampler2D uHex; uniform float uGrid; uniform vec2 uBoard;
vec4 hexInfo(vec2 xz, out float edge, out vec2 cell) {
  vec2 p = xz / ${HEX.toFixed(1)}; float r = (p.y - 0.57735) / 0.8660254, q = p.x - 0.5 - r * 0.5, s = -q - r; vec3 a = vec3(q, s, r), c = floor(a + 0.5), d = abs(c - a);
  if (d.x > d.y && d.x > d.z) c.x = -c.y - c.z; else if (d.y <= d.z) c.z = -c.x - c.y;
  float odd = mod(c.z, 2.0); cell = vec2(c.x + (c.z - odd) * 0.5, c.z); vec2 m = p - vec2(cell.x + odd * 0.5 + 0.5, c.z * 0.8660254 + 0.57735); m = abs(m); edge = 0.5 - max(m.x, m.x * 0.5 + m.y * 0.8660254);
  if (cell.x < 0.0 || cell.y < 0.0 || cell.x > uBoard.x || cell.y > uBoard.y) { edge = -1.0; return vec4(0.0); }
  return texelFetch(uHex, ivec2(cell), 0);
}`;

export class Land {
  constructor(L, { quality = 1 } = {}) {
    this.L = L; this.group = new THREE.Group(); this.m = getMap(L.scn); this.sc = SCENARIOS[L.scn]; this.snow = L.snow; this.dry = L.style === 'desert'; setBoard(this.m.w, this.m.h); this.q = quality; this.busy = new Set();
    this.hexData = new Uint8Array(this.m.w * this.m.h * 4); this.hexTex = new THREE.DataTexture(this.hexData, this.m.w, this.m.h); this.hexTex.needsUpdate = true; this.uGrid = { value: 1 };
    this.thins = []; this.count = {}; for (const row of this.sc.map) for (const c of row) this.count[c] = (this.count[c] || 0) + 1; this.size = this.m.w * this.m.h / 308;
    this.paint(); this.ground(); this.water(); this.woods(); this.villages(); this.works();
  }
  // roads (red), burnt and torn ground (green), rails and ditches (blue): one picture over the board, added to as the battle goes on
  paintAgain() { this.paint(); }
  paint() {
    const c = this.canvas ||= document.createElement('canvas'), n = this.L.near, W = this.q > 0.6 ? 2048 : 1024, k = this.k = W / n.w; c.width = W; c.height = Math.round(n.h * k); const g = this.g2 = c.getContext('2d', { willReadFrequently: false });
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height); g.setTransform(k, 0, 0, k, -n.x0 * k, -n.z0 * k); g.lineCap = g.lineJoin = 'round';
    g.globalCompositeOperation = 'lighter'; const r = rng(5), line = (pts, w, col) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); pts.forEach(([x, z], i) => { if (!i) g.moveTo(x, z); else { const [a, b] = pts[i - 1]; g.quadraticCurveTo(a, b, (a + x) / 2, (b + z) / 2); if (i === pts.length - 1) g.lineTo(x, z); } }); g.stroke(); };
    const beyond = (P) => { for (const [i, j] of [[0, 1], [P.length - 1, P.length - 2]]) { const [a, b] = P[i], [c1, d] = P[j]; if (a < 11 || a > BOARD[0] - 11 || b < 7 || b > BOARD[1] - 7) { const l = Math.hypot(a - c1, b - d), o = [a < 11 ? -1 : a > BOARD[0] - 11 ? 1 : (a - c1) / l * 0.6, b < 7 ? -1 : b > BOARD[1] - 7 ? 1 : (b - d) / l * 0.6]; P[i ? 'push' : 'unshift']([a + o[0] * 16, b + o[1] * 16], [a + o[0] * 34, b + o[1] * 34 + 3]); if (!i) [P[0], P[1]] = [P[1], P[0]]; } } return P; }; // on past the edge of the board
    const walk = (l) => { const out = []; for (let i = 0; i < l.length; i++) { const [a, b] = center(...l[i]); out.push([a, b]); } return out; };
    this.lines = []; const seen = new Set();
    for (const [x, y, a, b] of this.m.links) { const k2 = [key(x, y), key(a, b)].sort().join(); if (seen.has(k2)) continue; seen.add(k2); this.lines.push([center(x, y), center(a, b)]); }
    // follow the hexes the rules count as road, eased round the corners
    for (const l of this.sc.roads) { const pts = []; for (let i = 1; i < l.length; i++) { const seg = this.route(l[i - 1], l[i]); pts.push(...(i > 1 ? seg.slice(1) : seg)); } const P = beyond(pts.map((h) => center(...h))); line(P, 1.5, '#500000'); line(P, 0.7, '#ff0000'); }
    for (const l of this.sc.rails || []) { const P = beyond(walk(l)); line(P, 1.5, '#000060'); line(P, 0.7, '#0000d0'); }
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) { const t = this.m.t(x, y), [a, b] = center(x, y); if (t === 'd') { line([[a - 1.5, b - 5.4], [a - 0.5, b], [a - 1.6, b + 5.4]], 2.2, '#000090'); line([[a - 1.5, b - 5.4], [a - 0.5, b], [a - 1.6, b + 5.4]], 0.9, '#0000ff'); } if (t === 'b') for (let i = 0; i < 9; i++) { const t0 = i / 9 * 6.28, R = 3.6 + r(); line([[a + Math.cos(t0) * R, b + Math.sin(t0) * R], [a + Math.cos(t0 + 0.8) * (R - 0.6 + r()), b + Math.sin(t0 + 0.8) * (R - 0.6 + r())]], 0.38, '#0000e0'); } }
    if (this.mask) { this.mask.needsUpdate = true; return; } this.mask = new THREE.CanvasTexture(c); this.mask.flipY = false; this.mask.anisotropy = 4; this.mask.generateMipmaps = true; this.mask.minFilter = THREE.LinearMipmapLinearFilter;
  }
  route(a, b) { const m = this.m, out = [a], seen = m.links; let p = a, guard = 0; while ((p[0] !== b[0] || p[1] !== b[1]) && guard++ < 40) { const n = seen.filter(([x, y, u, v]) => x === p[0] && y === p[1] && !out.some((o) => o[0] === u && o[1] === v)).map(([, , u, v]) => [u, v]).sort((q, w) => Math.hypot(...center(...q).map((c, i) => c - center(...b)[i])) - Math.hypot(...center(...w).map((c, i) => c - center(...b)[i])))[0]; if (!n) { out.push(b); break; } out.push(n); p = n; } return out; }
  // marks saved with the battle: craters, burnt patches, track marks
  mark(m, live = true) {
    const g = this.g2;
    if (m.k === 'crater') { const q = g.createRadialGradient(m.x, m.z, 0, m.x, m.z, m.r); q.addColorStop(0, 'rgba(0,255,0,.95)'); q.addColorStop(0.45, 'rgba(0,200,0,.75)'); q.addColorStop(1, 'rgba(0,120,0,0)'); g.fillStyle = q; g.beginPath(); g.arc(m.x, m.z, m.r, 0, 7); g.fill(); const r = rng(Math.round(m.x * 97 + m.z * 31)); g.strokeStyle = 'rgba(0,130,0,.5)'; for (let i = 0; i < 9; i++) { const a = r() * 6.28; g.lineWidth = 0.12 + r() * 0.2; g.beginPath(); g.moveTo(m.x + Math.cos(a) * m.r * 0.5, m.z + Math.sin(a) * m.r * 0.5); g.lineTo(m.x + Math.cos(a) * m.r * (1.1 + r() * 0.7), m.z + Math.sin(a) * m.r * (1.1 + r() * 0.7)); g.stroke(); } }
    if (m.k === 'track') { const d = Math.hypot(m.x2 - m.x, m.z2 - m.z) || 1, nx = -(m.z2 - m.z) / d * 0.72, nz = (m.x2 - m.x) / d * 0.72; g.strokeStyle = 'rgba(0,95,0,.5)'; g.lineWidth = 0.3; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(m.x + nx * s, m.z + nz * s); g.lineTo(m.x2 + nx * s, m.z2 + nz * s); g.stroke(); } }
    if (live) this.mask.needsUpdate = true;
  }
  ground() {
    const { L } = this, N = L.near, F = L.far, mesh = (n, drop) => {
      const P = new Float32Array(n.gw * n.gh * 3), U = new Float32Array(n.gw * n.gh * 2), I = [];
      for (let j = 0; j < n.gh; j++) for (let i = 0; i < n.gw; i++) { const o = j * n.gw + i, x = n.x0 + i / (n.gw - 1) * n.w, z = n.z0 + j / (n.gh - 1) * n.h; let y = n.y[o]; if (drop && x > N.x0 + 1 && x < N.x0 + N.w - 1 && z > N.z0 + 1 && z < N.z0 + N.h - 1) y -= 3; P.set([x, y, z], o * 3); U.set([i / (n.gw - 1), 1 - j / (n.gh - 1)], o * 2); }
      for (let j = 0; j < n.gh - 1; j++) for (let i = 0; i < n.gw - 1; i++) { const o = j * n.gw + i; I.push(o, o + n.gw, o + n.gw + 1, o, o + n.gw + 1, o + 1); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); return g;
    };
    const g = mesh(N), sand = new Float32Array(N.y.length); if (L.sand) sand.set(L.sand); g.setAttribute('sand', new THREE.BufferAttribute(sand, 1)); g.setAttribute('flood', new THREE.BufferAttribute(this.flood(N), 1));
    const near = new THREE.MeshStandardMaterial({ map: L.picNear, roughness: this.snow ? 0.8 : 0.96 }), tint = new THREE.Color(...(TINT[L.style === 'omaha' && !L.sea ? 'normandy' : L.style]));
    weathered(near, { key: 'ground' + this.snow, uniforms: { uDry: { value: this.dry ? 1 : 0 }, uHex: { value: this.hexTex }, uGrid: this.uGrid, uBoard: { value: new THREE.Vector2(this.m.w - 1, this.m.h - 1) }, uMask: { value: this.mask }, uTint: { value: tint }, uEvenK: { value: L.sea ? 0.4 : 0.75 }, uSnowK: { value: this.snow ? 1 : 0 }, uAt: { value: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h) } },
      vsHead: 'attribute float sand, flood; varying float vSand, vFlood;', vs: 'vSand = sand; vFlood = flood;', fsHead: `${HEX_GLSL}\nfloat pool; uniform float uDry; varying float vFlood; uniform vec3 uHorizon, uZenith; uniform float uEvenK; uniform sampler2D uMask; uniform vec3 uTint; uniform float uSnowK; uniform vec4 uAt; varying float vSand;`,
      fs: /* glsl */ `
      vec3 gN = texture2D(uNoise, vW.xz * 0.21).rgb, gF = texture2D(uNoise, vW.xz * 0.9 + 0.37).rgb; float gB = texture2D(uNoise, vW.xz * 0.043).r, eye = distance(vW, cameraPosition), close = 1.0 - smoothstep(70.0, 210.0, eye);
      vec3 c = diffuseColor.rgb, raw = c; if (uSnowK < 0.5) { float l0 = dot(c, vec3(0.3, 0.6, 0.1)) + 1e-4, l1 = 0.17 * l0 / (l0 * 0.9 + 0.04); c *= mix(1.0, l1 / l0, uEvenK); } c *= uTint; float grey = dot(c, vec3(0.3, 0.6, 0.1)); c = mix(vec3(grey), c, mix(0.7, 1.0, uSnowK));
      if (uSnowK < 0.5) { float l2 = dot(c, vec3(0.3, 0.6, 0.1)); c *= min(1.0, (0.2 + 0.3 * max(l2 - 0.2, 0.0)) / max(l2, 1e-4)); l2 = dot(c, vec3(0.3, 0.6, 0.1)); c = mix(c, vec3(1.2, 0.99, 0.62) * l2, clamp((c.r - c.g) * 7.0, 0.0, 1.0) * 0.45); c.r = max(c.r, c.g * 0.84); c.b = min(c.b, c.g * 0.56); } // no white quarries, no orange, no emerald: the dry greens and browns of a summer field
      if (uDry > 0.5) { float l3 = dot(raw, vec3(0.3, 0.6, 0.1)) + 1e-4; c = mix(vec3(1.3, 0.96, 0.56), raw / l3, 0.22) * mix(0.37, l3, 0.4) * uTint * (0.9 + 0.2 * gB); c = mix(c, vec3(0.4, 0.31, 0.19) * (0.7 + 0.5 * gF.g), close * smoothstep(0.6, 0.72, gF.r * 0.6 + gN.b * 0.4) * 0.55); } // pale stony ground
      float green = clamp((c.g - max(c.r, c.b)) * 9.0, 0.0, 1.0) * (1.0 - uSnowK);
      c *= mix(1.0, 0.62 + 0.42 * gN.g + 0.34 * gF.b, close); c = mix(c, c * vec3(1.12, 1.06, 0.7), green * gB * 0.6); c += close * green * (gF.g - 0.5) * vec3(0.03, 0.045, 0.01);
      if (uSnowK > 0.5) { float lum = dot(c, vec3(0.3, 0.6, 0.1)); c = mix(c, vec3(0.34, 0.37, 0.41) * (0.75 + 0.5 * gN.g), (1.0 - smoothstep(0.02, 0.26, lum)) * 0.72); } if (uSnowK > 0.5) c = mix(c, c * (0.86 + 0.26 * gN.r) + (gF.r - 0.5) * 0.05, close);
      float wetS = 1.0 - smoothstep(0.02, 0.3, vW.y); c = mix(c, mix(vec3(0.56, 0.44, 0.28), vec3(0.3, 0.23, 0.15), wetS) * (0.82 + 0.3 * gN.g + 0.1 * gF.r), smoothstep(0.3, 0.62, vSand + (gN.r - 0.5) * 0.25) * (1.0 - smoothstep(0.7, 1.4, vW.y)));
      pool = smoothstep(0.5, 0.57, vFlood * (0.12 + 0.55 * texture2D(uNoise, vW.xz * 0.012 + 0.2).a + 0.36 * texture2D(uNoise, vW.xz * 0.045).r + 0.16 * gN.g)); c = mix(c, vec3(0.055, 0.07, 0.055), pool * 0.9);
      c = mix(c, vec3(0.27, 0.215, 0.135) * (0.75 + 0.4 * gN.g + 0.15 * gF.r), smoothstep(0.1, 0.6, -vFlood + (gN.r - 0.5) * 0.2));
      vec3 mk = texture2D(uMask, (vW.xz - uAt.xy) * uAt.zw).rgb;
      vec3 road = mix(mix(vec3(0.34, 0.265, 0.17), vec3(0.54, 0.42, 0.265), uDry), vec3(0.5, 0.49, 0.48), uSnowK) * (0.75 + 0.45 * gF.g); c = mix(c, road, smoothstep(0.2, 0.75, mk.r + (gF.r - 0.5) * 0.35) * 0.9);
      c = mix(c, mix(vec3(0.17, 0.12, 0.075), vec3(0.2, 0.19, 0.19), uSnowK) * (0.7 + 0.6 * gF.g), smoothstep(0.12, 0.8, mk.b + (gF.b - 0.5) * 0.25) * 0.85);
      c = mix(c, vec3(0.075, 0.06, 0.047) * (0.6 + 0.9 * gF.r), clamp(mk.g * 1.15 + (gF.g - 0.5) * 0.3 * step(0.05, mk.g), 0.0, 0.93));
      diffuseColor.rgb = c;`,
      last: /* glsl */ `
      if (pool > 0.01) { vec3 pv = normalize(cameraPosition - vW), pr = reflect(-pv, normalize(vec3((texture2D(uNoise, vW.xz * 0.06 + uTime * 0.006).rg - 0.5) * 0.07, 1.0).xzy)); outgoingLight = mix(outgoingLight, mix(uHorizon, uZenith, 1.0 - exp(-abs(pr.y) * 4.0)), pool * (0.1 + 0.7 * pow(1.0 - max(pv.y, 0.0), 3.0)) * (1.0 - clamp(texture2D(uMask, (vW.xz - uAt.xy) * uAt.zw).r * 2.0, 0.0, 1.0))); }
      { float e; vec2 cell; vec4 h = hexInfo(vW.xz, e, cell); if (e >= 0.0) {
        float px = fwidth(e) * 1.2, line = 1.0 - smoothstep(0.004, 0.004 + px + 0.006, e); int kind = int(h.r * 255.0 + 0.5);
        outgoingLight *= 1.0 - 0.3 * h.g; outgoingLight = mix(outgoingLight, vec3(dot(outgoingLight, vec3(0.3, 0.59, 0.11))) * vec3(0.93, 0.98, 1.06), 0.36 * h.g);
        outgoingLight = mix(outgoingLight, uSnowK > 0.5 ? vec3(0.13, 0.18, 0.25) : vec3(0.0), line * 0.26 * uGrid);
        // a line only around the selected unit and what it can attack; where it can go is a wash without edges
        vec3 k = kind == 1 ? vec3(0.93, 0.92, 0.84) : kind == 2 ? vec3(0.62, 0.035, 0.02) : kind == 3 ? vec3(0.9, 0.52, 0.1) : kind == 4 ? vec3(0.95, 0.76, 0.36) : vec3(1.0);
        if (kind == 1 && uSnowK > 0.5) k = vec3(0.1, 0.42, 0.72);
        if (kind > 0) { float thin = 1.0 - smoothstep(0.013, 0.013 + px, e); if (kind == 1 && uSnowK < 0.5) outgoingLight = outgoingLight * 1.3 + 0.022; else outgoingLight = mix(outgoingLight, k, kind == 1 ? 0.13 : kind == 5 ? 0.24 : kind == 3 ? 0.34 : 0.05 + 0.75 * thin); }
        int own = int(h.b * 255.0 + 0.5); if (own > 0) { float band = smoothstep(0.045, 0.053, e) * (1.0 - smoothstep(0.066, 0.074, e)); outgoingLight = mix(outgoingLight, own == 1 ? vec3(0.4, 0.05, 0.03) : own == 2 ? vec3(0.17, 0.36, 0.05) : vec3(0.08, 0.17, 0.32), band * 0.9); }
      } else outgoingLight *= 0.7; }` });
    this.near = new THREE.Mesh(g, near); this.near.receiveShadow = true;
    const fm = weathered(new THREE.MeshStandardMaterial({ map: L.picFar, roughness: 0.95 }), { key: 'far' + this.snow + this.dry, uniforms: { uTint: { value: tint }, uEvenK: { value: L.sea || this.snow ? 0 : 0.75 } }, fsHead: 'uniform vec3 uTint; uniform float uEvenK;', fs: 'float l0 = dot(diffuseColor.rgb, vec3(0.3, 0.6, 0.1)) + 1e-4; diffuseColor.rgb *= mix(1.0, 0.17 / (l0 * 0.9 + 0.04), uEvenK) * uTint * (0.8 + 0.4 * texture2D(uNoise, vW.xz * 0.05).g);' + (this.dry ? ' { float l = dot(diffuseColor.rgb, vec3(0.3, 0.6, 0.1)); diffuseColor.rgb = mix(vec3(1.3, 0.96, 0.56) * l, diffuseColor.rgb, 0.3) * 2.2; }' : this.snow ? '' : ' { vec3 c = mix(vec3(dot(diffuseColor.rgb, vec3(0.3, 0.6, 0.1))), diffuseColor.rgb, 0.7); c.r = max(c.r, c.g * 0.84); c.b = min(c.b, c.g * 0.56); diffuseColor.rgb = c; }') });
    this.far = new THREE.Mesh(mesh(F, true), fm); this.group.add(this.near, this.far);
  }
  scatter(kinds, items, { tile = 60, cast = true, mat, thin = 0 } = {}) { // items: [kind, x, y, z, turn, sx, sy, colour]
    const by = new Map(), o = new THREE.Object3D(); for (const it of items) { const k = `${it[0]}:${Math.floor(it[1] / tile)}:${Math.floor(it[3] / tile)}`; if (!by.has(k)) by.set(k, []); by.get(k).push(it); }
    for (const [k, list] of by) { if (thin) for (let i = list.length - 1; i > 0; i--) { const j = (i * 7919 + 13) % (i + 1); [list[i], list[j]] = [list[j], list[i]]; } const m = new THREE.InstancedMesh(kinds[k.split(':')[0]], mat, list.length); list.forEach(([, x, y, z, a, sx, sy, col], i) => { o.position.set(x, y, z); o.rotation.set(0, a, 0); o.scale.set(sx, sy, sx); o.updateMatrix(); m.setMatrixAt(i, o.matrix); if (col) m.setColorAt(i, col); }); m.computeBoundingSphere(); m.castShadow = cast; m.receiveShadow = true; this.group.add(m); if (thin) this.thins.push([m, list.length, thin]); }
  }
  // seen from far off, fewer trees do. d: how far the camera is
  distance(d) { const f = Math.round(THREE.MathUtils.smoothstep(d, 105, 260) * 10) / 10; if (f === this.thinned) return; this.thinned = f; for (const [m, n, least] of this.thins) m.count = Math.ceil(n * (1 - f * (1 - least))); }
  clear(x, z, r) { const h = hexAt(x, z); if (!h) return false; const [a, b] = center(...h); return Math.hypot(a - x, b - z) < r; } // room for the units in the middle of a hex
  onRoad(x, z, r) { return this.lines.some(([[a, b], [c, d]]) => { const l2 = (c - a) ** 2 + (d - b) ** 2, t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l2)); return Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) < r; }); }
  // the low ground round Carentan was under water that June
  flood(N) {
    const out = new Float32Array(N.y.length);
    if (!this.L.sea && this.count.w && !this.snow) for (let j = 0; j < N.gh; j++) for (let i = 0; i < N.gw; i++) { // broad rivers and lakes shine; what the picture shows as water but was a bank then is painted as earth
      const x = N.x0 + i / (N.gw - 1) * N.w, z = N.z0 + j / (N.gh - 1) * N.h, h = hexAt(x, z), t = h ? this.m.t(...h) : 'w'; if (this.L.coverAt(x, z) === 80) out[j * N.gw + i] = 'wr'.includes(t) ? 2 : -1;
    }
    for (let k = 0; k < 2; k++) { const a = Float32Array.from(out); for (let j = 1; j < N.gh - 1; j++) for (let i = 1; i < N.gw - 1; i++) { const o = j * N.gw + i; out[o] = (a[o] * 2 + a[o - 1] + a[o + 1] + a[o - N.gw] + a[o + N.gw]) / 6; } } // no saw teeth along the bank
    if (!this.sc.flooded) return out; const wet = []; for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) wet.push([...center(x, y), this.m.t(x, y) === 'm' ? 1 : 0]);
    const w = this.m.w; for (let j = 0; j < N.gh; j++) for (let i = 0; i < N.gw; i++) { const x = N.x0 + i / (N.gw - 1) * N.w, z = N.z0 + j / (N.gh - 1) * N.h, r = Math.round((z / HEX - 0.577) / S3), c = Math.round(x / HEX - 0.5); let s = 0, a = 0; for (let v = r - 1; v <= r + 1; v++) for (let u = c - 1; u <= c + 1; u++) { if (v < 0 || u < 0 || u >= w || v >= this.m.h) continue; const q = wet[v * w + u], k = Math.exp(-((q[0] - x) ** 2 + (q[1] - z) ** 2) / 22); a += k; s += k * q[2]; } out[j * N.gw + i] = a > 0.002 ? s / a : 0; }
    return out;
  }
  // rivers, and a bridge wherever a road crosses one
  water() {
    const { L } = this; if (!L.rivers.length) return; const P = [], I = [], C = [];
    for (const r of L.rivers) { const at = P.length / 3; r.forEach(([x, y, z], i) => { const a = r[Math.max(0, i - 1)], b = r[Math.min(r.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[2] - a[2]) || 1, nx = -(b[2] - a[2]) / l, nz = (b[0] - a[0]) / l, end = (q) => q[0] > 2 && q[2] > 2 && q[0] < BOARD[0] - 2 && q[2] < BOARD[1] - 2, near = Math.min(end(r[0]) ? i : 99, end(r[r.length - 1]) ? r.length - 1 - i : 99), w = RIVER * Math.min(1, 0.12 + near / 9); P.push(x - nx * w, y, z - nz * w, x + nx * w, y, z + nz * w); C.push(0, 1); if (i) I.push(at + i * 2 - 2, at + i * 2 - 1, at + i * 2, at + i * 2 - 1, at + i * 2 + 1, at + i * 2); }); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('across', new THREE.Float32BufferAttribute(C, 1)); g.setIndex(I); g.computeVertexNormals();
    const m = weathered(new THREE.MeshStandardMaterial({ color: this.snow ? '#4d5a60' : '#26301f', roughness: 0.25, side: THREE.DoubleSide, transparent: true, depthWrite: false }), { key: 'river' + this.snow, uniforms: { uSnowK: { value: this.snow ? 1 : 0 } }, vsHead: 'attribute float across; varying float vAcross;', vs: 'vAcross = across;', fsHead: 'varying float vAcross; uniform vec3 uHorizon, uZenith; uniform float uSnowK;',
      fs: 'float ice = uSnowK * smoothstep(0.26, 0.4, abs(vAcross - 0.5) + (texture2D(uNoise, vW.xz * 0.06).r - 0.5) * 0.3); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.62, 0.68, 0.73), ice); float rim = 0.5 - abs(vAcross - 0.5); diffuseColor.a = smoothstep(0.03, 0.17, rim + (texture2D(uNoise, vW.xz * 0.13).g - 0.5) * 0.09);', norm: 'normal = normalize((viewMatrix * vec4(normalize(vec3((texture2D(uNoise, vW.xz * 0.07 + uTime * 0.012).rg - 0.5) * 0.12, 1.0).xzy), 0.0)).xyz);',
      last: '{ vec3 pv = normalize(cameraPosition - vW); outgoingLight = mix(outgoingLight, mix(uHorizon, uZenith, 0.6), (0.12 + 0.6 * pow(1.0 - max(pv.y, 0.0), 3.0)) * (1.0 - ice * 0.8)); }' });
    if (this.dry) return; // a wadi: the bed is there, the water is not
    const mesh = new THREE.Mesh(g, m); mesh.receiveShadow = true; this.group.add(mesh);
    const items = [], done = [];
    for (const [[a, b], [c, d]] of this.lines) for (const r of L.rivers) for (let i = 1; i < r.length; i++) {
      const [x, y, z] = r[i - 1], [u, , v] = r[i], q = (c - a) * (v - z) - (d - b) * (u - x); if (Math.abs(q) < 1e-6) continue; const t = ((x - a) * (v - z) - (z - b) * (u - x)) / q, s = ((x - a) * (d - b) - (z - b) * (c - a)) / q; if (t < 0 || t > 1 || s < 0 || s > 1) continue;
      const px = a + (c - a) * t, pz = b + (d - b) * t, l = Math.hypot(c - a, d - b); if (done.some(([e, f]) => Math.hypot(e - px, f - pz) < 7.5)) continue; done.push([px, pz]);
      const cs = (c - a) / l, sn = (d - b) / l, top = Math.max(L.ground(px + cs * 3.4, pz + sn * 3.4), L.ground(px - cs * 3.4, pz - sn * 3.4), y + 0.35) + 0.12; L.decks.push({ x: px, z: pz, c: cs, s: sn, l: 3.6, w: 1.3, y: top }); items.push(['bridge', px, top, pz, -Math.atan2(sn, cs), 1, 1, null]);
    }
    if (items.length) { const stone = this.snow ? '#aeb4b8' : L.style === 'prokhorovka' ? '#6a5a44' : '#948b79', deck = this.snow ? '#c9d0d6' : L.style === 'prokhorovka' ? '#7a684e' : '#7d7464'; this.scatter({ bridge: join([box(7.4, 0.3, 2.1, 0, -0.15, 0, deck), box(7.4, 0.42, 0.18, 0, 0.18, 1.0, stone), box(7.4, 0.42, 0.18, 0, 0.18, -1.0, stone), ...[-1.9, 0, 1.9].map((x) => box(0.42, 2.2, 1.9, x, -1.35, 0, stone))]) }, items, { tile: 400, mat: weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92 }), { key: 'works' }) }); }
  }
  woods() {
    const { L, m } = this, N = L.near, r = rng(91), items = [], shrubs = [], winter = this.snow, c = new THREE.Color();
    const shades = winter ? { broad: ['#4b423a', '#6e665f'], conifer: ['#27382f', '#3b4d40'] } : L.style === 'italy' ? { broad: ['#5a6240', '#8a8c5e'], conifer: ['#33442a', '#4a5a36'] } : this.dry ? { broad: ['#5e6236', '#85814e'], conifer: ['#4a5230', '#6a6a40'] } : L.style === 'omaha' ? { broad: ['#4b5b2c', '#838c4a'], conifer: ['#33452a', '#4c5f38'] } : { broad: ['#55622f', '#90924c'], conifer: ['#3b4c2f', '#586a3f'] };
    const pick = () => (r() < (winter ? 0.72 : L.style === 'italy' ? 0.12 : 0.06) ? 'conifer' : 'broad'), put = (x, z, s = 1) => { const y = L.ground(x, z); if ((y < 0.12 && L.sea) || this.wet(x, z)) return; const k = pick(), sh = shades[k]; items.push([k + Math.floor(r() * 3), x, y - 0.05, z, r() * 6.28, (0.15 + r() * 0.07) * s, (0.15 + r() * 0.09) * s, c.set(sh[0]).lerp(new THREE.Color(sh[1]), r()).clone()]); };
    const want = Math.round((winter ? 13000 : this.dry ? 130 : L.style === 'italy' ? 6500 : 9000) * this.q * this.size ** 0.7), thick = (c, most, total, least) => Math.round(Math.max(least, Math.min(most, total / (this.count[c] || 1)))), inWood = thick('f', 46, 6500, 18) * Math.max(0.6, this.q), hedge = thick('g', 17, 2600, 9), reeds = thick('m', 26, 5200, 12);
    for (let i = 0, t = 0; i < want && t < want * 25; t++) { const x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if ((!this.dry && L.coverAt(x, z) !== 10) || (this.dry && L.coverAt(x, z) === 80) || this.clear(x, z, 3.1) || this.onRoad(x, z, 1.1)) continue; const h = hexAt(x, z); if (h && 'tbewsr'.includes(m.t(...h)) && r() < 0.8) continue; if (L.sea && h && (m.t(...h) !== 'f') && r() < ('hb'.includes(m.t(...h)) ? 0.93 : 0.6)) { i++; continue; } /* the bluffs were grass in 1944 */ put(x, z); i++; }
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      const t = m.t(x, y), [a, b] = center(x, y);
      if (t === 'f') for (let i = 0; i < inWood; i++) { const q = r() * 6.28, d = 3.2 + 2.3 * r(), px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (hexAt(px, pz)?.join() === `${x},${y}` && !this.onRoad(px, pz, 1.1)) put(px, pz, 1.1); }
      if (t === 'g') { const turn = 0.5 + 0.3 * Math.sin(x * 1.7 + y), ca = Math.cos(turn), sa = Math.sin(turn); for (const [u0, v0, u1, v1] of [[-5, -3.4, 5, -3.4], [-5, 3.4, 5, 3.4], [-3.9, -3.4, -3.9, 3.4], [4.1, -3.4, 4.1, 3.4]]) for (let i = 0; i < hedge; i++) { const f = i / hedge + r() * 0.03, u = u0 + (u1 - u0) * f, v = v0 + (v1 - v0) * f, px = a + u * ca - v * sa, pz = b + u * sa + v * ca; if (this.onRoad(px, pz, 0.9) || hexAt(px, pz)?.join() !== `${x},${y}`) continue; shrubs.push(['shrub' + Math.floor(r() * 2), px, L.ground(px, pz) - 0.05, pz, r() * 6, (0.24 + r() * 0.08) * (17 / hedge) ** 0.6, 0.36 + r() * 0.2, c.set('#2c451f').lerp(new THREE.Color('#587536'), r()).clone()]); if (r() < 0.1) put(px, pz, 0.95); } }
      if (this.dry && !'wsrt'.includes(t)) for (let i = 0; i < 9 * Math.max(0.5, this.q); i++) { const px = a + (r() - 0.5) * 9.6, pz = b + (r() - 0.5) * 8.6, s = 0.05 + r() * 0.09; if (this.onRoad(px, pz, 0.8)) continue; shrubs.push(['shrub' + Math.floor(r() * 2), px, L.ground(px, pz) - 0.03, pz, r() * 6, s, s * 0.9, c.set('#6f6a42').lerp(new THREE.Color('#99895a'), r()).clone()]); } // camel thorn
      if (t === 'm') for (let i = 0; i < reeds; i++) { const px = a + (r() - 0.5) * 9, pz = b + (r() - 0.5) * 9; shrubs.push(['shrub0', px, L.ground(px, pz), pz, r() * 6, 0.13 + r() * 0.1, 0.2 + r() * 0.2, c.set('#6d7a3a').lerp(new THREE.Color('#8d8a4a'), r()).clone()]); }
    }
    const kinds = {}; for (const k of ['broad', 'conifer']) for (let v = 0; v < 3; v++) kinds[k + v] = tree(k, v, winter); for (let v = 0; v < 2; v++) kinds['shrub' + v] = tree('shrub', v, winter);
    const mat = weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, map: leaves(), alphaTest: 0.42, side: THREE.DoubleSide }), { key: 'trees', vs: '#ifdef USE_INSTANCING\n{ vec3 ip = instanceMatrix[3].xyz; float k = max(transformed.y - 2.5, 0.0) / 8.0, ph = ip.x * 0.71 + ip.z * 0.53; transformed.xz += vec2(sin(uTime * 1.6 + ph), cos(uTime * 1.3 + ph * 1.7)) * 0.2 * k * k; }\n#endif', vsHead: 'uniform float uTime;',
      fs: 'diffuseColor.rgb *= 0.78 + 0.5 * texture2D(uNoise, vW.xz * 0.11 + vW.y * 0.17).g;', norm: 'normal = normalize(vNormal);' }); // a leaf is lit by where it sits on the crown, not by which way its card faces
    this.scatter(kinds, items, { mat, thin: 0.4 }); this.scatter(kinds, shrubs, { mat, thin: 0.3 });
  }
  wet(x, z) { this.near2 ||= (() => { const s = new Set(); for (const r of this.L.rivers) for (const [a, , b] of r) for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) s.add(Math.round(a / 1.6 + i) + ',' + Math.round(b / 1.6 + j)); return s; })(); return this.near2.has(Math.round(x / 1.6) + ',' + Math.round(z / 1.6)); }
  villages() {
    const { L, m } = this, r = rng(17), items = [], style = L.style, taken = new Map(), cell = (x, z) => Math.floor(x / 5) + ',' + Math.floor(z / 5), city = this.count.t > 60, per = Math.round(Math.max(6, Math.min(13, 1500 / (this.count.t || 1))));
    const free = (x, z, s) => { if (this.wet(x, z)) return false; for (let i = -5; i <= 5; i += 5) for (let j = -5; j <= 5; j += 5) for (const [a, b, q] of taken.get(cell(x + i, z + j)) || []) if (Math.hypot(a - x, b - z) < s + q) return false; return true; };
    const put = (k, x, z, turn, s, size) => { items.push([k, x, Math.min(L.ground(x, z), L.ground(x + 0.7, z), L.ground(x, z + 0.7)) - 0.06, z, turn, s, s, null]); const k2 = cell(x, z); if (!taken.has(k2)) taken.set(k2, []); taken.get(k2).push([x, z, size]); };
    const named = new Set(Object.keys(this.sc.names));
    for (const k of [...this.sc.owned.A, ...this.sc.owned.G]) if (named.has(k)) { const [a, b] = center(...k.split(',').map(Number)), x = a - 3.1, z = b + 2.1, c = cell(x, z); if (!taken.has(c)) taken.set(c, []); taken.get(c).push([x, z, 1.25]); } // room for the flag, see Flags in pieces.js
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      if (m.t(x, y) !== 't') continue; const [a, b] = center(x, y), big = BIG.has(this.sc.names[key(x, y)]), farm = /Oktyabrsky|Komsomolets/.test(this.sc.names[key(x, y)]);
      if (named.has(key(x, y)) && !farm) put('church', ...([[2.9, -3], [-2.9, -3], [3.2, 2.6], [-0.4, -3.9]].map(([p, q]) => [a + p, b + q]).find(([p, q]) => !this.wet(p, q)) || [a + 2.9, b - 3]), 0.3 + r() * 0.4, big ? 1.25 : 1, 1.2);
      for (let i = 0, n = 0; n < (big ? 24 : farm ? 9 : per) && i < 500; i++) { const q = r() * 6.28, d = 2.9 + r() * 2.4, px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (!free(px, pz, big ? 0.55 : 0.72) || this.onRoad(px, pz, 0.95)) continue; put(farm && r() < 0.6 ? 'barn' : (this.sc.city && (big || style === 'omaha') ? 'city' : 'house') + Math.floor(r() * 4), px, pz, Math.round(q / 1.57) * 1.57 + (r() - 0.5) * 0.5, 0.9 + r() * 0.3, 0.5); n++; }
    }
    for (let i = 0, n = 0; n < (city ? 120 : 260 * this.size ** 0.6) && i < 26000; i++) { const N = L.near, x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if (L.coverAt(x, z) !== 50 || this.clear(x, z, 3.2) || !free(x, z, 0.75) || this.onRoad(x, z, 0.95) || L.ground(x, z) < 0.8 && L.sea) continue; const h = hexAt(x, z); if (h && 'ewsbr'.includes(m.t(...h))) continue; put('house' + Math.floor(r() * 4), x, z, r() * 6.28, 0.85 + r() * 0.3, 0.5); n++; }
    const kinds = { church: church(SCENARIOS[L.scn].chapel || style), barn: house(style, 4) }; for (let v = 0; v < 4; v++) { kinds['house' + v] = house(style, v); if (this.sc.city) kinds['city' + v] = house('city', v); }
    this.scatter(kinds, items, { tile: 80, mat: weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9 }), WALLS) });
  }
  works() {
    const { L, m } = this, r = rng(29), items = [];
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      const t = m.t(x, y), [a, b] = center(x, y), at = (k, px, pz, turn, s = 1) => items.push([k, px, L.ground(px, pz) - 0.04, pz, turn, s, s, null]);
      if (t === 'b') { const sea = 0.9; if (L.sea && L.style === 'omaha') { at('bunker', a + 1.6, b - 3.1, sea, 1); at('bunker', a - 3.3, b + 0.6, sea + 0.3, 0.8); } for (let i = 0; i < 12; i++) { const q = i / 12 * 6.28 + r() * 0.2; at('bags', a + Math.cos(q) * 3.9, b + Math.sin(q) * 3.9, -q, 1); } }
      if (L.sea && L.style === 'omaha' && 'es'.includes(t)) for (let i = 0; i < (t === 'e' ? 14 : 8); i++) { const px = a + (r() - 0.5) * 9.4, pz = b + (r() - 0.5) * 9; if (L.ground(px, pz) > 0.7 || Math.hypot(px - a, pz - b) < 2.6) continue; at(r() < 0.7 ? 'hog' : 'stake', px, pz, r() * 6.28, 0.85 + r() * 0.3); }
    }
    const snowTop = this.snow ? '#dfe5ec' : null, kinds = { bunker: scale(join([box(5.6, 2.6, 5.2, 0, 1.0, 0, '#8d897d'), box(6.2, 0.7, 5.8, 0, 2.5, 0, snowTop || '#777567'), solid(new THREE.SphereGeometry(3.4, 12, 5, 0, 6.283, 0, 1.4).scale(1, 0.24, 0.95).translate(-0.5, 2.75, 0), snowTop || '#5d6b3a', true), box(0.3, 0.7, 3.0, 2.72, 1.6, 0, '#171613'), box(1.4, 0.35, 5.0, 2.7, 0.4, 0, '#6f6a5a')]), 0.42),
      bags: scale(join([0, 1, 2].flatMap((k) => Array.from({ length: 4 - (k > 1) }, (_, i) => solid(new THREE.SphereGeometry(1, 7, 5).scale(0.27, 0.16, 0.46).translate(0, 0.13 + k * 0.23, (i - 1.5 + (k % 2) * 0.5) * 0.84), k === 2 && snowTop ? snowTop : ['#8f8260', '#857857', '#978a68'][(i + k) % 3], true)))), 0.62),
      hog: scale(join([[1, 1, 1], [1, -1, -1], [-1, 1, -1]].map((d) => solid(new THREE.BoxGeometry(0.16, 2.6, 0.16).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(...d).normalize())).translate(0, 0.72, 0), '#4b3a30'))), 0.62), stake: scale(join([tube('y', 0.12, 3.4, 0, 1.2, 0, '#5b4a37', 0.1, 6).rotateZ(0.5), tube('y', 0.2, 0.12, -1.25, 2.5, 0, '#3c3a36', 0.2, 8)]), 0.6) };
    this.scatter(kinds, items, { tile: 90, mat: weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92 }), { key: 'works' }) });
  }
  // what each hex shows: kind of highlight, fog of war, and whose objective it is
  show(fn) { for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) { const o = (y * this.m.w + x) * 4, [kind, fog, own] = fn(x, y); this.hexData[o] = kind; this.hexData[o + 1] = fog ? 255 : 0; this.hexData[o + 2] = own; this.hexData[o + 3] = 255; } this.hexTex.needsUpdate = true; }
  dispose() { this.group.traverse((o) => { o.geometry?.dispose(); o.material?.dispose?.(); }); for (const t of [this.L.picNear, this.L.picFar, this.mask, this.hexTex]) t.dispose(); }
}

