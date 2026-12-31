// The bridges: where a road or a railway crosses a river, and what stands there. Timber on piles in the east, stone arches in the west
// and south, steel for the great rivers and for railways. A bridge is built in metres to the length and the banks it finds.
import * as THREE from 'three';
import { solid, box, tube, bar, join } from './build.js';
import { clad, STONE, LOGS, PLANKS, STEEL, DECK } from './scenery.js';

const S = 0.155, CLEAR = 0.78; // a metre as the houses have it, and how high a deck is over the water, in map units
const RAMP = { road: 1.7, rail: 2.1 }, HALF = { road: 0.86, rail: 0.7 };

// a road as it is painted: eased from the middle of one hex side to the next, like the lines in paint()
export function eased(P) {
  const out = [], mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  for (let i = 0; i < P.length - 1; i++) { const a = i ? mid(P[i - 1], P[i]) : P[0], b = mid(P[i], P[i + 1]); for (let k = 0; k < 12; k++) { const t = k / 12, u = 1 - t; out.push([u * u * a[0] + 2 * u * t * P[i][0] + t * t * b[0], u * u * a[1] + 2 * u * t * P[i][1] + t * t * b[1]]); } }
  out.push(P[P.length - 1]); return out;
}

// ways: [{ pts, rail }]; rivers: [[x, y, z]...]; half: half the width of a river. Gives { x, z, y (of the water), c, s (which way it runs), l (half its length over the water), rail }
export function crossings(ways, rivers, half) {
  const out = [];
  for (const { pts, rail } of [...ways].sort((a, b) => !!a.rail - !!b.rail)) for (let k = 1; k < pts.length; k++) {
    const [a, b] = pts[k - 1], [c, d] = pts[k]; if (a === c && b === d) continue;
    for (const r of rivers) for (let i = 1; i < r.length; i++) {
      const [x, y, z] = r[i - 1], [u, , v] = r[i]; if (Math.min(x, u) > Math.max(a, c) || Math.max(x, u) < Math.min(a, c) || Math.min(z, v) > Math.max(b, d) || Math.max(z, v) < Math.min(b, d)) continue;
      const q = (c - a) * (v - z) - (d - b) * (u - x); if (Math.abs(q) < 1e-9) continue; const t = ((x - a) * (v - z) - (z - b) * (u - x)) / q, s = ((x - a) * (d - b) - (z - b) * (c - a)) / q; if (t < 0 || t > 1 || s < 0 || s > 1) continue;
      const px = a + (c - a) * t, pz = b + (d - b) * t; if (out.some((o) => Math.hypot(o.x - px, o.z - pz) < (o.rail === !!rail ? 8 : 2.4))) continue;
      const p = pts[Math.max(0, k - 5)], n = pts[Math.min(pts.length - 1, k + 4)], j = r[Math.max(0, i - 3)], m = r[Math.min(r.length - 1, i + 2)], flow = Math.atan2(m[2] - j[2], m[0] - j[0]); let turn = Math.atan2(n[1] - p[1], n[0] - p[0]) - flow; turn = Math.atan2(Math.sin(turn), Math.cos(turn));
      const least = 0.87, side = Math.sign(turn) || 1, most = Math.PI - least; turn = side * Math.max(least, Math.min(most, Math.abs(turn))); // never too slanting, or it would lie along the river
      const way = flow + turn; out.push({ x: px, z: pz, y, c: Math.cos(way), s: Math.sin(way), l: (half + 0.35) / Math.sin(Math.abs(turn)), rail: !!rail });
    }
  }
  return out;
}

// how the deck lies: level over the water, down to the ground at both ends. ground(x, z): the height of the land
export function lay(o, ground) {
  const ramp = RAMP[o.rail ? 'rail' : 'road'], end = (k) => ground(o.x + o.c * k * (o.l + ramp), o.z + o.s * k * (o.l + ramp)), a = end(-1), b = end(1), top = Math.max(o.y + CLEAR, Math.min(a, b) + 0.05, Math.max(a, b) - 0.6);
  const at = (u) => { const k = Math.max(0, Math.min(1, (Math.abs(u) - o.l) / ramp)); return top + ((u < 0 ? a : b) + 0.03 - top) * k; };
  return { ...o, ramp, a, b, top, at, half: HALF[o.rail ? 'rail' : 'road'], reach: o.l + ramp };
}

