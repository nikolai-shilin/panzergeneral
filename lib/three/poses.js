// How a soldier stands, runs, fires and falls. Each pose is a handful of targets: where the hips are, how the back bends, where
// the feet and hands go. The limbs are solved from those, and the body's points follow the bones.
// Model frame: metres, x forward, y up, z to the right, feet at y = 0.
import * as THREE from 'three';

const V = (x, y, z) => new THREE.Vector3(x, y, z), Q = (x = 0, y = 0, z = 0) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'YZX'));
// Joints in the model at rest. Bones: body, waist, upper, head, then hip/knee/ankle left and right, arms, elbows, wrists.
const t = 0.12, arm = (s, l) => V(0, 0.47 - l * Math.cos(t), s * (0.2 + l * Math.sin(t)));
export const J = [V(0, 0, 0), V(0, 0.07, 0), V(0, 0.24, 0), V(0, 0.56, 0), ...[-1, 1].flatMap((s) => [V(0, 0.07, s * 0.095), V(0, -0.37, s * 0.095), V(0, -0.81, s * 0.095)]),
  arm(-1, 0), arm(1, 0), arm(-1, 0.27), arm(1, 0.27), arm(-1, 0.485), arm(1, 0.485)];

// lean and curl are radians forward, turn to the side, nod and look for the head, tip lays the cheek on the stock. feet: [ankle, toe pitch]. grip and fore: where
// the right and the left fist close; the weapon lies along the line between them. knees and elbows: which way they point.
const GAIT = 16;
export const POSES = {
  stand: { y: 0.86, lean: 0.08, curl: 0.1, turn: -0.4, nod: 0.12, tip: 0.24, feet: [[V(0.2, 0.08, -0.14), 0], [V(-0.2, 0.08, 0.16), 0]], grip: V(0.31, 1.41, 0.105), fore: V(0.585, 1.42, 0.065) },
  kneel: { y: 0.5, lean: 0.12, curl: 0.13, turn: -0.35, nod: 0.12, tip: 0.24, feet: [[V(0.3, 0.08, -0.16), 0], [V(-0.4, 0.13, 0.14), -1.2]], grip: V(0.34, 1.03, 0.105), fore: V(0.615, 1.04, 0.06) },
  prone: { y: 0.17, lean: 1.42, curl: -0.25, feet: [[V(-0.84, 0.1, -0.2), -1.35], [V(-0.82, 0.1, 0.24), -1.35]], grip: V(0.66, 0.24, 0.1), fore: V(0.92, 0.27, 0.02) },
  crew: { y: 0.52, lean: 0.3, curl: 0.15, feet: [[V(0.28, 0.08, -0.17), 0], [V(-0.36, 0.13, 0.15), -1.2]], grip: V(0.5, 0.84, 0.16), fore: V(0.5, 0.86, -0.14), empty: true },
  // standing easy: the weapon across the body or slung low; looking about
  rest: { y: 0.875, lean: 0.02, curl: 0.05, turn: -0.15, look: 0.35, feet: [[V(0.1, 0.08, -0.16), 0], [V(-0.12, 0.08, 0.15), 0]], grip: V(0.17, 0.98, 0.17), fore: V(0.3, 1.13, -0.13) },
  watch: { y: 0.55, lean: 0.12, curl: 0.12, turn: 0.1, look: -0.3, feet: [[V(0.32, 0.08, -0.15), 0], [V(-0.36, 0.13, 0.15), -1.2]], grip: V(0.22, 0.72, 0.17), fore: V(0.42, 0.86, -0.08) },
  // crews and passengers: on a bench with the rifle between the knees, standing with it across the chest, at a gun or a wheel
  sit: { y: 0.52, lean: 0.1, curl: 0.16, feet: [[V(0.44, 0.08, -0.15), 0], [V(0.36, 0.08, 0.15), 0]], grip: V(0.44, 0.62, 0.08), fore: V(0.41, 0.9, -0.05) },
  wait: { y: 0.875, lean: 0.03, curl: 0.12, turn: 0.1, feet: [[V(0.08, 0.08, -0.14), 0], [V(-0.08, 0.08, 0.14), 0]], grip: V(0.2, 1.02, 0.14), fore: V(0.25, 1.28, -0.12) },
  serve: { y: 0.86, lean: 0.08, curl: 0.12, feet: [[V(0.14, 0.08, -0.16), 0], [V(-0.18, 0.08, 0.16), 0]], grip: V(0.42, 1.24, 0.13), fore: V(0.42, 1.24, -0.13), empty: true },
  hatch: { y: 0.875, lean: 0.03, curl: 0.06, look: 0.25, feet: [[V(0.03, 0.08, -0.1), 0], [V(-0.03, 0.08, 0.1), 0]], grip: V(0.23, 1.13, 0.22), fore: V(0.23, 1.13, -0.22), empty: true }, // a commander, his hands on the rim
  scan: { y: 0.875, lean: 0.05, curl: 0.08, turn: 0.45, look: 0.35, feet: [[V(0.03, 0.08, -0.1), 0], [V(-0.03, 0.08, 0.1), 0]], grip: V(0.22, 1.13, 0.24), fore: V(0.1, 0.92, -0.24), empty: true }, // one hand on the rim, looking out to the side
  duck: { y: 0.875, lean: 0.14, curl: 0.2, turn: -0.3, look: -0.4, feet: [[V(0.03, 0.08, -0.1), 0], [V(-0.03, 0.08, 0.1), 0]], grip: V(0.1, 0.94, 0.22), fore: V(0.25, 1.13, -0.2), empty: true }, // leaning on the other, bent forward
  ride: { y: 0.86, lean: 0.06, curl: 0.12, feet: [[V(0.12, 0.12, -0.36), 0.18], [V(0.12, 0.12, 0.36), 0.18]], grip: V(0.36, 1.1, 0.07), fore: V(0.4, 1.12, -0.07), empty: true },
  // a loader: bent over the ammunition, then up with a round in the arms
  stoop: { y: 0.66, lean: 0.85, curl: 0.3, feet: [[V(0.16, 0.08, -0.2), 0], [V(-0.14, 0.09, 0.2), -0.15]], grip: V(0.6, 0.5, 0.14), fore: V(0.62, 0.5, -0.16), empty: true },
  carry: { y: 0.84, lean: 0.02, curl: 0.05, feet: [[V(0.24, 0.08, -0.12), 0], [V(-0.24, 0.12, 0.13), -0.35]], grip: V(0.3, 1.1, 0.15), fore: V(0.34, 1.12, -0.16), empty: true },
  // going to ground, and going down for good: on the back, or on the face
  dive: { y: 0.42, lean: 0.95, curl: 0.05, feet: [[V(-0.06, 0.12, -0.17), -0.7], [V(-0.62, 0.16, 0.17), -1.2]], grip: V(0.52, 0.5, 0.16), fore: V(0.78, 0.52, -0.06) },
  back1: { y: 0.7, lean: -0.35, curl: -0.1, nod: -0.3, feet: [[V(0.36, 0.09, -0.15), 0.2], [V(0.02, 0.08, 0.17), 0]], grip: V(0.12, 1.22, 0.5), fore: V(0.2, 1.38, -0.5), empty: true },
  back2: { y: 0.3, lean: -0.95, curl: 0.1, nod: 0.1, feet: [[V(0.62, 0.1, -0.17), 0.3], [V(0.4, 0.08, 0.2), 0]], grip: V(-0.4, 0.55, 0.58), fore: V(-0.42, 0.7, -0.6), empty: true },
  back3: { y: 0.12, lean: -1.5, curl: 0.02, nod: 0.3, feet: [[V(0.8, 0.09, -0.24), 1.1], [V(0.5, 0.08, 0.24), 0.1]], grip: V(-0.55, 0.07, 0.62), fore: V(-0.12, 0.07, -0.55), empty: true },
  face1: { y: 0.62, lean: 0.5, curl: 0.25, nod: 0.5, feet: [[V(0.12, 0.08, -0.14), 0], [V(-0.4, 0.14, 0.15), -1.0]], grip: V(0.3, 0.72, 0.16), fore: V(0.36, 0.78, -0.14), empty: true },
  face2: { y: 0.36, lean: 1.0, curl: 0.1, nod: 0.3, feet: [[V(-0.45, 0.12, -0.17), -1.2], [V(-0.6, 0.12, 0.18), -1.2]], grip: V(0.62, 0.3, 0.26), fore: V(0.66, 0.26, -0.24), empty: true },
  face3: { y: 0.13, lean: 1.52, curl: 0, nod: 0.25, look: 0.9, feet: [[V(-0.84, 0.1, -0.22), -1.4], [V(-0.72, 0.1, 0.3), -1.4]], grip: V(0.5, 0.06, 0.52), fore: V(0.85, 0.06, -0.36), empty: true },
  // an arm back with a grenade, and the arm through
  wind: { y: 0.8, lean: -0.12, curl: -0.1, turn: -0.7, feet: [[V(0.36, 0.08, -0.12), 0], [V(-0.3, 0.09, 0.16), -0.2]], grip: V(-0.42, 1.52, 0.3), fore: V(0.4, 1.25, -0.25), empty: true },
  hurl: { y: 0.78, lean: 0.4, curl: 0.2, turn: 0.45, feet: [[V(0.4, 0.08, -0.12), 0], [V(-0.42, 0.2, 0.14), -0.8]], grip: V(0.66, 1.32, 0.02), fore: V(0.02, 0.95, -0.35), empty: true },
};
// a run bent low with the weapon at the ready: one full stride of a runner recorded on film, from the CMU Graphics Lab Motion Capture
// Database (docs/style.md), in GAIT steps. Millimetres and thousandths: hips, lean, turn, and x, y, z and pitch of the left and right foot
const RUN = [[923,294,-102,-453,225,-82,-1053,68,252,61,-396],
  [939,298,-118,-549,308,-80,-1188,217,192,62,54],
  [932,308,-129,-591,408,-77,-1288,255,158,71,264],
  [916,306,-139,-568,477,-75,-1021,199,127,80,177],
  [880,320,-126,-458,546,-69,-833,50,104,93,90],
  [858,353,-105,-312,539,-62,-966,-109,103,95,0],
  [860,347,-62,-229,494,-61,-1222,-218,119,94,-93],
  [882,320,-16,-123,390,-63,-1132,-366,167,87,-409],
  [906,300,39,19,268,-67,-625,-487,227,73,-914],
  [918,282,62,179,179,-72,-204,-566,308,64,-1124],
  [907,306,73,241,134,-71,40,-590,400,60,-1159],
  [890,300,67,199,102,-63,30,-557,452,61,-1028],
  [862,316,58,50,80,-71,0,-452,498,61,-860],
  [854,348,21,-113,86,-78,-89,-302,480,61,-975],
  [865,352,-16,-220,108,-82,-231,-219,440,62,-1235],
  [896,325,-59,-349,163,-83,-605,-95,350,61,-930]];
