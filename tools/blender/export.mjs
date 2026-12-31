// Hands the shapes that are defined in lib/three to Blender: node tools/blender/export.mjs <folder> <id>...
// The men in open vehicles stay out of it: they are models of their own, and lib/three/seats.js, written here too, says where each sits.
// <id>.json: what the model says of itself, and the places of its wheels and links; <id>.f32: for every corner its place, normal, colour, paint, movement and tag
import fs from 'node:fs';
import { MODELS } from '../../lib/three/models.js';
import { lod, tags } from '../../lib/three/build.js';
import { CREWS } from '../../lib/three/more.js';
import { useFigures } from '../../lib/three/soldiers.js';

const root = new URL('../../', import.meta.url), [dir, ...ids] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true });
useFigures(JSON.parse(fs.readFileSync(new URL('public/models/figures-3.json', root)))); tags.on = true;
const seats = {};
for (const id of ids.length ? ids : Object.keys(MODELS)) {
  lod.far = false; lod.hatches = []; tags.list = []; const m = MODELS[id](), out = [], layers = {}, { body, turret, glass, ...rest } = m; let at = 0;
  for (const [name, g] of Object.entries({ body, turret, glass })) if (g) {
    let q = g.index ? g.toNonIndexed() : g; const T = q.attributes.tag.array, P = q.attributes.position.array, stay = [];
    for (let i = 0; i < P.length / 3; i += 3) { // a place for a man: feet, forward and up
      const t = T[i * 2], who = t > 0 && JSON.parse(tags.list[t - 1].kind).man; if (!who) { stay.push(i, i + 1, i + 2); continue; }
      const p = [...P.slice(i * 3, i * 3 + 9)], r = (v) => +v.toFixed(3); (seats[id] ||= []).push([name, ...who, r(p[0]), r(p[1]), r(p[2]), r(Math.atan2(p[2] - p[5], p[3] - p[0]))]);
    }
    q = q.setIndex(stay).toNonIndexed(); const n = q.attributes.position.count, A = new Float32Array(n * 16);
    for (const [k, o, w] of [['position', 0, 3], ['normal', 3, 3], ['color', 6, 3], ['paint', 9, 1], ['move', 10, 4], ['tag', 14, 2]]) { const a = q.attributes[k]; if (a) for (let i = 0; i < n; i++) for (let j = 0; j < w; j++) A[i * 16 + o + j] = a.array[i * w + j]; }
    layers[name] = [at, n]; at += n; out.push(Buffer.from(A.buffer));
  }
  fs.writeFileSync(`${dir}/${id}.f32`, Buffer.concat(out)); fs.writeFileSync(`${dir}/${id}.json`, JSON.stringify({ layers, info: { ...rest, hatches: lod.hatches }, places: tags.list }));
  console.log(id, Object.entries(layers).map(([k, [, n]]) => k + ' ' + n / 3).join(', '), '|', tags.list.length, Object.keys(rest).join());
}
// whoever has a crew in more.js borrows only the shape of his stand-in, not its men
if (!ids.length) fs.writeFileSync(new URL('lib/three/seats.js', root), `// Where the men of open vehicles and boats are: [part, who, pose, weapon, x, y, z of his feet, the way he looks]. Written by tools/blender/export.mjs.\nexport const SEATS = {\n${Object.entries(seats).filter(([k]) => !CREWS[k] || k === 'lcvp').map(([k, v]) => `  ${k}: ${JSON.stringify(v)},`).join('\n')}\n};\n`);
