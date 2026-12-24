// The vehicles, guns, aircraft and ships, built from published dimensions in metres. x forward, y up, z right, ground at 0.
// Each entry gives { body, turret?, pivot?, muzzle }: turret geometry turns about pivot; muzzle is where the shot leaves.
import * as THREE from 'three';
import { solid, join, box, tube, hull, block, both, oval, track, wheel, gun, PAINT, STEEL, RUBBER, WOOD, DARK, CANVAS } from './build.js';

const roads = (n, x0, x1, r, y = r + 0.06) => Array.from({ length: n }, (_, i) => [x0 + (x1 - x0) * i / (n - 1), y, r]);
const mg = (x, y, z, l = 0.6) => [tube('x', 0.035, l, x + l / 2, y, z, DARK, 0.03, 6), box(0.3, 0.1, 0.09, x - 0.05, y, z, DARK)];
const hatch = (x, y, z, r = 0.28) => [tube('y', r, 0.06, x, y, z, PAINT, r * 0.94, 12), box(0.05, 0.05, r, x - r * 0.9, y + 0.03, z)];
const tools = (x, y, z, l = 1.3) => [tube('x', 0.03, l, x, y, z, WOOD, 0.03, 5), box(0.26, 0.03, 0.18, x + l / 2, y, z, STEEL)];
const drum = (x, y, z, l = 0.9, r = 0.22) => [tube('x', r, l, x, y, z, PAINT, r, 12), box(0.04, 0.02, 0.46, x - 0.2, y + 0.2, z, STEEL), box(0.04, 0.02, 0.46, x + 0.2, y + 0.2, z, STEEL)];
const lamp = (x, y, z) => [tube('x', 0.09, 0.1, x, y, z, PAINT, 0.1, 8), tube('x', 0.075, 0.02, x + 0.06, y, z, '#d8d6c4', 0.075, 8)];

