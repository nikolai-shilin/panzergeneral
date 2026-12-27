// The parts every aircraft is made of: a smooth body through a few measured sections, wings and tail with their moving surfaces cut
// out, an open engine cowling, a clear hood with its frames over a cockpit with the pilot in it, and markings that lie on the skin.
// s is always metres behind the tip of the nose, y metres above the line of the propeller, z metres to the side.
import * as THREE from 'three';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';
import { solid, box, tube, bar, both, near, mark, lod, star, digits, PAINT, STEEL, DARK, GLASS } from './build.js';
import { man } from './soldiers.js';

export const each = (n, x0, x1, f) => Array.from({ length: n }, (_, i) => f(x0 + (x1 - x0) * (n > 1 ? i / (n - 1) : 0), i));
// a skin over rings of points, closed at both ends unless open
export function skin(rings, col = PAINT, crease = 0.8, open = false) {
  const p = [], n = rings[0].length, last = rings.length - 1, T = (a, b, c) => p.push(...a, ...b, ...c), mid = (r) => r.reduce((a, q) => [a[0] + q[0] / n, a[1] + q[1] / n, a[2] + q[2] / n], [0, 0, 0]);
  for (let k = 0; k < last; k++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, [a, b, c, d] = [rings[k][i], rings[k][j], rings[k + 1][i], rings[k + 1][j]]; T(a, b, c); T(b, d, c); }
  if (!open) { const A = mid(rings[0]), B = mid(rings[last]); for (let i = 0; i < n; i++) { const j = (i + 1) % n; T(A, rings[0][j], rings[0][i]); T(B, rings[last][i], rings[last][j]); } }
  let v = 0; for (let i = 0; i < p.length; i += 9) v += p[i] * (p[i + 4] * p[i + 8] - p[i + 5] * p[i + 7]) + p[i + 1] * (p[i + 5] * p[i + 6] - p[i + 3] * p[i + 8]) + p[i + 2] * (p[i + 3] * p[i + 7] - p[i + 4] * p[i + 6]); // turn it right side out
  if (v < 0) for (let i = 0; i < p.length; i += 9) for (let k = 0; k < 3; k++) [p[i + 3 + k], p[i + 6 + k]] = [p[i + 6 + k], p[i + 3 + k]];
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(toCreasedNormals(g, crease), col, true);
}
// a curve through measured points [[t, a, b...]...] that never swings beyond them
export function through(pts) {
  const n = pts.length, m = pts[0].length, slope = pts.map((q, i) => q.map((_, k) => { if (!k || !i || i === n - 1) { if (!k) return 0; const a = i ? n - 2 : 0; return (pts[a + 1][k] - pts[a][k]) / (pts[a + 1][0] - pts[a][0]); } const h0 = q[0] - pts[i - 1][0], h1 = pts[i + 1][0] - q[0], d0 = (q[k] - pts[i - 1][k]) / h0, d1 = (pts[i + 1][k] - q[k]) / h1; return d0 * d1 <= 0 ? 0 : 3 * (h0 + h1) / ((2 * h1 + h0) / d0 + (h1 + 2 * h0) / d1); }));
  return (t) => { let i = 0; while (i < n - 2 && t > pts[i + 1][0]) i++; const a = pts[i], b = pts[i + 1], h = b[0] - a[0], u = Math.max(0, Math.min(1, (t - a[0]) / h)), u2 = u * u, u3 = u2 * u; return Array.from({ length: m }, (_, k) => (k ? (2 * u3 - 3 * u2 + 1) * a[k] + (u3 - 2 * u2 + u) * h * slope[i][k] + (3 * u2 - 2 * u3) * b[k] + (u3 - u2) * h * slope[i + 1][k] : t)); };
}
// one section of a body: q below 1 makes it squarer
export const ring = ([x, y, h, w, q = 1], n = 18) => each(n, 0, 1 - 1 / n, (t) => { const a = t * 6.28319, c = Math.cos(a), s = Math.sin(a); return [x, y + Math.sign(c) * Math.abs(c) ** q * h, Math.sign(s) * Math.abs(s) ** q * w]; });
// a body turned round an axis: [[s, radius]...]; k: width to height
export const turn = (at, prof, y, col = PAINT, k = 1, crease = 0.7, n = 26) => skin(prof.map(([s, r]) => ring([at(s), y, r, r * k], lod.far ? 12 : n)), col, crease);

