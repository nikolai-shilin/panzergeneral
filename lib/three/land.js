// The ground of a battle: real heights and a real satellite picture (tools/terrain), with woods, hedges, villages, roads and
// field works stood on it. The way it is put together follows ryc-regatta's venues (skopea.js): tinted trees in three
// shapes a kind and houses (scenery.js), everything scattered from a fixed seed by what the land cover says.
import * as THREE from 'three';
import { SCENARIOS } from '../game/data.js';
import { getMap, key, unkey } from '../game/engine.js';
import { AIR, weathered } from './sky.js';
import { solid, box, tube, join } from './build.js';
import { paintGround } from './ground.js';
import { house, church, scale, WALLS } from './scenery.js';
import { tree, leaves, growing, pickTree, THICKEN } from './trees.js';
import { RIVER, joinRivers, bankMap, WATER_GLSL } from './water.js';

const { smoothstep } = THREE.MathUtils;
export const HEX = 10, S3 = Math.sqrt(3) / 2;
export const center = (x, y) => [(x + (y & 1) / 2 + 0.5) * HEX, (y * S3 + 0.57735) * HEX];
const extent = (w, h) => [(w + 0.5) * HEX, ((h - 1) * S3 + 1.1547) * HEX];
export const BOARD = extent(22, 14), GRID = [22, 14]; // of the battle on show; battles differ in size
export function setBoard(w, h) { GRID[0] = w; GRID[1] = h; [BOARD[0], BOARD[1]] = extent(w, h); }
export function hexAt(x, z, w = GRID[0], h = GRID[1]) {
  const px = x / HEX - 0.5, pz = z / HEX - 0.57735, r = pz / S3, q = px - r / 2, s = -q - r; let a = Math.round(q) || 0, b = Math.round(r) || 0; const c = Math.round(s), da = Math.abs(a - q), db = Math.abs(b - r), dc = Math.abs(c - s);
  if (da > db && da > dc) a = -b - c; else if (db > dc) b = -a - c;
  const col = a + (b - (b & 1)) / 2; return col >= 0 && b >= 0 && col < w && b < h ? [col + 0, b + 0] : null;
}
const RELIEF = { prokhorovka: 4.4, omaha: 2.7, bastogne: 3.2, desert: 5, italy: 2 }; // how much the heights are stretched, by the look of the country
export const SEASON = Object.fromEntries(Object.entries(SCENARIOS).map(([id, sc]) => [id, sc.snow ? 'snow' : sc.style === 'desert' || sc.hot ? 'desert' : sc.sea && sc.style === 'omaha' ? 'sand' : 'summer']));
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
  shapeBoard(L); if (L.sea && L.scn !== 'omaha') easeShore(L.near); stillWater(L, sc); carveRivers(L, sc.rivers); L.decks = [];
  // under water is the bed of a river, for what wades it: the water lies above
  L.ground = (x, z) => { let y = height(L.near, x, z) ?? height(L.far, x, z) ?? 0; if (L.bank && L.bank.at(x, z) > 0) y -= 0.24 * Math.min(1, L.bank.at(x, z)); for (const d of L.decks) { const u = (x - d.x) * d.c + (z - d.z) * d.s, v = (z - d.z) * d.c - (x - d.x) * d.s; if (Math.abs(u) < d.l && Math.abs(v) < d.w) return Math.max(y, d.y); } return y; };
  L.top = (x, z) => height(L.near, x, z) ?? 0; // the surface, water or land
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