function t34() {
  const h = [track([[2.45, 0.72, 0.3, 'idler'], ...roads(5, 1.75, -1.75, 0.41), [-2.5, 0.62, 0.32, 'drive']], -1.25, 0.5), track([[2.45, 0.72, 0.3, 'idler'], ...roads(5, 1.75, -1.75, 0.41), [-2.5, 0.62, 0.32, 'drive']], 1.25, 0.5),
    hull([[2.75, 0.85], [2.3, 0.42], [-2.4, 0.42], [-2.95, 0.95], [-2.5, 1.0]], 0.95), hull([[3.0, 0.98], [1.55, 1.62], [-1.9, 1.62], [-3.0, 1.0]], (y) => 1.5 - (y - 0.98) * 0.72),
    both((s) => box(5.9, 0.04, 0.52, 0, 1.03, s * 1.26)), box(0.75, 0.05, 0.62, 2.12, 1.42, 0.45, PAINT, -0.42), tube('x', 0.14, 0.16, 2.25, 1.38, -0.55, PAINT, 0.12), mg(2.3, 1.36, -0.55, 0.35),
    box(1.3, 0.05, 1.3, -1.75, 1.65, 0), [-1.4, -1.6, -1.8, -2.0, -2.2].map((x) => box(0.05, 0.05, 1.2, x, 1.69, 0, STEEL)), both((s) => tube('x', 0.13, 0.35, -2.95, 1.2, s * 0.55, STEEL, 0.13)), drum(-1.6, 1.33, 1.3), drum(-1.6, 1.33, -1.3), drum(-0.5, 1.33, 1.3), tools(0.7, 1.1, -1.42), box(0.9, 0.18, 0.3, 0.9, 1.15, 1.32), lamp(2.5, 1.35, -0.95)];
  const T = [block([[1.0, 0.35], [0.85, 0.62], [0, 0.85], [-0.75, 0.75], [-1.05, 0.45], [-1.05, -0.45], [-0.75, -0.75], [0, -0.85], [0.85, -0.62], [1.0, -0.35]], 0, 0.62, 0.78, -0.1), tube('x', 0.3, 0.5, 1.0, 0.3, 0, PAINT, 0.2, 10), hatch(-0.1, 0.66, 0.28), hatch(-0.1, 0.66, -0.28), gun(2.6, 0.075, 1.1, 0.32), both((s) => box(0.7, 0.03, 0.03, -0.3, 0.34, s * 0.86, STEEL))];
  return { body: join(h), turret: join(T), pivot: [0.45, 1.62, 0], muzzle: [3.75, 0.32, 0] };
}
function t70() {
  const w = [[1.75, 0.55, 0.26, 'drive'], ...roads(5, 1.25, -1.25, 0.28), [-1.8, 0.4, 0.26, 'idler']];
  return { body: join([track(w, -1.02, 0.3), track(w, 1.02, 0.3), hull([[2.0, 0.6], [1.7, 0.35], [-1.9, 0.35], [-2.1, 0.8]], 0.85), hull([[2.1, 0.72], [1.35, 1.12], [-1.7, 1.12], [-2.1, 0.75]], (y) => 1.18 - (y - 0.72) * 0.3), box(0.6, 0.05, 0.5, 1.6, 1.02, -0.35, PAINT, -0.45), box(0.9, 0.05, 0.9, -1.1, 1.15, 0.1), tools(0.4, 0.95, -1.15, 1), lamp(1.8, 0.98, -0.8)]),
    turret: join([block([[0.65, 0.3], [0.2, 0.62], [-0.6, 0.5], [-0.7, 0], [-0.6, -0.5], [0.2, -0.62], [0.65, -0.3]], 0, 0.5, 0.72), tube('x', 0.17, 0.3, 0.62, 0.22, 0, PAINT, 0.12), gun(1.35, 0.045, 0.65, 0.22), hatch(-0.1, 0.53, 0)]), pivot: [0, 1.12, -0.2], muzzle: [2, 0.22, 0] };
}
function pz4() {
  const w = [[2.45, 0.68, 0.34, 'drive'], ...roads(8, 1.85, -1.75, 0.235), [-2.5, 0.6, 0.28, 'idler']];
  const skirt = both((s) => [-2.1, -1.05, 0, 1.05, 2.1].map((x) => box(1.02, 0.78, 0.02, x, 1.08, s * 1.62)));
  return { body: join([track(w, -1.25, 0.4), track(w, 1.25, 0.4), hull([[2.75, 0.8], [2.35, 0.4], [-2.6, 0.4], [-2.85, 1.0], [2.5, 1.0]], 1.02), hull([[2.85, 0.95], [2.6, 1.12], [1.6, 1.2], [1.5, 1.68], [-1.2, 1.68], [-2.75, 1.5], [-2.85, 0.95]], 1.42), both((s) => box(5.7, 0.04, 0.45, 0, 1.06, s * 1.28)), skirt, tube('x', 0.16, 0.1, 1.56, 1.45, 0.62), mg(1.6, 1.45, 0.62, 0.3), box(0.05, 0.14, 0.42, 1.55, 1.5, -0.6, DARK), tube('z', 0.2, 1.7, -2.95, 0.95, 0, STEEL), box(1.2, 0.05, 1.1, -2.0, 1.64, 0), tools(-0.3, 1.14, -1.4), lamp(2.4, 1.2, -1.2), box(0.5, 0.12, 0.42, 2.45, 1.15, 0, '#5b554b')]),
    turret: join([block([[0.95, 0.55], [0.35, 0.95], [-0.8, 0.8], [-1.1, 0.55], [-1.1, -0.55], [-0.8, -0.8], [0.35, -0.95], [0.95, -0.55]], 0, 0.58, 0.8), box(0.6, 0.42, 1.3, -1.4, 0.3, 0), both((s) => [box(1.9, 0.62, 0.02, -0.35, 0.28, s * 1.22), box(0.05, 0.05, 0.35, -0.2, 0.3, s * 1.05)]), box(0.02, 0.62, 1.9, -1.85, 0.28, 0), tube('y', 0.33, 0.28, -0.6, 0.7, 0, PAINT, 0.3, 14), hatch(-0.6, 0.86, 0, 0.25), box(0.3, 0.36, 0.7, 0.95, 0.28, 0), gun(3.1, 0.07, 1.0, 0.28, 0, { brake: 0.42, sleeve: 0.5 })]), pivot: [0.15, 1.68, 0], muzzle: [4.1, 0.28, 0] };
}
function tiger() {
  const w = [[2.65, 0.82, 0.42, 'drive'], ...roads(8, 1.95, -1.95, 0.4), [-2.65, 0.65, 0.34, 'idler']];
  return { body: join([track(w, -1.42, 0.72), track(w, 1.42, 0.72), hull([[2.95, 0.85], [2.5, 0.45], [-3.0, 0.45], [-3.05, 1.2], [2.6, 1.2]], 0.95), hull([[2.95, 1.05], [2.6, 1.25], [1.95, 1.3], [1.85, 1.8], [-3.0, 1.8], [-3.1, 1.05]], 1.78), box(0.06, 0.15, 0.5, 1.92, 1.6, -0.75, DARK), tube('x', 0.17, 0.12, 1.92, 1.55, 0.8), mg(1.98, 1.55, 0.8, 0.3), both((s) => [tube('y', 0.19, 0.95, -3.2, 1.35, s * 0.55, PAINT, 0.19, 12), box(1.05, 0.06, 0.95, -2.2, 1.83, s * 1.0)]), box(1.1, 0.06, 1.1, -2.2, 1.83, 0), tools(0.4, 1.84, -1.4, 1.8), tools(0.2, 1.84, 1.35, 1.6), lamp(1.7, 1.9, 0)]),
    turret: join([block([[1.05, 0.75], [0.6, 1.02], [-0.7, 1.02], [-1.2, 0.7], [-1.35, 0], [-1.2, -0.7], [-0.7, -1.02], [0.6, -1.02], [1.05, -0.75]], 0, 0.8, 0.98), box(0.28, 0.72, 1.75, 1.15, 0.4, 0), tube('y', 0.4, 0.3, -0.55, 0.92, -0.45, PAINT, 0.38, 14), hatch(-0.55, 1.1, -0.45, 0.32), hatch(-0.05, 0.84, 0.5, 0.28), box(0.55, 0.45, 1.2, -1.6, 0.42, 0), both((s) => [0, 1, 2].map((i) => tube('y', 0.06, 0.25, 0.65 + i * 0.12, 0.7, s * 1.02, PAINT, 0.06, 6))), gun(4.1, 0.095, 1.25, 0.4, 0, { brake: 0.55, sleeve: 0.9 })]), pivot: [0.1, 1.8, 0], muzzle: [5.4, 0.4, 0] };
}
function panther() {
  const w = [[2.75, 0.85, 0.4, 'drive'], ...roads(8, 2.05, -2.0, 0.42), [-2.75, 0.7, 0.33, 'idler']];
  return { body: join([track(w, -1.38, 0.62), track(w, 1.38, 0.62), hull([[2.9, 0.9], [2.4, 0.5], [-2.9, 0.5], [-3.2, 1.2], [2.6, 1.2]], 0.95), hull([[3.25, 1.05], [1.9, 1.88], [-2.8, 1.88], [-3.3, 1.05]], (y) => 1.68 - (y - 1.05) * 0.55), both((s) => [-2, -1, 0, 1, 2].map((x) => box(0.96, 0.4, 0.02, x, 1.0, s * 1.72))), tube('x', 0.17, 0.14, 2.5, 1.58, 0.65), mg(2.55, 1.58, 0.65, 0.3), both((s) => [tube('y', 0.1, 0.75, -3.25, 1.6, s * 0.35, STEEL, 0.1, 10), tube('y', 0.42, 0.06, -2.1, 1.9, s * 0.8, STEEL, 0.42, 16), box(0.5, 0.5, 0.6, -3.35, 1.25, s * 0.9)]), tools(0, 1.4, -1.62, 1.6), lamp(2.3, 1.5, -1.1)]),
    turret: join([block([[1.15, 0.5], [0.95, 0.75], [-1.1, 1.0], [-1.25, 0.85], [-1.25, -0.85], [-1.1, -1.0], [0.95, -0.75], [1.15, -0.5]], 0, 0.75, 0.76, -0.1), tube('z', 0.34, 1.05, 1.12, 0.38, 0, PAINT, 0.34, 14), tube('y', 0.34, 0.26, -0.45, 0.86, -0.32, PAINT, 0.31, 14), hatch(-0.45, 1.01, -0.32, 0.26), mg(-0.2, 1.12, -0.32, 0.7), tube('x', 0.25, 0.05, -1.22, 0.4, 0, PAINT, 0.25, 14), gun(4.5, 0.085, 1.35, 0.38, 0, { brake: 0.5, sleeve: 0.6 })]), pivot: [0.35, 1.88, 0], muzzle: [5.9, 0.38, 0] };
}
function sherman() {
  const w = [[2.45, 0.78, 0.33, 'drive'], [1.75, 0.34, 0.26], [1.35, 0.34, 0.26], [0.25, 0.34, 0.26], [-0.15, 0.34, 0.26], [-1.25, 0.34, 0.26], [-1.65, 0.34, 0.26], [-2.45, 0.62, 0.29, 'idler']];
  return { body: join([track(w, -1.1, 0.42), track(w, 1.1, 0.42), both((s) => [1.55, 0.05, -1.45].map((x) => box(0.7, 0.5, 0.3, x, 0.62, s * 1.02))), hull([[2.75, 0.95], [2.65, 0.55], [2.3, 0.4], [-2.5, 0.4], [-2.8, 1.1], [2.6, 1.15]], 0.88), hull([[2.75, 1.0], [2.45, 1.25], [1.75, 1.88], [-1.7, 1.88], [-2.75, 1.6], [-2.8, 1.0]], 1.31), both((s) => box(5.4, 0.04, 0.36, 0, 1.12, s * 1.14)), both((s) => hatch(1.35, 1.9, s * 0.62, 0.26)), tube('x', 0.15, 0.14, 2.25, 1.5, 0.62), mg(2.3, 1.5, 0.62, 0.3), box(1.4, 0.05, 1.3, -1.75, 1.82, 0, PAINT, 0.24), box(0.6, 0.32, 1.7, -2.65, 1.75, 0, CANVAS), box(0.45, 0.3, 0.6, -2.4, 1.95, 0.6, '#6d6a4c'), tools(-0.4, 1.94, -1.1, 1.3), lamp(2.45, 1.4, -0.95), lamp(2.45, 1.4, 0.95), both((s) => solid(new THREE.CircleGeometry(0.3, 5).rotateY(s > 0 ? 0 : Math.PI).translate(0.2, 1.52, s * 1.322), '#dedccf'))]),
    turret: join([block(oval(1.15, 0.98, 18, -0.15, 0.85), 0, 0.68, 0.8, -0.15), box(0.3, 0.55, 1.0, 1.0, 0.36, 0), tube('x', 0.24, 0.35, 1.2, 0.36, 0, PAINT, 0.16), tube('y', 0.33, 0.14, -0.35, 0.74, 0.35, PAINT, 0.3, 14), hatch(-0.35, 0.84, 0.35, 0.26), hatch(-0.2, 0.71, -0.4, 0.22), tube('y', 0.03, 0.35, -0.6, 0.95, 0.35, STEEL), mg(-0.75, 1.14, 0.35, 1.1), box(0.6, 0.3, 1.0, -1.45, 0.35, 0, CANVAS), gun(2.15, 0.07, 1.2, 0.36)]), pivot: [0.15, 1.88, 0], muzzle: [3.4, 0.36, 0] };
}
function stug() {
  const w = [[2.3, 0.65, 0.32, 'drive'], ...roads(6, 1.65, -1.65, 0.26), [-2.35, 0.55, 0.28, 'idler']];
  return { body: join([track(w, -1.25, 0.4), track(w, 1.25, 0.4), hull([[2.6, 0.75], [2.2, 0.4], [-2.4, 0.4], [-2.7, 0.95], [2.3, 0.95]], 1.0), hull([[2.65, 0.95], [1.5, 1.15], [1.3, 1.75], [0.5, 1.95], [-1.0, 1.95], [-1.15, 1.45], [-2.6, 1.35], [-2.7, 0.95]], (y, x) => (x > -1.1 ? 1.42 - Math.max(0, y - 1.2) * 0.25 : 1.35)), both((s) => [-2, -1, 0, 1, 2].map((x) => box(0.97, 0.72, 0.02, x, 1.02, s * 1.62))), box(0.45, 0.42, 0.75, 1.5, 1.42, 0.15), gun(3.0, 0.07, 1.6, 1.45, 0.15, { brake: 0.42, sleeve: 0.35 }), tube('y', 0.32, 0.25, -0.3, 2.05, -0.6, PAINT, 0.3, 14), hatch(-0.4, 1.98, 0.55), box(0.03, 0.35, 0.5, 0.35, 2.15, 0.55), mg(0.4, 2.15, 0.55, 0.6), tube('z', 0.17, 1.4, -2.7, 1.1, 0, STEEL), box(0.7, 0.2, 1.6, -2.0, 1.45, 0, '#5b554b'), tools(0, 1.2, 1.4)]), muzzle: [4.6, 1.45, 0.15] };
}
function su122() {
  const w = [[2.45, 0.72, 0.3, 'idler'], ...roads(5, 1.75, -1.75, 0.41), [-2.5, 0.62, 0.32, 'drive']];
  return { body: join([track(w, -1.25, 0.5), track(w, 1.25, 0.5), hull([[2.75, 0.85], [2.3, 0.42], [-2.4, 0.42], [-2.95, 0.95]], 0.95), hull([[3.0, 0.98], [1.0, 2.15], [-0.6, 2.15], [-1.0, 1.62], [-1.95, 1.62], [-3.0, 1.0]], (y) => 1.5 - (y - 0.98) * 0.42), box(0.7, 0.75, 0.9, 1.95, 1.6, 0.1, PAINT, -0.2), gun(1.7, 0.13, 2.1, 1.62, 0.1, { sleeve: 0.5 }), tube('y', 0.3, 0.3, 0.4, 2.2, 0.75, PAINT, 0.27, 12), hatch(-0.2, 2.18, -0.4), drum(-1.6, 1.33, 1.3), drum(-1.6, 1.33, -1.3), box(1.2, 0.05, 1.2, -1.7, 1.65, 0), tools(0.6, 1.1, -1.45), lamp(2.4, 1.4, -0.9)]), muzzle: [3.9, 1.62, 0.1] };
}
function m18() {
  const w = [[2.35, 0.7, 0.33, 'drive'], ...roads(5, 1.6, -1.6, 0.33), [-2.35, 0.65, 0.3, 'idler']];
  return { body: join([track(w, -1.15, 0.32), track(w, 1.15, 0.32), hull([[2.65, 0.85], [2.2, 0.42], [-2.4, 0.42], [-2.75, 1.0], [2.4, 1.0]], 0.95), hull([[2.75, 0.95], [1.6, 1.42], [-2.0, 1.42], [-2.8, 1.0]], (y) => 1.4 - (y - 0.95) * 0.35), both((s) => box(1.6, 0.35, 0.3, -1.6, 1.6, s * 1.1, CANVAS)), hatch(1.3, 1.44, -0.55), hatch(1.3, 1.44, 0.55), tools(-0.2, 1.46, -1.05), lamp(2.4, 1.2, -0.9), both((s) => solid(new THREE.CircleGeometry(0.24, 5).rotateY(s > 0 ? 0 : Math.PI).translate(-0.3, 1.2, s * 1.33), '#dedccf'))]),
    turret: join([block([[1.1, 0.35], [0.7, 0.85], [-0.9, 0.95], [-1.4, 0.6], [-1.4, -0.6], [-0.9, -0.95], [0.7, -0.85], [1.1, -0.35]], 0, 0.72, 0.9), block([[0.6, 0.6], [-1.0, 0.7], [-1.0, -0.7], [0.6, -0.6]], 0.7, 0.03, 1, 0, DARK), tube('x', 0.3, 0.5, 1.1, 0.35, 0, PAINT, 0.18), gun(3.3, 0.065, 1.2, 0.35), tube('y', 0.03, 0.4, -0.7, 0.9, -0.6, STEEL), mg(-0.8, 1.12, -0.6, 1.1)]), pivot: [0, 1.42, 0], muzzle: [4.5, 0.35, 0] };
}
function m7() {
  const s0 = sherman(), w = [[2.45, 0.78, 0.33, 'drive'], [1.75, 0.34, 0.26], [1.35, 0.34, 0.26], [0.25, 0.34, 0.26], [-0.15, 0.34, 0.26], [-1.25, 0.34, 0.26], [-1.65, 0.34, 0.26], [-2.45, 0.62, 0.29, 'idler']]; void s0;
  return { body: join([track(w, -1.1, 0.42), track(w, 1.1, 0.42), both((s) => [1.55, 0.05, -1.45].map((x) => box(0.7, 0.5, 0.3, x, 0.62, s * 1.02))), hull([[2.75, 0.95], [2.65, 0.55], [2.3, 0.4], [-2.5, 0.4], [-2.8, 1.1], [2.6, 1.15]], 0.88), hull([[2.75, 1.0], [2.4, 1.25], [1.7, 1.75], [1.1, 1.8], [-2.75, 1.45], [-2.8, 1.0]], 1.31), both((s) => hull([[1.6, 1.7], [1.5, 2.35], [0.2, 2.35], [0, 2.0], [-2.4, 2.0], [-2.7, 1.4]], 0.03).translate(0, 0, s * 1.33)), box(0.04, 0.6, 1.7, 1.55, 2.0, -0.4), tube('y', 0.55, 0.85, 0.95, 2.2, 0.85, PAINT, 0.55, 14), mg(0.9, 2.75, 0.85, 1.2), box(0.6, 0.45, 0.6, 1.1, 2.05, 0, PAINT), gun(2.0, 0.09, 1.2, 2.1, 0, { tilt: 0.25 }), tube('x', 0.07, 1.3, 1.6, 2.33, 0, PAINT).rotateZ(0.06), [-1.8, -1.2].map((x) => box(0.5, 0.4, 1.8, x, 1.8, 0, '#7b6f4c')), lamp(2.45, 1.4, -0.95)]), muzzle: [3.2, 2.55, 0] };
}
function car(x0, x1, r, W, prof, half, extra) { return join([both((s) => [wheel(x0, r, r, s * W), wheel(x1, r, r, s * W)]), hull(prof, half), extra]); }
function ba64() {
  return { body: car(1.05, -1.05, 0.42, 0.72, [[1.65, 0.75], [1.35, 0.5], [-1.4, 0.5], [-1.75, 0.8], [-1.2, 1.25], [-0.55, 1.45], [0.35, 1.45], [0.75, 1.1]], (y) => 0.78 - Math.abs(y - 0.95) * 0.45, [lamp(1.5, 0.98, -0.45), box(0.3, 0.03, 0.4, 0.55, 1.34, 0, DARK, -1.0)]), turret: join([block(oval(0.42, 0.42, 8), 0, 0.3, 0.8), mg(0.35, 0.18, 0, 0.75)]), pivot: [-0.15, 1.45, 0], muzzle: [1.1, 0.18, 0] };
}
function sd222() {
  return { body: car(1.35, -1.35, 0.48, 0.85, [[2.2, 0.85], [1.9, 0.6], [-2.1, 0.6], [-2.4, 0.95], [-1.4, 1.45], [0.6, 1.5], [1.1, 1.15]], (y) => 0.98 - Math.abs(y - 1.0) * 0.45, [both((s) => [box(1.1, 0.05, 0.36, 1.35, 1.0, s * 0.95), box(1.1, 0.05, 0.36, -1.35, 1.0, s * 0.95)]), both((s) => lamp(2.0, 1.1, s * 0.6))]), turret: join([block([[0.55, 0.3], [0.2, 0.6], [-0.6, 0.55], [-0.8, 0], [-0.6, -0.55], [0.2, -0.6], [0.55, -0.3]], 0, 0.4, 1.12), gun(1.35, 0.03, 0.4, 0.3, -0.1), mg(0.4, 0.28, 0.12, 0.7)]), pivot: [-0.2, 1.48, 0], muzzle: [1.8, 0.3, 0] };
}
function m8() {
  return { body: join([both((s) => [1.55, -0.75, -1.85].map((x) => wheel(x, 0.5, 0.5, s * 1.0, 0.28))), hull([[2.35, 0.95], [2.1, 0.6], [-2.3, 0.6], [-2.5, 1.1], [-2.3, 1.4], [0.9, 1.45], [1.7, 1.2]], (y) => 1.12 - Math.abs(y - 1.0) * 0.35), both((s) => [box(1.25, 0.05, 0.4, 1.5, 1.1, s * 1.05), box(2.3, 0.35, 0.2, -1.3, 1.15, s * 1.1)]), both((s) => hatch(1.0, 1.48, s * 0.4, 0.24)), box(0.9, 0.05, 1.2, -1.7, 1.44, 0), lamp(2.2, 1.15, -0.8), lamp(2.2, 1.15, 0.8), both((s) => solid(new THREE.CircleGeometry(0.22, 5).rotateY(s > 0 ? 0 : Math.PI).translate(0.3, 1.1, s * 1.13), '#dedccf'))]),
    turret: join([block(oval(0.75, 0.72, 14), 0, 0.5, 0.9), block(oval(0.55, 0.5, 12), 0.49, 0.02, 1, 0, DARK), tube('x', 0.2, 0.3, 0.75, 0.25, 0, PAINT, 0.13), gun(1.4, 0.04, 0.8, 0.25), tube('y', 0.03, 0.4, -0.5, 0.65, 0, STEEL), mg(-0.6, 0.86, 0, 1.0)]), pivot: [-0.1, 1.45, 0], muzzle: [2.2, 0.25, 0] };
}
function halftrack(us, quad) {
  const w = us ? [[-0.55, 0.62, 0.27, 'drive'], ...roads(4, -0.95, -1.75, 0.2), [-2.2, 0.5, 0.26, 'idler']] : [[0.55, 0.62, 0.3, 'drive'], ...roads(6, 0.1, -1.75, 0.3), [-2.2, 0.5, 0.27, 'idler']];
  const front = us ? [[2.75, 0.95], [2.7, 0.65], [-2.85, 0.65], [-2.95, 1.0], [-2.95, 1.85], [0.5, 1.85], [0.95, 1.35], [2.65, 1.3]] : [[2.75, 0.9], [2.5, 0.6], [-2.4, 0.6], [-2.85, 1.15], [-2.45, 1.75], [0.45, 1.75], [0.95, 1.35], [2.6, 1.15]];
  const men = quad ? [] : both((s) => [-0.5, -1.2, -1.9].map((x) => [solid(new THREE.SphereGeometry(0.15, 8, 5).translate(x, 1.98, s * 0.4), us ? '#5a5a3a' : '#5d6558'), box(0.28, 0.3, 0.4, x, 1.75, s * 0.4, us ? '#6b6a48' : '#676d5e')]));
  const b = [track(w, -1.0, 0.3), track(w, 1.0, 0.3), both((s) => [wheel(1.95, 0.46, 0.46, s * 0.88, 0.26), box(1.3, 0.05, 0.42, 1.95, 1.0, s * 0.9), lamp(2.55, 1.18, s * 0.75)]), hull(front, us ? 0.95 : (y) => 0.98 - Math.abs(y - 1.15) * 0.3), box(2.6, 0.03, 1.4, -1.0, us ? 1.84 : 1.75, 0, DARK), men];
  if (quad) return { body: join([b, box(0.9, 0.1, 1.2, -1.6, 1.9, 0)]), turret: join([box(0.7, 0.7, 0.8, -0.1, 0.4, 0), box(0.06, 0.8, 0.9, 0.35, 0.5, 0), both((s) => [0.25, 0.6].map((y) => [mg(0.2, y, s * 0.62, 1.2), box(0.45, 0.25, 0.14, 0, y, s * 0.62, '#4c5134')]))]), pivot: [-1.6, 1.95, 0], muzzle: [1.5, 0.45, 0] };
  return { body: join([b, us ? [tube('y', 0.03, 0.4, 0.3, 2.0, 0, STEEL), mg(0.2, 2.2, 0, 1.0)] : [box(0.03, 0.4, 0.7, 0.35, 2.0, 0), mg(0.3, 2.0, 0, 0.8)]]), muzzle: [1.3, 2.1, 0] };
}
function truck(kind) { // kind: su, us, de
  const six = kind !== 'de', cab = kind === 'us' ? '#565b38' : PAINT;
  return join([both((s) => [wheel(1.85, 0.45, 0.45, s * 0.85), wheel(-1.1, 0.45, 0.45, s * 0.85, 0.34), six && wheel(-2.05, 0.45, 0.45, s * 0.85, 0.34), box(1.0, 0.05, 0.36, 1.85, 0.98, s * 0.86), lamp(2.5, 1.12, s * 0.62)]), box(5.0, 0.16, 0.8, -0.2, 0.72, 0, DARK), box(1.25, 0.62, 0.95, 1.9, 1.2, 0, cab), box(0.06, 0.6, 0.85, 2.54, 1.18, 0, STEEL), box(1.0, 1.25, 1.75, 0.75, 1.5, 0, cab), box(0.04, 0.45, 1.5, 1.27, 1.8, 0, '#8fa3a6'), both((s) => box(0.6, 0.42, 0.02, 0.8, 1.8, s * 0.885, '#8fa3a6')), box(3.0, 0.7, 2.0, -1.3, 1.25, 0, kind === 'us' ? PAINT : WOOD), solid(new THREE.CylinderGeometry(1.0, 1.0, 3.0, 12, 1, false, 0, Math.PI).rotateZ(Math.PI / 2).rotateX(-Math.PI / 2).scale(1, 0.95, 1).translate(-1.3, 1.6, 0), kind === 'de' ? '#7f7a62' : '#7d7a55', false)]);
}
function katyusha() {
  const t = [both((s) => [wheel(1.85, 0.45, 0.45, s * 0.85), wheel(-1.1, 0.45, 0.45, s * 0.85, 0.34), wheel(-2.05, 0.45, 0.45, s * 0.85, 0.34), box(1.0, 0.05, 0.36, 1.85, 0.98, s * 0.86)]), box(5.0, 0.16, 0.8, -0.2, 0.72, 0, DARK), box(1.25, 0.62, 0.95, 1.9, 1.2, 0), box(1.0, 1.25, 1.75, 0.75, 1.5, 0), box(0.04, 0.45, 1.5, 1.27, 1.8, 0, '#8fa3a6'), box(2.6, 0.12, 1.2, -1.4, 1.0, 0)];
  const rails = Array.from({ length: 8 }, (_, i) => [box(3.6, 0.1, 0.05, 0, 0, (i - 3.5) * 0.26, STEEL), tube('x', 0.075, 1.5, -0.9, 0.13, (i - 3.5) * 0.26, PAINT, 0.06, 7), tube('x', 0.075, 1.5, -0.9, -0.13, (i - 3.5) * 0.26, PAINT, 0.06, 7)]).flat(2).map((g) => g.rotateZ(0.42).translate(-1.1, 2.3, 0));
  return { body: join([t, rails, both((s) => box(0.1, 1.3, 0.1, -1.6, 1.6, s * 0.6))]), muzzle: [1, 3.2, 0] };
}
// towed guns: l barrel, r bore, shield [w, h], trails split or box, wheel radius
function field({ l, r, y = 0.85, wr = 0.48, W = 0.8, shield, brake = 0, tilt = 0.05, split = true, spoke = false, slope = 0.25, recoil = 0.05, sleeve = 0.5 }) {
  const [sw, sh] = shield, trail = split ? both((s) => tube('x', 0.07, 2.7, -1.35, 0, 0, PAINT, 0.09).rotateZ(0.22).rotateY(s * 0.38).translate(-0.05, 0.62, s * 0.12)) : [box(2.6, 0.16, 0.5, -1.4, 0.42, 0, PAINT, 0.14)];
  return { body: join([both((s) => [wheel(0, wr, wr, s * W, 0.16), spoke ? tube('z', wr * 0.8, 0.2, 0, wr, s * W, WOOD, wr * 0.8, 12) : null]), tube('z', 0.07, W * 2, 0, wr, 0), trail, box(0.05, sh, sw, 0.28, y + sh * 0.22, 0, PAINT, slope), box(0.7, 0.2, 0.26, 0.05, y - 0.1, 0), tube('x', 0.075, l * 0.42, l * 0.12, y + recoil + r * 2.2, 0, PAINT), box(0.35, 0.24, 0.24, -0.45, y, 0, STEEL), gun(l, r, -0.3, y, 0, { brake, sleeve, tilt }), box(0.5, 0.3, 0.35, -1.6, 0.15, 1.35, '#7b6f4c'), box(0.5, 0.3, 0.35, -2.1, 0.15, 1.25, '#7b6f4c')]), muzzle: [l - 0.3, y + l * tilt, 0] };
}
function flak88() {
  return { body: join([box(5.2, 0.16, 0.3, 0, 0.25, 0), box(0.3, 0.16, 4.2, 0, 0.25, 0), [[2.5, 0], [-2.5, 0], [0, 2], [0, -2]].map(([x, z]) => tube('y', 0.24, 0.1, x, 0.1, z, STEEL)), tube('y', 0.5, 0.75, 0, 0.65, 0, PAINT, 0.36, 12)]), turret: join([both((s) => box(0.9, 0.9, 0.12, 0, 0.35, s * 0.32)), both((s) => box(0.05, 1.5, 0.95, 0.75, 0.5, s * 0.72, PAINT, 0.15)), box(0.05, 0.6, 0.5, 0.78, 0.05, 0, PAINT, 0.15), gun(4.9, 0.085, -0.5, 0.65, 0, { tilt: 0.12, sleeve: 2 }), tube('x', 0.09, 1.7, 0.6, 1.0, 0, PAINT).rotateZ(0.05), box(0.7, 0.36, 0.36, -0.7, 0.62, 0, STEEL)]), pivot: [0, 1.0, 0], muzzle: [4.4, 1.25, 0] };
}
function flak37() {
  return { body: join([both((s) => [wheel(1.1, 0.35, 0.35, s * 0.75, 0.16), wheel(-1.1, 0.35, 0.35, s * 0.75, 0.16)]), box(3, 0.16, 0.6, 0, 0.5, 0), box(0.3, 0.12, 2.6, 0, 0.45, 0), tube('y', 0.42, 0.3, 0, 0.72, 0)]), turret: join([box(0.9, 0.4, 0.8, 0, 0.2, 0), box(0.04, 0.8, 1.5, 0.55, 0.45, 0, PAINT, 0.15), gun(2.6, 0.045, 0.1, 0.55, 0, { tilt: 0.3, sleeve: 0.8 }), tube('x', 0.09, 0.2, 2.65, 1.33, 0, PAINT, 0.05).rotateZ(0.02), both((s) => box(0.3, 0.05, 0.3, -0.3, 0.45, s * 0.6, STEEL))]), pivot: [0, 0.85, 0], muzzle: [2.7, 1.35, 0] };
}
function werfer() {
  const tubes = Array.from({ length: 6 }, (_, i) => { const a = i / 6 * 6.283; return [tube('x', 0.11, 1.35, 0, Math.sin(a) * 0.24, Math.cos(a) * 0.24, PAINT, 0.11, 10), tube('x', 0.09, 0.02, 0.68, Math.sin(a) * 0.24, Math.cos(a) * 0.24, DARK, 0.09, 8)]; }).flat().map((g) => g.rotateZ(0.6).translate(0.1, 1.05, 0));
  return { body: join([both((s) => wheel(0, 0.36, 0.36, s * 0.65, 0.15)), tubes, tube('z', 0.05, 1.3, 0, 0.36, 0), box(0.4, 0.5, 0.3, 0, 0.6, 0), both((s) => tube('x', 0.05, 2.1, -1.05, 0, 0).rotateZ(0.2).rotateY(s * 0.35).translate(0, 0.48, 0)), box(0.6, 0.35, 0.4, -1.4, 0.18, 1.2, '#7b6f4c')]), muzzle: [0.7, 1.5, 0] };
}
// aircraft: wings are plan outlines for one side, bent up by dihedral
function plane({ L, nose, r, span, chord, tip, sweep = 0, y = 0, cank = 0, kink = 0, dih = 0.07, tail = 1.9, can = 1.6, radial, gear, col2, blades = 3, star }) {
  const prof = radial ? [[nose, r * 0.92], [nose - 0.5, r], [nose - 1.6, r * 1.02], [-0.8, r * 0.85], [-L * 0.36, r * 0.5], [nose - L, r * 0.12]] : [[nose, r * 0.45], [nose - 0.6, r * 0.75], [nose - 1.8, r], [-0.6, r * 0.95], [-L * 0.36, r * 0.52], [nose - L, r * 0.12]];
  const body = solid(new THREE.LatheGeometry(prof.map(([a, b]) => new THREE.Vector2(b, a)).reverse(), 14).rotateZ(-Math.PI / 2).scale(1, 1.18, 0.92), PAINT, true);
  const wing = (s) => {
    const N = 8, up = [], P = (f, u, top) => { const z = f * span / 2, ch = chord + (tip - chord) * f, k = f < kink ? f / kink : 1, yy = y + (f < kink ? -cank * k : -cank + (f - kink) * span / 2 * dih * (cank ? 2.4 : 1)), th = ch * 0.07 * (top ? 1 : -0.6) * Math.sin(Math.min(1, u * 1.6) * Math.PI * 0.82 + 0.15); return [0.75 - sweep * f - u * ch + chord * 0.2, yy + th, s * z]; };
    for (let i = 0; i < N; i++) for (let j = 0; j < 4; j++) for (const top of [true, false]) { const a = P(i / N, j / 4, top), b = P((i + 1) / N, j / 4, top), c = P((i + 1) / N, (j + 1) / 4, top), d = P(i / N, (j + 1) / 4, top); up.push(...((s > 0) === top ? [a, d, b, b, d, c] : [a, b, d, b, c, d]).flat()); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(up, 3)); g.computeVertexNormals(); return solid(g, PAINT, true);
  };
  const tx = nose - L + 0.9, fin = hull([[tx + 0.8, r * 0.25], [tx + 0.1, tail * 0.8], [tx - 0.5, tail * 0.82], [tx - 0.75, r * 0.1]], 0.05, col2);
  const st = block([[tx + 0.5, 0], [tx + 0.1, span * 0.17], [tx - 0.45, span * 0.17], [tx - 0.55, 0], [tx - 0.45, -span * 0.17], [tx + 0.1, -span * 0.17]], r * 0.35, 0.07);
  const glass = solid(new THREE.SphereGeometry(1, 12, 6, 0, 6.283, 0, 1.6).scale(can, r * 0.75, r * 0.55).translate(-0.3, r * 0.85, 0), '#7d97a3', true);
  const prop = [solid(new THREE.ConeGeometry(r * (radial ? 0.3 : 0.45), 0.5, 10).rotateZ(-Math.PI / 2).translate(nose + 0.22, 0, 0), col2 || '#3a3a38', true), ...Array.from({ length: blades }, (_, i) => solid(new THREE.BoxGeometry(0.05, 1.5, 0.16).translate(0, 0.8, 0).rotateX(i / blades * 6.283).translate(nose + 0.12, 0, 0), '#2c2b29'))];
  const mark = both((s) => solid(star(s).rotateX(-Math.PI / 2).translate(0.15, y - cank + (0.7 - kink) * span / 2 * dih * (cank ? 2.4 : 1) + 0.16, s * span * 0.34), star.color));
  return { body: join([body, both(wing), fin, st, glass, prop, mark, radial && tube('x', r * 0.7, 0.05, nose + 0.01, 0, 0, DARK, r * 0.7, 14), both((s) => tube('x', 0.04, 0.7, 1.2, y - cank * 0.8, s * span * 0.2, DARK)), gear && both((s) => [box(0.3, 1.0, 0.3, 0.7, y - cank - 0.5, s * span * kink / 2), box(1.0, 0.45, 0.32, 0.65, y - cank - 1.05, s * span * kink / 2), tube('z', 0.32, 0.2, 0.7, y - cank - 1.2, s * span * kink / 2, RUBBER)])]), muzzle: [nose, 0, 0], prop: nose + 0.15 };
}
const pent = (col) => Object.assign(() => { const p = []; for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283 + Math.PI / 2, r = i % 2 ? 0.26 : 0.62; p.push(new THREE.Vector2(Math.cos(a) * r, Math.sin(a) * r)); } return new THREE.ShapeGeometry(new THREE.Shape(p)); }, { color: col });
const cross = Object.assign(() => { const w = 0.14, l = 0.6, p = [[w, l], [w, w], [l, w], [l, -w], [w, -w], [w, -l], [-w, -l], [-w, -w], [-l, -w], [-l, w], [-w, w], [-w, l]]; return new THREE.ShapeGeometry(new THREE.Shape(p.map(([a, b]) => new THREE.Vector2(a, b)))); }, { color: '#e8e6dc' });