const TOP = [[0, 0], [0.008, 0.16], [0.03, 0.33], [0.08, 0.5], [0.17, 0.64], [0.3, 0.7], [0.48, 0.6], [0.7, 0.38], [0.86, 0.19], [1, 0.015]], LOW = [[0.86, -0.08], [0.6, -0.2], [0.35, -0.3], [0.17, -0.31], [0.06, -0.23], [0.015, -0.11]];
const lerp = (L, u) => { let i = 0; while (i < L.length - 2 && u > L[i + 1][0]) i++; const [a, b] = [L[i], L[i + 1]]; return a[1] + (b[1] - a[1]) * Math.max(0, Math.min(1, (u - a[0]) / (b[0] - a[0]))); };
const UNDER = [[0, 0], ...LOW.slice().reverse(), [1, 0.0]];

// a flyer: leather helmet, goggles and the jacket of his air force
const JACKET = { SU: '#4b3a29', US: '#5d442e', DE: '#5b6064', PL: '#5a4a35', FR: '#5b4632', GB: '#5a5c5a', IT: '#6d6248' };
export const pilot = (nat, x, y, yaw = 0, rim = -9) => man('T_US', x, y, 0, { pose: 'sit', yaw, rim, coat: JACKET[nat] });
// an aircraft's wheel: a smooth fat tyre on a dished hub
export const wheel = (x, y, r, z, w = 0.2) => [solid(new THREE.TorusGeometry(r - w / 2, w / 2, lod.far ? 6 : 10, lod.far ? 12 : 26).translate(x, y, z), '#262523', true), tube('z', r - w * 0.75, w * 0.6, x, y, z, '#59605c', r - w * 0.75, 18), tube('z', (r - w) * 0.35, w * 0.85, x, y, z, '#3b3e3b', (r - w) * 0.3, 12)];