// Which places lie under lakes, broad rivers and floods. On the board the hexes have the last word: what the picture shows as water but was
// a bank then stays dry.
// The shore on flat land comes in square steps, from the cells of the land cover: even out the heights along it.
function easeShore(n) {
  const w = n.gw, h = n.gh, near = new Uint8Array(w * h), R = 4;
  for (let j = 1; j < h; j++) for (let i = 1; i < w; i++) { const o = j * w + i, s = n.y[o] < 0; if (s === n.y[o - 1] < 0 && s === n.y[o - w] < 0) continue; for (let b = Math.max(1, j - R); b <= Math.min(h - 2, j + R); b++) for (let a = Math.max(1, i - R); a <= Math.min(w - 2, i + R); a++) near[b * w + a] = 1; }
  for (let t = 0; t < 5; t++) { const y = Float32Array.from(n.y); for (let o = 0; o < near.length; o++) if (near[o]) n.y[o] = (4 * y[o] + 2 * (y[o - 1] + y[o + 1] + y[o - w] + y[o + w]) + y[o - w - 1] + y[o - w + 1] + y[o + w - 1] + y[o + w + 1]) / 16; }
  const seen = new Uint8Array(w * h); for (let o = 0; o < seen.length; o++) if (n.y[o] < 0 && !seen[o]) { // a puddle that is left behind the shore is land
    const pool = [o]; seen[o] = 1; for (let k = 0; k < pool.length; k++) { const c = pool[k], i = c % w; for (const q of [i ? c - 1 : -1, i < w - 1 ? c + 1 : -1, c - w, c + w]) if (q >= 0 && q < seen.length && !seen[q] && n.y[q] < 0) { seen[q] = 1; pool.push(q); } }
    if (pool.length < 250) for (const c of pool) n.y[c] = 0.06;
  }
}
function stillWater(L, sc) {
  const m = getMap(L.scn), low = new Map(), grain = (x, z) => Math.sin(x * 0.21 + Math.sin(z * 0.17) * 1.9) * Math.sin(z * 0.24 + Math.sin(x * 0.13 + 2) * 1.7);
  if (sc.flooded) for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) if (m.t(x, y) === 'm') low.set(x + ',' + y, center(x, y)); // the low ground round Carentan was under water that June
  const cover = (n, x, z) => { const i = Math.floor((x - n.x0) / n.w * n.cw), j = Math.floor((z - n.z0) / n.h * n.ch); return i >= 0 && j >= 0 && i < n.cw && j < n.ch ? n.cover[j * n.cw + i] : 0; };
  const lakes = sc.map.some((row) => row.includes('w')); // a reservoir of today, in a battle whose map has no lake, was a valley then
  L.lakes = L.style !== 'desert' && (lakes || low.size > 0); L.still = L.style === 'desert' ? () => 0 : (x, z) => {
    const blue = lakes && cover(L.near, x, z) === 80; if (!blue && !low.size) return 0; const h = hexAt(x, z, m.w, m.h), t = h && m.t(...h); if (blue && (!h || 'wr'.includes(t)) && (!L.sea || height(L.near, x, z) > 0.2)) return 1;
    if (!low.size || !h) return 0; let s = 0, a = 0; for (let v = h[1] - 1; v <= h[1] + 1; v++) for (let u = h[0] - 1; u <= h[0] + 1; u++) { const [cx, cz] = center(u, v), k = Math.exp(-((cx - x) ** 2 + (cz - z) ** 2) / 22); a += k; if (low.has(u + ',' + v)) s += k; } return Math.max(0, Math.min(1, s / a * 1.25 + grain(x, z) * 0.45 - 0.42));
  };
  const open = L.sea ? openSea(L.far) : null, F = L.far; L.stillFar = L.style === 'desert' || !lakes ? () => 0 : (x, z) => { const i = Math.min(F.cw - 1, Math.floor((x - F.x0) / F.w * F.cw)), j = Math.min(F.ch - 1, Math.floor((z - F.z0) / F.h * F.ch)); return F.cover[j * F.cw + i] === 80 && !open?.[j * F.cw + i] ? 1 : 0; };
}
// Rivers run along their real course. The land is brought down to the water, which falls as the land falls; the ground shader paints it.
function carveRivers(L, rivers) {
  const n = L.near, dx = n.w / (n.gw - 1), dz = n.h / (n.gh - 1), best = new Map(), inside = (x, z) => x > n.x0 + 4 && z > n.z0 + 4 && x < n.x0 + n.w - 4 && z < n.z0 + n.h - 4; L.rivers = []; if (L.style === 'desert') L.wadis = true;
  const salt = (x, z) => !!L.sea && (height(n, x, z) ?? 1) < 0;
  for (const line of joinRivers(rivers || [], (x, z) => L.still(x, z) > 0.5 || salt(x, z), inside, salt)) {
    const P = []; for (let i = 1; i < line.length; i++) { const [a, b] = line[i - 1], [c, d] = line[i], k = Math.max(1, Math.round(Math.hypot(c - a, d - b) / 1.4)); for (let j = 0; j < k; j++) P.push([a + (c - a) * j / k, b + (d - b) * j / k]); } P.push(line[line.length - 1]);
    const low = P.map(([x, z]) => { let y = 1e9; for (let q = 0; q < 8; q++) y = Math.min(y, height(n, x + Math.cos(q * 0.785) * 2.2, z + Math.sin(q * 0.785) * 2.2) ?? 1e9); return y; }); if (P.length < 3) continue;
    const pts = P.map(([x, z], i) => { let s = 0, w = 0; for (let j = Math.max(0, i - 7); j <= Math.min(P.length - 1, i + 7); j++) if (low[j] < 1e8) { s += low[j]; w++; } const e = Math.max(1, Math.min(i, P.length - 1 - i, 3)); let a = 0, b = 0, c = 0; for (let j = Math.max(0, i - e); j <= Math.min(P.length - 1, i + e); j++) { a += P[j][0]; b += P[j][1]; c++; } return [i && i < P.length - 1 ? a / c : x, w ? Math.max(s / w - 0.22, L.sea ? 0.04 : -1e9) : 0, i && i < P.length - 1 ? b / c : z, w > 0]; }).filter((p) => p[3]); if (pts.length < 3) continue; pts.open = line.open; L.rivers.push(pts);
    for (const [x, y, z] of pts) for (let j = Math.floor((z - 5 - n.z0) / dz); j <= (z + 5 - n.z0) / dz; j++) for (let i = Math.floor((x - 5 - n.x0) / dx); i <= (x + 5 - n.x0) / dx; i++) { if (i < 0 || j < 0 || i >= n.gw || j >= n.gh) continue; const o = j * n.gw + i, d = Math.hypot(n.x0 + i * dx - x, n.z0 + j * dz - z), was = best.get(o); if (d < 5 && (!was || d < was[0])) best.set(o, [d, y]); }
  }
  for (const [o, [d, y]] of best) { if (L.sea && n.y[o] < 0) continue; const k = 1 - smoothstep(d, 2.3, 5); n.y[o] += (y - n.y[o]) * k; }
  L.bank = L.wadis ? null : bankMap(n, L.lakes ? L.still : null, L.rivers); L.bankFar = bankMap(L.far, L.lakes ? L.stillFar : null, []);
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
  constructor(L, { quality = 1, renderer } = {}) {
    this.L = L; this.group = new THREE.Group(); this.m = getMap(L.scn); this.sc = SCENARIOS[L.scn]; this.snow = L.snow; this.dry = L.style === 'desert'; setBoard(this.m.w, this.m.h); this.q = quality; this.busy = new Set();
    this.hexData = new Uint8Array(this.m.w * this.m.h * 4); this.hexTex = new THREE.DataTexture(this.hexData, this.m.w, this.m.h); this.hexTex.needsUpdate = true; this.uGrid = { value: 1 };
    this.thins = []; this.levels = []; this.count = {}; for (const row of this.sc.map) for (const c of row) this.count[c] = (this.count[c] || 0) + 1; this.size = this.m.w * this.m.h / 308;
    this.pics = [paintGround(renderer, L, 'near', quality > 0.6 ? 1536 : 1024), paintGround(renderer, L, 'far', 768)];
    this.paint(); this.ground(); this.bridges(); this.woods(); this.villages(); this.works();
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
      for (let j = 0; j < n.gh; j++) for (let i = 0; i < n.gw; i++) { const o = j * n.gw + i, x = n.x0 + i / (n.gw - 1) * n.w, z = n.z0 + j / (n.gh - 1) * n.h; let y = n.y[o]; if (drop) { const deep = Math.min(x - N.x0, N.x0 + N.w - x, z - N.z0, N.z0 + N.h - z); if (deep > 1) y -= deep > 25 ? 20 : 3; } /* under the near land, well below it where it is hilly */ P.set([x, y, z], o * 3); U.set([i / (n.gw - 1), 1 - j / (n.gh - 1)], o * 2); }
      for (let j = 0; j < n.gh - 1; j++) for (let i = 0; i < n.gw - 1; i++) { const o = j * n.gw + i; I.push(o, o + n.gw, o + n.gw + 1, o, o + n.gw + 1, o + 1); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); return g;
    };
    const g = mesh(N), sand = new Float32Array(N.y.length); if (L.sand) sand.set(L.sand); g.setAttribute('sand', new THREE.BufferAttribute(sand, 1));
    const near = new THREE.MeshStandardMaterial({ map: this.pics[0].texture, roughness: this.snow ? 0.8 : 0.96 });
    weathered(near, { key: 'ground' + this.snow, uniforms: { uDry: { value: this.dry ? 1 : 0 }, uBank: { value: (L.bank || L.bankFar).texture }, uWater: { value: L.bank ? 1 : 0 }, uIce: { value: this.sc.ice ? 1 : 0 }, uSea: { value: L.sea && (L.style !== 'omaha' || L.scn === 'omaha') ? 1 : 0 }, uHex: { value: this.hexTex }, uGrid: this.uGrid, uBoard: { value: new THREE.Vector2(this.m.w - 1, this.m.h - 1) }, uMask: { value: this.mask }, uSnowK: { value: this.snow ? 1 : 0 }, uAt: { value: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h) } },
      vsHead: 'attribute float sand; varying float vSand;', vs: 'vSand = sand;', fsHead: `${HEX_GLSL}\n${WATER_GLSL}\nfloat wet = 0.0, wind = 0.0, ice = 0.0; uniform float uDry, uWater, uIce, uSea; uniform sampler2D uMask, uBank; uniform float uSnowK; uniform vec4 uAt; varying float vSand;`,
      fs: /* glsl */ `
      vec3 gN = texture2D(uNoise, vW.xz * 0.21).rgb, gF = texture2D(uNoise, vW.xz * 0.9 + 0.37).rgb; float gB = texture2D(uNoise, vW.xz * 0.043).r, eye = distance(vW, cameraPosition), close = 1.0 - smoothstep(70.0, 210.0, eye);
      vec3 c = diffuseColor.rgb * diffuseColor.rgb; float green = clamp((c.g - max(c.r, c.b)) * 9.0, 0.0, 1.0) * (1.0 - uSnowK); // the painted patches of ground.js, with a light grain
      c *= 0.93 + 0.14 * gB; c *= mix(1.0, 0.84 + 0.2 * gN.g + 0.12 * gF.b, close * (1.0 - 0.6 * uSnowK)); c += close * green * (gF.g - 0.5) * vec3(0.02, 0.03, 0.006);
      { float way = (diffuseColor.a - 0.5) * 2.0, q = floor(way * 6.0) * 0.52 + 0.3; float rows = sin(dot(vW.xz, vec2(cos(q), sin(q))) * 9.0 + (gN.r - 0.5) * 1.5); c *= 1.0 + rows * 0.075 * smoothstep(0.03, 0.08, way) * (1.0 - smoothstep(50.0, 115.0, eye)); } // drilled rows
      if (uDry > 0.5) c = mix(c, vec3(0.46, 0.33, 0.18) * (0.8 + 0.4 * gF.g), close * smoothstep(0.64, 0.74, gF.r * 0.6 + gN.b * 0.4) * 0.4); // stones
      float wetS = 1.0 - smoothstep(0.02, 0.3, vW.y); c = mix(c, mix(vec3(0.56, 0.44, 0.28), vec3(0.3, 0.23, 0.15), wetS) * (0.82 + 0.3 * gN.g + 0.1 * gF.r), smoothstep(0.3, 0.62, vSand + (gN.r - 0.5) * 0.25) * (1.0 - smoothstep(0.7, 1.4, vW.y)));
      if (uSea > 0.5) c = mix(c, mix(vec3(0.5, 0.42, 0.28), vec3(0.33, 0.33, 0.32), uSnowK) * (0.85 + 0.3 * gN.g), 1.0 - smoothstep(0.06, 0.34, vW.y + (gN.r - 0.5) * 0.2)); // a strip of beach
      float mid = 0.0; if (uWater > 0.5) { vec2 b = texture2D(uBank, (vW.xz - uAt.xy) * uAt.zw).rg; float d = (b.r * 255.0 - 128.0) / 20.0, px = max(fwidth(d), 0.02); mid = b.g; wet = smoothstep(-px, px, d);
        c = mix(c, mix(mix(vec3(0.24, 0.2, 0.11), vec3(0.11, 0.145, 0.05), smoothstep(0.4, 0.6, gN.r * 0.5 + gB * 0.5)), vec3(0.4, 0.45, 0.5), uSnowK) * (0.8 + 0.4 * gN.g), smoothstep(-0.75 - 0.5 * gN.b, -0.1, d) * 0.7); // damp ground along the bank
        ice = max(uIce, uSnowK * (1.0 - smoothstep(0.35, 0.6, d + (gB - 0.5) * 1.2 + (gN.r - 0.5) * 0.3))); wind = gust(vW.xz); c = mix(c, mix(waterBody(max(d, 0.0), uSnowK), iceBody(vW.xz), ice), wet); }
      vec3 mk = texture2D(uMask, (vW.xz - uAt.xy) * uAt.zw).rgb; mk *= vec3(1.0 - mid * wet, 1.0 - wet * (1.0 - ice), 1.0 - mid * wet); wet *= 1.0 - smoothstep(0.2, 0.75, max(mk.r, mk.b));
      vec3 road = mix(mix(vec3(0.56, 0.38, 0.19), vec3(0.36, 0.235, 0.12), uDry), vec3(0.5, 0.51, 0.53), uSnowK) * (0.88 + 0.24 * gF.g); c = mix(c, road, smoothstep(0.2, 0.75, mk.r + (gF.r - 0.5) * 0.35) * 0.9);
      c = mix(c, mix(vec3(0.19, 0.125, 0.06), vec3(0.2, 0.19, 0.19), uSnowK) * (0.7 + 0.6 * gF.g), smoothstep(0.12, 0.8, mk.b + (gF.b - 0.5) * 0.25) * 0.85);
      c = mix(c, vec3(0.075, 0.06, 0.047) * (0.6 + 0.9 * gF.r), clamp(mk.g * 1.15 + (gF.g - 0.5) * 0.3 * step(0.05, mk.g), 0.0, 0.93));
      diffuseColor = vec4(c, 1.0);`,
      norm: 'vec3 up = waterUp(vW.xz, 0.1 + 0.08 * wind); normal = normalize(mix(normal, (viewMatrix * vec4(up, 0.0)).xyz, wet * (1.0 - 0.8 * ice)));',
      last: /* glsl */ `
      if (wet > 0.01) outgoingLight = mix(outgoingLight, waterSky(outgoingLight, vW, up, wind, 1.0 - 0.45 * cloudAt(vW.xz)), wet * (1.0 - 0.85 * ice));
      { float e; vec2 cell; vec4 h = hexInfo(vW.xz, e, cell); if (e >= 0.0) {
        float px = fwidth(e) * 1.2, line = 1.0 - smoothstep(0.004, 0.004 + px + 0.006, e); int kind = int(h.r * 255.0 + 0.5);
        outgoingLight *= 1.0 - 0.3 * h.g; outgoingLight = mix(outgoingLight, vec3(dot(outgoingLight, vec3(0.3, 0.59, 0.11))) * vec3(0.93, 0.98, 1.06), 0.36 * h.g);
        outgoingLight = mix(outgoingLight, uSnowK > 0.5 ? vec3(0.13, 0.18, 0.25) : vec3(0.0), line * 0.26 * uGrid);
        // a line only around the selected unit and what it can attack; where it can go is a wash without edges
        vec3 k = kind == 1 ? vec3(0.93, 0.92, 0.84) : kind == 2 ? vec3(0.62, 0.035, 0.02) : kind == 3 ? vec3(0.9, 0.52, 0.1) : kind == 4 ? vec3(0.95, 0.76, 0.36) : vec3(1.0);
        if (kind == 1 && uSnowK > 0.5) k = vec3(0.1, 0.42, 0.72);
        if (kind > 0) { float thin = 1.0 - smoothstep(0.013, 0.013 + px, e); if (kind == 1 && uSnowK < 0.5) outgoingLight = outgoingLight * 1.3 + 0.022; else outgoingLight = mix(outgoingLight, k, kind == 1 ? 0.13 : kind == 5 ? 0.24 : kind == 3 ? 0.34 : 0.05 + 0.75 * thin); }
        int own = int(h.b * 255.0 + 0.5); if (own > 0) { float band = smoothstep(0.045, 0.053, e) * (1.0 - smoothstep(0.066, 0.074, e)); outgoingLight = mix(outgoingLight, own == 1 ? vec3(0.4, 0.05, 0.03) : own == 2 ? vec3(0.17, 0.36, 0.05) : vec3(0.08, 0.17, 0.32), band * 0.9); }
      } else outgoingLight *= mix(0.7, 0.92, wet); }` });
    this.near = new THREE.Mesh(g, near); this.near.receiveShadow = true;
    const fm = weathered(new THREE.MeshStandardMaterial({ map: this.pics[1].texture, roughness: 0.95 }), { key: 'far', uniforms: { uBank: { value: L.bankFar.texture }, uAt: { value: new THREE.Vector4(F.x0, F.z0, 1 / F.w, 1 / F.h) }, uSnowK: { value: this.snow ? 1 : 0 }, uIce: { value: this.sc.ice ? 1 : 0 } }, fsHead: `${WATER_GLSL} uniform sampler2D uBank; uniform vec4 uAt; uniform float uSnowK, uIce; float wet, wind;`,
      fs: 'diffuseColor.rgb *= diffuseColor.rgb * (0.93 + 0.14 * texture2D(uNoise, vW.xz * 0.043).r); { float d = (texture2D(uBank, (vW.xz - uAt.xy) * uAt.zw).r * 255.0 - 128.0) / 20.0, px = max(fwidth(d), 0.02); wet = smoothstep(-px, px, d); wind = gust(vW.xz); diffuseColor.rgb = mix(diffuseColor.rgb, mix(waterBody(max(d, 0.0), uSnowK), iceBody(vW.xz), uIce), wet); }',
      norm: 'vec3 up = waterUp(vW.xz, 0.1); normal = normalize(mix(normal, (viewMatrix * vec4(up, 0.0)).xyz, wet));', last: 'outgoingLight = mix(outgoingLight, waterSky(outgoingLight, vW, up, wind, 1.0 - 0.45 * cloudAt(vW.xz)), wet * (1.0 - 0.85 * uIce));' });
    this.far = new THREE.Mesh(mesh(F, true), fm); this.group.add(this.near, this.far);
  }
  scatter(kinds, items, { tile = 60, cast = true, mat, thin = 0, plain = null } = {}) { // items: [kind, x, y, z, turn, sx, sy, colour]
    const by = new Map(), o = new THREE.Object3D(); for (const it of items) { const k = `${it[0]}:${Math.floor(it[1] / tile)}:${Math.floor(it[3] / tile)}`; if (!by.has(k)) by.set(k, []); by.get(k).push(it); }
    for (const [k, list] of by) { if (thin) for (let i = list.length - 1; i > 0; i--) { const j = (i * 7919 + 13) % (i + 1); [list[i], list[j]] = [list[j], list[i]]; } const m = new THREE.InstancedMesh(kinds[k.split(':')[0]], mat, list.length); list.forEach(([, x, y, z, a, sx, sy, col], i) => { o.position.set(x, y, z); o.rotation.set(0, a, 0); o.scale.set(sx, sy, sx); o.updateMatrix(); m.setMatrixAt(i, o.matrix); if (col) m.setColorAt(i, col); }); m.computeBoundingSphere(); if (plain) this.levels.push([m, m.geometry, plain[k.split(':')[0]]]); m.castShadow = cast; m.receiveShadow = true; this.group.add(m); if (thin) this.thins.push([m, list.length, thin]); }
  }
  // seen from far off, fewer trees do. d: how far the camera is
  distance(d, cam) {
    const close = this.q > 0.6 ? 30 : 18; for (const [m, near, far] of this.levels) { const s = m.boundingSphere, g = s.center.distanceTo(cam.position) - s.radius * 0.5 < close ? near : far; if (m.geometry !== g) m.geometry = g; }
    const f = Math.round(smoothstep(d, 105, 260) * 10) / 10; if (f === this.thinned) return; this.thinned = f; for (const [m, n, least] of this.thins) m.count = Math.ceil(n * (1 - f * (1 - least)));
  }
  clear(x, z, r) { const h = hexAt(x, z); if (!h) return false; const [a, b] = center(...h); return Math.hypot(a - x, b - z) < r; } // room for the units in the middle of a hex
  onRoad(x, z, r) { return this.lines.some(([[a, b], [c, d]]) => { const l2 = (c - a) ** 2 + (d - b) ** 2, t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l2)); return Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) < r; }); }
  // a bridge wherever a road crosses a river
  bridges() {
    const { L } = this; if (!L.rivers.length || this.dry) return; // a wadi: the bed is there, the water is not
    const items = [], done = [];
    for (const [[a, b], [c, d]] of this.lines) for (const r of L.rivers) for (let i = 1; i < r.length; i++) {
      const [x, y, z] = r[i - 1], [u, , v] = r[i], q = (c - a) * (v - z) - (d - b) * (u - x); if (Math.abs(q) < 1e-6) continue; const t = ((x - a) * (v - z) - (z - b) * (u - x)) / q, s = ((x - a) * (d - b) - (z - b) * (c - a)) / q; if (t < 0 || t > 1 || s < 0 || s > 1) continue;
      const px = a + (c - a) * t, pz = b + (d - b) * t, l = Math.hypot(c - a, d - b); if (done.some(([e, f]) => Math.hypot(e - px, f - pz) < 7.5)) continue; done.push([px, pz]);
      const cs = (c - a) / l, sn = (d - b) / l, top = Math.max(L.ground(px + cs * 3.4, pz + sn * 3.4), L.ground(px - cs * 3.4, pz - sn * 3.4), y + 0.45) + 0.12; L.decks.push({ x: px, z: pz, c: cs, s: sn, l: 3.6, w: 1.3, y: top }); items.push(['bridge', px, top, pz, -Math.atan2(sn, cs), 1, 1, null]);
    }
    if (items.length) { const stone = this.snow ? '#aeb4b8' : L.style === 'prokhorovka' ? '#6a5a44' : '#948b79', deck = this.snow ? '#c9d0d6' : L.style === 'prokhorovka' ? '#7a684e' : '#7d7464'; this.scatter({ bridge: join([box(7.4, 0.3, 2.1, 0, -0.15, 0, deck), box(7.4, 0.42, 0.18, 0, 0.18, 1.0, stone), box(7.4, 0.42, 0.18, 0, 0.18, -1.0, stone), ...[-1.9, 0, 1.9].map((x) => box(0.42, 2.2, 1.9, x, -1.35, 0, stone))]) }, items, { tile: 400, mat: weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92 }), { key: 'works' }) }); }
  }
  woods() {
    const { L, m } = this, N = L.near, r = rng(91), items = [], shrubs = [], winter = this.snow, c = new THREE.Color(), c2 = new THREE.Color(), shade = (a, b) => c.set(a).lerp(c2.set(b), r()).clone();
    const list = growing({ snow: winter, style: L.style, lat: this.sc.sun.lat }), most = list.reduce((a, b) => (b[1] > a[1] ? b : a))[0], used = new Map(), shape = (k) => { const v = k === most ? Math.floor(r() * 3) : Math.floor(r() * 2), id = k + v; used.set(id, [k, v]); return id; };
    // trees of a kind stand together: a slow wave over the land says which, with a few strangers among them
    const stand = (x, z) => { const s = Math.sin(x * 0.083 + 2.1 * Math.sin(z * 0.047)) * Math.sin(z * 0.091 + 1.7 * Math.sin(x * 0.039 + 1)); return r() < 0.3 ? r() : Math.min(0.999, Math.max(0, 0.5 + 0.62 * s * (1 - 0.35 * Math.abs(s)))); };
    const put = (x, z, s = 1) => { const y = L.ground(x, z); if ((y < 0.12 && L.sea) || this.wet(x, z)) return; const [k, , a, b] = pickTree(list, stand(x, z)), size = s * (0.142 + r() * 0.062); items.push([shape(k), x, y - 0.03, z, r() * 6.28, size * (0.9 + r() * 0.2), size, shade(a, b)]); };
    const bush = (k, x, z, sx, sy, a, b) => shrubs.push([k === 'reed' ? (used.set('reed0', ['reed', 0]), 'reed0') : shape('shrub'), x, L.top(x, z) - (k === 'shrub' ? 0.1 : 0.04), z, r() * 6, sx, sy, shade(a, b)]);
    const want = Math.round((winter ? 11000 : this.dry ? 110 : L.style === 'italy' ? 5600 : 7500) * this.q * this.size ** 0.7), thick = (c, most, total, least) => Math.round(Math.max(least, Math.min(most, total / (this.count[c] || 1)))), inWood = thick('f', 46, 6500, 18) * Math.max(0.6, this.q), hedge = thick('g', 17, 2600, 9), reeds = thick('m', 26, 5200, 12);
    for (let i = 0, t = 0; i < want && t < want * 25; t++) { const x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if ((!this.dry && L.coverAt(x, z) !== 10) || (this.dry && L.coverAt(x, z) === 80) || this.clear(x, z, 3.1) || this.onRoad(x, z, 1.1)) continue; if (!this.dry && ![[1.6, 0], [-1.6, 0], [0, 1.6], [0, -1.6]].every(([i, j]) => L.coverAt(x + i, z + j) === 10) && r() < 0.8) continue; /* few loners: a wood has an edge */ const h = hexAt(x, z); if (h && 'tbewsr'.includes(m.t(...h)) && r() < 0.8) continue; if (L.sea && h && (m.t(...h) !== 'f') && r() < ('hb'.includes(m.t(...h)) ? 0.93 : 0.6)) { i++; continue; } /* the bluffs were grass in 1944 */ put(x, z); i++; }
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      const t = m.t(x, y), [a, b] = center(x, y);
      if (t === 'f') for (let i = 0; i < inWood; i++) { const q = r() * 6.28, d = 3.2 + 2.3 * r(), px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (hexAt(px, pz)?.join() === `${x},${y}` && !this.onRoad(px, pz, 1.1)) put(px, pz, 1.1); }
      if (t === 'g') { const turn = 0.5 + 0.3 * Math.sin(x * 1.7 + y), ca = Math.cos(turn), sa = Math.sin(turn); for (const [u0, v0, u1, v1] of [[-5, -3.4, 5, -3.4], [-5, 3.4, 5, 3.4], [-3.9, -3.4, -3.9, 3.4], [4.1, -3.4, 4.1, 3.4]]) for (let i = 0; i < hedge; i++) { const f = i / hedge + r() * 0.03, u = u0 + (u1 - u0) * f, v = v0 + (v1 - v0) * f, px = a + u * ca - v * sa, pz = b + u * sa + v * ca; if (this.onRoad(px, pz, 0.9) || hexAt(px, pz)?.join() !== `${x},${y}`) continue; bush('shrub', px, pz, (0.24 + r() * 0.08) * (17 / hedge) ** 0.6, 0.32 + r() * 0.16, '#46662c', '#6f8f42'); if (r() < 0.1) put(px, pz, 0.95); } }
      if (this.dry && !'wsrt'.includes(t)) for (let i = 0; i < 4 * Math.max(0.5, this.q); i++) { const px = a + (r() - 0.5) * 9.6, pz = b + (r() - 0.5) * 8.6, s = 0.05 + r() * 0.09; if (this.onRoad(px, pz, 0.8)) continue; bush('shrub', px, pz, s, s * 0.9, '#6f6a42', '#99895a'); } // camel thorn
      if (this.dry && t === 't') for (let i = 0; i < 5; i++) { const q = r() * 6.28, d = 3.4 + r() * 1.9, px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (!this.onRoad(px, pz, 1)) put(px, pz, 1.1); }
      if (t === 'm') for (let i = 0; i < reeds; i++) { const px = a + (r() - 0.5) * 9, pz = b + (r() - 0.5) * 9; if (L.bank?.at(px, pz) > 1.2 && r() < 0.6) continue; /* open water */ if (r() < 0.8) bush('reed', px, pz, 0.3 + r() * 0.2, 0.3 + r() * 0.16, winter ? '#a08f68' : '#86983f', winter ? '#bdae88' : '#b0b45c'); else if (!this.wet(px, pz)) bush('shrub', px, pz, 0.14 + r() * 0.08, 0.16 + r() * 0.1, '#5d7338', '#848f4c'); }
    }
    // reeds, bushes and a tree here and there along the rivers
    if (!this.dry) for (const line of L.rivers) for (let i = 2; i < line.length - 1; i++) for (const side of [-1, 1]) {
      if (r() > 0.55 * Math.max(0.6, this.q)) continue; const [x0, , z0] = line[i - 1], [x1, , z1] = line[i], l = Math.hypot(x1 - x0, z1 - z0) || 1, d = RIVER + 0.35 + r() * 0.7, px = x1 - (z1 - z0) / l * side * d, pz = z1 + (x1 - x0) / l * side * d, b = L.bank.at(px, pz); if (b > 0.15 || b < -1.6 || this.onRoad(px, pz, 1.3) || (L.sea && L.ground(px, pz) < 0.1)) continue;
      const q = r(); if (q < 0.62) bush('reed', px, pz, 0.26 + r() * 0.16, 0.28 + r() * 0.16, winter ? '#a08f68' : '#86983f', winter ? '#bdae88' : '#b4b45e'); else if (q < 0.9) bush('shrub', px, pz, 0.15 + r() * 0.1, 0.16 + r() * 0.12, winter ? '#6b6158' : '#557234', winter ? '#8b8177' : '#849a4a'); else if (!this.clear(px, pz, 3)) put(px + (px - x1) * 0.4, pz + (pz - z1) * 0.4, 0.9);
    }
    const kinds = {}, plain = {}; for (const [id, [k, v]] of used) { kinds[id] = tree(k, v, winter, 'near'); plain[id] = tree(k, v, winter, 'far'); }
    this.spare = [...Object.values(kinds), ...Object.values(plain)];
    const mat = weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, map: leaves(), alphaTest: 0.4, alphaToCoverage: true, side: THREE.DoubleSide }), { key: 'trees', vs: '#ifdef USE_INSTANCING\n{ vec3 ip = instanceMatrix[3].xyz; float k = max(transformed.y - 2.5, 0.0) / 8.0, ph = ip.x * 0.71 + ip.z * 0.53; transformed.xz += vec2(sin(uTime * 1.6 + ph), cos(uTime * 1.3 + ph * 1.7)) * 0.16 * k * k; }\n#endif', vsHead: 'uniform float uTime;',
      fs: THICKEN, norm: 'normal = normalize(vNormal);' }); // a leaf is lit by where it sits on the crown, not by which way its card faces
    this.scatter(kinds, items, { mat, thin: 0.4, tile: 80, plain }); this.scatter(kinds, shrubs, { mat, thin: 0.3, tile: 80, plain });
  }
  wet(x, z) { return !!this.L.bank && this.L.bank.at(x, z) > -0.7; }
  villages() {
    const { L, m } = this, r = rng(17), items = [], style = L.style, taken = new Map(), cell = (x, z) => Math.floor(x / 5) + ',' + Math.floor(z / 5), city = this.count.t > 60, per = Math.round(Math.max(6, Math.min(13, 1500 / (this.count.t || 1))));
    const free = (x, z, s) => { if (this.wet(x, z) || (L.sea && L.ground(x, z) < 0.03)) return false; for (let i = -5; i <= 5; i += 5) for (let j = -5; j <= 5; j += 5) for (const [a, b, q] of taken.get(cell(x + i, z + j)) || []) if (Math.hypot(a - x, b - z) < s + q) return false; return true; };
    const put = (k, x, z, turn, s, size) => { items.push([k, x, Math.min(L.ground(x, z), L.ground(x + 0.7, z), L.ground(x, z + 0.7)) - 0.06, z, turn, s, s, null]); const k2 = cell(x, z); if (!taken.has(k2)) taken.set(k2, []); taken.get(k2).push([x, z, size]); };
    const named = new Set(Object.keys(this.sc.names));
    for (const k of [...this.sc.owned.A, ...this.sc.owned.G]) if (named.has(k)) { const [a, b] = center(...k.split(',').map(Number)), x = a - 3.1, z = b + 2.1, c = cell(x, z); if (!taken.has(c)) taken.set(c, []); taken.get(c).push([x, z, 1.25]); } // room for the flag, see Flags in pieces.js
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      if (m.t(x, y) !== 't') continue; const [a, b] = center(x, y), big = BIG.has(this.sc.names[key(x, y)]), farm = /Oktyabrsky|Komsomolets/.test(this.sc.names[key(x, y)]);
      if (named.has(key(x, y)) && !farm) put('church', ...([[2.9, -3], [-2.9, -3], [3.2, 2.6], [-0.4, -3.9]].map(([p, q]) => [a + p, b + q]).find(([p, q]) => !this.wet(p, q)) || [a + 2.9, b - 3]), 0.3 + r() * 0.4, big ? 1.25 : 1, 1.2);
      for (let i = 0, n = 0; n < (big ? 24 : farm ? 9 : per) && i < 500; i++) { const q = r() * 6.28, d = 2.9 + r() * 2.4, px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (!free(px, pz, big ? 0.55 : 0.72) || this.onRoad(px, pz, 0.95)) continue; put(farm && r() < 0.6 ? 'barn' : (this.sc.city && (big || style === 'omaha') ? 'city' : 'house') + Math.floor(r() * 4), px, pz, Math.round(q / 1.57) * 1.57 + (r() - 0.5) * 0.5, 0.9 + r() * 0.3, 0.5); n++; }
    }
    for (let i = 0, n = 0; n < (city ? 90 : 130 * this.size ** 0.6) && i < 26000; i++) { const N = L.near, x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if (L.coverAt(x, z) !== 50 || this.clear(x, z, 3.2) || !free(x, z, 0.75) || this.onRoad(x, z, 0.95) || L.ground(x, z) < 0.8 && L.sea) continue; const h = hexAt(x, z); if (h && 'ewsbr'.includes(m.t(...h))) continue; put('house' + Math.floor(r() * 4), x, z, r() * 6.28, 0.85 + r() * 0.3, 0.5); n++; }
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
  dispose() { for (const g of this.spare) g.dispose(); this.L.bank?.texture.dispose(); this.L.bankFar.texture.dispose(); this.group.traverse((o) => { o.geometry?.dispose(); o.material?.dispose?.(); }); for (const t of [...this.pics, this.mask, this.hexTex]) t.dispose(); }
}