function lcvp() {
  const W = '#6b7264';
  return { body: join([hull([[5.2, 1.5], [4.6, 0.2], [-5.2, 0], [-5.4, 1.5]], 1.6, W), hull([[5.0, 1.45], [-3.2, 1.45], [-3.2, 1.55], [5.0, 1.55]], 1.35, '#3f3d33'), both((s) => box(10.2, 0.75, 0.14, -0.2, 1.85, s * 1.55, W)), box(0.16, 1.7, 2.9, 5.15, 1.9, 0, W, 0.18), box(0.14, 0.75, 3.0, -5.35, 1.85, 0, W), box(1.1, 0.7, 0.9, -4.2, 2.0, -0.9, W), box(1.6, 0.4, 1.6, -4.0, 1.7, 0.4, '#565b50'), Array.from({ length: 15 }, (_, i) => { const x = 3.6 - Math.floor(i / 3) * 1.35, z = (i % 3 - 1) * 0.8; return [solid(new THREE.SphereGeometry(0.17, 8, 5).translate(x, 2.55, z), '#5a5a3a', true), box(0.35, 0.75, 0.5, x, 2.05, z, '#75714f')]; })]), muzzle: [4, 2.4, 0] };
}
function destroyer() { // drawn a good deal smaller than the vehicles, or it would fill the bay
  const G = '#7f8a91', D = '#59636a', deck = '#4d5a66', prof = [[53, 6.5], [50, 0], [-51, 0], [-53, 4], [8, 4], [10, 6]];
  const taper = (y, x) => 5.6 * Math.min(1, Math.max(0.03, (54 - x) / 34) ** 0.7) * (x < -38 ? 0.86 : 1);
  const turret = (x, y, back) => [block([[2.6, 1.2], [1.6, 2.2], [-2.6, 2.2], [-2.6, -2.2], [1.6, -2.2], [2.6, -1.2]], 0, 2.6, 0.92, 0, G), tube('x', 0.3, 5.5, 4.5, 1.5, 0, D, 0.2)].map((g) => g.rotateY(back ? Math.PI : 0).translate(x, y, 0));
  return { body: join([hull(prof, taper, G), hull([[52, 6.45], [10, 6.0], [10, 6.1], [52, 6.6]], (y, x) => taper(y, x) * 0.97, deck), box(60, 0.15, 10, -22, 4.05, 0, deck), turret(37, 6.3), turret(29, 8.6), box(9, 2.6, 6, 27, 7, 0, G), turret(-38, 4.1, true), turret(-30, 6.4, true), box(8, 2.4, 5, -28, 5.2, 0, G), box(12, 5, 7.5, 16, 8, 0, G), box(7, 3.5, 6, 17, 12, 0, G), box(0.3, 1, 5.4, 20.4, 12.8, 0, DARK), tube('y', 1.6, 2, 14, 14.8, 0, D, 1.6, 12), tube('y', 0.3, 13, 9, 18, 0, D, 0.12, 6), box(0.2, 0.2, 7, 9, 21, 0, D), box(2, 1.4, 3, 9, 24.5, 0, D), [2, -10].map((x) => [tube('y', 1.9, 8, x, 9, 0, G, 1.6, 12).scale(1, 1, 1), tube('y', 1.65, 1.2, x, 13.4, 0, DARK, 1.6, 12)]), box(26, 2.6, 5, -5, 5.2, 0, G), [-4, -16].map((x) => box(6, 1, 3, x, 7, 0, D)), both((s) => [0, -8, -18].map((x) => [tube('y', 0.8, 1.2, x, 5, s * 3.8, D, 0.6, 8), tube('x', 0.1, 2.4, x + 1.2, 6.2, s * 3.8, DARK)]))]), muzzle: [40, 9, 0] };
}

