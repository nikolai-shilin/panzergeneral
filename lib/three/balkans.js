// Vehicles, guns and aircraft of the Balkan armies: Greek, Yugoslav, Partisan, the Italian ones of 1940, and the Czechoslovak ones. Most used what the
// bigger armies had built, so the shapes come from there and the paint tells them apart (SAME in baked.js). The light tank M3A3 is drawn here.
// These are the stand-ins; those with markings of their own come from tools/blender/lent.py.
import { join, box, tube, hull, block, cast, round, plate, bolts, both, road, sprocket, belt, barrel, digits, near, PAINT, STEEL, DARK, unmarked } from './build.js';
import { mg, browning, hatch, scope, lamp, guard, shovel, axe, cable, hook, grille, roll, can, pack, aerial } from './parts.js';
import { EARLY } from './early.js';
import { LATE } from './late.js';
import { GUNS } from './guns.js';
import { PLANES } from './planes.js';
import { flownBy } from './airframe.js';
import { LORRIES, uhlan } from './lorries.js';
import { CARS } from './cars.js';

const each = (n, x0, x1, f) => Array.from({ length: n }, (_, i) => f(x0 + ((x1 - x0) * i) / (n - 1), i));

// M3A3: two bogies a side, a large idler that runs on the ground, sloped plates all round, the turret long behind
function stuart() {
  const Z = 0.98, w = [1.12, 0.56, -0.28, -0.84];
  return { body: join([both((s) => [w.map((x) => road(x, 0.3, 0.25, s * Z, 0.2, { ribs: 5, hub: 0.32, tyre: 0.17 })), sprocket(1.86, 0.74, 0.3, s * Z, 0.28, { teeth: 14, holes: 0, hub: 0.36 }), road(-1.72, 0.4, 0.36, s * Z, 0.2, { ribs: 6, hub: 0.28, tyre: 0.13 }),
    each(3, 1.1, -0.85, (x) => tube('z', 0.075, 0.2, x, 0.93, s * Z, STEEL, 0.075, 10)), belt([[1.86, 0.74, 0.3], ...w.map((x) => [x, 0.3, 0.25]), [-1.72, 0.4, 0.36], [-0.85, 0.93, 0.075]], s * Z, 0.29, { pitch: 0.14, sag: 0.03, spans: 3, kind: 'rubber' }),
    [0.84, -0.56].map((x) => [hull([[x - 0.16, 0.42], [x + 0.16, 0.42], [x + 0.12, 0.8], [x - 0.12, 0.8]], 0.05).translate(0, 0, s * (Z - 0.19)), box(0.62, 0.09, 0.07, x, 0.36, s * (Z - 0.17)), tube('y', 0.07, 0.3, x + 0.09, 0.62, s * (Z - 0.16), STEEL, 0.07, 10), tube('y', 0.07, 0.3, x - 0.09, 0.62, s * (Z - 0.16), STEEL, 0.07, 10)]),
    plate([[1.55, 1.1, s * 0.8], [1.55, 1.1, s * 1.15], [2.12, 1.06, s * 1.15], [2.12, 1.06, s * 0.8]], 0.018), plate([[2.12, 1.06, s * 0.8], [2.12, 1.06, s * 1.15], [2.27, 0.84, s * 1.15], [2.27, 0.84, s * 0.8]], 0.018), box(3.7, 0.02, 0.32, -0.3, 1.06, s * 0.99),
    lamp(2.0, 1.2, s * 0.86, 0.075), guard(2.02, 1.22, s * 0.86, 0.13), digits('27', 0.24, 0.1, 1.33, s * 1.13, s, 0.42), can(-1.3, 1.6, s * 0.78, '#4b4c34', Math.PI / 2), hook(2.08, 0.62, s * 0.5)]),
    tube('z', 0.33, 1.4, 1.75, 0.76, 0, PAINT, 0.33, 24), hull([[1.95, 0.6], [1.7, 0.4], [-1.75, 0.4], [-2.05, 0.75], [-2.0, 1.08], [1.8, 1.08]], 0.76), hull([[2.05, 0.98], [1.2, 1.62], [-1.75, 1.62], [-2.2, 1.0]], (y) => 1.12 - Math.max(0, y - 1.05) * 0.42),
    both((s) => [hatch(1.02, 1.63, s * 0.4, 0.24), scope(1.2, 1.63, s * 0.4)]), mg(1.75, 1.25, 0.46, 0.3), bolts([1.92, 1.1, -0.95], [1.92, 1.1, 0.95], 12, [0.6, 0.8, 0]), grille(-1.35, 1.63, 0, 0.7, 1.1, 8), cable([[1.0, 1.64, 0.76], [0, 1.64, 0.8], [-1.5, 1.64, 0.76]]), shovel(-0.5, 1.64, -0.72, 0.9), axe(0.55, 1.64, -0.72), box(0.4, 0.34, 1.5, -2.08, 1.36, 0), roll(-2.1, 1.6, 0, 1.4, 0.12)]),
  turret: join([tube('y', 0.66, 0.06, 0, 0.01, 0, PAINT, 0.66, 22), block([[0.66, 0.36], [0.4, 0.66], [-0.5, 0.68], [-1.15, 0.5], [-1.15, -0.5], [-0.5, -0.68], [0.4, -0.66], [0.66, -0.36]], 0.03, 0.56, 0.93, -0.02), cast([[0.1, round([[0.82, 0.26], [0.5, 0.32], [0.5, -0.32], [0.82, -0.26]], 0.1)], [0.3, round([[0.94, 0.24], [0.5, 0.32], [0.5, -0.32], [0.94, -0.24]], 0.1)], [0.5, round([[0.78, 0.22], [0.5, 0.28], [0.5, -0.28], [0.78, -0.22]], 0.1)]], 1),
    barrel([[0, 0.3, 0.06, 0.05], [0.3, 1.25, 0.04, 0.034]], 0.9, 0.3), mg(0.92, 0.3, 0.16, 0.18), hatch(-0.12, 0.58, 0.28, 0.26), hatch(-0.12, 0.58, -0.28, 0.26), scope(0.3, 0.58, 0.26), browning(-0.6, 0.88, 0.0, 0.26), box(0.2, 0.12, 0.3, -1.0, 0.6, 0, DARK), near(() => [pack(-1.32, 0.12, 0.2, { yaw: Math.PI, seed: 3 }), pack(-1.32, 0.12, -0.22, { yaw: Math.PI, seed: 5 })]), aerial(-0.95, 0.56, 0.4, 1.7)]), pivot: [0.15, 1.63, 0], muzzle: [2.15, 0.3, 0] };
}
const { tanks: E, guns: G } = EARLY;
export const BALKANS = {
  tanks: { y_r35: E.f_h39, t_stu: stuart, t_t34: LATE.tanks.r_t3485, c_38: unmarked(E.g_38t), c_t34: LATE.tanks.r_t3485 },
  cars: { e_cav: () => uhlan('GR'), y_cav: () => uhlan('YU'), truck_GR: LORRIES.truck_IT, truck_YU: LORRIES.truck_FR, truck_YP: LORRIES.truck_IT, truck_CS: CARS.truck_SU },
  guns: { e_37: G.p_37, e_65: G.p_75, e_75: G.p_75, e_aa: GUNS.r_61k, y_37: G.p_37, y_75: G.p_75, y_40: GUNS.r_61k, t_47: G.r_45, t_75: G.p_75, t_37: GUNS.r_61k, c_37: G.p_37, c_zis: GUNS.r_zis, c_75: GUNS.g_lefh, c_aa: GUNS.r_61k },
  planes: { y_109: flownBy('YU', PLANES.g_109e), t_il2: PLANES.r_il2, i_87: flownBy('IT', PLANES.g_87b) },
};
