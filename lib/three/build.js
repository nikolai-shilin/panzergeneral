// Small solid-modelling helpers. Everything returns non-indexed geometry with position, normal, color and paint, where
// paint is 1 on surfaces that take the vehicle's camouflage, 0 on rubber, wood, bare metal and cloth, and 4 on glass.
import * as THREE from 'three';
import { mergeGeometries, toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';

export const PAINT = null, STEEL = '#4a4844', RUBBER = '#2b2a28', WOOD = '#7a5c3a', DARK = '#1f1e1c', CANVAS = '#7b7253', GLASS = 'glass', LENS = 'lens';
const c = new THREE.Color();
export const lod = { far: false, hatches: [] }; // far: while true, parts are built plainer, with fewer sides and no small fittings; hatches: where the last model built has them
// for tools/blender/export.mjs only: every point gets the number of its solid and of the wheel or link it belongs to, whose places are listed here
const solids = { n: 0 }, finer = (n) => (tags.on ? Math.ceil(n * 1.4) : n); export const tags = { on: false, list: [] };
const tagged = (list, kind, at) => { if (tags.on) { tags.list.push({ kind: JSON.stringify(kind), at }); for (const g of [list].flat(9)) if (g) { const a = g.attributes.tag.array; for (let i = 0; i < a.length; i += 2) a[i] = tags.list.length; } } return list; };
// a place for a man (soldiers.js): the three corners say where his feet are, which way he looks and where up is
export const seat = (kind, M) => tagged([solid(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array([0, 0, 0, 1, 0, 0, 0, 1, 0]), 3)).applyMatrix4(M), '#ffffff')], { man: kind }, [0, 0, 0, 0]);
export const near = (f) => (lod.far ? null : f());
export function solid(g, col = PAINT, smooth = false) {
  let q = g.index ? g.toNonIndexed() : g;
  if (!smooth) q.computeVertexNormals();
  const n = q.attributes.position.count, C = new Float32Array(n * 3), P = new Float32Array(n).fill(col === GLASS || col === LENS ? 4 : col ? 0 : 1);
  c.set(col === GLASS ? '#1b2529' : col === LENS ? '#5f6766' : col || '#ffffff'); for (let i = 0; i < n; i++) C.set([c.r, c.g, c.b], i * 3);
  const o = new THREE.BufferGeometry();
  o.setAttribute('position', new THREE.BufferAttribute(Float32Array.from(q.attributes.position.array), 3)); o.setAttribute('normal', new THREE.BufferAttribute(Float32Array.from(q.attributes.normal.array), 3));
  o.setAttribute('color', new THREE.BufferAttribute(C, 3)); o.setAttribute('paint', new THREE.BufferAttribute(P, 1));
  if (tags.on) { const t = new Float32Array(n * 2); solids.n++; for (let i = 0; i < n; i++) t[i * 2 + 1] = solids.n; o.setAttribute('tag', new THREE.BufferAttribute(t, 2)); }
  return o;
}
// what a part does when the model is at work, worked out by the shader (models.js, MOVE). The fourth number says which kind:
// 0 nothing; 1 a wheel turning about its axle (x, y), radius z; 1.2 to 1.9 a front wheel, which steers as well (the rest of the
// number says how far out it stands); 2 and up a track link, going (x, y, z) to the next one's place, the rest of the number being
// their distance; -1 a barrel, running back along (x, y, z); -2 a propeller's blades, turning about the line along x through (y, z);
// -3 a point of a soldier or a horse, going (x, y, z) to where it is in the next step of a movement.
export const moves = (g) => { if (!g.attributes.move) g.setAttribute('move', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 4), 4)); return g.attributes.move.array; };
export const mark = (list, x, y, z, w) => { for (const g of [list].flat(9)) if (g) { const a = moves(g); for (let i = 0; i < a.length; i += 4) { a[i] = x; a[i + 1] = y; a[i + 2] = z; a[i + 3] = w; } } return list; };
export const still = (list) => mark(list, 0, 0, 0, 0);
// a wheel that has been laid flat or hung on a side as a spare does not turn
const spare = (g) => { const a = g.attributes.move?.array; if (!a || a[3] < 0.9 || a[3] > 1.9) return g; const P = g.attributes.position.array, l = a[2] * 1.2; for (let i = 0; i < P.length; i += 3) if (Math.hypot(P[i] - a[0], P[i + 1] - a[1]) > l) return still(g); return g; };
export const join = (list) => { const l = list.flat(9).filter(Boolean).map(spare); if (l.some((q) => q.attributes.move)) l.forEach(moves); if (tags.on) for (const q of l) if (!q.attributes.tag) q.setAttribute('tag', new THREE.BufferAttribute(new Float32Array(q.attributes.position.count * 2).fill(-1), 2)); const g = mergeGeometries(l); g.computeBoundingSphere(); return g; };
export const box = (w, h, d, x, y, z, col, rz = 0) => solid(new THREE.BoxGeometry(w, h, d).rotateZ(rz).translate(x, y, z), col);
// a cylinder along x, y or z, r2 at its far end
export function tube(axis, r, l, x, y, z, col, r2 = r, seg = 10) {
  const g = new THREE.CylinderGeometry(r2, r, l, lod.far ? Math.max(5, Math.ceil(seg * 0.6)) : finer(seg)); // smooth round the side, flat on the ends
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


// a cast shape: outlines [y, [[x, z]...]] of equal count, one above the other, with soft edges under the crease angle
export function cast(rings, crease = 0.9, col = PAINT) {
  const p = [], n = rings[0][1].length, at = (k, i) => { const [y, o] = rings[k], q = o[i % n]; return [q[0], y, q[1]]; };
  const up = shape(rings[0][1]).getPoints().reduce((a, q, i, l) => { const w = l[(i + 1) % l.length]; return a + q.x * w.y - w.x * q.y; }, 0) > 0, tri = (a, b, d) => p.push(...(up ? [a, d, b] : [a, b, d]).flat());
  for (let k = 0; k < rings.length - 1; k++) for (let i = 0; i < n; i++) { const a = at(k, i), b = at(k, i + 1), d = at(k + 1, i), e = at(k + 1, i + 1); tri(a, b, d); tri(b, e, d); }
  for (const [k, flip] of [[0, true], [rings.length - 1, false]]) { const m = [0, rings[k][0], 0]; for (const q of rings[k][1]) { m[0] += q[0] / n; m[2] += q[1] / n; } for (let i = 0; i < n; i++) flip ? tri(m, at(k, i + 1), at(k, i)) : tri(m, at(k, i), at(k, i + 1)); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(toCreasedNormals(g, crease), col, true);
}
// a body with soft corners, l by h by w: k near 1 is an egg, near 0.2 a box with its edges rounded. lump dents it, as cloth and bags are
export function pod(l, h, w, x, y, z, { k = 0.4, up = k, lump = 0, col = PAINT, seed = 1, seg = 16 } = {}) {
  const g = new THREE.SphereGeometry(1, lod.far ? 8 : (seg = finer(seg)), lod.far ? 5 : Math.ceil(seg * 0.62)), P = g.attributes.position, e = (v, q) => Math.sign(v) * Math.abs(v) ** q;
  for (let i = 0; i < P.count; i++) {
    let a = P.getX(i), b = P.getY(i), c2 = P.getZ(i); const f = Math.hypot(a, c2) || 1e-6, m = e(Math.min(1, f), up); a = e(a / f, k) * m; c2 = e(c2 / f, k) * m; b = e(b, up);
    const d = 1 + lump * (Math.sin(a * 5.1 + seed * 2.3 + c2 * 2.2) * 0.4 + Math.sin(c2 * 6.7 + seed * 5.1 - b * 3) * 0.35 + Math.sin(b * 7.3 + a * 3.1 + seed) * 0.25);
    P.setXYZ(i, x + a * l / 2 * d, y + b * h / 2 * d, z + c2 * w / 2 * d);
  }
  g.computeVertexNormals(); const N = g.attributes.normal, n = (lod.far ? 8 : seg) + 1; for (let i = 0; i < P.count; i += n) { const j = i + n - 1, v = [0, 1, 2].map((q) => N.array[i * 3 + q] + N.array[j * 3 + q]), L = Math.hypot(...v) || 1; for (const q of [i, j]) N.setXYZ(q, v[0] / L, v[1] / L, v[2] / L); }
  return solid(g, col, true);
}
export const cloth = (list) => { for (const g of [list].flat(9)) if (g) g.attributes.paint.array.fill(8); return list; }; // woven: the paint shader gives it folds
// give the vehicle's paint another shade
export const tint = (g, col) => { c.set(col); const C = g.attributes.color.array; for (let i = 0; i < C.length; i += 3) C.set([c.r, c.g, c.b], i); g.attributes.paint.array.fill(1); return g; };
// a skin stretched over cross sections: at(x) gives the right half as [[y, z]...], outside first; the left half is its mirror image
export function loft(X, at, { crease = 0.5, col = PAINT, front = false, back = false } = {}) {
  const p = [], tri = (a, b, d) => p.push(...a, ...b, ...d), S = X.map((x) => at(x).map(([y, z, dx = 0]) => [x + dx, y, z])), m = ([x, y, z]) => [x, y, -z], quad = (a, b, d, e) => { tri(a, b, d); tri(b, e, d); tri(m(a), m(d), m(b)); tri(m(b), m(d), m(e)); };
  for (let i = 0; i < S.length - 1; i++) for (let j = 0; j < S[i].length - 1; j++) quad(S[i][j], S[i][j + 1], S[i + 1][j], S[i + 1][j + 1]);
  for (const [on, q, f] of [[front, S[0], 1], [back, S[S.length - 1], -1]]) if (on) for (let j = 0; j < q.length - 1; j++) { const a = q[j], b = q[j + 1]; f > 0 ? (tri(a, m(b), b), tri(a, m(a), m(b))) : (tri(a, b, m(b)), tri(a, m(b), m(a))); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(toCreasedNormals(g, crease), col, true);
}
// an open box, tub or turret: walls t thick through the outlines, open at the top, with a floor inside at height y
export function tub(rings, t, y, col = PAINT, crease = 0.9) {
  const inner = rings.map(([h, o]) => { let cx = 0, cz = 0, L = 0, W = 0; for (const [x, z] of o) { cx += x / o.length; cz += z / o.length; } for (const [x, z] of o) { L = Math.max(L, Math.abs(x - cx)); W = Math.max(W, Math.abs(z - cz)); } return [h, o.map(([x, z]) => [cx + (x - cx) * (1 - t / L), cz + (z - cz) * (1 - t / W)])]; }).reverse();
  const deep = inner.filter(([h]) => h > y + 0.02), a = deep[deep.length - 1], b = inner[deep.length] || a, k = b === a ? 0 : (a[0] - y) / (a[0] - b[0]);
  return cast([...rings, ...deep, [y, a[1].map((p, i) => [p[0] + (b[1][i][0] - p[0]) * k, p[1] + (b[1][i][1] - p[1]) * k])]], crease, col);
}
// an outline with its corners rounded by r, a few points to each
export function round(pts, r, k = 3) {
  const out = [], n = pts.length;
  pts.forEach((p, i) => {
    const a = pts[(i + n - 1) % n], b = pts[(i + 1) % n], la = Math.hypot(a[0] - p[0], a[1] - p[1]), lb = Math.hypot(b[0] - p[0], b[1] - p[1]), ra = Math.min(r, la * 0.48) / la, rb = Math.min(r, lb * 0.48) / lb, A = [p[0] + (a[0] - p[0]) * ra, p[1] + (a[1] - p[1]) * ra], B = [p[0] + (b[0] - p[0]) * rb, p[1] + (b[1] - p[1]) * rb];
    for (let j = 0; j <= k; j++) { const t = j / k, u = 1 - t; out.push([u * u * A[0] + 2 * u * t * p[0] + t * t * B[0], u * u * A[1] + 2 * u * t * p[1] + t * t * B[1]]); }
  });
  return out;
}
export const grow = (pts, k, cx = 0, dx = 0) => pts.map(([x, z]) => [cx + (x - cx) * k + dx, z * k]);
// turned on a lathe about the z axis: [[radius, z]...] from the inside face to the outside, side s
export function turned(prof, x, y, z, s, col, seg = 20) {
  const g = new THREE.LatheGeometry(prof.map(([r, a]) => new THREE.Vector2(r, a)), lod.far ? 10 : finer(seg)).rotateX(Math.PI / 2); if (s < 0) g.rotateY(Math.PI);
  return solid(toCreasedNormals(g, 0.7), col, true).translate(x, y, z);
}
// a flat plate between corner points [x, y, z], t thick along its normal
export function plate(pts, t, col) {
  const v = pts.map((p) => new THREE.Vector3(...p)), n = new THREE.Vector3().crossVectors(v[1].clone().sub(v[0]), v[2].clone().sub(v[0])).normalize().multiplyScalar(t / 2), a = v.map((q) => q.clone().add(n)), b = v.map((q) => q.clone().sub(n)), p = [], tri = (...q) => q.forEach((w) => p.push(w.x, w.y, w.z)), N = v.length;
  for (let i = 1; i < N - 1; i++) { tri(a[0], a[i], a[i + 1]); tri(b[0], b[i + 1], b[i]); } for (let i = 0; i < N; i++) { const j = (i + 1) % N; tri(a[i], b[i], b[j]); tri(a[i], b[j], a[j]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return solid(g, col);
}
// a bar or cable through points
export const rope = (pts, r, col = STEEL, seg = 5) => solid(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, 'catmullrom', 0.3), Math.max(2, (pts.length - 1) * (lod.far ? 2 : 4)), r, lod.far ? 3 : seg, false), col, true);
export const bar = (a, b, r, col = PAINT, seg = 6) => { const A = new THREE.Vector3(...a), d = new THREE.Vector3(...b).sub(A), l = d.length(); return solid(new THREE.CylinderGeometry(r, r, l, seg).translate(0, l / 2, 0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize())).translate(...a), col, true); };
// a row of n bolt heads from a to b, standing out along d
export const bolts = (a, b, n, d, r = 0.022, col = PAINT) => near(() => Array.from({ length: n }, (_, i) => { const t = n > 1 ? i / (n - 1) : 0, g = new THREE.CylinderGeometry(r * 0.8, r, r * 1.1, 5).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(...d).normalize())); return solid(g.translate(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t), col); }));