export const MODELS = {
  r_t34: t34, r_t70: t70, r_su122: su122, r_ba64: ba64, r_bm13: katyusha, r_61k: flak37,
  r_zis: () => field({ l: 3.2, r: 0.055, shield: [1.6, 0.85], brake: 0.35, wr: 0.5 }), r_m30: () => field({ l: 2.8, r: 0.085, shield: [1.75, 1.05], tilt: 0.3, wr: 0.58, y: 1.0 }),
  u_m4: sherman, u_m18: m18, u_m7: m7, u_m8: m8, u_arminf: () => halftrack(true), u_m16: () => halftrack(true, true),
  u_57: () => field({ l: 2.9, r: 0.045, shield: [1.7, 0.7], y: 0.75, wr: 0.42 }), u_m2: () => field({ l: 2.5, r: 0.08, shield: [1.9, 0.95], tilt: 0.3, y: 1.0, wr: 0.5 }),
  g_pz4: pz4, g_tiger: tiger, g_pz5: panther, g_stug: stug, g_222: sd222, g_pzgren: () => halftrack(false), g_88: flak88, g_werfer: werfer,
  g_pak: () => field({ l: 3.5, r: 0.055, shield: [1.95, 0.72], brake: 0.38, y: 0.78, wr: 0.42, slope: 0.4 }), g_lefh: () => field({ l: 2.7, r: 0.08, shield: [1.9, 1.0], brake: 0.36, tilt: 0.28, y: 1.0, wr: 0.56 }),
  r_la5: () => plane({ L: 8.6, nose: 2.9, r: 0.62, span: 9.8, chord: 2.3, tip: 1.2, y: -0.35, radial: true, star: pent('#b3271e'), col2: '#8f2a22' }), r_il2: () => plane({ L: 11.6, nose: 3.9, r: 0.68, span: 14.6, chord: 2.9, tip: 1.5, y: -0.4, can: 1.9, tail: 2.1, star: pent('#b3271e') }),
  u_p47: () => plane({ L: 11, nose: 3.4, r: 0.82, span: 12.4, chord: 2.9, tip: 1.4, y: -0.45, radial: true, blades: 4, tail: 2.3, star: pent('#ece9dc'), col2: '#d9d7cc' }),
  g_109: () => plane({ L: 9, nose: 3.0, r: 0.52, span: 9.9, chord: 2.1, tip: 1.0, y: -0.35, star: cross }), g_87: () => plane({ L: 11.5, nose: 3.6, r: 0.6, span: 13.8, chord: 2.7, tip: 1.6, y: -0.2, cank: 0.75, kink: 0.3, can: 2.1, tail: 2.1, gear: true, star: cross }),
  u_dd: destroyer, lcvp, truck_SU: () => ({ body: truck('su'), muzzle: [0, 1, 0] }), truck_US: () => ({ body: truck('us'), muzzle: [0, 1, 0] }), truck_DE: () => ({ body: truck('de'), muzzle: [0, 1, 0] }),
};
const cache = {};
export const model = (id) => (cache[id] ||= MODELS[id]());

