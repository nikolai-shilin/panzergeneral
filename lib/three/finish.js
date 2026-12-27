// The last step of every model: its sharp edges are found, so that the paint can round and wear them; big plates are cut into
// smaller triangles; and the light that reaches each corner is worked out once and kept in its colour, so that gaps between
// wheels, undersides and the foot of a turret are dark at any time of day.
import * as THREE from 'three';
import { moves } from './build.js';

const KEYS = [['position', 3], ['normal', 3], ['color', 3], ['paint', 1], ['move', 4], ['edge', 3]];
// edge: how far each corner lies from the three sides of its triangle, in metres. A side that is no real edge has NONE added and
// an inner corner INNER, so after interpolation the shader still knows how near an edge is and which kind it is.
export const NONE = 1000, INNER = 100;
function edges(geo, unit) {
  const P = geo.attributes.position.array, N = geo.attributes.normal.array, n = P.length / 3, out = new Float32Array(n * 3), ids = new Map(), id = new Int32Array(n), sides = new Map();
  for (let i = 0; i < n; i++) { const k = (Math.round(P[i * 3] * 1000) + 65536) * 68719476736 + (Math.round(P[i * 3 + 1] * 1000) + 65536) * 262144 + Math.round(P[i * 3 + 2] * 1000) + 65536; if (!ids.has(k)) ids.set(k, ids.size); id[i] = ids.get(k); }
  const M = ids.size; for (let t = 0; t < n; t += 3) for (let e = 0; e < 3; e++) { const k = id[t + e] * M + id[t + (e + 1) % 3]; if (!sides.has(k)) sides.set(k, t * 4 + e); }
  const sub = (i, j) => [P[i * 3] - P[j * 3], P[i * 3 + 1] - P[j * 3 + 1], P[i * 3 + 2] - P[j * 3 + 2]], dot = (i, j) => N[i * 3] * N[j * 3] + N[i * 3 + 1] * N[j * 3 + 1] + N[i * 3 + 2] * N[j * 3 + 2];
  for (let t = 0; t < n; t += 3) {
    const u = sub(t + 1, t), v = sub(t + 2, t), nx = u[1] * v[2] - u[2] * v[1], ny = u[2] * v[0] - u[0] * v[2], nz = u[0] * v[1] - u[1] * v[0], area = Math.hypot(nx, ny, nz);
    for (let e = 0; e < 3; e++) {
      const a = t + e, b = t + (e + 1) % 3, o = t + (e + 2) % 3, q = sides.get(id[b] * M + id[a]), l = Math.hypot(...sub(b, a)) || 1; let add = NONE;
      if (q !== undefined) { const T = q >> 2, E = q & 3, far = T + (E + 2) % 3; if (dot(a, T + (E + 1) % 3) < 0.88 || dot(b, T + E) < 0.88) { const w = sub(far, a); add = w[0] * nx + w[1] * ny + w[2] * nz > 1e-7 * area ? INNER : 0; } }
      out[a * 3 + e] = out[b * 3 + e] = add; out[o * 3 + e] = add + area / l / unit;
    }
  }
  geo.setAttribute('edge', new THREE.BufferAttribute(out, 3)); return geo;
}
function cut(geo, max) { // halve the longest side until none is longer than max
  const S = KEYS.reduce((a, [, s]) => a + s, 0), src = KEYS.map(([k]) => geo.attributes[k].array), n = geo.attributes.position.count, m2 = max * max; let out = new Float32Array(n * S * 1.5), o = 0;
  const load = (i) => { const v = new Float32Array(S); let q = 0; for (let k = 0; k < KEYS.length; k++) { const s = KEYS[k][1], a = src[k]; for (let j = 0; j < s; j++) v[q++] = a[i * s + j]; } return v; };
  const d = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2, todo = [];
  for (let i = 0; i < n; i += 3) {
    todo.push([load(i), load(i + 1), load(i + 2)]);
    while (todo.length) {
      const [a, b, c] = todo.pop(), x = d(a, b), y = d(b, c), z = d(c, a), l = Math.max(x, y, z);
      if (l <= m2) { if (o + 3 * S > out.length) { const big = new Float32Array(out.length * 2 + 3 * S); big.set(out); out = big; } out.set(a, o); out.set(b, o + S); out.set(c, o + 2 * S); o += 3 * S; continue; }
      const [p, q, r] = l === x ? [a, b, c] : l === y ? [b, c, a] : [c, a, b], h = p.map((v, k) => (v + q[k]) / 2); todo.push([p, h, r], [h, q, r]);
    }
  }
  const g = new THREE.BufferGeometry(), N = o / S; let at = 0;
  for (const [k, s] of KEYS) { const a = new Float32Array(N * s); for (let i = 0; i < N; i++) for (let j = 0; j < s; j++) a[i * s + j] = out[i * S + at + j]; g.setAttribute(k, new THREE.BufferAttribute(a, s)); at += s; }
  return g;
}
const RAYS = Array.from({ length: 22 }, (_, i) => { const y = 1 - (i + 0.5) / 11, r = Math.sqrt(1 - y * y), a = i * 2.39996; return [Math.cos(a) * r, y, Math.sin(a) * r]; });