export function airframe(N) { // N: how far the tip of the nose lies before the model's middle
  const X = (s) => N - s, A = { X };
  // body: [[s, top, bottom, half width, squareness]...]
  A.body = (sec, col = PAINT, k = 0) => {
    const f = (A.fus = through(sec.map(([s, t, l, w, q = 1]) => [s, t, l, w, q]))), a = sec[0][0], b = sec.at(-1)[0], n = lod.far ? 9 : 30, at = (s, g = 0) => { const [, t, l, w, q = 1] = f(s); return [X(s), (t + l) / 2, (t - l) / 2 + g, w + g, q]; }; A.at = at; if (k) return null;
    return skin(each(n, 0, 1, (t) => ring(at(a + (b - a) * t), lod.far ? 12 : 26)), col, 1.2);
  };
  A.side = (s, y) => { const [, m, h, w, q] = A.at(s), d = Math.min(0.995, Math.abs(y - m) / h); return w * (1 - d ** (2 / q)) ** (q / 2); };
  A.top = (s, z) => { const [, m, h, w, q] = A.at(s), d = Math.min(0.995, Math.abs(z) / w); return m + h * (1 - d ** (2 / q)) ** (q / 2); };
  A.band = (s0, s1, col, g = 0.008) => skin([A.at(s0, g), A.at((s0 + s1) / 2, g), A.at(s1, g)].map((r) => ring(r, lod.far ? 12 : 26)), col, 1.2);
  // wing: [[z, s of the leading edge, chord, y, thickness]...] straight from one to the next; the last `round` metres are drawn in to a curved tip
  A.surface = (st, round = 0.5, blunt = 0.45) => {
    const end = st.at(-1)[0], raw = (z) => { let i = 0; while (i < st.length - 2 && z > st[i + 1][0]) i++; const a = st[i], b = st[i + 1], t = (z - a[0]) / (b[0] - a[0]); return a.map((v, k) => v + (b[k] - v) * t); };
    const at = (z) => { const r = raw(z), u = Math.max(0, (z - end + round) / round); if (!round || u <= 0) return r; const k = Math.sqrt(Math.max(0, 1 - u * u)); return [z, r[1] + r[2] * blunt * (1 - k), Math.max(0.02, r[2] * k), r[3], Math.max(0.012, r[4] * (0.35 + 0.65 * k))]; };
    const Z = st.map((q) => q[0]).filter((z) => z < end - round - 0.01); if (round) for (let i = 0, n = lod.far ? 3 : 7; i <= n; i++) Z.push(end - round + round * Math.sin(i / n * 1.5708)); else Z.push(end);
    const from = st[0][0], up = (z, u) => { const [, s, c, y, t] = at(z); return [s + u * c, y + lerp(TOP, u) * t, y + lerp(UNDER, u) * t]; };
    const lines = (z0, z1, u, both2 = true) => near(() => { const n = Math.max(1, Math.ceil(Math.abs(z1 - z0) / 0.7)); return each(n, 0, (n - 1) / n, (t) => { const za = z0 + (z1 - z0) * t, zb = z0 + (z1 - z0) * (t + 1 / n), a = up(za, u), b = up(zb, u); return [1, both2 && 2].filter(Boolean).map((k) => [a, b, k]); }).flat(); });
    return { st, at, up, Z, from, end, lines, side: false };
  };
  const paste = (p, col) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(g, col); };
  const quad = (p, a, b, c, d, want) => { // facing the way of want
    const n = new THREE.Vector3().subVectors(new THREE.Vector3(...b), new THREE.Vector3(...a)).cross(new THREE.Vector3().subVectors(new THREE.Vector3(...c), new THREE.Vector3(...a))); if (n.dot(want) >= 0) p.push(...a, ...b, ...c, ...a, ...c, ...d); else p.push(...a, ...c, ...b, ...a, ...d, ...c);
  };
  const SEAM = '#23241f', put = (S, s2, u, z, v) => (S.fin ? [X(u), z, v] : [X(u), v, s2 * z]);
  // the skin of one side, with the gaps of its moving surfaces: cuts [[z0, z1, u, ends]...] in shares of the chord
  A.build = (S, s2, col, cuts = []) => {
    const L = lod.far ? TOP.filter((_, i) => i % 2 === 0 || i === 9) : TOP, W = lod.far ? LOW.filter((_, i) => i % 2) : LOW;
    const out = [skin(S.Z.map((z) => { const [, s, c, y, t] = S.at(z); return [...L, ...W].map(([u, v]) => put(S, s2, s + u * c, z, y + (S.fin && v < 0 ? v * 2.2 : v) * t)); }), col, 0.7)];
    near(() => { const p = [], e = 0.006, w = 0.013;
      for (const [z0, z1, u, ends = 3] of cuts) { const n = Math.max(1, Math.ceil(Math.abs(z1 - z0) / 0.6)), P = (z, uu, k, ds = 0, dz = 0) => { const q = S.up(z, uu), v = S.fin ? (k === 1 ? q[1] : 2 * S.at(z)[3] - q[1]) : q[k]; return put(S, s2, q[0] + ds, z + dz, v + (k === 1 ? e : -e)); };
        for (const k of [1, 2]) { const want = S.fin ? new THREE.Vector3(0, 0, k === 1 ? 1 : -1) : new THREE.Vector3(0, k === 1 ? 1 : -1, 0);
          for (let i = 0; i < n; i++) { const a = z0 + (z1 - z0) * i / n, b = z0 + (z1 - z0) * (i + 1) / n; quad(p, P(a, u, k, -w), P(b, u, k, -w), P(b, u, k, w), P(a, u, k, w), want); }
          for (const [on, z] of [[ends & 1, z0], [ends & 2, z1]]) if (on) for (let i = 0; i < 3; i++) { const a = u + (0.985 - u) * i / 3, b = u + (0.985 - u) * (i + 1) / 3; quad(p, P(z, a, k, 0, -w * 0.7), P(z, a, k, 0, w * 0.7), P(z, b, k, 0, w * 0.7), P(z, b, k, 0, -w * 0.7), want); } } }
      if (p.length) out.push(paste(p, SEAM)); });
    return out;
  };
  A.wing = (st, { round, blunt, cuts = [], col } = {}) => { const S = (A.w = A.surface(st, round, blunt)); return both((q) => A.build(S, q, col, cuts)); };
  A.tail = (st, { round = 0.35, blunt = 0.45, hinge = 0.6, col, from = st[0][0] + 0.12 } = {}) => { const S = (A.t = A.surface(st, round, blunt)); return both((q) => A.build(S, q, col, [[from, S.end - round * 0.55, hinge]])); };
  // fin and rudder by their outline from the side: [[y, s of the front, s of the back]...], thick t at the foot
  A.fin = (st, { t = 0.09, hinge = null, col } = {}) => {
    const f = through(st), a = st[0][0], b = st.at(-1)[0], S = { fin: true, st, from: a, end: b, Z: each(lod.far ? 6 : 17, 0, 1, (k) => a + (b - a) * Math.sin(k * 1.5708) ** 0.9), at: (y) => { const [, s0, s1] = f(y), u = Math.max(0, (y - b + (b - a) * 0.16) / ((b - a) * 0.16)), k = Math.max(0.12, Math.sqrt(1 - u * u)), c = s1 - s0; return [y, s0 + c * 0.5 * (1 - k), c * k, 0, t * (1 - 0.72 * (y - a) / (b - a))]; } };
    S.up = (y, u) => { const [, s, c, m, k] = S.at(y); return [s + u * c, m + lerp(TOP, u) * k, m - lerp(TOP, u) * k]; }; A.f = S;
    const out = A.build(S, 1, col); if (hinge) near(() => { const p = [], [h0, h1] = hinge, n = 6, y0 = a + 0.05, y1 = b - 0.1; for (const k of [1, -1]) for (let i = 0; i < n; i++) { const Y = [i, i + 1].map((j) => y0 + (y1 - y0) * j / n), H = Y.map((y) => { const s = h0 + (h1 - h0) * (y - y0) / (y1 - y0), [, s0, c] = S.at(y); return [s, k * (lerp(TOP, (s - s0) / c) * S.at(y)[4] + 0.006)]; }); quad(p, [X(H[0][0] - 0.013), Y[0], H[0][1]], [X(H[1][0] - 0.013), Y[1], H[1][1]], [X(H[1][0] + 0.013), Y[1], H[1][1]], [X(H[0][0] + 0.013), Y[0], H[0][1]], new THREE.Vector3(0, 0, k)); } out.push(paste(p, SEAM)); });
    return out;
  };
  // a stripe painted right round the wing
  A.stripe = (z0, z1, col, S = A.w) => both((q) => skin([z0, z1].map((z) => { const [, s, c, y, t] = S.at(z); return [...TOP, ...LOW].map(([u, v]) => [X(s - 0.006 + u * (c + 0.012)), y + v * t * 1.02 + Math.sign(v) * 0.007, q * z]); }), col, 0.7));
  // hood: glass over sections [[s, top, sill, half width, squareness]...]. posts: at which sections a frame goes over; rails: [from, to, how far round (0 the top, 1 the sill)...]
  A.hood = (sec, { posts = [], rails = [], col = PAINT, crew = [], nat, head = 0.2, r = 0.017, dark = true } = {}) => {
    const at = ([s, t, l, w, q = 0.9], a) => { const c = Math.cos(a), k = Math.sin(a); return [X(s), l + Math.max(0, c) ** q * (t - l), Math.sign(k) * Math.abs(k) ** q * w]; }, n = 14, hoop = (i, m = n) => each(m + 1, -1.5708, 1.5708, (a) => at(sec[i], a));
    if (lod.far) return skin(sec.map((q, i) => hoop(i, 8)), GLASS, 1.2);
    A.glass = [...(A.glass || []), skin(sec.map((q, i) => hoop(i)), GLASS, 0.5, true)]; const f = sec[0][0], b = sec.at(-1)[0];
    const line = (P) => P.slice(1).map((q, i) => (Math.hypot(...q.map((v, k) => v - P[i][k])) > 1e-3 ? bar(P[i], q, r, col, 5) : null));
    return [posts.map((i) => line(hoop(i, 8))), rails.map(([i0, i1, k]) => (k ? [-1, 1] : [1]).map((g) => line(sec.slice(i0, i1 + 1).map((q) => at(q, g * k * 1.5708))))), line(sec.map((q) => at(q, 1.5708))), line(sec.map((q) => at(q, -1.5708))),
      dark && A.lay(new THREE.PlaneGeometry((b - f) * 0.86, sec[1][3] * 1.5, 8, 4), (f + b) / 2, 0, '#1a1b19', 0.012), crew.map(([s, y, yaw = 0]) => [pilot(nat, X(s), y, yaw, y - 0.62), !yaw && box(0.07, 0.62, 0.36, X(s + 0.24), y - 0.36, 0, '#3b3a33')])];
  };
  // ---- markings. Shapes are drawn flat, x forward and y up, cut fine and laid on the skin
  const fine = (g, max = 0.16) => { let q = g.index ? g.toNonIndexed() : g, p = [...q.attributes.position.array]; if (lod.far) max = 0.4; for (let n = 0; n < 5; n++) { const o = []; let cut = false; for (let i = 0; i < p.length; i += 9) { const v = [0, 3, 6].map((k) => [p[i + k], p[i + k + 1], p[i + k + 2]]), l = [0, 1, 2].map((k) => Math.hypot(...v[k].map((a, j) => a - v[(k + 1) % 3][j]))), m = Math.max(...l); if (m <= max) { o.push(...v.flat()); continue; } cut = true; const k = l.indexOf(m), a = v[k], b2 = v[(k + 1) % 3], c = v[(k + 2) % 3], h = a.map((x, j) => (x + b2[j]) / 2); o.push(...a, ...h, ...c, ...h, ...b2, ...c); } p = o; if (!cut) break; } return p; };
  const drape = (g, f) => { const p = fine(g); for (let i = 0; i < p.length; i += 3) [p[i], p[i + 1], p[i + 2]] = f(p[i], p[i + 1]); return p; };
  A.lay = (g, s, z, col, d = 0.01) => paste(drape(g, (x, y) => [X(s) + x, A.top(s - x, z - y) + d, z - y]), col); // on the back of the body
  A.onSide = (s, y, q) => (g, col, d = 0) => paste(drape(g, (x, v) => [X(s) + q * x, y + v, q * (A.side(s - q * x, y + v) + 0.008 + d)]), col);
  A.onWing = (s, z, q, S = A.w) => (g, col, d = 0) => { g.rotateZ(-Math.PI / 2); // what is up on the drawing points forward
    const lie = (x, v) => { const Z = Math.max(S.from, Math.min(S.end - 0.01, z - q * v)), [, l, c] = S.at(Z); return [X(s) + x, S.up(Z, Math.max(0, Math.min(1, (s - x - l) / c)))[1] + 0.008 + d, q * Z]; }; return paste(drape(g, lie), col); };
  A.onFin = (s, y, q) => (g, col, d = 0) => paste(drape(g, (x, v) => { const [, l, c, , t] = A.f.at(y + v); return [X(s) + q * x, y + v, q * (lerp(TOP, Math.max(0, Math.min(1, (s - q * x - l) / c))) * t + 0.008 + d)]; }), col);
  A.number = (text, h, s, y, q, col) => { // figures as the vehicles carry them (build.js), pressed onto the body
    return [digits(text, h, X(s), y, 0, q, 0, col)].flat(9).filter(Boolean).map((g) => { const C = g.attributes.color.array, k = g.attributes.paint.array[0], P = fine(g, 0.09); for (let i = 0; i < P.length; i += 3) P[i + 2] = q * (A.side(N - P[i], P[i + 1]) + 0.012); const o = paste(P, '#ffffff'), K = o.attributes.color.array; for (let i = 0; i < K.length; i += 3) K.set([C[0], C[1], C[2]], i); o.attributes.paint.array.fill(k); return o; });
  };
  // ---- engines and fittings
  // spinner and blades. s: where the blades sit; r, len: the spinner; R: half across the blades
  A.prop = (s, y, R, n, { r = 0.3, len = 0.6, col = PAINT, tip = '#c79b2c', wide = 1, blade = '#26262a' } = {}) => {
    const x = X(s), nose = each(lod.far ? 4 : 9, 0, 1, (t) => ring([x - 0.12 + len * t, y, Math.max(0.012, r * Math.sqrt(1 - t ** 1.9)), Math.max(0.012, r * Math.sqrt(1 - t ** 1.9))], lod.far ? 8 : 20));
    const cut = ([q, w, h, tw]) => each(8, 0, 7 / 8, (u) => { const a = u * 6.28319, z = Math.cos(a) * w * wide, e = Math.sin(a) * h; return [z * Math.sin(tw) + e * Math.cos(tw), q * R, z * Math.cos(tw) - e * Math.sin(tw)]; }), one = (L, c, t) => skin(L.map(cut), c, 1).rotateX(t * 6.28319 + 0.3).translate(x, y, 0);
    const st = [[0.1, 0.045, 0.045, 1.15], [0.22, 0.07, 0.04, 1.02], [0.38, 0.105, 0.03, 0.86], [0.58, 0.122, 0.021, 0.68], [0.76, 0.115, 0.015, 0.55], [0.9, 0.092, 0.011, 0.46]];
    return [skin(nose, col, 1), tube('x', r * 1.0, 0.02, x - 0.13, y, 0, DARK, r, 16), mark(each(n, 0, 1 - 1 / n, (t) => [one(st, blade, t), one([[0.9, 0.092, 0.0115, 0.46], [0.965, 0.066, 0.009, 0.43], [1, 0.018, 0.006, 0.4]], tip, t)]), 0, y, 0, -2)];
  };
  // an air-cooled engine behind an open ring of the cowling: [[s, r]...] from the lip back
  A.radial = (prof, y, { k = 1, cyl = 9, gill = null, col, face = 0.86 } = {}) => {
    const [s0, r0] = prof[0], x = X(s0), inner = r0 * 0.93, gills = gill && near(() => each(gill[2] || 22, 0, 1, (t) => { const a = t * 6.28319; return bar([X(gill[0]), y + Math.cos(a) * gill[1], Math.sin(a) * gill[1] * k], [X(gill[0] + 0.2), y + Math.cos(a) * (gill[1] + 0.02), Math.sin(a) * (gill[1] + 0.02) * k], 0.012, DARK, 4); }));
    return [skin([[s0 + 0.3, inner * 0.9], [s0 + 0.08, inner * 0.96], [s0, r0], ...prof.slice(1)].map(([s, r]) => ring([X(s), y, r, r * k], lod.far ? 12 : 28)), col, 0.7), tube('x', inner * 0.95, 0.02, x - 0.2, y, 0, '#171614', inner * 0.95, 20),
      near(() => [each(cyl, 0, 1 - 1 / cyl, (t) => { const a = t * 6.28319, c = Math.cos(a), q = Math.sin(a), R = inner * face; return [bar([x - 0.12, y + c * R * 0.36, q * R * 0.36 * k], [x - 0.12, y + c * R, q * R * k], r0 * 0.15, '#4a4742', 9), each(5, 0.5, 0.95, (u) => bar([x - 0.12, y + c * R * u, q * R * u * k], [x - 0.12, y + c * R * (u + 0.03), q * R * (u + 0.03) * k], r0 * 0.175, '#33312d', 9)), bar([x - 0.04, y + c * R * 0.3, q * R * 0.3 * k], [x - 0.06, y + c * R * 0.92, q * R * 0.92 * k], 0.012, '#7d7970', 5)]; }), tube('x', r0 * 0.3, 0.22, x - 0.02, y, 0, '#55534d', r0 * 0.2, 14)]), gills];
  };
  // exhaust stubs down each side of an engine, swept back, with the burnt plate behind them
  A.stubs = (n, s0, s1, y, r = 0.045) => near(() => both((q) => [each(n, s0, s1, (s) => { const z = A.side(s, y); return bar([X(s), y, q * (z - 0.05)], [X(s + 0.17), y - 0.015, q * (z + 0.075)], r, '#4e4137', 7); }), A.onSide((s0 + s1) / 2 + 0.1, y, q)(new THREE.PlaneGeometry(s1 - s0 + 0.35, r * 3.1), '#3b352e', 0)]));
  A.gun = (s0, s1, y, z, r = 0.022) => both((q) => [tube('x', r, s1 - s0, X((s0 + s1) / 2), y, q * z, DARK, r * 0.9, 7), near(() => tube('x', r * 1.5, (s1 - s0) * 0.3, X(s1 - (s1 - s0) * 0.15), y, q * z, '#3a3934', r * 1.5, 7))]);
  A.bulge = (s, y, z, l, h, w, col) => solid(new THREE.SphereGeometry(1, lod.far ? 8 : 14, lod.far ? 5 : 9).scale(l, h, w).translate(X(s), y, z), col, true);
  // a scoop or radiator bath: sections [[s, middle y, half height, half width]...], its mouth dark
  A.scoop = (sec, z = 0, { q = 0.6, col, mouth = true } = {}) => { const R = sec.map((v) => ring([X(v[0]), v[1], v[2], v[3], q], lod.far ? 8 : 16).map(([a, b, c]) => [a, b, c + z])), m = sec[0]; return [skin(R, col, 0.7), mouth && skin([ring([X(m[0]) + 0.006, m[1], m[2] * 0.86, m[3] * 0.9, q], 14), ring([X(m[0]) - 0.02, m[1], m[2] * 0.86, m[3] * 0.9, q], 14)].map((r) => r.map(([a, b, c]) => [a, b, c + z])), '#191a18')]; };
  A.bomb = (s, y, z, l, r, col = '#4b5047') => [skin([[0, 0.02], [0.06, 0.45], [0.16, 0.82], [0.3, 1], [0.55, 0.98], [0.78, 0.62], [0.95, 0.24], [1, 0.12]].map(([t, k]) => ring([X(s + t * l), y, r * k, r * k], lod.far ? 7 : 14).map(([a, b, c]) => [a, b, c + z])), col, 0.9), near(() => [0, 1, 2, 3].map((i) => box(l * 0.26, r * 1.05, 0.012, 0, r * 0.72, 0, col).rotateX(0.785 + i * 1.5708).translate(X(s + l * 0.88), y, z)))];
  A.aerial = (s, y, h, lean = 0.08) => near(() => bar([X(s), y, 0], [X(s + lean), y + h, 0], 0.016, '#3c3d38', 5));
  A.wire = (a, b) => near(() => bar([X(a[0]), a[1], a[2] || 0], [X(b[0]), b[1], b[2] || 0], 0.005, '#4b4b47', 3));
  return A;
}