// Camouflage and weather, worked out in the model's own frame so that it stays put as the vehicle moves.
// Camouflage in broad soft patches; snow lies on what faces up, dust and mud gather low down.
export const COATS = {
  SU: { base: '#4d5936', a: '#454f31', b: '#5a6340', mix: 0.5 }, US: { base: '#565a38', a: '#4d5132', b: '#606444', mix: 0.4 }, DE: { base: '#a3935f', a: '#55613a', b: '#6f4a31', mix: 1 },
  AIR_SU: { base: '#5b6b52', a: '#3e4b3a', b: '#6f7d72', mix: 0.8 }, AIR_US: { base: '#a9adb0', a: '#9ea3a6', b: '#b6b9bb', mix: 0.4 }, AIR_DE: { base: '#66736f', a: '#4a5550', b: '#5b6964', mix: 0.9 },
};
export function coat(key, season) {
  const C = COATS[key], m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.72, metalness: 0.12 });
  const u = { cBase: { value: new THREE.Color(C.base) }, cA: { value: new THREE.Color(C.a) }, cB: { value: new THREE.Color(C.b) }, cMix: { value: C.mix }, cSnow: { value: season === 'snow' ? 1 : 0 }, cDust: { value: new THREE.Color(season === 'snow' ? '#8f8d88' : season === 'sand' ? '#a08c68' : '#7b6a4b') } };
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float paint; varying float vPaint; varying vec3 vObj, vObjN;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPaint = paint; vObj = position; vObjN = normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying float vPaint; varying vec3 vObj, vObjN; uniform vec3 cBase, cA, cB, cDust; uniform float cMix, cSnow;
float cw(vec3 p) { return sin(p.x * 1.7 + 1.3 * sin(p.z * 1.9 + p.y)) * sin(p.z * 2.1 + 1.1 * sin(p.y * 2.3 + p.x * 0.9)) + 0.35 * sin(p.x * 4.1 + p.y * 3.0) * sin(p.z * 3.7 - p.x); }
float cg(vec3 p) { return fract(sin(dot(floor(p * 34.0), vec3(12.9, 78.2, 37.7))) * 43758.5); }`).replace('#include <color_fragment>', `#include <color_fragment>
{ vec3 paintC = mix(cBase, cA, smoothstep(0.12, 0.2, cw(vObj)) * cMix); paintC = mix(paintC, cB, smoothstep(0.22, 0.3, cw(vObj.zxy * 1.1 + 5.0)) * cMix);
  diffuseColor.rgb = mix(diffuseColor.rgb, paintC * diffuseColor.rgb, vPaint); diffuseColor.rgb *= 0.9 + 0.2 * cg(vObj);
  diffuseColor.rgb = mix(diffuseColor.rgb, cDust, (1.0 - smoothstep(0.2, 1.3, vObj.y)) * 0.45 * step(0.0, vObj.y));
  if (cSnow > 0.5) diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.89, 0.93), smoothstep(0.55, 0.95, vObjN.y) * smoothstep(-0.5, 0.25, cw(vObj * 1.7)) * 0.85); }`);
  };
  return m;
}