// kind: 'timber', 'stone', 'steel' (a truss with the road between its sides), 'arch' (the great bridges), 'rail'. o: from lay()
export function bridge(kind, o, { snow = false, brick = false } = {}) {
  const L = o.l / S, H = (o.top - o.y) / S, R = o.ramp / S, W = o.half / S, A = (o.a + 0.03 - o.y) / S, B = (o.b + 0.03 - o.y) / S, g = [], both = (f) => [f(-1), f(1)];
  const wall = brick ? '#a5735a' : '#b3a68c', pale = brick ? '#c0a88e' : '#c9bea4', steel = '#5f6d66', cap = snow ? '#e4e9ef' : null, spread = (from, to, n, f) => Array.from({ length: n }, (_, i) => f(from + (to - from) * (n > 1 ? i / (n - 1) : 0.5), i));
  // a layer that follows the deck, y0 to y1 over it, from z0 to z1
  const run = (z0, z1, y0, y1, col, skin, from = -L - R, to = L + R) => {
    const xs = [from, -L, L, to].filter((x, i, all) => x >= from && x <= to && all.indexOf(x) === i), yy = (x) => (x < -L ? H + (A - H) * (-L - x) / R : x > L ? H + (B - H) * (x - L) / R : H), s = new THREE.Shape([...xs.map((x) => new THREE.Vector2(x, yy(x) + y0)), ...[...xs].reverse().map((x) => new THREE.Vector2(x, yy(x) + y1))]);
    g.push(clad(solid(new THREE.ExtrudeGeometry(s, { depth: z1 - z0, bevelEnabled: false }).translate(0, 0, z0), col), skin)); };
  // the ends on the banks: walls that hold the ramps
  const banks = (z, skin = STONE, col = wall) => { for (const [x0, x1, y] of [[-L - R, -L + 0.8, A], [L - 0.8, L + R, B]]) { const s = new THREE.Shape((x0 < 0 ? [[x0, -3], [x1, -3], [x1, H - 0.1], [-L, H - 0.1], [x0, y - 0.1]] : [[x0, -3], [x1, -3], [x1, y - 0.1], [L, H - 0.1], [x0, H - 0.1]]).map((p) => new THREE.Vector2(...p))); g.push(clad(solid(new THREE.ExtrudeGeometry(s, { depth: 2 * z, bevelEnabled: false }).translate(0, 0, -z), col), skin)); } };
  const surface = (z, col) => { run(-z, z, -0.1, 0.06, snow ? '#d3d9df' : col, snow ? 0 : DECK); if (!snow) for (const s of [-1, 1]) run(s * (z - 0.42) - 0.42, s * (z - 0.42) + 0.42, 0, 0.2, pale, STONE); if (snow) for (const s of [-1, 1]) run(s * 1.9 - 0.65, s * 1.9 + 0.65, 0, 0.1, '#a4a9ae', 0); };
  const pier = (x, z, top, w = 1.5) => g.push(clad(box(w, top + 3, 2 * z, x, (top - 3) / 2, 0, wall), STONE), ...both((s) => clad(box(w * 0.74, (top + 3) * 0.72, w * 0.74, 0, 0, 0, wall).rotateY(Math.PI / 4).translate(x, (top + 3) * 0.36 - 3, s * z), STONE)), box(w + 0.5, 0.4, 2 * z + 0.6, x, top - 0.1, 0, cap || pale));
  if (kind === 'timber') {
    const log = snow ? '#8b7d6b' : '#8f7350', dark = '#6a553d', bents = Math.max(2, Math.round(2 * L / 5)), post = (x, y) => both((s) => clad(box(0.24, 1.35, 0.24, x, y + 0.6, s * (W - 0.05), log), LOGS));
    const down = (x) => (x < -L ? H + (A - H) * (-L - x) / R : x > L ? H + (B - H) * (x - L) / R : H);
    for (const x of [...spread(-L, L, bents + 1, (v) => v), -L - R * 0.5, L + R * 0.5]) { const y = down(x) - 0.75;
      for (const z of [-0.84, -0.3, 0.3, 0.84]) g.push(bar([x, -3, z * W * (Math.abs(z) > 0.5 ? 1.16 : 1)], [x, y, z * W], 0.27, log, 7)); g.push(clad(box(0.5, 0.45, 2 * W + 0.9, x, y, 0, dark), LOGS)); if (Math.abs(x) <= L + 0.1) for (const s of [-1, 1]) g.push(bar([x + 0.32, 0.5, -s * W * 0.9], [x + 0.32, y, s * W * 0.8], 0.13, dark, 5)); }
    for (const z of [-0.85, -0.28, 0.28, 0.85]) run(z * W - 0.2, z * W + 0.2, -0.62, -0.2, dark, LOGS);
    run(-W, W, -0.22, 0, snow ? '#a79f94' : '#a58b66', PLANKS); if (snow) for (const [a, b] of [[-W + 0.3, -2.6], [-1.2, 1.2], [2.6, W - 0.3]]) run(a, b, -0.02, 0.1, '#dfe5eb', 0); for (const s of [-1, 1]) { run(s * (W - 0.35) - 0.16, s * (W - 0.35) + 0.16, 0, 0.3, log, LOGS); run(s * (W - 0.05) - 0.09, s * (W - 0.05) + 0.09, 1.12, 1.32, cap || log, 0); run(s * (W - 0.05) - 0.07, s * (W - 0.05) + 0.07, 0.6, 0.76, log, 0); }
    for (const x of spread(-L - R + 0.4, L + R - 0.4, Math.round((L + R) / 1.15), (v) => v)) g.push(post(x, down(x)));
  }
  if (kind === 'stone') {
    const n = 2 * L < 19 ? 1 : 2 * L < 34 ? 3 : 5, w = 2 * L / n, thick = n > 1 ? 1.3 : 0, spring = 0.2, side = new THREE.Shape([[-L - R, -3], [L + R, -3], [L + R, B - 0.1], [L, H - 0.1], [-L, H - 0.1], [-L - R, A - 0.1]].map((p) => new THREE.Vector2(...p)));
    for (let i = 0; i < n; i++) { const x = -L + w * (i + 0.5), a = (w - thick) / 2, b = H - 1.05 - spring, h = new THREE.Path(); h.moveTo(x - a, -2.9); h.lineTo(x - a, spring); for (let k = 1; k < 14; k++) { const t = Math.PI * (1 - k / 14); h.lineTo(x + Math.cos(t) * a, spring + Math.sin(t) * b); } h.lineTo(x + a, spring); h.lineTo(x + a, -2.9); side.holes.push(h);
      for (let k = 0; k < 13; k++) { const t = Math.PI * (k + 0.5) / 13, turn = Math.atan2(Math.sin(t) * a, Math.cos(t) * b); g.push(...both((s) => solid(new THREE.BoxGeometry(0.6, 0.9 * Math.min(a, b) * 0.26 + 0.12, 0.3).rotateZ(turn - Math.PI / 2 ).translate(x + Math.cos(t) * (a + 0.28), spring + Math.sin(t) * (b + 0.28), s * (W + 0.02)), k % 2 ? pale : wall))); }
      if (i) g.push(...both((s) => clad(box(1.25, H * 0.5 + 3, 1.25, 0, 0, 0, wall).rotateY(Math.PI / 4).translate(x - w / 2, (H * 0.5 - 3) / 2, s * (W + 0.1)), STONE)), ...both((s) => solid(new THREE.ConeGeometry(0.92, 0.9, 4).translate(x - w / 2, H * 0.5 + 0.45, s * (W + 0.1)), cap || pale))); }
    g.push(clad(solid(new THREE.ExtrudeGeometry(side, { depth: 2 * W, bevelEnabled: false }).translate(0, 0, -W), wall), STONE)); surface(W - 0.5, '#a89778');
    for (const s of [-1, 1]) { const z = s * (W - 0.22); run(z - 0.27, z + 0.27, -0.1, 0.95, wall, STONE); run(z - 0.36, z + 0.36, 0.93, 1.15, cap || pale, 0); run(s * (W + 0.05) - 0.12, s * (W + 0.05) + 0.12, -0.32, -0.08, pale, 0); }
  }
  if (kind === 'steel' || kind === 'arch' || kind === 'rail') {
    const rail = kind === 'rail', long = kind === 'arch' ? 7.4 : rail ? 3.9 : 2.7, z = W, n = Math.max(4, 2 * Math.round(L / 3.4)), X = (i) => -L + 2 * L * i / n, up = (i) => (kind === 'arch' ? 0.9 + Math.sin(Math.PI * i / n) * long : long), y0 = H - 0.35, beam = (a, b, w, h = w) => { const d = Math.hypot(b[0] - a[0], b[1] - a[1]); return clad(solid(new THREE.BoxGeometry(d + 0.1, h, w).rotateZ(Math.atan2(b[1] - a[1], b[0] - a[0])).translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2]), steel), STEEL); };
    banks(W - 0.1); for (const s of [-1, 1]) pier(s * (L - 0.6), W + 0.4, H - 1.0, 1.7); if (L > 15) pier(0, W + 0.4, H - 1.0);
    for (const s of [-1, 1]) { g.push(beam([-L, y0, s * z], [L, y0, s * z], 0.5, 0.95));
      for (let i = 0; i < n; i++) { const first = kind !== 'arch' && !i, last = kind !== 'arch' && i === n - 1; g.push(beam([X(i), y0 + (first ? 0 : up(i)), s * z], [X(i + 1), y0 + (last ? 0 : up(i + 1)), s * z], 0.5, 0.42)); if (i && (kind === 'arch' || i < n)) g.push(clad(box(kind === 'arch' ? 0.16 : 0.32, up(i), 0.22, X(i), y0 + up(i) / 2, s * z, steel), STEEL)); if (kind !== 'arch' && !first && !last) g.push(beam(i < n / 2 ? [X(i), y0 + up(i), s * z] : [X(i), y0, s * z], i < n / 2 ? [X(i + 1), y0, s * z] : [X(i + 1), y0 + up(i + 1), s * z], 0.18, 0.26)); }
      run(s * (z - 0.5) - 0.05, s * (z - 0.5) + 0.05, 0.95, 1.05, steel, 0); }
    for (let i = 0; i <= n; i++) g.push(box(0.35, 0.5, 2 * z, X(i), y0 - 0.25, 0, '#4d5852')); if (kind === 'arch') for (let i = 2; i < n - 1; i++) if (up(i) > 5) g.push(box(0.3, 0.4, 2 * z, X(i), y0 + up(i), 0, steel));
    if (rail) { run(-1.9, 1.9, -0.25, -0.12, snow ? '#ccd3da' : '#6e6557', 0); const m = L + R, down = (x) => (x < -L ? H + (A - H) * (-L - x) / R : x > L ? H + (B - H) * (x - L) / R : H); for (const x of spread(-m + 0.5, m - 0.5, Math.round(m / 0.55), (v) => v)) g.push(box(0.42, 0.24, 3.4, x, down(x) - 0.02, 0, '#54422f')); for (const s of [-1, 1]) run(s * 1.1 - 0.09, s * 1.1 + 0.09, 0.08, 0.3, '#8d8a86', 0); } else surface(W - 0.35, '#918a78');
    for (const s of [-1, 1]) for (const [a, b] of [[-L - R, -L], [L, L + R]]) { run(s * (W - 0.3) - 0.25, s * (W - 0.3) + 0.25, -0.1, 0.75, wall, STONE, a, b); run(s * (W - 0.3) - 0.33, s * (W - 0.3) + 0.33, 0.73, 0.92, cap || pale, 0, a, b); }
  }
  const all = join(g.flat(9).map((q) => (q.attributes.skin ? q : clad(q, 0)))); return all.scale(S, S, S).rotateY(-Math.atan2(o.s, o.c)).translate(o.x, o.y, o.z);
}
