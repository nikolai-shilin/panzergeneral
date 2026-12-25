// Poses the ryc-regatta sailor (a MakeHuman body, CC0, dressed in Blender) as a soldier and writes public/models/figures-2.json.
//   node tools/figures/bake.mjs ../ryc-regatta
// Only the body, clothes, boots and hands are taken. The modern helmet, cap and glasses are left out; helmets, webbing
// and weapons are made in lib/three/soldiers.js. Model frame: metres, x forward, y up, z to the right, feet at y = 0.
import fs from 'node:fs';
import zlib from 'node:zlib';
import path from 'node:path';
import * as THREE from 'three';

const src = path.join(process.argv[2] || '../ryc-regatta', 'public/game/crew.bin');
const raw = zlib.gunzipSync(fs.readFileSync(src)), buf = raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.length);
const len = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, len))), at = 4 + len;
const V = (x, y, z) => new THREE.Vector3(x, y, z), Q = (x = 0, y = 0, z = 0) => new THREE.Quaternion().setFromEuler(new THREE.Euler(x, y, z, 'YZX'));

// Joints in the model at rest. Bones: body, waist, upper, head, then hip/knee/ankle left and right, arms, elbows, wrists.
const t = 0.12, arm = (s, l) => V(0, 0.47 - l * Math.cos(t), s * (0.2 + l * Math.sin(t)));
const J = [V(0, 0, 0), V(0, 0.07, 0), V(0, 0.24, 0), V(0, 0.56, 0), ...[-1, 1].flatMap((s) => [V(0, 0.07, s * 0.095), V(0, -0.37, s * 0.095), V(0, -0.81, s * 0.095)]),
  arm(-1, 0), arm(1, 0), arm(-1, 0.27), arm(1, 0.27), arm(-1, 0.485), arm(1, 0.485)];

// lean and curl are radians forward. foot: [ankle, toe pitch]. hands: where the fists close. aim: the rifle's direction.
const POSES = {
  advance: { y: 0.82, lean: 0.2, curl: 0.2, feet: [[V(0.34, 0.1, -0.1), 0.05], [V(-0.38, 0.22, 0.1), -0.7]], grip: V(0.16, 1.06, 0.16), fore: V(0.4, 1.2, -0.14) },
  stand: { y: 0.86, lean: 0.06, curl: 0.06, turn: -0.35, feet: [[V(0.2, 0.08, -0.14), 0], [V(-0.2, 0.08, 0.16), 0]], grip: V(0.24, 1.36, 0.1), fore: V(0.52, 1.38, 0.05) },
  kneel: { y: 0.5, lean: 0.1, curl: 0.1, turn: -0.3, feet: [[V(0.3, 0.08, -0.16), 0], [V(-0.4, 0.13, 0.14), -1.2]], grip: V(0.26, 0.98, 0.1), fore: V(0.54, 1.0, 0.04) },
  prone: { y: 0.17, lean: 1.42, curl: -0.25, feet: [[V(-0.84, 0.1, -0.2), -1.35], [V(-0.82, 0.1, 0.24), -1.35]], grip: V(0.66, 0.24, 0.1), fore: V(0.92, 0.27, 0.02) },
  crew: { y: 0.52, lean: 0.3, curl: 0.15, feet: [[V(0.28, 0.08, -0.17), 0], [V(-0.36, 0.13, 0.15), -1.2]], grip: V(0.5, 0.84, 0.16), fore: V(0.5, 0.86, -0.14), empty: true },
  // crews and passengers: on a bench with the rifle between the knees, standing with it across the chest, at a gun or a wheel
  sit: { y: 0.52, lean: 0.1, curl: 0.16, feet: [[V(0.44, 0.08, -0.15), 0], [V(0.36, 0.08, 0.15), 0]], grip: V(0.44, 0.62, 0.08), fore: V(0.41, 0.9, -0.05) },
  wait: { y: 0.875, lean: 0.03, curl: 0.12, turn: 0.1, feet: [[V(0.08, 0.08, -0.14), 0], [V(-0.08, 0.08, 0.14), 0]], grip: V(0.2, 1.02, 0.14), fore: V(0.25, 1.28, -0.12) },
  serve: { y: 0.86, lean: 0.08, curl: 0.12, feet: [[V(0.14, 0.08, -0.16), 0], [V(-0.18, 0.08, 0.16), 0]], grip: V(0.42, 1.24, 0.13), fore: V(0.42, 1.24, -0.13), empty: true },
};

