// Takes the ryc-regatta sailor (a MakeHuman body, CC0, dressed in Blender) apart for use as a soldier and writes
// public/models/figures-3.json: the body at rest, with the bones that move each point. lib/three/poses.js bends it.
//   node tools/figures/bake.mjs ../ryc-regatta
// Only the body, clothes, boots and hands are taken. The modern helmet, cap and glasses are left out; helmets, webbing
// and weapons are made in lib/three/soldiers.js and arms.js. Model frame: metres, x forward, y up, z to the right.
import fs from 'node:fs';
import zlib from 'node:zlib';
import path from 'node:path';

const src = path.join(process.argv[2] || '../ryc-regatta', 'public/game/crew.bin');
const raw = zlib.gunzipSync(fs.readFileSync(src)), buf = raw.buffer.slice(raw.byteOffset, raw.byteOffset + raw.length);
const len = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, len))), at = 4 + len;

const WANT = ['jacket', 'trousers', 'boot_l', 'boot_r', 'hand_l', 'hand_r', 'glove_l', 'glove_r', 'face', 'collar'];
const b64 = (a) => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64');
const out = { source: 'ryc-regatta crew.bin; body: MakeHuman (CC0)', regions: ['jacket', 'trousers', 'cap', 'boot', 'sole', 'hand', 'skin', 'lens', 'dark', 'tape', 'accent'], levels: {} };
for (const name of ['near', 'far']) {
  const L = head.levels[name], n = L.n, a = (T, o, k, m = n) => new T(buf.slice(at + o, at + o + m * k * T.BYTES_PER_ELEMENT));
  const P = a(Int16Array, L.p, 3), I = a(Uint16Array, L.i, 1, L.ni), R = a(Uint8Array, L.r, 1), C = a(Uint8Array, L.c, 3), si = a(Uint8Array, L.si, 4), sw = a(Uint8Array, L.sw, 4), N = a(Int8Array, L.nn, 3);
  const map = new Map(), idx = [];
  for (const part of WANT) { if (!L.parts[part] || (part.startsWith('glove') && L.parts.hand_l)) continue; const [s, c] = L.parts[part]; for (let i = s; i < s + c; i++) { if (!map.has(I[i])) map.set(I[i], map.size); idx.push(map.get(I[i])); } }
  const vs = [...map.keys()], take = (T, A, k, f = (x) => x) => b64(T.from(vs.flatMap((v) => Array.from({ length: k }, (_, q) => f(A[v * k + q])))));
  out.levels[name] = { n: vs.length, index: b64(Uint16Array.from(idx)), region: take(Uint8Array, R, 1), shade: b64(Uint8Array.from(vs, (v) => Math.round((C[v * 3] + C[v * 3 + 1] + C[v * 3 + 2]) / 3))),
    rest: take(Int16Array, P, 3, (x) => Math.round(x / 3.2767)), normal: take(Int8Array, N, 3), bone: take(Uint8Array, si, 4), weight: take(Uint8Array, sw, 4) };
}
fs.mkdirSync('public/models', { recursive: true }); fs.writeFileSync('public/models/figures-3.json', JSON.stringify(out));
console.log(Object.entries(out.levels).map(([k, l]) => `${k}: ${l.n} points`).join(', '));
