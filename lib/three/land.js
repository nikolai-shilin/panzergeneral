// The ground of a battle: real heights and a real satellite picture (tools/terrain), with woods, hedges, villages, roads and
// field works stood on it. The way it is put together follows ryc-regatta's venues (skopea.js): tinted trees in three
// shapes a kind, houses by country (villages.js), everything scattered from a fixed seed by what the land cover says.
import * as THREE from 'three';
import { SCENARIOS } from '../game/data.js';
import { getMap, key, unkey } from '../game/engine.js';
import { AIR, weathered } from './sky.js';
import { join, lod } from './build.js';
import { paintGround } from './ground.js';
import { wallMat } from './scenery.js';
import { settle } from './villages.js';
import { detail, work } from './details.js';
import { countryOf } from './country.js';
import { Ways, WAYS_GLSL, railway, ditches, poles, wires } from './ways.js';
import { Fields, FIELDS_GLSL, seasonOf, WHEAT, YOUNG, ROOTS } from './fields.js';
import { fieldSites, part, APRON, STRIP } from './airfields.js';
import { tree, leaves, loadLeaves, growing, yearOf, inSeason, TURNS, pickTree, THICKEN, OWN, THROUGH } from './trees.js';
import { crossings, eased, lay, bridge } from './bridges.js';
import { Meadow, detailTexture } from './meadow.js';
import { cutEdge, trimmed } from './edge.js';
import { RIVER, joinRivers, bankMap, WATER_GLSL } from './water.js';

const { smoothstep } = THREE.MathUtils;
export const HEX = 10, S3 = Math.sqrt(3) / 2;
export const center = (x, y) => [(x + (y & 1) / 2 + 0.5) * HEX, (y * S3 + 0.57735) * HEX];
export const extent = (w, h) => [(w + 0.5) * HEX, ((h - 1) * S3 + 1.1547) * HEX];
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
  const [meta, near] = await Promise.all([fetch(`${base}${scn}.json`).then((r) => { if (!r.ok) throw new Error('map ' + r.status); return r.json(); }), pic('near'), loadLeaves(base.replace(/terrain\/$/, 'scenery/'))]);
  const sc = SCENARIOS[scn], L = { scn, sea: sc.sea, style: sc.style, snow: !!sc.snow || scn === 'narvik' /* deep snow lay on the mountains that May */, picNear: near }, k = HEX / (meta.hexKm * 1000) * (sc.relief ?? RELIEF[sc.style]), [W, H] = extent(sc.map[0].length, sc.map.length);
  for (const p of ['near', 'far']) {
    const m = meta[p], raw = new Uint16Array(bytes(m.height).buffer), y = new Float32Array(raw.length);
    const lift = L.sea ? 0 : -meta.near.lo;
    for (let i = 0; i < y.length; i++) y[i] = (raw[i] * m.step + m.lo + lift) * k;
    L.k = k; L.base = L.sea ? 0 : meta.near.lo; L[p] = { gw: m.gw, gh: m.gh, y, cover: bytes(m.cover), cw: m.cw, ch: m.ch, x0: -m.margin * HEX, z0: -m.margin * HEX, w: W + 2 * m.margin * HEX, h: H + 2 * m.margin * HEX };
  }
  L.year = yearOf(sc.sun, sc.style, L.snow); shapeBoard(L); if (L.sea && L.scn !== 'omaha') easeShore(L.near); stillWater(L, sc); carveRivers(L, sc.rivers); L.decks = [];
  // under water is the bed of a river, for what wades it: the water lies above
  L.ground = (x, z) => { let y = height(L.near, x, z) ?? height(L.far, x, z) ?? 0; if (L.bank && L.bank.at(x, z) > 0) y -= 0.24 * Math.min(1, L.bank.at(x, z)); for (const d of L.decks) { const u = (x - d.x) * d.c + (z - d.z) * d.s, v = (z - d.z) * d.c - (x - d.x) * d.s; if (Math.abs(u) < d.reach && Math.abs(v) < d.half) return Math.max(y, d.at(u)); } return y; };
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