RUN.forEach((r, i) => {
  const [y, lean, turn, ax, ay, az, ap, bx, by, bz, bp] = r.map((v) => v / 1000), up = y - 0.92, sway = Math.sin(((i + 9) / GAIT) * 6.2832);
  POSES['run' + i] = { y, lean, curl: 0.14, turn, nod: -0.12, feet: [[V(ax, ay, az), ap], [V(bx, by, bz), bp]], grip: V(0.25 + 0.05 * sway, 1.12 + up * 1.4, 0.17 - 0.03 * sway), fore: V(0.5 + 0.03 * sway, 1.26 + up * 1.4, -0.1 - 0.04 * sway) };
});
export const STRIDE = GAIT;
POSES.advance = POSES.run0;

const FIST = [0.076, 0.03]; // from the wrist to the middle of a closed hand: along the arm, and in from the palm
// The figure's hands hang open. This closes them, once, in the body at rest: the fingers are wound round a bar 5 cm thick
export function close(L) {
  const R = L.rest, N = L.normal, knuckle = -0.085, mid = 0.262, turnR = 0.036;
  for (let i = 0; i < L.n; i++) {
    const y = R[i * 3 + 1] / 10000, s = Math.sign(R[i * 3 + 2]), z = R[i * 3 + 2] / 10000 * s, x = R[i * 3] / 10000; if (z < 0.18 || y > -0.03) continue;
    if (z < 0.236 && x > 0.03) { R[i * 3] = (0.036 + (x - 0.036) * 0.5) * 10000; continue; } if (y > knuckle) continue; // the thumb lies along the bar
    const d = knuckle - y, a = Math.min(2.7, d / turnR), rad = Math.max(0.02, Math.min(0.05, turnR + z - mid + d * 0.13)), c = Math.cos(a), t2 = Math.sin(a), ny = N[i * 3 + 1], nz = N[i * 3 + 2] * s;
    R[i * 3 + 1] = (knuckle - rad * t2) * 10000; R[i * 3 + 2] = s * (mid - turnR + rad * c) * 10000; N[i * 3 + 1] = -nz * t2 + ny * c; N[i * 3 + 2] = s * (nz * c + ny * t2);
  }
}
export function skin(p) {
  const M = [], q = [], pos = [], body = Q(0, p.turn || 0, -p.lean);
  const put = (i, quat, where) => { q[i] = quat; pos[i] = where; M[i] = new THREE.Matrix4().compose(where, quat, V(1, 1, 1)).multiply(new THREE.Matrix4().makeTranslation(-J[i].x, -J[i].y, -J[i].z)); };
  const hang = (i, k) => J[i].clone().sub(J[k]).applyQuaternion(q[k]).add(pos[k]);
  put(0, body, V(0, p.y, 0)); put(1, body.clone().multiply(Q(0, 0, -p.curl * 0.4)), hang(1, 0)); put(2, body.clone().multiply(Q(0, 0, -p.curl)), hang(2, 1));
  const down = Math.abs(p.lean) > 1.45 && p.empty; put(3, down ? q[2].clone().multiply(Q(p.look || 0, 0, -(p.nod || 0))) : Q(p.tip || 0, p.look || 0, -0.06 - (p.nod || 0)), hang(3, 2)); // a man who is up keeps his eyes level
  // two bones from a joint to a target, the middle joint towards the pole
  const reach = (a, b, c, from, target, pole, end, ext = 0) => { // ext: how far past the last joint the target lies, for a fist
    const S = pos[a] = hang(a, from), l1 = J[a].distanceTo(J[b]), l2 = J[b].distanceTo(J[c]) + ext, d = target.clone().sub(S), D = Math.min(d.length(), l1 + l2 - 0.004); d.normalize();
    const c1 = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), side = pole.clone().addScaledVector(d, -pole.dot(d)).normalize();
    const E = S.clone().addScaledVector(d, l1 * c1).addScaledVector(side, l1 * Math.sqrt(Math.max(0, 1 - c1 * c1))), T = S.clone().addScaledVector(d, D);
    const turn = (i, k, base, to) => { const r = J[k].clone().sub(J[i]).normalize().applyQuaternion(base); return new THREE.Quaternion().setFromUnitVectors(r, to.clone().sub(i === a ? S : E).normalize()).multiply(base); };
    if (ext) T.addScaledVector(T.clone().sub(E).normalize(), -ext); put(a, turn(a, b, q[from], E), S); put(b, turn(b, c, q[a], T), E); put(c, end || q[b], T); return [E, T];
  };
  // a fist round the weapon: along says which way the bar in the fist runs, from the little finger to the thumb. The forearm turns
  // half of the way, the wrist the rest, and the arm is set again so that the bar lies inside the fingers and not in the palm
  const fist = (j, h, pole, along) => {
    const s = j * 2 - 1, set = (to) => reach(10 + j, 12 + j, 14 + j, 2, to, pole, null, FIST[0]), roll = ([E, T]) => { const f = T.clone().sub(E).normalize(), flat = (v) => v.addScaledVector(f, -v.dot(f)).normalize(), x = flat(V(1, 0, 0).applyQuaternion(q[12 + j])), w = flat(along.clone()), a = Math.atan2(x.clone().cross(w).dot(f), x.dot(w)); return new THREE.Quaternion().setFromAxisAngle(f, a); };
    let R = roll(set(h)); const inward = V(0, 0, -s).applyQuaternion(q[12 + j]).applyQuaternion(R), at = set(h.clone().addScaledVector(inward, -FIST[1])); R = roll(at); const half = new THREE.Quaternion().slerp(R, 0.5), arm = q[12 + j]; put(12 + j, half.multiply(arm), at[0]); put(14 + j, R.multiply(arm), at[1]);
  };
  p.feet.forEach(([f, pitch], j) => { const s = j * 2 - 1; reach(4 + j * 3, 5 + j * 3, 6 + j * 3, 0, f, p.lean > 1 ? V(0.1, -1, s * 0.3) : p.lean < -0.8 ? V(0.5, 1, s * 0.25) : V(1, 0.15, s * 0.12), Q(0, -s * 0.15, pitch)); });
  const line = p.fore.clone().sub(p.grip).normalize(), up = V(0, 1, 0).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(1, 0, 0), line));
  [p.fore, p.grip].forEach((h, j) => { const s = j * 2 - 1; if (!p.empty) return fist(j, h.clone().addScaledVector(up, j ? -0.02 : 0.026), V(-0.25, -1, s * 0.75), j ? up.clone().addScaledVector(line, 0.55) : line); const back = h.clone().add(p.empty ? V(-0.05, 0, 0) : V(-0.03, -0.03, 0)); reach(10 + j, 12 + j, 14 + j, 2, back, Math.abs(p.lean) > 1.3 && p.empty ? V(0, 0.3, s) : V(-0.25, -1, s * 0.75)); });
  return M;
}
// the points of a level of the figure in a pose: { p, n } in metres and unit normals
export function bend(L, name) {
  L.poses ||= {}; if (L.poses[name]) return L.poses[name];
  const M = skin(POSES[name]).map((m) => m.elements), P = new Float32Array(L.n * 3), N = new Float32Array(L.n * 3);
  for (let i = 0; i < L.n; i++) {
    const x = L.rest[i * 3] / 10000, y = L.rest[i * 3 + 1] / 10000, z = L.rest[i * 3 + 2] / 10000, a = L.normal[i * 3], b = L.normal[i * 3 + 1], c = L.normal[i * 3 + 2]; let px = 0, py = 0, pz = 0, nx = 0, ny = 0, nz = 0, sum = 0;
    for (let j = 0; j < 4; j++) { const g = L.weight[i * 4 + j]; if (!g) continue; sum += g; const e = M[L.bone[i * 4 + j]]; px += g * (e[0] * x + e[4] * y + e[8] * z + e[12]); py += g * (e[1] * x + e[5] * y + e[9] * z + e[13]); pz += g * (e[2] * x + e[6] * y + e[10] * z + e[14]); nx += g * (e[0] * a + e[4] * b + e[8] * c); ny += g * (e[1] * a + e[5] * b + e[9] * c); nz += g * (e[2] * a + e[6] * b + e[10] * c); }
    const l = Math.hypot(nx, ny, nz) || 1; P.set([px / sum, py / sum, pz / sum], i * 3); N.set([nx / l, ny / l, nz / l], i * 3);
  }
  return (L.poses[name] = { p: P, n: N });
}
// where the weapon lies in his hands
export const grip = (M) => new THREE.Matrix4().compose(M.grip, new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), M.fore.clone().sub(M.grip).normalize()), new THREE.Vector3(1, 1, 1));
