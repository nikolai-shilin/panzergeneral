// Fittings that many vehicles share: hatches, lamps, tools, tow cables, spare track, stowage.
import * as THREE from 'three';
import { solid, box, tube, rope, bar, bolts, near, both, PAINT, STEEL, WOOD, DARK, CANVAS, LENS } from './build.js';

export const at = (list, f) => list.flat(9).filter(Boolean).map(f); // move or turn a group of parts
export const place = (list, x, y, z, { yaw = 0, tilt = 0, roll = 0 } = {}) => at([list], (g) => g.rotateX(roll).rotateZ(tilt).rotateY(yaw).translate(x, y, z));
export const mg = (x, y, z, l = 0.6, r = 0.02) => [tube('x', r, l, x + l / 2, y, z, DARK, r * 0.9, 7), tube('x', r * 1.7, l * 0.35, x + l * 0.2, y, z, DARK, r * 1.6, 7)];
export const browning = (x, y, z, post = 0.4) => [tube('y', 0.03, post, x, y - post / 2, z, STEEL, 0.03, 6), box(0.6, 0.15, 0.1, x - 0.05, y + 0.06, z, '#33322f'), tube('x', 0.032, 0.45, x + 0.45, y + 0.07, z, '#33322f', 0.032, 7), tube('x', 0.017, 0.65, x + 0.98, y + 0.07, z, DARK, 0.017, 6), box(0.3, 0.2, 0.15, x, y + 0.05, z + 0.14, '#47452f'), box(0.06, 0.16, 0.14, x - 0.4, y + 0.04, z, DARK)];
export const hatch = (x, y, z, r = 0.27) => [tube('y', r * 1.12, 0.035, x, y + 0.015, z, PAINT, r * 1.1, 18), tube('y', r, 0.05, x, y + 0.045, z, PAINT, r * 0.92, 18), near(() => [box(0.1, 0.05, 0.2, x - r, y + 0.05, z), bar([x + r * 0.2, y + 0.11, z - 0.07], [x + r * 0.2, y + 0.11, z + 0.07], 0.012, STEEL)])];
export const scope = (x, y, z, yaw = 0) => place([box(0.12, 0.1, 0.2, 0, 0.05, 0), box(0.01, 0.05, 0.15, 0.062, 0.065, 0, '#20282c')], x, y, z, { yaw });
export const lamp = (x, y, z, r = 0.09, glass = LENS) => [tube('x', r * 0.55, r * 1.4, x - r * 0.4, y, z, PAINT, r, 12), tube('x', r * 0.9, 0.012, x + r * 0.32, y, z, glass, r * 0.86, 12), tube('y', 0.015, r * 1.2, x - r * 0.3, y - r * 1.1, z, PAINT, 0.015, 5)];
export const guard = (x, y, z, r = 0.16) => near(() => [-1, 1].map((s) => rope([[x - r, y - r, z + s * r * 0.5], [x + r * 0.7, y - r * 0.2, z + s * r * 0.5], [x + r * 0.7, y + r * 0.7, z + s * r * 0.5], [x - r, y + r * 0.8, z + s * r * 0.5]], 0.012, PAINT, 4)));
export const shovel = (x, y, z, l = 1.1) => [tube('x', 0.02, l * 0.75, x - l * 0.12, y, z, WOOD, 0.02, 6), box(l * 0.24, 0.02, 0.2, x + l * 0.38, y, z, STEEL)];
export const axe = (x, y, z, l = 0.9) => [tube('x', 0.018, l, x, y, z, WOOD, 0.018, 6), box(0.07, 0.03, 0.22, x + l * 0.44, y, z + 0.05, STEEL)];
export const cable = (pts, r = 0.02) => near(() => rope(pts, r, '#5e5a50', 5));
export const hook = (x, y, z, d = 1) => near(() => [box(0.12, 0.16, 0.05, x, y, z - 0.05), box(0.12, 0.16, 0.05, x, y, z + 0.05), solid(new THREE.TorusGeometry(0.07, 0.022, 5, 10).rotateX(Math.PI / 2).translate(x + d * 0.09, y - 0.02, z), STEEL, true)]);
export const slats = (x0, x1, y, z, w, n, h = 0.03) => near(() => Array.from({ length: n }, (_, i) => box(0.035, h, w, x0 + (x1 - x0) * (i + 0.5) / n, y + h / 2, z, PAINT, 0.5)));
export const grille = (x, y, z, l, w, n = 8) => [box(l, 0.02, w, x, y + 0.01, z, '#211f1c'), box(l + 0.08, 0.05, 0.05, x, y + 0.02, z - w / 2), box(l + 0.08, 0.05, 0.05, x, y + 0.02, z + w / 2), slats(x - l / 2, x + l / 2, y, z, w, n)];
// spare track links in a row: along axis 'z' on a front plate, 'x' on a side
export const links = (x, y, z, n, w, { axis = 'z', tilt = 0, step = 0.15 } = {}) => Array.from({ length: n }, (_, i) => { const d = (i - (n - 1) / 2) * step; return [box(0.045, w, step * 0.86, 0, 0, 0, '#5a5248'), box(0.05, w * 0.92, 0.03, 0.03, 0, 0, '#777064'), near(() => box(0.06, w * 0.18, 0.05, 0.05, 0, 0.03, '#4d463d'))].flat(2).filter(Boolean).map((g) => { g.translate(0, 0, d).rotateZ(tilt); if (axis === 'x') g.rotateY(z > 0 ? -Math.PI / 2 : Math.PI / 2); return g.translate(x, y, z); }); });
export const roll = (x, y, z, l, r = 0.13, axis = 'z', col = CANVAS) => [tube(axis, r, l, x, y, z, col, r * 0.94, 9), near(() => [-0.3, 0.3].map((k) => tube(axis, r * 1.06, 0.03, x + (axis === 'x' ? k * l : 0), y, z + (axis === 'z' ? k * l : 0), '#4d4430', r * 1.05, 9)))];
export const can = (x, y, z, col = PAINT, yaw = 0) => place([box(0.17, 0.44, 0.34, 0, 0.22, 0, col), near(() => [-1, 1].map((s) => [box(0.012, 0.03, 0.4, s * 0.088, 0.22, 0, col).rotateX(0).translate(0, 0, 0), box(0.012, 0.34, 0.03, s * 0.088, 0.22, 0, col)])), tube('z', 0.018, 0.2, 0, 0.47, -0.02, col, 0.018, 5), tube('y', 0.03, 0.04, 0, 0.45, 0.13, col, 0.03, 6)], x, y, z, { yaw });
export const crate = (x, y, z, w = 0.55, h = 0.3, d = 0.32, col = '#7c6c46') => [box(w, h, d, x, y + h / 2, z, col), near(() => both((s) => box(0.05, h + 0.02, d + 0.025, x + s * w * 0.32, y + h / 2, z, '#695a39')))];
export const drum = (x, y, z, l, r) => [tube('x', r, l, x, y, z, PAINT, r, 18), near(() => [[-0.5, 0], [0.5, 0]].map(([k]) => tube('x', r * 0.86, 0.03, x + k * l, y, z, PAINT, r * 0.8, 14))), both((s) => tube('x', r * 1.03, 0.045, x + s * l * 0.28, y, z, STEEL, r * 1.03, 18)), near(() => tube('y', 0.035, 0.05, x + l * 0.35, y + r, z, PAINT, 0.03, 7))];
export const aerial = (x, y, z, h = 2) => [tube('y', 0.03, 0.14, x, y + 0.07, z, DARK, 0.02, 6), near(() => tube('y', 0.008, h, x, y + h / 2, z, DARK, 0.004, 4))];
export const rail = (pts, r = 0.014) => near(() => rope(pts, r, PAINT, 4));
export const pintle = bolts;