export const HEX_GLSL = /* glsl */ `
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
    this.L = L; this.group = new THREE.Group(); this.m = getMap(L.scn); this.sc = SCENARIOS[L.scn]; this.snow = L.snow; this.dry = L.style === 'desert'; setBoard(this.m.w, this.m.h); this.q = quality; this.few = quality > 0.6 ? 1 : 0.55; /* tufts and grain a phone draws */ this.busy = new Set();
    this.hexData = new Uint8Array(this.m.w * this.m.h * 4); this.hexTex = new THREE.DataTexture(this.hexData, this.m.w, this.m.h); this.hexTex.needsUpdate = true; this.uGrid = { value: 1 };
    this.thins = []; this.levels = []; this.count = {}; for (const row of this.sc.map) for (const c of row) this.count[c] = (this.count[c] || 0) + 1; this.size = this.m.w * this.m.h / 308;
    this.pics = [paintGround(renderer, L, quality > 0.6 ? 1536 : 1024)];
    this.wallMat = wallMat(this.snow); this.small = []; this.ways2 = new Ways(L.near, quality > 0.6); this.paint(); this.fields = fieldSites(L, this.m, this.sc, (x, z, r) => this.onRoad(x, z, r)); this.level();
    this.farm(); this.ground(); this.bridges(); this.villages(); this.airfields(); this.tracks(); this.works(); this.woods(); this.ways2.done(); this.meadow();
  }
  // burnt and torn ground (green), ditches (blue): one picture over the board, added to as the battle goes on
  paintAgain() { this.paint(); }
  paint() {
    const c = this.canvas ||= document.createElement('canvas'), n = this.L.near, W = this.q > 0.6 ? 2048 : 1024, k = this.k = W / n.w; c.width = W; c.height = Math.round(n.h * k); const g = this.g2 = c.getContext('2d', { willReadFrequently: false });
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height); g.setTransform(k, 0, 0, k, -n.x0 * k, -n.z0 * k); g.lineCap = g.lineJoin = 'round';
    g.globalCompositeOperation = 'lighter'; const line = (pts, w, col) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); pts.forEach(([x, z], i) => { if (!i) g.moveTo(x, z); else { const [a, b] = pts[i - 1]; g.quadraticCurveTo(a, b, (a + x) / 2, (b + z) / 2); if (i === pts.length - 1) g.lineTo(x, z); } }); g.stroke(); };
    const beyond = (P) => { for (const [i, j] of [[0, 1], [P.length - 1, P.length - 2]]) { const [a, b] = P[i], [c1, d] = P[j]; if (a < 11 || a > BOARD[0] - 11 || b < 7 || b > BOARD[1] - 7) { const l = Math.hypot(a - c1, b - d), o = [a < 11 ? -1 : a > BOARD[0] - 11 ? 1 : (a - c1) / l * 0.6, b < 7 ? -1 : b > BOARD[1] - 7 ? 1 : (b - d) / l * 0.6]; P[i ? 'push' : 'unshift']([a + o[0] * 16, b + o[1] * 16], [a + o[0] * 34, b + o[1] * 34 + 3]); if (!i) [P[0], P[1]] = [P[1], P[0]]; } } return P; }; // on past the edge of the board
    const walk = (l) => { const out = []; for (let i = 0; i < l.length; i++) { const [a, b] = center(...l[i]); out.push([a, b]); } return out; };
    this.lines = []; this.ways = []; this.ditches = []; const seen = new Set();
    for (const [x, y, a, b] of this.m.links) { const k2 = [key(x, y), key(a, b)].sort().join(); if (seen.has(k2)) continue; seen.add(k2); this.lines.push([center(x, y), center(a, b)]); }
    // follow the hexes the rules count as road, eased round the corners
    for (const l of this.sc.roads) { const pts = []; for (let i = 1; i < l.length; i++) { const seg = this.route(l[i - 1], l[i]); pts.push(...(i > 1 ? seg.slice(1) : seg)); } const P = beyond(pts.map((h) => center(...h))); this.ways.push({ pts: trimmed(eased(P), hexAt) }); }
    for (const l of this.sc.rails || []) { const P = beyond(walk(l)); this.ways.push({ pts: trimmed(eased(P), hexAt), rail: true }); }
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) if (this.m.t(x, y) === 'd') { // in legs that turn a little each time, through to the next hex of the ditch
      const at = (u, v) => { const [c1, d] = center(u, v); return [c1 - 1.9, d + 2.7]; }, is = ([u, v]) => u >= 0 && v >= 0 && u < this.m.w && v < this.m.h && this.m.t(u, v) === 'd', k0 = x - (y & 1 ? 0 : 1), [a, b] = at(x, y), on = [[x + 1, y], [k0, y + 1], [k0 + 1, y + 1]].filter(is), back = [[x - 1, y], [k0, y - 1], [k0 + 1, y - 1]].filter(is);
      const past = (n) => { const [c1, d] = n ? at(...n) : [a - 1, b - 9]; return [a + (a - c1) * 0.52, b + (b - d) * 0.52]; }; // where the ditch ends it runs on to the edge of the hex
      for (const [p, q, e, g1] of [...on.map((h) => [a, b, ...at(...h)]), ...(on.length ? [] : [[a, b, ...past(back[0])]]), ...(back.length ? [] : [[...past(on[0] || [x, Math.max(0, y - 2)]), a, b]])]) { const n = Math.max(2, Math.round(Math.hypot(e - p, g1 - q) / 2.4)), P = Array.from({ length: n + 1 }, (_, i) => { const f = i / n, z = (i && i < n ? (i % 2 ? 0.42 : -0.42) : 0) / Math.hypot(e - p, g1 - q); return [p + (e - p) * f - (g1 - q) * z, q + (g1 - q) * f + (e - p) * z]; }); for (let i = 1; i <= n; i++) { const s = [P[i - 1], P[i]]; line(s, 2.3, '#000048'); line(s, 0.62, '#0000d0'); this.ditches.push(s); } }
    }
    // red: how wet a marsh is, with pools here and there where nobody has to stand
    const q0 = rng(57), blot = (x, z, r, v) => { const q = g.createRadialGradient(x, z, 0, x, z, r); q.addColorStop(0, `rgb(${v},0,0)`); q.addColorStop(0.5, `rgb(${Math.round(v * 0.8)},0,0)`); q.addColorStop(1, '#000'); g.fillStyle = q; g.fillRect(x - r, z - r, 2 * r, 2 * r); };
    if (this.L.style !== 'desert' && !this.sc.flooded) for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) if (this.m.t(x, y) === 'm') { const [a, b] = center(x, y); blot(a, b, 6.6, 62); for (let i = 0, t = q0() * 6.28; i < 5; i++) { t += 0.9 + q0() * 0.7; const d = 3.1 + q0() * 1.4, px = a + Math.cos(t) * d, pz = b + Math.sin(t) * d; if (this.onRoad(px, pz, 2)) continue; const u = q0() * 3.14; for (let k = 0; k < 3; k++) { const e = (k - 1) * (0.7 + q0() * 0.7); blot(px + Math.cos(u) * e, pz + Math.sin(u + k * 0.3) * e, 0.8 + q0() * 0.8, 105); } } }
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
  // an airfield is laid out on level ground: the land under it is smoothed to one even slope and eases back into the hills round it
  level() {
    const { L } = this, N = L.near; for (const f of this.fields) { if (f.sea) continue; const at = (u) => L.top(f.x + f.c * u, f.z + f.s * u); let m = 0, k = 0, n = 0; for (let u = -10; u <= 10; u++) { const y = Math.max(at(u), L.sea ? 0.5 : -1e9); m += y; k += y * u; n++; } m /= n; k = Math.max(-0.045, Math.min(0.045, k / 770));
      const R = 19, dx = N.w / (N.gw - 1), dz = N.h / (N.gh - 1); for (let j = Math.max(0, Math.ceil((f.z - R - N.z0) / dz)); j <= Math.min(N.gh - 1, (f.z + R - N.z0) / dz); j++) for (let i = Math.max(0, Math.ceil((f.x - R - N.x0) / dx)); i <= Math.min(N.gw - 1, (f.x + R - N.x0) / dx); i++) { const x = N.x0 + i * dx, z = N.z0 + j * dz, o = j * N.gw + i, u = (x - f.x) * f.c + (z - f.z) * f.s, v = ((z - f.z) * f.c - (x - f.x) * f.s) * f.back, d = Math.hypot(Math.max(0, Math.abs(u) - 11), Math.max(0, v - 6, -2.6 - v)); if (d > 5 || (L.sea && N.y[o] < 0.25) || (L.bank && L.bank.at(x, z) > -1.5)) continue; N.y[o] += (m + k * Math.max(-11, Math.min(11, u)) - N.y[o]) * (1 - smoothstep(d, 0, 5)); } }
  }
  // fields lie on open, fairly level land; not in villages, woods or wet meadows, and not in the desert
  farm() {
    const { L, m } = this, N = L.near, { cw, ch } = N, S = new Float32Array((cw + 1) * (ch + 1)), R = Math.max(1, Math.round(1.7 / N.w * cw)); // how much wood, town and water lies round a point: specks do not count
    for (let j = 0; j < ch; j++) for (let i = 0, run = 0; i < cw; i++) { const k = N.cover[j * cw + i]; run += k === 10 || k === 50 || k === 80 || k === 90 || !k ? 1 : 0; S[(j + 1) * (cw + 1) + i + 1] = S[j * (cw + 1) + i + 1] + run; }
    const room = (x, z) => { const u = (x - N.x0) / N.w * cw, v = (z - N.z0) / N.h * ch, i0 = Math.max(0, Math.min(cw, Math.round(u - R))), i1 = Math.max(0, Math.min(cw, Math.round(u + R))), j0 = Math.max(0, Math.min(ch, Math.round(v - R))), j1 = Math.max(0, Math.min(ch, Math.round(v + R))), n = (i1 - i0) * (j1 - j0), w = cw + 1; return n ? (0.5 - (S[j1 * w + i1] - S[j0 * w + i1] - S[j1 * w + i0] + S[j0 * w + i0]) / n) * 3 : 0; }, open = (x, z) => room(x, z) > 0;
    const good = (x, z) => { const h = hexAt(x, z); if (!h || !open(x, z) || 'twsebm'.includes(m.t(...h)) || Math.hypot(L.top(x + 1.5, z) - L.top(x - 1.5, z), L.top(x, z + 1.5) - L.top(x, z - 1.5)) > 0.75 || (L.sea && L.top(x, z) < 0.6)) return false; return !(L.bank && L.bank.at(x, z) > -1); };
    this.farmed = !this.dry; this.crops = new Fields(L.near, { style: L.style, season: seasonOf(this.sc.date), good, k: this.q > 0.6 ? 3.2 : 2.2 }); if (this.dry) this.crops.w = this.crops.h = 2;
    this.crops.texture((x, z) => { const h = this.farmed && hexAt(x, z); if (!h) return 0; if (m.t(...h) !== 't') return room(x, z); const [a, b] = center(...h); return Math.min(room(x, z), (Math.hypot(a - x, b - z) - 4.9) * 1.5); }); // no furrows between the houses
  }
  ground() {
    const { L } = this, N = L.near, mesh = (n) => { // only what the board covers; the shader cuts it along the hexes
      const P = new Float32Array(n.gw * n.gh * 3), U = new Float32Array(n.gw * n.gh * 2), on = new Uint8Array(n.gw * n.gh), I = [];
      for (let j = 0; j < n.gh; j++) for (let i = 0; i < n.gw; i++) { const o = j * n.gw + i, x = n.x0 + i / (n.gw - 1) * n.w, z = n.z0 + j / (n.gh - 1) * n.h; P.set([x, n.y[o], z], o * 3); for (const [a, b] of [[0, 0], [2, 0], [-2, 0], [0, 2], [0, -2]]) if (hexAt(x + a, z + b)) { on[o] = 1; break; } U.set([i / (n.gw - 1), 1 - j / (n.gh - 1)], o * 2); }
      for (let j = 0; j < n.gh - 1; j++) for (let i = 0; i < n.gw - 1; i++) { const o = j * n.gw + i; if (on[o] || on[o + 1] || on[o + n.gw] || on[o + n.gw + 1]) I.push(o, o + n.gw, o + n.gw + 1, o, o + n.gw + 1, o + 1); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); return g;
    };
    const g = mesh(N), sand = new Float32Array(N.y.length); if (L.sand) sand.set(L.sand); g.setAttribute('sand', new THREE.BufferAttribute(sand, 1));
    const near = new THREE.MeshStandardMaterial({ map: this.pics[0].texture, roughness: this.snow ? 0.8 : 0.96 });
    weathered(near, { key: 'ground' + this.snow, uniforms: { uDetail: { value: detailTexture() }, uFields: { value: this.crops.tex }, uFieldPx: { value: new THREE.Vector2(1 / this.crops.w, 1 / this.crops.h) }, uFarmed: { value: this.farmed ? 1 : 0 }, uRock: { value: L.style === 'italy' ? 1 : 0 }, uDry: { value: this.dry ? 1 : 0 }, uCold: { value: L.year === 'bare' ? 1 : 0 }, uBank: { value: (L.bank || L.bankFar).texture }, uWater: { value: L.bank ? 1 : 0 }, uIce: { value: this.sc.ice ? 1 : 0 }, uSea: { value: L.sea && (L.style !== 'omaha' || L.scn === 'omaha') ? 1 : 0 }, uHex: { value: this.hexTex }, uGrid: this.uGrid, uBoard: { value: new THREE.Vector2(this.m.w - 1, this.m.h - 1) }, uMask: { value: this.mask }, uWays: { value: this.ways2.texture }, uStrips: { value: Array.from({ length: 6 }, (_, i) => { const f = this.fields[i]; return f && !f.sea ? new THREE.Vector4(f.x, f.z, f.c, f.s) : new THREE.Vector4(0, 0, 0, 0); }) }, uStripSize: { value: new THREE.Vector4(...STRIP, 0, 0) }, uSnowK: { value: this.snow ? 1 : 0 }, uAt: { value: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h) } },
      vsHead: 'attribute float sand; varying float vSand;', vs: 'vSand = sand;', fsHead: `${HEX_GLSL}\n${WATER_GLSL}\n${WAYS_GLSL}\nfloat wet = 0.0, wind = 0.0, ice = 0.0, pads = 0.0; uniform float uDry, uCold, uWater, uIce, uSea, uRock; uniform sampler2D uMask, uBank, uDetail; vec4 det = vec4(0.5); float bump = 0.0; ${FIELDS_GLSL} uniform float uSnowK; uniform vec4 uAt; varying float vSand;`,
      fs: /* glsl */ `
      { float e; vec2 cell; hexInfo(vW.xz, e, cell); if (e < 0.0) discard; } // the map ends here, see edge.js
      vec3 gN = texture2D(uNoise, vW.xz * 0.21).rgb, gF = texture2D(uNoise, vW.xz * 0.9 + 0.37).rgb; float gB = texture2D(uNoise, vW.xz * 0.043).r, eye = distance(vW, cameraPosition), close = 1.0 - smoothstep(70.0, 210.0, eye), here = 1.0 - smoothstep(22.0, 95.0, eye);
      if (here > 0.0) det = mix(vec4(0.5), texture2D(uDetail, vW.xz * 0.45) * 0.66 + texture2D(uDetail, vec2(vW.x * 0.6 - vW.z * 0.8, vW.x * 0.8 + vW.z * 0.6) * 0.171) * 0.34, here); // two sizes, turned, so that it does not show that it repeats
      vec3 wN = normalize((vec4(vNormal, 0.0) * viewMatrix).xyz); float steep = 1.0 - wN.y;
      vec3 c = diffuseColor.rgb * diffuseColor.rgb; float green = clamp((c.g - max(c.r, c.b)) * 9.0, 0.0, 1.0) * (1.0 - uSnowK); // the painted patches of ground.js, with a light grain
      c *= 0.97 + 0.06 * gB; c *= mix(1.0, 0.89 + 0.12 * gN.g + 0.1 * gF.b, close * (1.0 - 0.6 * uSnowK)); c += close * green * (gF.g - 0.5) * vec3(0.02, 0.03, 0.006);
      { float grass = max(green, 0.35) * (1.0 - uSnowK) * (1.0 - uDry), lit = (det.r - 0.5) * 1.35; c *= 1.0 + lit * grass; c += lit * grass * vec3(0.012, 0.016, 0.0); bump = (det.r - 0.5) * 0.02 * grass;
        c *= 1.0 + (det.a - 0.5) * (0.3 * uDry * smoothstep(0.38, 0.6, gN.g * 0.5 + gB * 0.5) + 0.07 * uSnowK) + (det.b - 0.5) * 0.35 * uDry * smoothstep(0.42, 0.62, gN.b); bump += (det.a - 0.5) * (0.02 * uDry * smoothstep(0.38, 0.6, gN.g * 0.5 + gB * 0.5) + 0.008 * uSnowK);
        // on steep slopes the turf breaks: earth, or bare rock in the mountains of the south and the desert
        float broken = smoothstep(mix(0.17, 0.23, uRock), mix(0.36, 0.5, uRock), steep + (gN.r - 0.5) * 0.16 + (det.g - 0.5) * mix(0.1, 0.045, uRock) + (gB - 0.5) * 0.12); float beds = 0.5 + 0.5 * sin(vW.y * 9.0 + gN.g * 5.0 + gB * 8.0); vec3 rock = mix(mix(vec3(0.33, 0.235, 0.13), vec3(0.33, 0.295, 0.215), uRock), vec3(0.5, 0.37, 0.22), uDry) * (0.72 + 0.3 * beds * max(uRock, uDry) + 0.55 * det.g);
        if (uRock > 0.5) { float out1 = smoothstep(0.56, 0.76, gB * 0.45 + gN.b * 0.38 + gF.r * 0.17 + min(steep, 0.3) * 0.3) * smoothstep(0.035, 0.09, steep); broken = max(broken * 0.75, out1 * 0.5); } // ribs of rock on every slope
        { float tread = sin(vW.y * 15.0 + gN.g * 3.0 + gB * 5.0), fine = 1.0 - smoothstep(0.35, 1.1, fwidth(vW.y) * 15.0), on = smoothstep(0.03, 0.11, steep) * (1.0 - broken) * (1.0 - uDry) * fine * here; c *= 1.0 + on * (0.07 * tread - 0.03) * (1.0 - 0.6 * uSnowK); bump += on * tread * 0.008; c = mix(c, c * vec3(1.03, 1.0, 0.88), smoothstep(0.04, 0.16, steep) * (1.0 - uSnowK) * (1.0 - uDry) * 0.5); } // steps in the turf along a slope, which is drier than the flat
        c = mix(c, rock, broken * mix(0.72, 0.4, uSnowK) * (1.0 - 0.35 * uSnowK)); bump += broken * ((det.g - 0.5) * mix(0.06, 0.03, uRock) + beds * 0.025 * uRock); }
      c = fieldsOn(c, vW, (vW.xz - uAt.xy) * uAt.zw, 1.0 - smoothstep(0.14, 0.22, steep), gN, gF, gB, eye, det, uSnowK); // see fields.js
      if (uDry > 0.5) { float gravel = smoothstep(0.5, 0.62, gB * 0.75 + gN.r * 0.25), wash = smoothstep(0.1, 0.0, abs(texture2D(uNoise, vW.xz * vec2(0.011, 0.017) + 0.21).g - 0.5 + (gN.g - 0.5) * 0.05)); // plains of gravel, and the pale beds where water ran once
        c = mix(c, c * vec3(0.86, 0.85, 0.86) * (1.0 + 0.5 * (det.b - 0.5) * here), gravel * 0.65); c = mix(c, vec3(0.62, 0.47, 0.285) * (0.94 + 0.12 * gF.g), wash * 0.3); bump += gravel * (det.b - 0.5) * 0.02; }
      if (uDry > 0.5) c = mix(c, vec3(0.46, 0.33, 0.18) * (0.8 + 0.4 * gF.g), close * smoothstep(0.64, 0.74, gF.r * 0.6 + gN.b * 0.4) * 0.4); // stones
      float wetS = 1.0 - smoothstep(0.02, 0.3, vW.y); c = mix(c, mix(vec3(0.56, 0.44, 0.28), vec3(0.3, 0.23, 0.15), wetS) * (0.82 + 0.3 * gN.g + 0.1 * gF.r), smoothstep(0.3, 0.62, vSand + (gN.r - 0.5) * 0.25) * (1.0 - smoothstep(0.7, 1.4, vW.y)));
      if (uSea > 0.5) c = mix(c, mix(vec3(0.5, 0.42, 0.28), vec3(0.33, 0.33, 0.32), uSnowK) * (0.85 + 0.3 * gN.g), 1.0 - smoothstep(0.06, 0.34, vW.y + (gN.r - 0.5) * 0.2)); // a strip of beach
      float mid = 0.0; if (uWater > 0.5) { vec2 b = texture2D(uBank, (vW.xz - uAt.xy) * uAt.zw).rg; float d = (b.r * 255.0 - 128.0) / 20.0, px = max(fwidth(d), 0.02); mid = b.g; wet = smoothstep(-px, px, d);
        c = mix(c, mix(mix(vec3(0.24, 0.2, 0.11), vec3(0.11, 0.145, 0.05), smoothstep(0.4, 0.6, gN.r * 0.5 + gB * 0.5)), vec3(0.4, 0.45, 0.5), uSnowK) * (0.8 + 0.4 * gN.g), smoothstep(-0.75 - 0.5 * gN.b, -0.1, d) * 0.7); // damp ground along the bank
        { float bar1 = smoothstep(0.52, 0.62, texture2D(uNoise, vW.xz * 0.06 + 0.7).g), edge = smoothstep(-0.42 - 0.3 * gF.r, -0.16, d); c = mix(c, vec3(0.42, 0.335, 0.2) * (0.8 + 0.4 * gF.g), edge * bar1 * 0.85 * (1.0 - uSnowK)); c *= 1.0 - 0.35 * smoothstep(-0.16, -0.02, d) * (1.0 - uSnowK); } // here and there sand, and a dark wet line at the water
        ice = max(uIce, uSnowK * (1.0 - smoothstep(0.35, 0.6, d + (gB - 0.5) * 1.2 + (gN.r - 0.5) * 0.3))); wind = gust(vW.xz); vec3 body = waterBody(max(d, 0.0) * (0.75 + 0.5 * gN.g), uSnowK);
        { vec2 g = vW.xz / 0.2, i = floor(g); float r = fract(sin(dot(i, vec2(12.99, 78.23))) * 43758.5), q = fract(r * 57.3); vec2 f = fract(g) - 0.5 - (vec2(r, q) - 0.5) * 0.36; float bed = smoothstep(0.6, 0.66, texture2D(uNoise, vW.xz * 0.075 + 0.13).r + (gN.g - 0.5) * 0.12) * smoothstep(0.12, 0.3, d) * (1.0 - smoothstep(0.75, 1.15, d)) * (1.0 - uSnowK) * (1.0 - uDry) * (1.0 - uCold), w = fwidth(g.x) + fwidth(g.y), l = length(f), leaf = (1.0 - smoothstep(0.3 - 0.1 * q, 0.34 - 0.1 * q + w * 0.4, l)) * step(0.3, r) * step(0.12, abs(atan(f.y, f.x) + 3.0 - 6.0 * r)); pads = bed * mix(leaf, 0.45, smoothstep(0.4, 1.0, w)); body = mix(body, vec3(0.13, 0.215, 0.06) * (0.8 + 0.4 * q), pads); } // water lilies in the shallows
        c = mix(c, mix(body, iceBody(vW.xz), ice), wet); }
      vec3 mk = texture2D(uMask, (vW.xz - uAt.xy) * uAt.zw).rgb; mk *= vec3(1.0 - mid * wet, 1.0 - wet * (1.0 - ice), 1.0 - mid * wet); vec3 dryLand = c; c = waysOn(c, vW, (vW.xz - uAt.xy) * uAt.zw, gN, gF, gB, eye, uSnowK, uDry, det); bump *= 1.0 - way; c = stripsOn(c, vW, gN, gF, eye, uSnowK, uDry); { float under = wet * (1.0 - ice); c = mix(c, dryLand, under * (1.0 - way * (1.0 - mid))); way *= 1.0 - mid * wet; } wet *= 1.0 - smoothstep(0.2, 0.75, max(way, mk.b));
      if (mk.r > 0.01) { float damp = mk.r * (1.0 - way), pool = smoothstep(0.5, 0.56, damp + (gN.r - 0.5) * 0.5 + (gN.g - 0.5) * 0.4) * (1.0 - wet), rim = smoothstep(0.36, 0.5, damp + (gN.r - 0.5) * 0.5 + (gN.g - 0.5) * 0.4); // a marsh: rank green, dark at the edge of its pools
        c = mix(c, c * mix(vec3(0.74, 0.9, 0.66), vec3(0.93), uSnowK), smoothstep(0.04, 0.2, damp)); c = mix(c, mix(vec3(0.12, 0.115, 0.045), vec3(0.45, 0.5, 0.56), uSnowK) * (0.8 + 0.4 * gF.g), rim * 0.7);
        c = mix(c, mix(waterBody(0.25 + damp * 0.5, 0.0), iceBody(vW.xz), uSnowK), pool); ice = mix(ice, uSnowK, pool); wet = max(wet, pool); bump *= 1.0 - pool; }
      c = mix(c, mix(vec3(0.19, 0.125, 0.06), vec3(0.2, 0.19, 0.19), uSnowK) * (0.7 + 0.6 * gF.g), smoothstep(0.12, 0.8, mk.b + (gF.b - 0.5) * 0.25) * 0.85);
      c *= 1.0 - 0.6 * smoothstep(0.62, 0.9, mk.b); // the bottom of a ditch lies in shade
      c = mix(c, vec3(0.075, 0.06, 0.047) * (0.6 + 0.9 * gF.r), clamp(mk.g * 1.15 + (gF.g - 0.5) * 0.3 * step(0.05, mk.g), 0.0, 0.93));
      diffuseColor = vec4(c, 1.0);`,
      norm: '{ vec3 p = -vViewPosition, a = dFdx(p), b = dFdy(p), r1 = cross(b, normal), r2 = cross(normal, a); float t = dot(a, r1); vec3 g = (dFdx(bump) * r1 + dFdy(bump) * r2) * sign(t) / max(abs(t), 1e-9); normal = normalize(normal - clamp(g, -0.6, 0.6)); }\nvec3 up = waterUp(vW.xz, 0.17 + 0.1 * wind); normal = normalize(mix(normal, (viewMatrix * vec4(up, 0.0)).xyz, wet * (1.0 - 0.8 * ice)));',
      last: /* glsl */ `
      if (wet > 0.01) outgoingLight = mix(outgoingLight, waterSky(outgoingLight, vW, up, wind, 1.0 - 0.45 * cloudAt(vW.xz)), wet * (1.0 - 0.85 * ice) * (1.0 - 0.85 * pads));
      { float e; vec2 cell; vec4 h = hexInfo(vW.xz, e, cell); if (e >= 0.0) {
        float px = fwidth(e) * 1.2, line = 1.0 - smoothstep(0.004, 0.004 + px + 0.006, e); int kind = int(h.r * 255.0 + 0.5);
        outgoingLight *= 1.0 - 0.3 * h.g; outgoingLight = mix(outgoingLight, vec3(dot(outgoingLight, vec3(0.3, 0.59, 0.11))) * vec3(0.93, 0.98, 1.06), 0.36 * h.g);
        outgoingLight = mix(outgoingLight, uSnowK > 0.5 ? vec3(0.13, 0.18, 0.25) : vec3(0.0), line * 0.26 * uGrid);
        // a line only around the selected unit and what it can attack; where it can go is a wash without edges
        vec3 k = kind == 1 ? vec3(0.93, 0.92, 0.84) : kind == 2 ? vec3(0.62, 0.035, 0.02) : kind == 3 ? vec3(0.9, 0.52, 0.1) : kind == 4 ? vec3(0.95, 0.76, 0.36) : kind > 5 ? vec3(0.05, 0.27, 0.6) : vec3(1.0); // 6 and 7: where aircraft refit, in reach and not
        if (kind == 1 && uSnowK > 0.5) k = vec3(0.1, 0.42, 0.72);
        if (kind > 0) { float thin = 1.0 - smoothstep(0.013, 0.013 + px, e); if (kind == 1 && uSnowK < 0.5) outgoingLight = outgoingLight * 1.3 + 0.022; else outgoingLight = mix(outgoingLight, k, kind == 1 ? 0.13 : kind == 5 ? 0.24 : kind == 3 ? 0.34 : kind == 6 ? max(0.4, 0.85 * thin) : kind == 7 ? 0.17 : 0.05 + 0.75 * thin); }
        int own = int(h.b * 255.0 + 0.5); if (own > 0) { float band = smoothstep(0.045, 0.053, e) * (1.0 - smoothstep(0.066, 0.074, e)); outgoingLight = mix(outgoingLight, own == 1 ? vec3(0.4, 0.05, 0.03) : own == 2 ? vec3(0.17, 0.36, 0.05) : vec3(0.08, 0.17, 0.32), band * 0.9); }
      } }` });
    this.near = new THREE.Mesh(g, near); this.near.receiveShadow = true;
    this.group.add(this.near, cutEdge(L, this.m.w, this.m.h, center, { snow: this.snow, dry: this.dry }));
  }
  scatter(kinds, items, { tile = 60, cast = true, mat, thin = 0, plain = null, upTo = 0 } = {}) { // items: [kind, x, y, z, turn, sx, sy, colour]
    const by = new Map(), o = new THREE.Object3D(); for (const it of items) { if (!hexAt(it[1], it[3])) continue; /* nothing stands beyond the edge of the map */ const k = `${it[0]}:${Math.floor(it[1] / tile)}:${Math.floor(it[3] / tile)}`; if (!by.has(k)) by.set(k, []); by.get(k).push(it); }
    for (const [k, list] of by) { if (thin) for (let i = list.length - 1; i > 0; i--) { const j = (i * 7919 + 13) % (i + 1); [list[i], list[j]] = [list[j], list[i]]; } const m = new THREE.InstancedMesh(kinds[k.split(':')[0]], mat, list.length); list.forEach(([, x, y, z, a, sx, sy, col], i) => { o.position.set(x, y, z); o.rotation.set(0, a, 0); o.scale.set(sx, sy, sx); o.updateMatrix(); m.setMatrixAt(i, o.matrix); if (col) m.setColorAt(i, col); }); m.computeBoundingSphere(); if (upTo) this.small.push([m, upTo]); if (plain) this.levels.push([m, m.geometry, plain[k.split(':')[0]]]); m.castShadow = cast; m.receiveShadow = true; this.group.add(m); if (thin) this.thins.push([m, list.length, thin]); }
  }
  // grass that stands round the place the camera looks at; none on roads, in yards, in the water or under roofs
  meadow() {
    const { L, m } = this, N = L.near, W = this.ways2, plain = this.snow || this.dry, town = (x, z) => { const h = hexAt(x, z); return !h || ('wse'.includes(m.t(...h)) && L.sea); };
    const where = (x, z) => { if ((this.snow && Math.sin(x * 0.23 + 2 * Math.sin(z * 0.17)) < 0.75) || town(x, z) || W.read(x, z, 0) < 0.17 || W.read(x, z, 1) > 0.3 || W.read(x, z, 3) > 0.93 || (L.bank && L.bank.at(x, z) > -0.15) || this.onField(x, z, 0.1) || (L.sea && L.top(x, z) < 0.35)) return null; if (this.crops.crop(x, z, 0.1) % 5) return null; /* pasture and hay */ const wild = L.coverAt(x, z), trod = W.read(x, z, 2); if (trod > 0.4 && Math.sin(x * 37 + z * 91) > -0.6) return null; return [L.top(x, z), (wild === 40 ? 0.085 : wild === 90 ? 0.2 : 0.12) * (0.75 + 0.5 * Math.sin(x * 0.9 + 2 * Math.sin(z * 0.7)) ** 2) * (1 - 0.5 * trod)]; };
    this.grass = new Meadow({ picture: this.pics[0].texture, at: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h), where, count: Math.round((this.snow ? 420 : this.dry ? 600 : 28000) * this.q * this.few), tint: plain ? (this.snow ? '#a39778' : '#b09a60') : null }); this.group.add(this.grass.mesh);
    // grain stands in the fields that are ripe, and low and green in those just sown
    const T = this.crops, ripe = new THREE.Color(0.49, 0.35, 0.118), green = new THREE.Color(0.2, 0.32, 0.07), leafy = new THREE.Color(0.15, 0.25, 0.06), grain = (x, z) => { const k = T.crop(x, z, 0.24), beet = k === ROOTS; if ((k !== WHEAT && k !== YOUNG && !beet) || W.read(x, z, 0) < 0.2 || W.read(x, z, 1) > 0.3 || W.read(x, z, 2) > 0.5 || this.dug(x, z, 1.3) || this.onField(x, z, 0.1) || (L.bank && L.bank.at(x, z) > -0.15)) return null; const f = T.at(x, z), w0 = z * f.c - x * f.s, v = beet ? (Math.round(w0 * 9 / 6.2832 - 0.25) + 0.25) * 6.2832 / 9 : Math.round(w0 / 0.26) * 0.26, u = x * f.c + z * f.s, px = u * f.c - v * f.s, pz = u * f.s + v * f.c; return [L.top(px, pz), k === WHEAT ? 0.185 : beet ? 0.085 : 0.075, k === WHEAT ? ripe : beet ? leafy : green, px, pz, -f.turn]; };
    if (this.farmed && !this.snow) { this.grain = new Meadow({ picture: this.pics[0].texture, at: new THREE.Vector4(N.x0, N.z0, 1 / N.w, 1 / N.h), where: grain, count: Math.round(26000 * this.q * this.few), grain: true }); this.group.add(this.grain.mesh); }
  }
  // seen from far off, fewer trees do. d: how far the camera is
  distance(d, cam) {
    const close = this.q > 0.6 ? 30 : 18; for (const [m, near, far] of this.levels) { const s = m.boundingSphere, g = s.center.distanceTo(cam.position) - s.radius * 0.5 < close ? near : far; if (m.geometry !== g) m.geometry = g; }
    const k = this.q > 0.6 ? 1 : 0.6; for (const [m, far] of this.small) { const s = m.geometry.boundingSphere && m.isInstancedMesh ? m.boundingSphere : m.geometry.boundingSphere; m.visible = s.center.distanceTo(cam.position) - s.radius < far * k; } if (this.wires) this.wires.visible = d < 110 * k;
    const f = Math.round(smoothstep(d, 105, 260) * 10) / 10; if (f === this.thinned) return; this.thinned = f; for (const [m, n, least] of this.thins) m.count = Math.ceil(n * (1 - f * (1 - least)));
  }
  clear(x, z, r) { const h = hexAt(x, z); if (!h) return false; const [a, b] = center(...h); return Math.hypot(a - x, b - z) < r; } // room for the units in the middle of a hex
  onRoad(x, z, r) { return this.lines.some(([[a, b], [c, d]]) => { const l2 = (c - a) ** 2 + (d - b) ** 2, t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / l2)); return Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) < r; }); }
  // a bridge wherever a road crosses a river
  bridges() {
    const { L } = this; if (!L.rivers.length || this.dry) return; // a wadi: the bed is there, the water is not
    const kind = (o) => { if (o.rail) return 'rail'; const h = hexAt(o.x, o.z), great = Object.entries(this.sc.names).some(([k, name]) => /bridge$/i.test(name) && h && Math.hypot(center(...unkey(k))[0] - o.x, center(...unkey(k))[1] - o.z) < 13), east = /SU|PL|FI/.test(this.sc.nation.A + this.sc.nation.G); return great ? 'arch' : east ? (this.sc.city || (h && this.m.t(...h) === 't') ? 'steel' : 'timber') : 'stone'; };
    const all = crossings(this.ways, L.rivers, RIVER).filter((o) => hexAt(o.x, o.z)).map((o) => lay(o, L.ground)); if (!all.length) return; L.decks.push(...all);
    const mesh = new THREE.Mesh(join(all.map((o) => bridge(kind(o), o, { snow: this.snow, brick: this.sc.nation.A === 'GB' && L.style === 'omaha' }))), wallMat()); mesh.castShadow = mesh.receiveShadow = true; this.group.add(mesh);
  }
  dug(x, z, r) { return this.ditches.some(([[a, b], [c, d]]) => { const t = Math.max(0, Math.min(1, ((x - a) * (c - a) + (z - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2))); return Math.hypot(x - a - (c - a) * t, z - b - (d - b) * t) < r; }); }
  onBridge(x, z, r) { return this.L.decks.some((o) => { const u = (x - o.x) * o.c + (z - o.z) * o.s, v = (z - o.z) * o.c - (x - o.x) * o.s; return Math.abs(u) < o.reach + r && Math.abs(v) < o.half + r; }); }
  woods() {
    const { L, m } = this, N = L.near, W2 = this.ways2, r = rng(91), items = [], shrubs = [], winter = this.snow, c = new THREE.Color(), c2 = new THREE.Color(), shade = (a, b) => c.set(a).lerp(c2.set(b), r()).clone();
    const year = L.year, turn = TURNS[year], turnTo = turn && new THREE.Color(turn[0]), list = inSeason(growing({ snow: winter, style: L.style, lat: this.sc.sun.lat }), year), most = list.reduce((a, b) => (b[1] > a[1] ? b : a))[0], used = new Map(), shape = (k) => { const v = k === most ? Math.floor(r() * 5) : Math.floor(r() * 2), id = k + v; used.set(id, [k, v]); return id; };
    // trees of a kind stand together: a slow wave over the land says which, with a few strangers among them
    const stand = (x, z) => { const s = Math.sin(x * 0.083 + 2.1 * Math.sin(z * 0.047)) * Math.sin(z * 0.091 + 1.7 * Math.sin(x * 0.039 + 1)); return r() < 0.3 ? r() : Math.min(0.999, Math.max(0, 0.5 + 0.62 * s * (1 - 0.35 * Math.abs(s)))); };
    const put = (x, z, s = 1, yard = false, only = null) => { const y = L.ground(x, z); if ((y < 0.12 && L.sea) || this.wet(x, z) || this.onBridge(x, z, 0.35) || this.onField(x, z, 0.8) || this.dug(x, z, 1.2) || (!yard && this.settled.taken(x, z, 0.3))) return; const [k, , a, b] = only || pickTree(list, stand(x, z)), size = s * (0.142 + r() * 0.062); items.push([shape(k), x, y - 0.03, z, r() * 6.28, size * (0.84 + r() * 0.34), size, c.set(a).lerp(c2.set(b), 0.6 * r() + 0.4 * (0.5 + 0.5 * Math.sin(x * 0.19 + 1.3 * Math.sin(z * 0.11)) * Math.sin(z * 0.17 + 1))).clone()]); W2.under(x, z, size * (k === 'oak' ? 6 : k === 'cypress' || k === 'poplar' ? 3 : 4.4), (yard ? 0.6 : 0.75) * (year === 'bare' ? 0.6 : 1)); };
    const bush = (k, x, z, sx, sy, a, b) => shrubs.push([k === 'reed' ? (used.set('reed0', ['reed', 0]), 'reed0') : shape('shrub'), x, L.top(x, z) - (k === 'shrub' ? Math.min(0.1, sy * 0.35) : 0.04), z, r() * 6, sx, sy, !turn ? shade(a, b) : k === 'reed' && year === 'bare' ? shade('#b3a271', '#d9c996') : shade(a, b).lerp(turnTo, turn[1])]);
    const sparse = year === 'bare' ? 0.72 : 1, want = Math.round(sparse * (winter ? 11000 : this.dry ? 110 : L.style === 'italy' ? 5600 : 7500) * this.q * this.size ** 0.7), thick = (c, most, total, least) => Math.round(Math.max(least, Math.min(most, total / (this.count[c] || 1)))), inWood = thick('f', 46, 6500, 18) * Math.max(0.6, this.q) * sparse, hedge = thick('g', 17, 2600, 9), reeds = thick('m', 26, 5200, 12), fir = list.find((k) => k[0] === 'spruce');
    const rim = (x, z, w = 0) => { const h = hexAt(x, z); if (!h) return false; const [a, b] = center(...h), q = Math.atan2(z - b, x - a), s = h[0] * 2.3 + h[1] * 4.1; return Math.hypot(a - x, b - z) < 3.15 + 0.38 * Math.sin(q * 2 + s) + 0.3 * Math.sin(q * 5 + s * 1.7) + w; }, floor = []; // the room for the units in a wood is a glade, not a circle
    const wild = (x, z, w) => !this.onRoad(x, z, w) && !this.wet(x, z) && !this.onField(x, z, 0.8) && !this.settled.taken(x, z, 0.3) && !(L.sea && L.ground(x, z) < 0.12);
    for (let i = 0, t = 0; i < want && t < want * 25; t++) { const x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if ((!this.dry && L.coverAt(x, z) !== 10) || (this.dry && L.coverAt(x, z) === 80) || rim(x, z) || this.onRoad(x, z, 1.1)) continue; if (!this.dry && ![[1.6, 0], [-1.6, 0], [0, 1.6], [0, -1.6]].every(([i, j]) => L.coverAt(x + i, z + j) === 10) && r() < 0.8) continue; /* few loners: a wood has an edge */ const h = hexAt(x, z); if (h && 'tbewsr'.includes(m.t(...h)) && r() < 0.8) continue; if (L.sea && h && (m.t(...h) !== 'f') && r() < ('hb'.includes(m.t(...h)) ? 0.93 : 0.6)) { i++; continue; } /* the bluffs were grass in 1944 */ put(x, z); i++; }
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      const t = m.t(x, y), [a, b] = center(x, y);
      if (t === 'f') for (let i = 0; i < inWood; i++) { const q = r() * 6.28, d = 2.5 + 3 * r(), px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (!rim(px, pz) && hexAt(px, pz)?.join() === `${x},${y}` && !this.onRoad(px, pz, 1.1)) put(px, pz, 1.1); }
      if (t === 'f' && !this.dry) { // its floor: old leaves, fern and young trees, and now and then a trunk or some stumps
        if (!winter) W2.patch(3, a, b, 6.2, 0.55);
        for (let i = 0, n = 26 * Math.max(0.5, this.q), s0 = r() * 6; i < n; i++) { const q = r() * 6.28, d = 1.7 + 2.3 * Math.sqrt(r()), px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (Math.sin(q * 2 + s0) < -0.45 || !wild(px, pz, 0.9)) continue; if (winter) { if (d > 2.7 && r() < 0.3) put(px, pz, 0.25 + r() * 0.3, false, fir); continue; } const s = d < 2.6 ? 0.06 + r() * 0.05 : 0.12 + r() * 0.16; bush('shrub', px, pz, s * 1.25, s, '#6c8a38', '#a5b45c'); }
        for (let i = 0; i < 2; i++) { const q = r() * 6.28, d = 2.9 + r() * 0.8, px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d, k = r(); if (k > 0.62 || !wild(px, pz, 1.2)) continue; floor.push([k < 0.36 ? 'fallen' : k < 0.54 ? 'stumps' : 'wood', px, L.ground(px, pz) - 0.03, pz, r() * 6.28, 1, 1, null]); }
      }
      if (t === 'g') { const turn = 0.5 + 0.3 * Math.sin(x * 1.7 + y), ca = Math.cos(turn), sa = Math.sin(turn); for (const [u0, v0, u1, v1] of [[-5, -3.4, 5, -3.4], [-5, 3.4, 5, 3.4], [-3.9, -3.4, -3.9, 3.4], [4.1, -3.4, 4.1, 3.4]]) for (let i = 0; i < hedge; i++) { const f = i / hedge + r() * 0.03, u = u0 + (u1 - u0) * f, v = v0 + (v1 - v0) * f, px = a + u * ca - v * sa, pz = b + u * sa + v * ca; if (this.onRoad(px, pz, 0.9) || this.onField(px, pz, 0.4) || hexAt(px, pz)?.join() !== `${x},${y}`) continue; bush('shrub', px, pz, (0.24 + r() * 0.08) * (17 / hedge) ** 0.6, 0.32 + r() * 0.16, '#46662c', '#6f8f42'); if (r() < 0.1) put(px, pz, 0.95); } }
      if (this.dry && !'wsrt'.includes(t)) for (let i = 0, cx = a + (r() - 0.5) * 8, cz = b + (r() - 0.5) * 7, n = (r() < 0.6 ? 16 : 4) * Math.max(0.5, this.q); i < n; i++) { const q = r() * 6.28, d = r() ** 0.7 * (n > 4 ? 2.9 : 4), px = cx + Math.cos(q) * d * 1.3, pz = cz + Math.sin(q) * d * 0.8, s = 0.05 + r() ** 2 * 0.13; if (this.onRoad(px, pz, 0.8) || this.clear(px, pz, 2) || this.settled.taken(px, pz, 0.2)) continue; bush('shrub', px, pz, s, s * 0.8, '#7f8150', '#b3a76c'); } // camel thorn
      if (this.dry && t === 't') for (let i = 0; i < 5; i++) { const q = r() * 6.28, d = 3.4 + r() * 1.9, px = a + Math.cos(q) * d, pz = b + Math.sin(q) * d; if (!this.onRoad(px, pz, 1)) put(px, pz, 1.1); }
      if (!this.dry && !winter && t === 'h' && (L.style === 'italy' || countryOf(L.scn) === 'greece')) for (let c = 0; c < 3; c++) { const cx = a + (r() - 0.5) * 9, cz = b + (r() - 0.5) * 8; for (let i = 0; i < 8 * Math.max(0.6, this.q); i++) { const q = r() * 6.28, d = r() ** 0.7 * 1.5, px = cx + Math.cos(q) * d, pz = cz + Math.sin(q) * d, s = 0.07 + r() * 0.12; if (this.onRoad(px, pz, 0.8) || this.clear(px, pz, 2.4) || this.wet(px, pz) || this.settled.taken(px, pz, 0.2)) continue; bush('shrub', px, pz, s, s * (0.8 + r() * 0.3), '#5b6b3a', '#8c8c55'); } } // scrub of the south
      if (t === 'm') for (let i = 0; i < reeds; i++) { const px = a + (r() - 0.5) * 9, pz = b + (r() - 0.5) * 9; if (L.bank?.at(px, pz) > 1.2 && r() < 0.6) continue; /* open water */ if (r() < 0.8) bush('reed', px, pz, 0.3 + r() * 0.2, 0.3 + r() * 0.16, winter ? '#a08f68' : '#86983f', winter ? '#bdae88' : '#b0b45c'); else if (!this.wet(px, pz)) bush('shrub', px, pz, 0.14 + r() * 0.08, 0.16 + r() * 0.1, '#5d7338', '#848f4c'); }
    }
    // bushes and young trees where a wood meets the open
    if (!this.dry) for (let i = 0, n = 0; n < 1300 * this.q * this.size ** 0.7 && i < 26000; i++) { const x = N.x0 + r() * N.w, z = N.z0 + r() * N.h; if (L.coverAt(x, z) === 10 || ![[1.1, 0.3], [-0.3, 1.1], [-1.1, -0.3], [0.3, -1.1]].some(([a, b]) => L.coverAt(x + a, z + b) === 10)) continue; const h = hexAt(x, z); if (!h || 'tbwser'.includes(m.t(...h)) || this.clear(x, z, 2.8) || this.crops.crop(x, z, 0.3) % 5 || !wild(x, z, 1)) continue; n++; if (winter) { if (n % 3 === 0) put(x, z, 0.25 + r() * 0.35, false, fir); continue; } /* bare twigs come to nothing from afar: young firs instead */ const s = 0.08 + r() ** 2 * 0.14; bush('shrub', x, z, s * 1.1, s, '#58752f', '#8da04c'); }
    // reeds, bushes and a tree here and there along the rivers
    if (!this.dry) for (const line of L.rivers) for (let i = 2; i < line.length - 1; i++) for (const side of [-1, 1]) {
      if (r() > (Math.sin(i * 0.33 + side * 2) > -0.1 ? 0.95 : 0.3) * Math.max(0.6, this.q)) continue; /* thick in places, open in others */ const [x0, , z0] = line[i - 1], [x1, , z1] = line[i], l = Math.hypot(x1 - x0, z1 - z0) || 1, d = RIVER + 0.35 + r() * 0.7, px = x1 - (z1 - z0) / l * side * d, pz = z1 + (x1 - x0) / l * side * d, b = L.bank.at(px, pz); if (b > 0.15 || b < -1.6 || this.onRoad(px, pz, 1.3) || this.onBridge(px, pz, 0.3) || (L.sea && L.ground(px, pz) < 0.1)) continue;
      const q = r(); if (winter && q < 0.9) { if (q < 0.34) bush('reed', px, pz, 0.1 + r() * 0.09, 0.14 + r() * 0.12, '#c4b287', '#e6d9b4'); else if (q < 0.4) put(px, pz, 0.3 + r() * 0.3, false, fir); } else if (q < 0.62) for (let k = 0; k < 2; k++) bush('reed', px + (r() - 0.5) * 0.9, pz + (r() - 0.5) * 0.9, 0.15 + r() * 0.2, 0.17 + r() * 0.24, '#86983f', '#b4b45e'); else if (q < 0.9) bush('shrub', px, pz, 0.15 + r() * 0.1, 0.16 + r() * 0.12, winter ? '#6b6158' : '#557234', winter ? '#8b8177' : '#849a4a'); else if (!this.clear(px, pz, 3)) put(px + (px - x1) * 0.4, pz + (pz - z1) * 0.4, 0.9);
    }
    // avenues: along stretches of the roads trees stand in two even rows
    const lane = list.find((k) => k[0] === (L.style === 'italy' ? 'cypress' : winter ? 'oak' : 'poplar')) || list.find((k) => k[0] === 'birch'); let rows = 0;
    if (!this.dry && lane) this.ways.forEach(({ pts, rail }, w) => { if (rail) return; let run = 0, next = 0; for (let i = 1; i < pts.length; i++) { const [a, b] = pts[i - 1], [c, d] = pts[i], l = Math.hypot(c - a, d - b); if (!l) continue; for (; next <= run + l; next += 1.5) { if (Math.sin(next * 0.06 + w * 2.3) < -0.1 || rows > 900 * this.q) continue; const f = (next - run) / l, x = a + (c - a) * f, z = b + (d - b) * f, nx = -(d - b) / l, nz = (c - a) / l; for (const s of [-1, 1]) { const px = x + nx * s * 1.2, pz = z + nz * s * 1.2, h = hexAt(px, pz); if (!h || 'tbwsefg'.includes(m.t(...h)) || r() < 0.08 || this.clear(px, pz, 2.3) || this.onRoad(px, pz, 0.95) || L.coverAt(px, pz) === 10) continue; put(px, pz, 0.62 + r() * 0.12, false, lane); rows++; } } run += l; } });
    // stones: on the steep slopes of the south, over the desert, and what the ice left in the north
    const rocks = floor, land = countryOf(L.scn), stony = this.dry ? 5 : L.style === 'italy' || land === 'greece' ? 9 : land === 'north' ? 3 : 0, tint = this.dry ? ['#dcb886', '#ffdcab'] : land === 'north' ? ['#8d8f90', '#b5b4b0'] : ['#aaa392', '#d2cab6'];
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) for (let i = 0; i < stony; i++) { const [a, b] = center(x, y), px = a + (r() - 0.5) * 9.6, pz = b + (r() - 0.5) * 8.6, g = L.top(px, pz), lean = Math.hypot(L.top(px + 0.7, pz) - g, L.top(px, pz + 0.7) - g) / 0.7, pick = r(), s = 0.45 + r() ** 2 * 0.95; if (pick > (this.dry ? 0.4 + lean : land === 'north' ? 0.4 : lean * 1.5 - 0.35) || 'wsr'.includes(m.t(x, y)) || this.clear(px, pz, 2.6) || this.onRoad(px, pz, 0.9) || this.wet(px, pz) || this.onField(px, pz, 0.6) || this.settled.taken(px, pz, 0.3)) continue; if (land !== 'north' && r() < (this.dry ? 0.16 : 0.45) && !this.clear(px, pz, 3.1)) { const gx = L.top(px + 0.5, pz) - L.top(px - 0.5, pz), gz = L.top(px, pz + 0.5) - L.top(px, pz - 0.5), e = 0.75 + r() * 0.6; rocks.push(['crag' + Math.floor(r() * 2), px, g - 0.12, pz, Math.atan2(-gx, -gz) + (r() - 0.5) * 0.5, e, e * (0.8 + r() * 0.4), shade(...tint)]); W2.under(px, pz, 1.1 * e, 0.6); continue; } /* a ledge that looks down the slope */ rocks.push(['rock' + Math.floor(r() * 3), px, g - 0.05, pz, r() * 6.28, s, s * (0.8 + r() * 0.4), shade(...tint)]); W2.under(px, pz, 0.5 * s, 0.7); }
    if (rocks.length) { const k = {}, p = {}; this.both(rocks, detail, k, p); this.scatter(k, rocks, { mat: this.wallMat, plain: p, tile: 60, upTo: 170 }); }
    for (const [x, z, s] of this.settled.trees) put(x, z, s, true);
    const kinds = {}, plain = {}; for (const [id, [k, v]] of used) { kinds[id] = tree(k, v, winter, 'near', year === 'bare'); plain[id] = tree(k, v, winter, 'far', year === 'bare'); }
    this.spare = [...Object.values(kinds), ...Object.values(plain)];
    const mat = weathered(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, map: leaves(), alphaTest: 0.4, alphaToCoverage: true, side: THREE.DoubleSide }), { key: 'trees', vs: OWN + '#ifdef USE_INSTANCING\n{ vec3 ip = instanceMatrix[3].xyz; float k = max(transformed.y - 2.5, 0.0) / 8.0, ph = ip.x * 0.71 + ip.z * 0.53; transformed.xz += vec2(sin(uTime * 1.6 + ph), cos(uTime * 1.3 + ph * 1.7)) * 0.16 * k * k; }\n#endif', vsHead: 'uniform float uTime;', fsHead: 'uniform vec3 uSunDir, uSunCol; uniform float uGrey;', last: THROUGH,
      fs: THICKEN, norm: 'normal = normalize(vNormal);' }); // a leaf is lit by where it sits on the crown, not by which way its card faces
    this.scatter(kinds, items, { mat, thin: 0.4, tile: 80, plain }); this.scatter(kinds, shrubs, { mat, thin: 0.3, tile: 80, plain });
  }
  wet(x, z) { return !!this.L.bank && this.L.bank.at(x, z) > -0.7; }
  onField(x, z, r) { return this.fields.some((f) => { if (f.sea) return false; const u = (x - f.x) * f.c + (z - f.z) * f.s, v = (z - f.z) * f.c - (x - f.x) * f.s; return Math.abs(u) < STRIP[0] + 1 + r && v * f.back > -STRIP[1] - r && v * f.back < 6 + r; }); }
  big(x, y) { return BIG.has(this.sc.names[key(x, y)]); }
  // the buildings, their yards, the fields at harvest and the harbours: see villages.js
  villages() {
    const S = this.settled = settle(this), at = { mat: this.wallMat, plain: S.plain, tile: 60 }; this.spareWalls = [...Object.values(S.kinds), ...Object.values(S.plain)];
    this.scatter(S.kinds, S.items, at); this.scatter(S.kinds, S.small, { ...at, upTo: 105 });
  }
  airfields() {
    const { L } = this, items = [], kinds = {}, plain = {}; for (const f of this.fields) if (!f.sea) for (const [k, u, v, t] of APRON) { const a = f.x + f.c * u - f.s * v * f.back, b = f.z + f.s * u + f.c * v * f.back; if (this.wet(a, b) || (f.side == null && this.clear(a, b, 2.2))) continue; items.push([k, a, L.ground(a, b) - 0.05, b, t - Math.atan2(f.s, f.c) + (f.back < 0 ? 0 : Math.PI), 1, 1, null]); }
    this.both(items, part, kinds, plain); this.scatter(kinds, items, { mat: this.wallMat, plain, tile: 60 });
  }
  both(items, make, kinds, plain) { for (const k of new Set(items.map((i) => i[0]))) { kinds[k] = make(k); lod.far = true; try { plain[k] = make(k); } finally { lod.far = false; } this.spareWalls.push(kinds[k], plain[k]); } }
  // roads into the picture the ground reads, railways as they are laid, and telegraph lines beside both
  tracks() {
    const { L } = this, lines = [], items = [], kinds = {}, plain = {}, ok = (x, z) => !this.wet(x, z) && !this.onRoad(x, z, 0.75) && !this.clear(x, z, 1.9) && !this.onField(x, z, 0.3) && !this.settled.taken(x, z, 0.05) && !(L.sea && L.ground(x, z) < 0.1);
    let n = 0; for (const { pts, rail } of this.ways) { if (rail) { const g = railway(pts, L.top, (x, z) => L.decks.some((o) => o.rail && Math.hypot(x - o.x, z - o.z) < o.reach)); if (g) { const mesh = new THREE.Mesh(g, this.wallMat); mesh.receiveShadow = true; this.group.add(mesh); } } else this.ways2.road(pts); if (rail || (!this.dry && n++ % 2 === 0)) lines.push(poles(pts, rail ? 1.25 : 1.0, 5, ok)); }
    if (this.dry) { // where lorries went their own way over the open desert, two wheels side by side, and what they left
      const r = rng(83), W = this.ways2; for (let k = 0; k < Math.round(this.m.w * this.m.h / 26); k++) { let x = r() * BOARD[0], z = r() * BOARD[1], a = r() * 6.28; const turn = (r() - 0.5) * 0.008, n = 200 + r() * 260; for (let i = 0; i < n; i++) { a += turn + 0.014 * Math.sin(i * 0.05 + k); x += Math.cos(a) * 0.22; z += Math.sin(a) * 0.22; const h = hexAt(x, z); if (!h || 'twse'.includes(this.m.t(...h)) || (L.sea && L.top(x, z) < 0.35)) break; for (const s of [-0.24, 0.24]) W.patch(3, x - Math.sin(a) * s, z + Math.cos(a) * s, 0.2, 0.74 * Math.min(1, 3 * Math.sin(Math.PI * i / n))); if (i === 40 && r() < 0.5 && ok(x + Math.sin(a), z - Math.cos(a))) items.push(['drums', x + Math.sin(a), L.ground(x + Math.sin(a), z - Math.cos(a)) - 0.02, z - Math.cos(a), r() * 6, 1, 1, null]); } }
    }
    for (const l of lines) for (const p of l) if (p) items.push(['pole_', p[0], L.ground(p[0], p[1]) - 0.02, p[1], p[2], 1, 1, null]); this.both(items, detail, kinds, plain); this.scatter(kinds, items, { mat: this.wallMat, plain, tile: 60, upTo: 120 });
    const w = new THREE.LineSegments(wires(lines, L.ground), new THREE.LineBasicMaterial({ color: '#22211f', transparent: true, opacity: 0.4 })); w.geometry.computeBoundingSphere(); this.group.add(w); this.wires = w;
  }
  works() {
    const { L, m } = this, r = rng(29), items = [], kinds = {}, plain = {}, country = countryOf(L.scn), shore = L.sea && L.style === 'omaha' && L.scn === 'omaha', concrete = /19(44|45)/.test(this.sc.date) && ['normandy', 'germany', 'holland'].includes(country);
    for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) {
      const t = m.t(x, y), [a, b] = center(x, y), at = (k, px, pz, turn, s = 1) => { if (this.wet(px, pz) || this.onField(px, pz, 0.2)) return false; items.push([k, px, L.ground(px, pz) - 0.04, pz, turn, s, s, this.dry ? (k === 'trench' ? new THREE.Color(1.95, 1.72, 1.45) : k === 'sangar' ? new THREE.Color(1.6, 1.3, 0.98) : k === 'tent' ? new THREE.Color(2.1, 1.65, 1.35) : null) : null]); return true; };
      if (t === 'b' && !/airfield/i.test(this.sc.names[key(x, y)] || '')) { // a ring of trenches with nests and dugouts in it, wire in front, a gap where the road goes through
        const foe = this.sc.edge[this.sc.attacker], face = { n: -Math.PI / 2, s: Math.PI / 2, e: 0, w: Math.PI }[foe], n = 9; this.ways2.patch(2, a, b, 5, 0.9);
        for (let i = 0; i < n; i++) { const q = face + (i + 0.5) / n * 6.283, R = 3.75 + (i % 2) * 0.42, px = a + Math.cos(q) * R, pz = b + Math.sin(q) * R; if (this.onRoad(px, pz, 0.9) || this.settled.taken(px, pz, 0.3)) continue; const turn = -q; if (i % 3 === 1 || (i % 3 === 0 && this.dry)) at(this.dry ? 'sangar' : i === 1 || i === 7 ? (concrete ? 'bunker' : 'dugout') : 'nest', px, pz, turn, i === 1 || i === 7 ? 0.95 : 0.8); else at('trench', px, pz, turn + Math.PI / 2 + (i % 2 ? 0.16 : -0.16), 0.62); }
        for (let i = -2; i <= 2; i++) { const q = face + i * 0.42, px = a + Math.cos(q) * 5.15, pz = b + Math.sin(q) * 5.15; if (!this.onRoad(px, pz, 0.7)) at(concrete && country === 'germany' ? 'teeth' : 'wire', px, pz, -q + Math.PI / 2, concrete && country === 'germany' ? 0.5 : 0.52); }
        at('tent', a - Math.cos(face) * 3, b - Math.sin(face) * 3.2, 0.5, 0.8); at('crates', a - Math.cos(face + 0.4) * 2.7, b - Math.sin(face + 0.4) * 2.9, 1.1, 0.8);
        if (shore) for (const [px, pz, q, s] of [[a + 1.6, b - 3.1, 0.9, 1], [a - 3.3, b + 0.6, 1.2, 0.85]]) if (!items.some((o) => o[0] === 'bunker' && Math.hypot(o[1] - px, o[3] - pz) < 3.4)) at('bunker', px, pz, q, s); }
      if (L.sea && L.style === 'omaha' && 'es'.includes(t)) for (let i = 0; i < (t === 'e' ? 14 : 8); i++) { const px = a + (r() - 0.5) * 9.4, pz = b + (r() - 0.5) * 9; if (L.ground(px, pz) > 0.7 || Math.hypot(px - a, pz - b) < 2.6) continue; at(r() < 0.7 ? 'hog' : 'stake', px, pz, r() * 6.28, 0.85 + r() * 0.3); }
    }
    const cut = ditches(this.ditches, L.top, (x, z) => hexAt(x, z) && !this.onRoad(x, z, 1.1) && !this.wet(x, z)); if (cut) { const mesh = new THREE.Mesh(cut, this.wallMat); mesh.castShadow = mesh.receiveShadow = true; this.group.add(mesh); }
    this.both(items, work, kinds, plain); this.scatter(kinds, items, { tile: 60, mat: this.wallMat, plain });
  }
  // what each hex shows: kind of highlight, fog of war, and whose objective it is
  show(fn) { for (let y = 0; y < this.m.h; y++) for (let x = 0; x < this.m.w; x++) { const o = (y * this.m.w + x) * 4, [kind, fog, own] = fn(x, y); this.hexData[o] = kind; this.hexData[o + 1] = fog ? 255 : 0; this.hexData[o + 2] = own; this.hexData[o + 3] = 255; } this.hexTex.needsUpdate = true; }
  dispose() { for (const g of [...this.spare, ...this.spareWalls]) g.dispose(); this.ways2.texture.dispose(); this.crops.tex.dispose(); this.L.bank?.texture.dispose(); this.L.bankFar.texture.dispose(); this.group.traverse((o) => { o.geometry?.dispose(); o.material?.dispose?.(); }); for (const t of [...this.pics, this.mask, this.hexTex]) t.dispose(); }
}