function skin(p) {
  const M = [], q = [], pos = [], body = Q(0, p.turn || 0, -p.lean);
  const put = (i, quat, where) => { q[i] = quat; pos[i] = where; M[i] = new THREE.Matrix4().compose(where, quat, V(1, 1, 1)).multiply(new THREE.Matrix4().makeTranslation(-J[i].x, -J[i].y, -J[i].z)); };
  const hang = (i, k) => J[i].clone().sub(J[k]).applyQuaternion(q[k]).add(pos[k]);
  put(0, body, V(0, p.y, 0)); put(1, body.clone().multiply(Q(0, 0, -p.curl * 0.4)), hang(1, 0)); put(2, body.clone().multiply(Q(0, 0, -p.curl)), hang(2, 1)); put(3, Q(0, 0, -0.06), hang(3, 2));
  // two bones from a joint to a target, the middle joint towards the pole
  const reach = (a, b, c, from, target, pole, end) => {
    const S = pos[a] = hang(a, from), l1 = J[a].distanceTo(J[b]), l2 = J[b].distanceTo(J[c]), d = target.clone().sub(S), D = Math.min(d.length(), l1 + l2 - 0.004); d.normalize();
    const c1 = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D), side = pole.clone().addScaledVector(d, -pole.dot(d)).normalize();
    const E = S.clone().addScaledVector(d, l1 * c1).addScaledVector(side, l1 * Math.sqrt(Math.max(0, 1 - c1 * c1))), T = S.clone().addScaledVector(d, D);
    const turn = (i, k, base, to) => { const r = J[k].clone().sub(J[i]).normalize().applyQuaternion(base); return new THREE.Quaternion().setFromUnitVectors(r, to.clone().sub(i === a ? S : E).normalize()).multiply(base); };
    put(a, turn(a, b, q[from], E), S); put(b, turn(b, c, q[a], T), E); put(c, end || q[b], T);
  };
  p.feet.forEach(([f, pitch], j) => reach(4 + j * 3, 5 + j * 3, 6 + j * 3, 0, f, p.lean > 1 ? V(0.1, -1, (j * 2 - 1) * 0.3) : V(1, 0.15, (j * 2 - 1) * 0.12), Q(0, (j * -2 + 1) * 0.15, pitch)));
  [p.fore, p.grip].forEach((h, j) => { const s = j * 2 - 1, back = h.clone().add(p.empty ? V(-0.05, 0, 0) : V(-0.03, -0.03, 0)); reach(10 + j, 12 + j, 14 + j, 2, back, V(-0.25, -1, s * 0.75)); });
  return { M, head: M[3] };
}

const WANT = ['jacket', 'trousers', 'boot_l', 'boot_r', 'hand_l', 'hand_r', 'glove_l', 'glove_r', 'face', 'collar'];
const b64 = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64');
const out = { source: 'ryc-regatta crew.bin; body: MakeHuman (CC0)', regions: ['jacket', 'trousers', 'cap', 'boot', 'sole', 'hand', 'skin', 'lens', 'dark', 'tape', 'accent'], levels: {}, poses: {} };
for (const [k, p] of Object.entries(POSES)) out.poses[k] = { grip: p.grip.toArray(), fore: p.fore.toArray(), empty: !!p.empty, head: skin(p).head.elements.map((x) => +x.toFixed(4)) };
for (const name of ['near', 'far']) {
  const L = head.levels[name], n = L.n, a = (T, o, k, m = n) => new T(buf.slice(at + o, at + o + m * k * T.BYTES_PER_ELEMENT));
  const P = a(Int16Array, L.p, 3), I = a(Uint16Array, L.i, 1, L.ni), R = a(Uint8Array, L.r, 1), C = a(Uint8Array, L.c, 3), si = a(Uint8Array, L.si, 4), sw = a(Uint8Array, L.sw, 4), N = a(Int8Array, L.nn, 3);
  const map = new Map(), idx = [];
  for (const part of WANT) { if (!L.parts[part] || (part.startsWith('glove') && L.parts.hand_l)) continue; const [s, c] = L.parts[part]; for (let i = s; i < s + c; i++) { if (!map.has(I[i])) map.set(I[i], map.size); idx.push(map.get(I[i])); } }
  const vs = [...map.keys()], lv = { n: vs.length, index: b64(Uint16Array.from(idx)), region: b64(Uint8Array.from(vs, (v) => R[v])), shade: b64(Uint8Array.from(vs, (v) => Math.round((C[v * 3] + C[v * 3 + 1] + C[v * 3 + 2]) / 3))), rest: b64(Int16Array.from(vs.flatMap((v) => [0, 1, 2].map((q) => Math.round(P[v * 3 + q] / 3.2767))))), poses: {} }; // rest: the unposed body, by which belts, straps and boots are laid out
  for (const [k, p] of Object.entries(POSES)) {
    const { M } = skin(p), pos = new Int16Array(vs.length * 3), nor = new Int8Array(vs.length * 3), v = V(), w = V(), s = V();
    vs.forEach((o, i) => {
      s.set(0, 0, 0); w.set(0, 0, 0); let sum = 0;
      for (let j = 0; j < 4; j++) { const g = sw[o * 4 + j]; if (!g) continue; sum += g; const m = M[si[o * 4 + j]]; s.addScaledVector(v.set(P[o * 3], P[o * 3 + 1], P[o * 3 + 2]).divideScalar(32767).applyMatrix4(m), g); w.addScaledVector(v.set(N[o * 3], N[o * 3 + 1], N[o * 3 + 2]).transformDirection(m), g); }
      s.divideScalar(sum); w.normalize(); pos.set([s.x, s.y, s.z].map((x) => Math.round(x * 10000)), i * 3); nor.set([w.x, w.y, w.z].map((x) => Math.round(x * 127)), i * 3);
    });
    lv.poses[k] = { p: b64(pos), n: b64(nor) };
  }
  out.levels[name] = lv;
}
fs.mkdirSync('public/models', { recursive: true }); fs.writeFileSync('public/models/figures-2.json', JSON.stringify(out));
console.log(Object.entries(out.levels).map(([k, l]) => `${k}: ${l.n} points`).join(', '));