// ---- national markings, each through a function that lays shapes on wing, body or fin
const starG = (r) => new THREE.ShapeGeometry(new THREE.Shape(each(10, 0, 0.9, (t) => { const a = t * 6.28319 + 1.5708, q = Math.round(t * 10) % 2 ? r * 0.382 : r; return new THREE.Vector2(Math.cos(a) * q, Math.sin(a) * q); }))), P = (l, w) => new THREE.PlaneGeometry(l, w), disc = (r) => new THREE.CircleGeometry(r, 28);
// Aircraft that one army flew with another's shape: their own markings stand where the builder's would have been
const OWN = { GR: [[1, '#3f6ea5'], [0.68, '#e2ded2'], [0.36, '#3f6ea5']], YU: [[1, '#2f4270'], [0.7, '#e2ded2'], [0.4, '#a8322c']], IT: [[1, '#23231f'], [0.9, '#cfc6ab'], [0.62, '#23231f'], [0.5, '#cfc6ab'], [0.2, '#23231f']] };
let flown = null;
export const flownBy = (nat, build) => () => { flown = OWN[nat]; try { return build(); } finally { flown = null; } };
const marked = (theirs) => (r, put, ...more) => (flown ? r < 0.3 ? [] : rings(r, flown, put) : theirs(r, put, ...more));
export const redStar = marked((r, put, edge = '#e4e0d6') => [edge && put(starG(r * 1.2), edge), put(starG(r), '#a8261f', 0.006)]);
export const rings = (r, cols, put) => cols.map(([k, c], i) => put(disc(r * k), c, i * 0.005));
export const chequer = marked((r, put) => [[-1, -1, '#d8d5cb'], [1, 1, '#d8d5cb'], [-1, 1, '#a8322c'], [1, -1, '#a8322c']].map(([a, b, c]) => put(P(r, r).translate(a * r / 2, b * r / 2, 0), c)));
// the black cross with its white angles; w: width of an arm to its length
export const cross = marked((l, put, w = 0.24) => [put(P(l * 2, l * w * 2), '#1b1b1a'), put(P(l * w * 2, l * 2), '#1b1b1a', 0.001), [0, 1, 2, 3].map((i) => [-1, 1].map((q) => put(P(l * (1 - w), l * 0.11).translate(l * (1 + w) / 2, q * l * (w + 0.055), 0).rotateZ(i * Math.PI / 2), '#dedbd0', 0.003)))]);
export const barStar = (r, put) => [put(P(r * 4.2, r * 1.12), '#26304a'), put(disc(r * 1.14), '#26304a', 0.003), put(P(r * 3.9, r * 0.5), '#dcdad0', 0.004), put(disc(r), '#26304a', 0.006), put(starG(r), '#dcdad0', 0.009)];
export const FR = [[1, '#a8322c'], [0.7, '#e2ded2'], [0.38, '#2f4f8c']], GB_TOP = [[1, '#2f4270'], [0.42, '#a8322c']], GB_SIDE = [[1.22, '#c79b2c'], [1, '#2f4270'], [0.68, '#e2ded2'], [0.36, '#a8322c']], GB_C = [[1.1, '#c79b2c'], [1, '#2f4270'], [0.62, '#e2ded2'], [0.5, '#a8322c']];
export const flash = (cols, w, h, put) => cols.map((c, i) => put(P(w, h).translate((1 - i) * w, 0, 0), c));