// ---- running gear. A wheel is a tyre and a dished disc, with holes, ribs or bolts as the photographs show them.
export function road(x, y, r, z, w, { tyre = 0.16, holes = 0, bolt = 0, ribs = 0, hub = 0.3, dish = 0.35, steel = false, hole = 0.09, boltAt = 0.7, col = PAINT, seg = 20 } = {}) {
  const s = Math.sign(z), h = w / 2, R = r * (1 - tyre), H = r * hub, d = w * dish, out = [turned([[R * 0.98, -h], [r * 0.97, -h], [r, -h * 0.8], [r, h * 0.8], [r * 0.97, h], [R * 0.98, h], [R * 0.95, h * 0.6]], x, y, z, s, steel ? '#4d4840' : RUBBER, seg)];
  out.push(turned([[0.001, h * 1.12], [H * 0.6, h * 1.12], [H * 0.75, h * 0.95], [H, h * 0.8], [H * 1.15, h - d], [R * 0.86, h - d * 0.8], [R * 0.92, h * 0.96], [R, h * 0.96]].reverse(), x, y, z, s, col, seg), turned([[R, -h * 0.9], [0.001, -h * 0.9]], x, y, z, s, DARK, 10));
  const face = (a, q, g, off, c2) => solid(g.translate(q, 0, 0).rotateZ(a).translate(0, 0, off), c2, true);
  if (holes) for (let i = 0; i < holes; i++) out.push(face(i / holes * 6.2832, (R * 0.86 + H * 1.15) / 2, new THREE.CircleGeometry(r * hole, 9).scale(1.25, 1, 1), h - d * 0.86 + 0.006, '#22201d').rotateY(s < 0 ? Math.PI : 0).translate(x, y, z));
  if (ribs) for (let i = 0; i < ribs; i++) out.push(solid(new THREE.BoxGeometry(R * 0.86 - H * 1.02, r * 0.07, d * 1.1).translate((R * 0.86 + H * 1.02) / 2, 0, h - d * 0.75).rotateZ((i + 0.5) / ribs * 6.2832).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z), col));
  if (bolt && !lod.far) for (let i = 0; i < bolt; i++) out.push(solid(new THREE.CylinderGeometry(r * 0.032, r * 0.036, 0.03, 5).rotateX(Math.PI / 2).translate(r * boltAt, 0, boltAt > 0.6 ? h * 0.98 : h - d * 0.8).rotateZ(i / bolt * 6.2832).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z), col));
  return tagged(mark(out, x, y, r, 1), ['road', r, w, tyre, holes, bolt, ribs, hub, dish, steel, hole, boltAt, col, seg], [x, y, z, 0]);
}
export function sprocket(x, y, r, z, w, { teeth = 16, holes = 0, spokes = 0, col = PAINT, hub = 0.34 } = {}) {
  const s = Math.sign(z), out = [];
  for (const q of [-1, 1]) {
    const zz = z + q * w * 0.36; if (lod.far || !teeth) { out.push(tube('z', r * 0.93, 0.03, x, y, zz, col, r * 0.93, 18)); continue; }
    const pts = []; for (let i = 0; i < teeth; i++) for (const [t, d] of [[-0.3, 0.9], [-0.12, 1.12], [0.12, 1.12], [0.3, 0.9]]) { const a = (i + t) / teeth * 6.2832; pts.push(new THREE.Vector2(Math.cos(a) * r * d, Math.sin(a) * r * d)); }
    const disc = new THREE.Shape(pts), open = spokes || 0; // between the spokes the wheel is open
    for (let i = 0; i < open; i++) { const a = i / open * 6.2832, w2 = 3.1416 / open, hole = [[-0.72, 0.76], [0, 0.79], [0.72, 0.76], [0.5, hub + 0.1], [-0.5, hub + 0.1]].map(([t, d]) => new THREE.Vector2(Math.cos(a + t * w2) * r * d, Math.sin(a + t * w2) * r * d)); disc.holes.push(new THREE.Path(hole.reverse())); }
    out.push(solid(new THREE.ExtrudeGeometry(disc, { depth: 0.034, bevelEnabled: false }).translate(x, y, zz - 0.017), col), q === s && !spokes && tube('z', r * 0.74, 0.02, x, y, zz + s * 0.024, col, r * 0.7, 16));
  }
  const f = z + s * (w * 0.36 + 0.017);
  for (let i = 0; i < holes; i++) out.push(solid(new THREE.CircleGeometry(r * 0.13, 8).translate(r * 0.62, 0, 0).rotateZ(i / holes * 6.2832).rotateY(s < 0 ? Math.PI : 0).translate(x, y, f + s * 0.002), '#1d1b19'));
  for (let i = 0; i < (lod.far ? 0 : spokes); i++) out.push(solid(new THREE.BoxGeometry(r * 0.42, r * 0.05, 0.03).translate(r * 0.58, 0, 0).rotateZ((i + 0.5) / spokes * 6.2832).translate(x, y, f + s * 0.012), col));
  out.push(tube('z', r * hub, w * 0.94, x, y, z + s * 0.02, col, r * hub, 12), tube('z', r * hub * 0.6, 0.05, x, y, z + s * (w * 0.47 + 0.04), col, r * hub * 0.45, 10)); if (!lod.far) for (let i = 0; i < 8; i++) out.push(solid(new THREE.CylinderGeometry(0.014, 0.016, 0.025, 5).rotateX(Math.PI / 2).translate(r * hub * 0.8, 0, 0).rotateZ(i / 8 * 6.2832).translate(x, y, z + s * (w * 0.49 + 0.02)), col));
  return tagged(mark(out.filter(Boolean), x, y, r, 1), ['sprocket', r, w, teeth, holes, spokes, col, hub], [x, y, z, 0]);
}
// the belt round circles [[x, y, r]...]; sag lets the top run hang in so many spans between its rollers
export function belt(circles, z, w, { pitch = 0.17, sag = 0.03, spans = 1, kind = 'steel', gap = 0.045 } = {}) {
  const pts = []; for (const [x, y, r] of circles) for (let a = 0; a < 24; a++) pts.push([x + Math.cos(a / 24 * 6.2832) * (r + gap), y + Math.sin(a / 24 * 6.2832) * (r + gap)]);
  pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]); const cross = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), half = (list) => { const h = []; for (const p of list) { while (h.length > 1 && cross(h[h.length - 2], h[h.length - 1], p) <= 0) h.pop(); h.push(p); } h.pop(); return h; };
  const loop = [...half(pts), ...half([...pts].reverse())], fine = [], xs = circles.map((q) => q[0]), x0 = Math.min(...xs), x1 = Math.max(...xs), mid = circles.reduce((a, q) => a + q[1], 0) / circles.length;
  loop.forEach((p, i) => { const q = loop[(i + 1) % loop.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]), n = Math.max(1, Math.round(l / 0.12)); for (let k = 0; k < n; k++) { let x = p[0] + (q[0] - p[0]) * k / n, y = p[1] + (q[1] - p[1]) * k / n; if (y > mid + 0.08 && x > x0 && x < x1) y -= Math.abs(Math.sin((x - x0) / (x1 - x0) * Math.PI * spans)) * sag; fine.push([x, y]); } });
  let len = 0; const seg = fine.map((p, i) => { const q = fine[(i + 1) % fine.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]), s = [p, q, len, l]; len += l; return s; }), N = Math.round(len / (lod.far ? pitch * 2 : pitch)), P = len / N, out = [];
  const spot = Array.from({ length: N }, (_, i) => { const d = (i + 0.5) * P, [p, q, l0, l] = seg.find((e) => d <= e[2] + e[3]) || seg[seg.length - 1], f = (d - l0) / l; return [p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, Math.atan2(q[1] - p[1], q[0] - p[0])]; });
  for (let i = 0; i < N; i++) {
    const [x, y, a] = spot[i], [x2, y2, a2] = spot[(i + 1) % N], c1 = Math.cos(a), s1 = Math.sin(a), c2 = Math.cos(a2), s2 = Math.sin(a2), A = i % 2 ? '#423c35' : '#443e36';
    const put = (g, col) => { const o = solid(g.rotateZ(a).translate(x, y, z), col), Q = o.attributes.position.array, m = moves(o); for (let k = 0, e = 0; k < Q.length; k += 3, e += 4) { const u = Q[k] - x, v = Q[k + 1] - y, X = u * c1 + v * s1, Y = v * c1 - u * s1; m[e] = x2 + X * c2 - Y * s2 - Q[k]; m[e + 1] = y2 + X * s2 + Y * c2 - Q[k + 1]; m[e + 3] = 2 + P; } out.push(o); if (tags.on) link.push(o); }, link = [], shut = () => tagged(link, ['link', w, kind, P], [x, y, z, a, (i + 1) % N - i]);
    if (lod.far) { put(new THREE.BoxGeometry(P * 0.86, 0.045, w), kind === 'rubber' ? '#2c2926' : A); continue; }
    if (kind === 'rubber') { // rubber blocks with a chevron, held at both ends by steel connectors
      put(new THREE.BoxGeometry(P * 0.9, 0.055, w * 0.88), '#2a2724'); for (const e of [-1, 1]) put(new THREE.BoxGeometry(P * 0.24, 0.03, w * 0.46).rotateY(e * 0.42).translate(0, -0.04, e * w * 0.21), '#24211f'), put(new THREE.BoxGeometry(P * 0.62, 0.075, 0.06).translate(P / 2, 0, e * w * 0.47), '#5d574d'); put(new THREE.BoxGeometry(P * 0.4, 0.09, 0.03).translate(P / 2, 0.06, 0), '#4b463e');
    } else { // cast links: a plate, two pads with a worn cleat each, knuckles that mesh with the next link, a guide horn
      put(new THREE.BoxGeometry(P * 0.74, 0.03, w), A); for (const e of [-1, 1]) { put(new THREE.BoxGeometry(P * 0.5, 0.028, w * 0.42).translate(0, -0.026, e * w * 0.25), '#3d3831'); put(new THREE.BoxGeometry(P * 0.15, 0.03, w * 0.46).translate(-P * 0.12, -0.045, e * w * 0.25), '#77706a'); }
      const K = pitch < 0.16 ? 3 : 5; for (let k = 0; k < K; k++) put(new THREE.BoxGeometry(P * 0.3, 0.042, w * 0.65 / K).translate((k % 2 ? 0.42 : -0.42) * P, 0, (k - (K - 1) / 2) * w * 1.02 / K), '#48423a'); put(new THREE.BoxGeometry(P * 0.42, 0.08, 0.045).translate(0, 0.05, 0), A);
    }
    shut();
  }
  return out;
}
export const tyre = (x, y, r, z, w = 0.24, { hub = 0.52, lugs = 0, col = PAINT, holes = 6 } = {}) => { // a pneumatic tyre on a pressed disc
  const s = Math.sign(z) || 1, h = w / 2, R = r * hub, out = [turned([[R, -h * 0.7], [r * 0.82, -h], [r * 0.95, -h * 0.85], [r, -h * 0.5], [r, h * 0.5], [r * 0.95, h * 0.85], [r * 0.82, h], [R, h * 0.7]], x, y, z, s, RUBBER, 22), turned([[R, h * 0.72], [R * 0.93, h * 0.75], [R * 0.86, h * 0.35], [R * 0.5, h * 0.55], [R * 0.36, h * 0.6], [R * 0.34, h * 1.0], [R * 0.2, h * 1.1], [0.001, h * 1.1]], x, y, z, s, col, 18), turned([[R, -h * 0.6], [0.001, -h * 0.4]], x, y, z, s, DARK, 10)];
  if (!lod.far) { for (let i = 0; i < holes; i++) out.push(solid(new THREE.CircleGeometry(R * 0.12, 7).translate(R * 0.68, 0, h * 0.5).rotateZ(i / holes * 6.2832).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z), '#1d1b19')); const n = lugs || 32; for (let i = 0; i < n; i++) for (const q of [-1, 1]) out.push(solid(new THREE.BoxGeometry(0.016 + r * 0.04, 0.012, h * 0.94).rotateY(q * 0.35).translate(0, r + 0.004, q * h * 0.42).rotateZ((i + (q > 0 ? 0.5 : 0)) / n * 6.2832).translate(x, y, z), '#242321')); }
  return tagged(mark(out, x, y, r, x > 0.9 ? 1.2 + 0.25 * Math.abs(z) : 1), ['tyre', r, w, hub, lugs, col, holes], [x, y, z, 0]);
};