// unit: metres to one step of the paint's patterns, 1 for vehicles and more for a ship
export function finish(geo, { ground = true, detail = 0.6, lift = 0, dry = Infinity, unit = 1 } = {}) {
  moves(geo); edges(geo, unit).computeBoundingBox(); const s = geo.boundingBox.getSize(new THREE.Vector3()), long = Math.max(s.x, s.y, s.z), g = cut(geo, long > 30 ? 9 : Math.max(detail, long / 14)), P = g.attributes.position.array, N = g.attributes.normal.array, C = g.attributes.color.array, n = P.length / 3;
  const e = Math.max(0.05, long / 90), lo = geo.boundingBox.min, W = Math.ceil(s.x / e) + 3, H = Math.ceil(s.y / e) + 3, D = Math.ceil(s.z / e) + 3, full = new Uint8Array(W * H * D), at = (x, y, z) => { const i = Math.floor((x - lo.x) / e) + 1, j = Math.floor((y - lo.y) / e) + 1, k = Math.floor((z - lo.z) / e) + 1; return i < 0 || j < 0 || k < 0 || i >= W || j >= H || k >= D ? -1 : i + W * (j + H * k); };
  for (let i = 0; i < n; i += 3) { // mark the cells that the surface passes through
    const a = i * 3, ux = P[a + 3] - P[a], uy = P[a + 4] - P[a + 1], uz = P[a + 5] - P[a + 2], vx = P[a + 6] - P[a], vy = P[a + 7] - P[a + 1], vz = P[a + 8] - P[a + 2], m = Math.max(1, Math.ceil(Math.max(Math.hypot(ux, uy, uz), Math.hypot(vx, vy, vz)) / e * 1.2));
    for (let q = 0; q <= m; q++) for (let r = 0; r <= m - q; r++) { const f = q / m, h = r / m, k = at(P[a] + ux * f + vx * h, P[a + 1] + uy * f + vy * h, P[a + 2] + uz * f + vz * h); if (k >= 0) full[k] = 1; }
  }
  const seen = new Map(), reach = 11, shades = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const a = i * 3, key = Math.round(P[a] * 50) + ',' + Math.round(P[a + 1] * 50) + ',' + Math.round(P[a + 2] * 50) + ',' + Math.round(N[a] * 3) + Math.round(N[a + 1] * 3) + Math.round(N[a + 2] * 3); let open = seen.get(key);
    if (open === undefined) {
      let sum = 0, got = 0; const x = P[a] + N[a] * e * 1.6, y = P[a + 1] + N[a + 1] * e * 1.6, z = P[a + 2] + N[a + 2] * e * 1.6;
      for (const [rx, ry, rz] of RAYS) {
        const w = rx * N[a] + ry * N[a + 1] + rz * N[a + 2]; if (w < 0.12) continue; let f = 1; sum += w;
        for (let t = 1; t <= reach; t++) { const Y = y + ry * e * t; if (ground && Y < 0) { f = 0.45; break; } const k = at(x + rx * e * t, Y, z + rz * e * t); if (k < 0) { if (!ground || ry >= 0) break; continue; } if (full[k]) { f = (t / reach) * 0.45; break; } }
        got += w * f;
      }
      open = 0.2 + 0.8 * (got / (sum || 1)) ** 1.05; seen.set(key, open);
    }
    shades[i] = open; C[a] *= open; C[a + 1] *= open; C[a + 2] *= open;
  }
  // a wheel turns, so its shade must be the same all the way round
  const ring = new Map(), M = g.attributes.move.array;
  for (let pass = 0; pass < 2; pass++) for (let i = 0; i < n; i++) { if (M[i * 4 + 3] < 0.9 || M[i * 4 + 3] > 1.9) continue; const o = shades[i], k = `${M[i * 4]},${M[i * 4 + 1]},${Math.round(P[i * 3 + 2] * 25)},${Math.round(Math.hypot(P[i * 3] - M[i * 4], P[i * 3 + 1] - M[i * 4 + 1]) * 25)}`; let q = ring.get(k); if (!q) ring.set(k, (q = [0, 0])); if (!pass) { q[0] += o; q[1]++; } else { const f = q[0] / q[1] / o; C[i * 3] *= f; C[i * 3 + 1] *= f; C[i * 3 + 2] *= f; } }
  if (lift) for (let i = 0, a = g.attributes.paint.array; i < n; i++) a[i] += lift; // tells the paint that this part rides high, out of the mud
  else for (let i = 0, a = g.attributes.paint.array; i < n; i += 3) if ((P[i * 3 + 1] + P[i * 3 + 4] + P[i * 3 + 7]) / 3 > dry) for (let k = 0; k < 3; k++) a[i + k] += 2; // and so does what lies above 'dry'
  g.computeBoundingSphere(); return g;
}
