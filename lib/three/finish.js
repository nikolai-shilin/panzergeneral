// The last step of every model: big plates are cut into smaller triangles, and the light that reaches each corner is worked out
// once and kept in its colour, so that gaps between wheels, undersides and the foot of a turret are dark at any time of day.
import * as THREE from 'three';

const KEYS = [['position', 3], ['normal', 3], ['color', 3], ['paint', 1]];
function cut(geo, max) { // halve the longest side until none is longer than max
  const src = KEYS.map(([k]) => geo.attributes[k].array), out = [[], [], [], []], n = geo.attributes.position.count;
  const vert = (i) => src.flatMap((a, k) => Array.from(a.subarray(i * KEYS[k][1], (i + 1) * KEYS[k][1])));
  const put = (v) => { let o = 0; KEYS.forEach(([, s], k) => { for (let j = 0; j < s; j++) out[k].push(v[o++]); }); };
  const d = (a, b) => (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2, m2 = max * max;
  for (let i = 0; i < n; i += 3) {
    const todo = [[vert(i), vert(i + 1), vert(i + 2)]];
    while (todo.length) {
      const [a, b, c] = todo.pop(), x = d(a, b), y = d(b, c), z = d(c, a), l = Math.max(x, y, z);
      if (l <= m2) { put(a); put(b); put(c); continue; }
      const [p, q, r] = l === x ? [a, b, c] : l === y ? [b, c, a] : [c, a, b], h = p.map((v, k) => (v + q[k]) / 2); todo.push([p, h, r], [h, q, r]);
    }
  }
  const g = new THREE.BufferGeometry(); KEYS.forEach(([k, s], i) => g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(out[i]), s))); return g;
}
const RAYS = Array.from({ length: 22 }, (_, i) => { const y = 1 - (i + 0.5) / 11, r = Math.sqrt(1 - y * y), a = i * 2.39996; return [Math.cos(a) * r, y, Math.sin(a) * r]; });

export function finish(geo, { ground = true, detail = 0.6, lift = 0 } = {}) {
  geo.computeBoundingBox(); const s = geo.boundingBox.getSize(new THREE.Vector3()), long = Math.max(s.x, s.y, s.z), g = long > 30 ? geo : cut(geo, Math.max(detail, long / 14)), P = g.attributes.position.array, N = g.attributes.normal.array, C = g.attributes.color.array, n = P.length / 3;
  const e = Math.max(0.05, long / 90), lo = geo.boundingBox.min, W = Math.ceil(s.x / e) + 3, H = Math.ceil(s.y / e) + 3, D = Math.ceil(s.z / e) + 3, full = new Uint8Array(W * H * D), at = (x, y, z) => { const i = Math.floor((x - lo.x) / e) + 1, j = Math.floor((y - lo.y) / e) + 1, k = Math.floor((z - lo.z) / e) + 1; return i < 0 || j < 0 || k < 0 || i >= W || j >= H || k >= D ? -1 : i + W * (j + H * k); };
  for (let i = 0; i < n; i += 3) { // mark the cells that the surface passes through
    const a = i * 3, ux = P[a + 3] - P[a], uy = P[a + 4] - P[a + 1], uz = P[a + 5] - P[a + 2], vx = P[a + 6] - P[a], vy = P[a + 7] - P[a + 1], vz = P[a + 8] - P[a + 2], m = Math.max(1, Math.ceil(Math.max(Math.hypot(ux, uy, uz), Math.hypot(vx, vy, vz)) / e * 1.2));
    for (let q = 0; q <= m; q++) for (let r = 0; r <= m - q; r++) { const f = q / m, h = r / m, k = at(P[a] + ux * f + vx * h, P[a + 1] + uy * f + vy * h, P[a + 2] + uz * f + vz * h); if (k >= 0) full[k] = 1; }
  }
  const seen = new Map(), reach = 11;
  for (let i = 0; i < n; i++) {
    const a = i * 3, key = Math.round(P[a] * 50) + ',' + Math.round(P[a + 1] * 50) + ',' + Math.round(P[a + 2] * 50) + ',' + Math.round(N[a] * 3) + Math.round(N[a + 1] * 3) + Math.round(N[a + 2] * 3); let open = seen.get(key);
    if (open === undefined) {
      let sum = 0, got = 0; const x = P[a] + N[a] * e * 1.6, y = P[a + 1] + N[a + 1] * e * 1.6, z = P[a + 2] + N[a + 2] * e * 1.6;
      for (const [rx, ry, rz] of RAYS) {
        const w = rx * N[a] + ry * N[a + 1] + rz * N[a + 2]; if (w < 0.12) continue; let f = 1; sum += w;
        for (let t = 1; t <= reach; t++) { const Y = y + ry * e * t; if (ground && Y < 0) { f = 0.45; break; } const k = at(x + rx * e * t, Y, z + rz * e * t); if (k < 0) { if (!ground || ry >= 0) break; continue; } if (full[k]) { f = (t / reach) * 0.45; break; } }
        got += w * f;
      }
      open = 0.32 + 0.68 * (got / (sum || 1)) ** 0.85; seen.set(key, open);
    }
    C[a] *= open; C[a + 1] *= open; C[a + 2] *= open;
  }
  if (lift) for (let i = 0, a = g.attributes.paint.array; i < n; i++) a[i] += lift; // tells the paint that this part rides high, out of the mud
  g.computeBoundingSphere(); return g;
}
