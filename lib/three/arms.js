// What soldiers carry, to published measurements: each army's rifle, submachine gun and light machine gun, in metres. A weapon lies
// along x with the right fist at 0 and the line of the barrel a little above it. reach: how far forward the left hand holds it.
import * as THREE from 'three';
import { solid, box, tube, hull, rope, lod } from './build.js';

const BLUE = '#26272a', GREY = '#45464a', DULL = '#5a5a58';
const oval = (h, y0, y1) => (y) => h * Math.sqrt(Math.max(0.12, 1 - (((y - y0) / (y1 - y0)) * 2 - 1) ** 2 * 0.75)); // wood is round, not square
const wood = (pts, half, col) => { const ys = pts.map((p) => p[1]); return hull(pts, oval(half, Math.min(...ys), Math.max(...ys)), col); };
const flat = (pts, half, col) => hull(pts, half, col);
const sling = (a, b, drop, col) => rope([[a, -0.06, 0.01], [a + (b - a) * 0.3, -0.06 - drop, 0.02], [a + (b - a) * 0.7, -0.05 - drop * 0.9, 0.02], [b, 0.01, 0.01]], 0.007, col, 4);

// a bolt or gas rifle. butt: behind the fist; end: the muzzle; fore: where the wood stops; bare: height of barrel and band
function rifle({ butt = 0.35, end = 0.75, fore = 0.5, col = '#4a3220', pistol = false, mag = null, bolt = 1, guard = 0, bayonet = 0, cage = false, band = [0.2, 0.42], strap = '#4a3524', gas = 0, nose = 0 }) {
  const y = 0.045, out = [
    // butt, wrist and forestock in one piece of wood
    wood([[-butt, 0.008], [-0.1, 0.03], [-0.05, 0.022], [0.05, 0.05], [fore, 0.052], [fore, 0.016], [0.1, 0.0], [0.03, -0.004], ...(pistol ? [[-0.035, -0.05], [-0.07, -0.052], [-0.1, -0.03]] : [[-0.06, -0.02], [-0.11, -0.03]]), [-butt + 0.02, -0.125], [-butt - 0.005, -0.12]], 0.021, col),
    box(0.012, 0.13, 0.036, -butt - 0.004, -0.056, 0, DULL), tube('x', 0.0145, 0.2, 0.07, y + 0.012, 0, GREY, 0.014, 8), tube('x', 0.0105, end - 0.15, (end + 0.15) / 2, y + 0.008, 0, BLUE, 0.0085, 8),
    rope([[0.05, -0.002, 0], [0.035, -0.04, 0], [-0.02, -0.042, 0], [-0.045, -0.012, 0]], 0.004, BLUE, 4), box(0.006, 0.02, 0.005, 0, -0.016, 0, BLUE), box(0.012, 0.026, 0.006, end - 0.03, y + 0.026, 0, BLUE), box(0.05, 0.016, 0.018, 0.2, y + 0.03, 0, BLUE)];
  if (guard) out.push(wood([[0.24, 0.05], [0.24, 0.072], [guard, 0.068], [guard, 0.05]], 0.016, col));
  for (const x of band) out.push(box(0.014, 0.058, 0.043, x, 0.034, 0, GREY));
  if (bolt) out.push(tube('z', 0.006, 0.05, -0.01, y + 0.008, 0.035, DULL, 0.006, 6), solid(new THREE.SphereGeometry(0.011, 6, 5).translate(-0.01, bolt > 1 ? y - 0.028 : y + 0.004, 0.066), DULL, true));
  if (mag) out.push(flat([[mag[0], 0.005], [mag[1], 0.005], [mag[1] - 0.006, -mag[2]], [mag[0] + 0.012, -mag[2] + 0.012]], 0.014, BLUE));
  if (gas) out.push(tube('x', 0.008, gas - fore, (gas + fore) / 2, y - 0.012, 0, BLUE, 0.008, 6));
  if (nose) out.push(tube('x', 0.021, 0.07, fore + 0.03, 0.045, 0, GREY, 0.019, 9));
  if (cage) out.push(box(0.02, 0.04, 0.022, end - 0.03, y + 0.02, 0, BLUE));
  if (bayonet) out.push(flat([[end - 0.03, y + 0.002], [end + bayonet, y + 0.006], [end + 0.05, y + 0.016]], 0.004, '#8d8f90'));
  if (!lod.far) out.push(sling(-butt + 0.08, band[0] + 0.02, 0.07, strap));
  return out;
}
export const RIFLES = {
  DE: () => rifle({ butt: 0.36, end: 0.75, fore: 0.6, guard: 0.38, col: '#4d331f', pistol: true, bolt: 2, band: [0.3, 0.52], strap: '#33241a' }), // Kar 98k, 1.11 m
  SU: () => rifle({ butt: 0.4, end: 0.83, fore: 0.72, guard: 0.68, col: '#5c3a21', mag: [0.06, 0.15, 0.05], band: [0.36, 0.6], bayonet: 0.43 }), // Mosin 1891/30, 1.23 m, its spike fixed
  US: () => rifle({ butt: 0.36, end: 0.74, fore: 0.5, guard: 0.48, col: '#46301f', pistol: true, bolt: 0, gas: 0.7, band: [0.26, 0.49], strap: '#7d7450' }), // M1 Garand, 1.10 m
  GB: () => rifle({ butt: 0.37, end: 0.76, fore: 0.7, guard: 0.68, col: '#5a3e26', pistol: true, bolt: 2, mag: [0.06, 0.16, 0.085], nose: 1, band: [0.32, 0.5], strap: '#958a62' }), // Lee-Enfield, 1.13 m
  FR: () => rifle({ butt: 0.38, end: 0.92, fore: 0.72, guard: 0.6, col: '#4f3621', mag: [0.05, 0.14, 0.045], band: [0.34, 0.62] }), // Berthier, 1.31 m
  IT: () => rifle({ butt: 0.38, end: 0.9, fore: 0.76, guard: 0.68, col: '#573b25', mag: [0.05, 0.13, 0.065], bolt: 2, band: [0.36, 0.64] }), // Carcano, 1.28 m
};
RIFLES.PL = () => rifle({ butt: 0.36, end: 0.74, fore: 0.62, guard: 0.4, col: '#5b3e27', pistol: true, bolt: 1, band: [0.3, 0.54] }); // wz. 29
const jacket = (x0, x1, y, r) => [tube('x', r, x1 - x0, (x0 + x1) / 2, y, 0, BLUE, r, 10), ...(lod.far ? [] : Array.from({ length: Math.floor((x1 - x0) / 0.042) }, (_, i) => [0, 2.1, 4.2].map((a) => solid(new THREE.CircleGeometry(r * 0.42, 6).scale(1.5, 1, 1).translate(0, 0, r * 1.02).rotateX(a + 0.6).translate(x0 + 0.03 + i * 0.042, y, 0), '#0c0c0d')))).flat()];
const curved = (x, y, l, lean, w) => flat([[x - w, y], [x + w, y], [x + w + lean * 0.4, y - l * 0.55], [x + w + lean, y - l], [x - w + lean, y - l + 0.01], [x - w + lean * 0.4, y - l * 0.5]], 0.012, BLUE);
export const SMGS = {
  // MP 40: tube, folding stock let down, straight magazine
  DE: () => [tube('x', 0.02, 0.3, 0.06, 0.045, 0, BLUE, 0.02, 9), tube('x', 0.0095, 0.22, 0.32, 0.045, 0, BLUE, 0.0095, 7), box(0.02, 0.04, 0.012, 0.4, 0.06, 0, BLUE), flat([[-0.09, 0.03], [0.2, 0.03], [0.2, 0.005], [0.0, -0.005], [-0.09, -0.002]], 0.017, '#3b2c22'), flat([[-0.035, 0.0], [0.0, 0.0], [-0.02, -0.085], [-0.055, -0.08]], 0.014, '#35271e'), box(0.03, 0.25, 0.022, 0.17, -0.12, 0, BLUE), box(0.045, 0.06, 0.03, 0.17, 0.0, 0, BLUE), tube('x', 0.006, 0.24, -0.2, 0.0, 0.012, GREY, 0.006, 5), tube('x', 0.006, 0.24, -0.2, 0.0, -0.012, GREY, 0.006, 5), box(0.012, 0.11, 0.03, -0.32, -0.02, 0, GREY)],
  // PPSh-41: wooden stock, slotted jacket cut off at a slant, the drum
  SU: () => [wood([[-0.37, 0.0], [-0.08, 0.03], [0.14, 0.03], [0.14, -0.005], [0.02, -0.01], [-0.04, -0.045], [-0.09, -0.03], [-0.35, -0.13]], 0.021, '#5c3a21'), flat([[-0.12, 0.03], [-0.12, 0.066], [0.14, 0.066], [0.14, 0.03]], 0.018, BLUE), jacket(0.14, 0.4, 0.05, 0.021), flat([[0.4, 0.03], [0.44, 0.066], [0.4, 0.072]], 0.021, BLUE), tube('z', 0.072, 0.045, 0.13, -0.06, 0, BLUE, 0.072, 16), tube('z', 0.03, 0.055, 0.13, -0.06, 0, GREY, 0.03, 10), box(0.012, 0.022, 0.008, 0.38, 0.08, 0, BLUE)],
  // Thompson M1
  US: () => [wood([[-0.37, -0.005], [-0.1, 0.02], [-0.08, -0.01], [-0.35, -0.13]], 0.02, '#46301f'), flat([[-0.12, 0.02], [-0.12, 0.066], [0.17, 0.066], [0.17, 0.01], [0.0, 0.0]], 0.02, BLUE), tube('x', 0.012, 0.29, 0.31, 0.048, 0, BLUE, 0.011, 8), wood([[0.18, 0.03], [0.36, 0.03], [0.35, -0.005], [0.19, -0.012]], 0.019, '#46301f'), flat([[-0.04, 0.0], [0.0, 0.0], [-0.02, -0.09], [-0.06, -0.085]], 0.014, '#46301f'), box(0.034, 0.17, 0.018, 0.12, -0.08, 0, BLUE), box(0.012, 0.022, 0.008, 0.44, 0.068, 0, BLUE)],
  // Sten Mk II: magazine out to the left, a bare tube for a stock
  GB: () => [tube('x', 0.019, 0.33, 0.03, 0.045, 0, GREY, 0.019, 9), jacket(0.19, 0.33, 0.045, 0.018), box(0.03, 0.022, 0.2, 0.15, 0.045, -0.12, BLUE), tube('x', 0.01, 0.27, -0.24, 0.02, 0, GREY, 0.01, 6), box(0.014, 0.14, 0.022, -0.38, -0.02, 0, GREY), box(0.1, 0.035, 0.024, -0.01, 0.012, 0, GREY)],
  // Beretta 38
  IT: () => [wood([[-0.38, 0.0], [-0.08, 0.028], [0.3, 0.026], [0.3, 0.0], [0.02, -0.008], [-0.04, -0.045], [-0.09, -0.03], [-0.36, -0.13]], 0.02, '#573b25'), tube('x', 0.018, 0.26, 0.03, 0.05, 0, BLUE, 0.018, 9), jacket(0.16, 0.5, 0.05, 0.018), box(0.03, 0.18, 0.02, 0.13, -0.09, 0, BLUE)],
};
SMGS.FI = () => [wood([[-0.36, 0.0], [-0.08, 0.03], [0.16, 0.028], [0.16, 0.0], [0.02, -0.008], [-0.04, -0.045], [-0.09, -0.03], [-0.34, -0.13]], 0.021, '#5b3e27'), tube('x', 0.02, 0.3, 0.02, 0.052, 0, BLUE, 0.02, 9), jacket(0.17, 0.46, 0.05, 0.022), tube('z', 0.068, 0.05, 0.13, -0.06, 0, BLUE, 0.068, 16)]; // Suomi
SMGS.PL = SMGS.FR = null; // few had one: they carry the rifle
const legs = (x, y, l = 0.3) => [-1, 1].map((s) => rope([[x, y, 0], [x + 0.015, y - l * 0.5, s * 0.055], [x + 0.03, y - l, s * 0.1]], 0.0065, GREY, 5)).concat([-1, 1].map((s) => box(0.03, 0.008, 0.02, x + 0.035, y - l, s * 0.1, GREY)));
export const LMGS = {
  // MG 42: square pressed jacket with its slots, belt from the left
  DE: () => [flat([[-0.4, 0.045], [-0.38, 0.075], [-0.17, 0.066], [-0.17, 0.02], [-0.3, 0.0], [-0.39, -0.06]], 0.019, '#3a2c22'), box(0.36, 0.075, 0.05, 0.01, 0.045, 0, '#3d3e40'), box(0.2, 0.03, 0.06, 0.03, 0.09, 0, '#37383a'), flat([[-0.045, 0.01], [-0.01, 0.01], [-0.03, -0.08], [-0.065, -0.075]], 0.014, '#35271e'), box(0.54, 0.05, 0.044, 0.46, 0.05, 0, '#3f4042'), ...(lod.far ? [] : [0, 1, 2, 3, 4, 5, 6].flatMap((i) => [-1, 1].map((s) => box(0.045, 0.018, 0.002, 0.25 + i * 0.066, 0.05, s * 0.0226, '#0d0d0e')))), tube('x', 0.017, 0.08, 0.77, 0.05, 0, BLUE, 0.026, 9), legs(0.68, 0.03), ...(lod.far ? [] : Array.from({ length: 9 }, (_, i) => tube('x', 0.006, 0.055, 0.05, 0.07 - i * i * 0.0032, -0.04 - i * 0.013, '#a5823f', 0.003, 5)))],
  // DP-28: the pan on top
  SU: () => [wood([[-0.42, 0.03], [-0.14, 0.05], [-0.14, 0.012], [-0.05, -0.045], [-0.09, -0.055], [-0.2, -0.02], [-0.4, -0.09]], 0.021, '#5c3a21'), box(0.32, 0.06, 0.046, 0.02, 0.035, 0, '#35363a'), tube('y', 0.137, 0.026, 0.06, 0.09, 0, '#34363a', 0.132, 20), tube('y', 0.05, 0.02, 0.06, 0.11, 0, GREY, 0.045, 12), jacket(0.18, 0.56, 0.045, 0.026), tube('x', 0.012, 0.14, 0.62, 0.05, 0, BLUE, 0.012, 8), tube('x', 0.018, 0.09, 0.73, 0.05, 0, BLUE, 0.028, 9), legs(0.54, 0.02)],
  // BAR
  US: () => [wood([[-0.42, 0.01], [-0.12, 0.03], [-0.1, -0.01], [-0.4, -0.12]], 0.021, '#46301f'), flat([[-0.13, 0.02], [-0.13, 0.07], [0.22, 0.07], [0.22, 0.0], [0.0, -0.002]], 0.02, BLUE), flat([[-0.045, 0.0], [-0.01, 0.0], [-0.03, -0.085], [-0.065, -0.08]], 0.014, '#46301f'), box(0.06, 0.13, 0.022, 0.12, -0.06, 0, BLUE), wood([[0.22, 0.06], [0.44, 0.055], [0.44, 0.005], [0.22, -0.005]], 0.026, '#46301f'), tube('x', 0.011, 0.36, 0.62, 0.05, 0, BLUE, 0.01, 8), tube('x', 0.01, 0.2, 0.52, 0.015, 0, BLUE, 0.01, 7), legs(0.7, 0.04)],
  // Bren: curved magazine above, cone at the muzzle
  GB: () => [wood([[-0.42, 0.03], [-0.16, 0.05], [-0.16, 0.0], [-0.4, -0.1]], 0.022, '#5a3e26'), flat([[-0.18, 0.0], [-0.18, 0.065], [0.24, 0.07], [0.24, 0.015], [0.1, 0.0]], 0.021, '#333438'), flat([[-0.045, 0.0], [-0.01, 0.0], [-0.03, -0.085], [-0.065, -0.08]], 0.014, '#5a3e26'), flat([[0.05, 0.07], [0.11, 0.07], [0.135, 0.17], [0.18, 0.25], [0.125, 0.27], [0.075, 0.18]], 0.012, BLUE), tube('x', 0.013, 0.42, 0.44, 0.055, 0, BLUE, 0.011, 8), tube('x', 0.01, 0.34, 0.4, 0.02, 0, BLUE, 0.01, 7), tube('x', 0.012, 0.07, 0.68, 0.055, 0, BLUE, 0.024, 9), box(0.1, 0.02, 0.016, 0.3, 0.09, 0, '#5a3e26'), legs(0.56, 0.02)],
};
LMGS.YU = LMGS.GB; // both came from the Czech gun of Brno
SMGS.GR = SMGS.YU = null; LMGS.CS = LMGS.GB; SMGS.CS = SMGS.SU; // the Czechoslovaks: the gun of Brno itself, and what came from the east
LMGS.PL = LMGS.US; // the Poles had a Browning of their own
LMGS.FR = () => [wood([[-0.42, 0.03], [-0.14, 0.045], [-0.14, 0.0], [-0.4, -0.1]], 0.022, '#4f3621'), box(0.36, 0.06, 0.042, 0.04, 0.035, 0, '#333438'), flat([[-0.045, 0.0], [-0.01, 0.0], [-0.03, -0.085], [-0.065, -0.08]], 0.014, '#4f3621'), flat([[0.07, 0.07], [0.13, 0.07], [0.14, 0.24], [0.08, 0.24]], 0.012, BLUE), tube('x', 0.012, 0.44, 0.46, 0.05, 0, BLUE, 0.01, 8), wood([[0.22, 0.03], [0.42, 0.03], [0.42, -0.01], [0.22, -0.015]], 0.022, '#4f3621'), legs(0.6, 0.03)];
LMGS.IT = () => [wood([[-0.4, 0.03], [-0.14, 0.045], [-0.14, 0.0], [-0.38, -0.1]], 0.022, '#573b25'), box(0.38, 0.07, 0.05, 0.04, 0.04, 0, '#38393c'), box(0.09, 0.05, 0.12, 0.12, 0.04, 0.08, '#38393c'), tube('x', 0.02, 0.34, 0.4, 0.05, 0, BLUE, 0.018, 9), tube('x', 0.018, 0.08, 0.6, 0.05, 0, BLUE, 0.024, 9), legs(0.5, 0.02)];
LMGS.GR = LMGS.FR; SMGS.YP = SMGS.IT; LMGS.YP = LMGS.IT; // the Partisans fought with what they took

export function weapon(nat, arm) {
  const k = nat === 'FI' && arm === 'rifle' ? 'SU' : nat === 'FI' && arm === 'mg' ? 'SU' : nat, set = arm === 'smg' ? SMGS : arm === 'mg' ? LMGS : RIFLES, make = set[k] || RIFLES[k] || RIFLES.DE;
  return make().flat(9).filter(Boolean);
}
// a stick or an egg, as they threw them
export const grenade = (nat) => (nat === 'DE' ? [tube('y', 0.012, 0.24, 0, -0.02, 0, '#7a5c3a', 0.012, 6), tube('y', 0.034, 0.1, 0, 0.13, 0, '#4d5548', 0.034, 9)] : [solid(new THREE.SphereGeometry(0.034, 8, 6).scale(1, 1.25, 1), '#3f4530', true), box(0.012, 0.03, 0.012, 0, 0.045, 0, DULL)]);
