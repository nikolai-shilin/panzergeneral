// Hands the shapes that are defined in lib/three to Blender: node tools/blender/export.mjs <folder> <id>...
// <id>.json: what the model says of itself, and the places of its wheels and links; <id>.f32: for every corner its place, normal, colour, paint, movement and tag
import fs from 'node:fs';
import { MODELS } from '../../lib/three/models.js';
import { lod, tags } from '../../lib/three/build.js';
import { useFigures } from '../../lib/three/soldiers.js';

const root = new URL('../../', import.meta.url), [dir, ...ids] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true });
useFigures(JSON.parse(fs.readFileSync(new URL('public/models/figures-3.json', root)))); tags.on = true;
for (const id of ids.length ? ids : Object.keys(MODELS)) {
  lod.far = false; lod.hatches = []; tags.list = []; const m = MODELS[id](), out = [], layers = {}, { body, turret, glass, ...rest } = m; let at = 0;
  for (const [name, g] of Object.entries({ body, turret, glass })) if (g) {
    const q = g.index ? g.toNonIndexed() : g, n = q.attributes.position.count, A = new Float32Array(n * 16);
    for (const [k, o, w] of [['position', 0, 3], ['normal', 3, 3], ['color', 6, 3], ['paint', 9, 1], ['move', 10, 4], ['tag', 14, 2]]) { const a = q.attributes[k]; if (a) for (let i = 0; i < n; i++) for (let j = 0; j < w; j++) A[i * 16 + o + j] = a.array[i * w + j]; }
    layers[name] = [at, n]; at += n; out.push(Buffer.from(A.buffer));
  }
  fs.writeFileSync(`${dir}/${id}.f32`, Buffer.concat(out)); fs.writeFileSync(`${dir}/${id}.json`, JSON.stringify({ layers, info: { ...rest, hatches: lod.hatches }, places: tags.list }));
  console.log(id, Object.entries(layers).map(([k, [, n]]) => k + ' ' + n / 3).join(', '), '|', tags.list.length, Object.keys(rest).join());
}