// ---- guns: steps [[from, to, radius]...] along the barrel, then a muzzle brake of baffles if it has one
export function barrel(steps, x, y, z = 0, { brake, tilt = 0, bore = 0.6, col = PAINT } = {}) {
  const g = steps.map(([a, b, r, r2 = r]) => tube('x', r, b - a, (a + b) / 2, 0, 0, col, r2, 14)), l = steps[steps.length - 1][1], r = steps[steps.length - 1][3] ?? steps[steps.length - 1][2]; let end = l, R = r;
  if (brake) { const [L, k, n = 2] = brake; R = r * k; for (let i = 0; i < n; i++) { const a = l + L * i / n; g.push(tube('x', r * 1.05, L / n, a + L / n / 2, 0, 0, DARK, r * 1.05, 10), tube('x', R * (i ? 1 : 0.96), L / n * 0.55, a + L / n * 0.32, 0, 0, col, R * 1.02, 14), box(L / n, R * 0.5, R * 0.9, a + L / n / 2, R * 0.72, 0, col), box(L / n, R * 0.5, R * 0.9, a + L / n / 2, -R * 0.72, 0, col)); } end = l + L; g.push(tube('x', R, L * 0.12, end - L * 0.06, 0, 0, col, R * 0.96, 14)); }
  g.push(tube('x', r * bore * 1.2, 0.012, end + 0.004, 0, 0, '#0f0e0d', r * bore * 1.2, 10));
  return mark(g.map((q) => q.rotateZ(tilt).translate(x, y, z)), -Math.cos(tilt), -Math.sin(tilt), 0, -1);
}

