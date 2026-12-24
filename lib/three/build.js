// Small solid-modelling helpers. Everything returns non-indexed geometry with position, normal, color and paint, where
// paint is 1 on surfaces that take the vehicle's camouflage and 0 on rubber, wood, bare metal and cloth.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

export const PAINT = null, STEEL = '#4a4844', RUBBER = '#2b2a28', WOOD = '#7a5c3a', DARK = '#1f1e1c', CANVAS = '#8b8260';
const c = new THREE.Color();
export function solid(g, col = PAINT, smooth = false) {
  let q = g.index ? g.toNonIndexed() : g;
  if (!smooth) q.computeVertexNormals();
  const n = q.attributes.position.count, C = new Float32Array(n * 3), P = new Float32Array(n).fill(col ? 0 : 1);
  c.set(col || '#ffffff'); for (let i = 0; i < n; i++) C.set([c.r, c.g, c.b], i * 3);
  const o = new THREE.BufferGeometry();
  o.setAttribute('position', new THREE.BufferAttribute(Float32Array.from(q.attributes.position.array), 3)); o.setAttribute('normal', new THREE.BufferAttribute(Float32Array.from(q.attributes.normal.array), 3));
  o.setAttribute('color', new THREE.BufferAttribute(C, 3)); o.setAttribute('paint', new THREE.BufferAttribute(P, 1));
  return o;
}
export const join = (list) => { const g = mergeGeometries(list.flat(9).filter(Boolean)); g.computeBoundingSphere(); return g; };
export const box = (w, h, d, x, y, z, col, rz = 0) => solid(new THREE.BoxGeometry(w, h, d).rotateZ(rz).translate(x, y, z), col);
// a cylinder along x, y or z, r2 at its far end
export function tube(axis, r, l, x, y, z, col, r2 = r, seg = 10) {
  const g = new THREE.CylinderGeometry(r2, r, l, seg); // smooth round the side, flat on the ends
  if (axis === 'x') g.rotateZ(-Math.PI / 2); if (axis === 'z') g.rotateX(Math.PI / 2);
  return solid(g.translate(x, y, z), col, true);
}
const shape = (pts) => new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)));
// a side profile [[x, y]...] given width; half(y) is the half width at that height, so the sides can slope
export function hull(profile, half, col) {
  const g = new THREE.ExtrudeGeometry(shape(profile), { depth: 2, bevelEnabled: false }).translate(0, 0, -1), P = g.attributes.position;
  for (let i = 0; i < P.count; i++) P.setZ(i, P.getZ(i) * (typeof half === 'function' ? half(P.getY(i), P.getX(i)) : half));
  return solid(g, col);
}
// a plan outline [[x, z]...] raised to h, its top drawn in by k round (cx, 0)
export function block(plan, y, h, k = 1, cx = 0, col = PAINT) {
  const g = new THREE.ExtrudeGeometry(shape(plan), { depth: h, bevelEnabled: false }).rotateX(Math.PI / 2).translate(0, h, 0), P = g.attributes.position;
  for (let i = 0; i < P.count; i++) { const q = 1 + (k - 1) * (P.getY(i) / h); P.setXYZ(i, cx + (P.getX(i) - cx) * q, P.getY(i) + y, P.getZ(i) * q); }
  return solid(g, col);
}
export const both = (f) => [f(-1), f(1)];
export const oval = (l, w, n = 14, cx = 0, sq = 1) => Array.from({ length: n }, (_, i) => { const a = (i / n) * Math.PI * 2, s = Math.sin(a), k = Math.cos(a); return [cx + Math.sign(k) * Math.abs(k) ** sq * l, Math.sign(s) * Math.abs(s) ** sq * w]; });

// wheels: [[x, y, r]...] in order round the belt; the track is the band round their hull
export function track(wheels, z, w, { road, inner = '#57544c' } = {}) {
  const pts = [];
  for (const [x, y, r] of wheels) for (let a = 0; a < 14; a++) pts.push([x + Math.cos(a / 14 * 6.2832) * (r + 0.05), y + Math.sin(a / 14 * 6.2832) * (r + 0.05)]);
  pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]); // convex hull
  const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), half = (list) => { const h = []; for (const p of list) { while (h.length > 1 && cross(h[h.length - 2], h[h.length - 1], p) <= 0) h.pop(); h.push(p); } h.pop(); return h; };
  const loop = [...half(pts), ...half([...pts].reverse())], out = [];
  let len = 0; const seg = loop.map((p, i) => { const q = loop[(i + 1) % loop.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); const s = [p, q, len, l]; len += l; return s; });
  const N = Math.round(len / 0.24);
  for (let i = 0; i < N; i++) { // one plate a link, with its cleat
    const d = (i + 0.5) / N * len, s = seg.find((q) => d <= q[2] + q[3]) || seg[seg.length - 1], f = (d - s[2]) / s[3], x = s[0][0] + (s[1][0] - s[0][0]) * f, y = s[0][1] + (s[1][1] - s[0][1]) * f, a = Math.atan2(s[1][1] - s[0][1], s[1][0] - s[0][0]);
    out.push(solid(new THREE.BoxGeometry(len / N * 0.9, 0.05, w).rotateZ(a).translate(x, y, z), '#5b554b'), solid(new THREE.BoxGeometry(0.05, 0.04, w * 0.94).translate(0, -0.04, 0).rotateZ(a).translate(x, y, z), '#7b7468'));
  }
  for (const [x, y, r, kind = 'road'] of wheels) {
    const s = Math.sign(z), rubber = kind === 'road' && !road?.steel;
    out.push(tube('z', r, w * 0.8, x, y, z, rubber ? RUBBER : inner, r, 14), tube('z', r * 0.78, w * 0.86, x, y, z, PAINT, r * 0.78, 12), tube('z', r * 0.24, w * 0.98, x, y, z + s * 0.02, inner, r * 0.2, 7));
  }
  return out;
}
export const wheel = (x, y, r, z, w = 0.22) => [tube('z', r, w, x, y, z, RUBBER, r, 14), tube('z', r * 0.55, w * 1.12, x, y, z, PAINT, r * 0.55, 10), tube('z', r * 0.18, w * 1.3, x, y, z, STEEL, r * 0.18, 6)];
export function gun(l, r, x, y, z = 0, { brake = 0, sleeve = 0, tilt = 0 } = {}) {
  const g = [tube('x', r, l, l / 2, 0, 0, PAINT, r * 0.72, 9), tube('x', r * 0.55, 0.02, l + 0.005, 0, 0, DARK, r * 0.5, 8)];
  if (sleeve) g.push(tube('x', r * 1.5, sleeve, sleeve / 2, 0, 0, PAINT, r * 1.3, 9));
  if (brake) g.push(tube('x', r * 1.35, brake * 0.42, l - brake * 0.75, 0, 0, PAINT, r * 1.5, 9), tube('x', r * 1.45, brake * 0.36, l - brake * 0.15, 0, 0, PAINT, r * 1.2, 9));
  return g.map((q) => q.rotateZ(tilt).translate(x, y, z));
}
