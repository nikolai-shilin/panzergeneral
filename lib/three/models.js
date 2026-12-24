// The vehicles, guns, aircraft and ships, built from published dimensions in metres. x forward, y up, z right, ground at 0.
// Each entry gives { body, turret?, pivot?, muzzle }: turret geometry turns about pivot; muzzle is where the shot leaves.
import * as THREE from 'three';
import { lod } from './build.js';
import { finish } from './finish.js';
import { TANKS } from './tanks.js';
import { CARS } from './cars.js';
import { GUNS } from './guns.js';
import { PLANES } from './planes.js';
import { SHIPS } from './ships.js';

export const MODELS = { ...TANKS, ...CARS, ...GUNS, ...PLANES, ...SHIPS };
const cache = {};
// far: the plainer build, for when the camera is high up
export function model(id, far = false) {
  const key = far ? id + ':far' : id; if (cache[key]) return cache[key];
  lod.far = far; let m; try { m = MODELS[id](); } finally { lod.far = false; } const fly = id in PLANES; m.body = finish(m.body, { ground: !fly, lift: id in SHIPS ? 2 : 0, detail: far ? 1.4 : 0.6 }); if (m.turret) m.turret = finish(m.turret, { ground: false, detail: far ? 1.4 : 0.6, lift: /^(g_88|r_61k)$/.test(id) ? 0 : 2 });
  return (cache[key] = m);
}

export const built = (id) => id in cache;

// Paint and weather, worked out in the model's own frame so that they stay put as the vehicle moves: camouflage, faded and
// streaked by rain, chipped to the primer and steel, with dust on what faces up, mud low down, and snow in winter.
export const COATS = {
  SU: { base: '#555b40', a: '#4b5138', b: '#62674b', mix: 0.35 }, US: { base: '#605d42', a: '#545139', b: '#6b684e', mix: 0.35 }, DE: { base: '#9c8b62', a: '#555b3e', b: '#6a4c39', mix: 1 },
  AIR_SU: { base: '#5d6a66', a: '#3f4a48', b: '#6f7d78', mix: 0.9, under: '#8fa9b8' }, AIR_US: { base: '#a7a8a6', a: '#9c9d9b', b: '#b3b3b0', mix: 0.4, metal: 0.55 }, AIR_DE: { base: '#59615e', a: '#3d4643', b: '#4b5450', mix: 0.9, under: '#93a5ad' },
};
export function coat(key, season) {
  const C = COATS[key], air = key.startsWith('AIR'), m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.78, metalness: 0.08 }), col = (v) => ({ value: new THREE.Color(v) });
  const u = { cBase: col(C.base), cA: col(C.a), cB: col(C.b), cMix: { value: C.mix }, cSnow: { value: season === 'snow' ? 1 : 0 }, cAir: { value: air ? 1 : 0 }, cMetal: { value: C.metal || 0 }, cUnder: col(C.under || C.base), cDust: col(season === 'snow' ? '#8b8780' : season === 'sand' ? '#a8956f' : '#85724f'), cMud: col(season === 'snow' ? '#6d675e' : season === 'sand' ? '#8d7852' : '#584630') };
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float paint; varying float vPaint, vHigh; varying vec3 vObj, vObjN;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvHigh = step(1.5, paint); vPaint = paint - 2.0 * vHigh; vObj = position; vObjN = normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying float vPaint, vHigh; varying vec3 vObj, vObjN; uniform vec3 cBase, cA, cB, cDust, cMud, cUnder; uniform float cMix, cSnow, cAir, cMetal; float gChip, gDirt;
float h3(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float n3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(h3(i), h3(i + vec3(1, 0, 0)), f.x), mix(h3(i + vec3(0, 1, 0)), h3(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(h3(i + vec3(0, 0, 1)), h3(i + vec3(1, 0, 1)), f.x), mix(h3(i + vec3(0, 1, 1)), h3(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
float f3(vec3 p) { return n3(p) * 0.6 + n3(p * 2.3 + 7.0) * 0.28 + n3(p * 5.1 + 3.0) * 0.12; }`).replace('#include <color_fragment>', `#include <color_fragment>
{ vec3 q = vObj + 40.0; float near = 1.0 - smoothstep(0.02, 0.09, length(fwidth(vObj)));
  float w1 = f3(q * vec3(1.15, 0.9, 1.15)), w2 = f3(q.zxy * 1.05 + 11.0), big = f3(q * 0.8 + 3.0), mid = n3(q * 6.0);
  vec3 c = mix(cBase, cA, smoothstep(0.52, 0.57, w1) * cMix * 0.92); c = mix(c, cB, smoothstep(0.55, 0.6, w2) * cMix * 0.85);
  if (cAir > 0.5) c = mix(c, cUnder, 1.0 - smoothstep(-0.35, -0.1, vObjN.y));
  c *= 0.88 + 0.24 * big; c = mix(c, vec3(dot(c, vec3(0.34, 0.5, 0.16))) * 1.12, 0.12 * smoothstep(0.4, 0.7, mid)); // faded unevenly
  float side = 1.0 - abs(vObjN.y), streak = n3(vec3(q.x * 13.0, q.y * 0.9, q.z * 13.0)); c *= 1.0 - 0.2 * side * smoothstep(0.55, 0.85, streak) * (1.0 - cAir); // rain has run down the plates
  gChip = smoothstep(0.735, 0.76, n3(q * 17.0) * 0.55 + n3(q * 4.0 + 9.0) * 0.45) * near * vPaint * (1.0 - 0.75 * cAir); c = mix(c, vec3(0.115, 0.1, 0.09), gChip * 0.8);
  diffuseColor.rgb = mix(diffuseColor.rgb, c * diffuseColor.rgb, vPaint); diffuseColor.rgb *= 0.93 + 0.14 * n3(q * 30.0) * near + 0.07 * (1.0 - near);
  float low = 1.0 - smoothstep(0.25, 1.25, vObj.y + (big - 0.5) * 0.9 + (mid - 0.5) * 0.3), top = smoothstep(0.6, 0.95, vObjN.y) * smoothstep(0.35, 0.7, big * 0.7 + mid * 0.3), shade = 0.35 + 0.65 * vColor.g / max(0.35, max(vColor.r, max(vColor.g, vColor.b)));
  gDirt = (1.0 - cAir) * step(-0.05, vObj.y); low *= 1.0 - vHigh;
  diffuseColor.rgb = mix(diffuseColor.rgb, cDust * (0.75 + 0.4 * mid) * shade, top * 0.34 * gDirt); diffuseColor.rgb = mix(diffuseColor.rgb, mix(cMud, cDust, mid) * shade, low * 0.6 * gDirt); gDirt *= low;
  if (cSnow > 0.5) diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.89, 0.93), smoothstep(0.55, 0.95, vObjN.y) * smoothstep(0.38, 0.6, big) * 0.88 * (1.0 - 0.6 * cAir)); }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + 0.2 * gDirt - 0.3 * gChip - 0.4 * cMetal * vPaint, 0.2, 1.0);').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = max(max(metalnessFactor, gChip * 0.6), cMetal * vPaint);');
  };
  return m;
}