// ---- markings, laid just clear of the plate. Side s, leaning back by lean.
export const worn = (g) => { g.attributes.paint.array.fill(0.5); return g; }; // half paint: a marking, which fades and flakes and lets the coat under it through
const stick = (g, x, y, z, s, lean, col) => worn(solid(g.rotateX(-lean).rotateY(s < 0 ? Math.PI : 0).translate(x, y, z), col));
const starShape = (r, k = 0.382) => new THREE.Shape(Array.from({ length: 10 }, (_, i) => { const a = i / 10 * 6.2832 + Math.PI / 2, q = i % 2 ? r * k : r; return new THREE.Vector2(Math.cos(a) * q, Math.sin(a) * q); }));
export const star = (r, x, y, z, s, lean = 0, col = '#dfddd0', ring = false) => [stick(new THREE.ShapeGeometry(starShape(r)), x, y, z, s, lean, col), ring && stick(new THREE.RingGeometry(r * 1.08, r * 1.22, 28), x, y, z, s, lean, col)];
export const flat = (g, x, y, z, yaw = 0) => g.rotateX(-Math.PI / 2).rotateY(yaw).translate(x, y, z); // on a top face
export const starTop = (r, x, y, z, yaw = 0, col = '#dfddd0', ring = false) => [worn(solid(flat(new THREE.ShapeGeometry(starShape(r)), x, y, z, yaw - Math.PI / 2), col)), ring && worn(solid(flat(new THREE.RingGeometry(r * 1.08, r * 1.22, 28), x, y, z), col))];
let plain = false;
export const unmarked = (build) => () => { plain = true; try { return build(); } finally { plain = false; } }; // a captured or bought tank, without the crosses
export function cross(l, x, y, z, s, lean = 0) { // black cross with white angles, l from middle to tip
  if (plain) return [];
  const w = l * 0.3, e = l * 0.13, out = []; for (let i = 0; i < 4; i++) for (const q of [-1, 1]) out.push(stick(new THREE.PlaneGeometry(l - w, e).translate((l + w) / 2, q * (w + e / 2), 0).rotateZ(i * Math.PI / 2), x, y, z, s, lean, '#dedbd0'));
  out.push(stick(new THREE.PlaneGeometry(l * 2, w * 2), x, y, z, s, lean, '#1b1b1a'), stick(new THREE.PlaneGeometry(w * 2, l * 2), x, y, z, s, lean, '#1b1b1a')); return out;
}
// figures as a stencil or brush leaves them: strokes through points in a box 1 wide and 2 high
const arc = (cx, cy, rx, ry, a, b, n = 7) => Array.from({ length: n + 1 }, (_, i) => { const t = (a + (b - a) * i / n) * Math.PI / 180; return [cx + Math.cos(t) * rx, cy + Math.sin(t) * ry]; });
const FIGURE = {
  0: [arc(0, 0, 0.5, 1, 0, 360, 16)], 1: [[[-0.25, 0.62], [0.08, 1], [0.08, -1]]], 2: [[...arc(0, 0.5, 0.48, 0.5, 170, -35, 8), [-0.5, -1], [0.52, -1]]], 3: [[...arc(-0.02, 0.5, 0.46, 0.5, 150, -80, 8), ...arc(-0.02, -0.48, 0.5, 0.52, 80, -150, 9)]], 4: [[[0.22, -1], [0.22, 1], [-0.52, -0.42], [0.54, -0.42]]],
  5: [[[0.44, 1], [-0.36, 1], [-0.44, 0.12], ...arc(-0.02, -0.38, 0.5, 0.62, 115, -145, 10)]], 6: [[[0.32, 0.95], ...arc(0.05, 0.1, 0.55, 0.85, 110, 190, 5), ...arc(0, -0.45, 0.5, 0.55, 180, -180, 14)]], 7: [[[-0.5, 1], [0.5, 1], [-0.12, -1]]], 8: [arc(0, 0.5, 0.42, 0.5, 0, 360, 14), arc(0, -0.48, 0.5, 0.52, 0, 360, 14)], 9: [[...arc(0, 0.45, 0.5, 0.55, 0, 360, 14), ...arc(-0.05, -0.1, 0.55, 0.85, 10, -70, 5)]],
};
export function digits(text, h, x, y, z, s, lean = 0, col = '#dcd9cb') {
  // a tactical number comes in four versions, and the paint shows one of them, so that vehicles of a unit differ (dress.js)
  if (!lod.far && /^\d{2,3}$/.test(text)) return [0, 1, 2, 3].map((i) => { const n = +text, g = lettering(n % 10 + i > 9 ? n - i : n + i, h, x, y, z, s, lean, col); for (const q of g) q.attributes.paint.array.fill(16 * (i + 1) + 0.5); return g; }).flat();
  return lettering(text, h, x, y, z, s, lean, col);
}
function lettering(text, h, x, y, z, s, lean, col) {
  const w = h * 0.5, t = h * 0.075, step = w * 1.5, p = [], word = String(text);
  [...word].forEach((q, i) => { const o = (i - (word.length - 1) / 2) * step; for (const line of FIGURE[q] || []) for (let k = 0; k < line.length - 1; k++) {
    const a = [o + line[k][0] * w, line[k][1] * h / 2], b = [o + line[k + 1][0] * w, line[k + 1][1] * h / 2], l = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / l * t, (b[1] - a[1]) / l * t], e = 0.45, A = [a[0] - u[0] * e, a[1] - u[1] * e], B = [b[0] + u[0] * e, b[1] + u[1] * e];
    p.push(A[0] + u[1], A[1] - u[0], 0, B[0] + u[1], B[1] - u[0], 0, B[0] - u[1], B[1] + u[0], 0, A[0] + u[1], A[1] - u[0], 0, B[0] - u[1], B[1] + u[0], 0, A[0] - u[1], A[1] + u[0], 0); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); return [stick(g, x, y, z, s, lean, col)];
}
