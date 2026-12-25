// The vehicles, guns, aircraft and ships, built from published dimensions in metres. x forward, y up, z right, ground at 0.
// Each entry gives { body, turret?, pivot?, muzzle }: turret geometry turns about pivot; muzzle is where the shot leaves.
import * as THREE from 'three';
import './paint.js';
import { lod } from './build.js';
import { finish } from './finish.js';
import { TANKS as TANKS_43 } from './tanks.js';
import { CARS as CARS_43 } from './cars.js';
import { GUNS as GUNS_43 } from './guns.js';
import { PLANES as PLANES_43 } from './planes.js';
import { EARLY } from './early.js';
import { SHIPS } from './ships.js';

const TANKS = { ...TANKS_43, ...EARLY.tanks }, CARS = { ...CARS_43, ...EARLY.cars }, GUNS = { ...GUNS_43, ...EARLY.guns }, PLANES = { ...PLANES_43, ...EARLY.planes };
export const MODELS = { ...TANKS, ...CARS, ...GUNS, ...PLANES, ...SHIPS };
const cache = {}, BIG = 1.1;
// far: the plainer build, for when the camera is high up
export function model(id, far = false) {
  const key = far ? id + ':far' : id; if (cache[key]) return cache[key];
  lod.far = far; let m; try { m = MODELS[id](); } finally { lod.far = false; }
  if (m.turret && (id in TANKS || id in CARS)) { m.turret.scale(BIG, BIG, BIG); m.muzzle = m.muzzle.map((v) => v * BIG); } // a miniature's turret is a little too large for it
  const fly = id in PLANES; m.body = finish(m.body, { ground: !fly, lift: id in SHIPS ? 2 : 0, dry: id in GUNS ? 0.55 : Infinity, unit: id === 'u_dd' ? 8 : 1, detail: far ? 1.4 : 0.6 }); if (m.turret) m.turret = finish(m.turret, { ground: false, detail: far ? 1.4 : 0.6, lift: /^(g_88e?|r_61k|[pfb]_40)$/.test(id) ? 0 : 2 });
  return (cache[key] = m);
}

export const built = (id) => id in cache;

// A plain sky, horizon and field for paint, glass and steel to reflect; one small picture serves every model.
const airs = new WeakMap();
export function outdoors(renderer) {
  if (airs.has(renderer)) return airs.get(renderer);
  const s = new THREE.Scene(), g = new THREE.SphereGeometry(50, 32, 24), P = g.attributes.position, C = new Float32Array(P.count * 3), c = new THREE.Color(), stop = [[-1, '#3d382c'], [-0.12, '#5b5542'], [-0.01, '#6e6a58'], [0.03, '#dfe3e2'], [0.25, '#b4c4d2'], [1, '#6f8dac']].map(([y, v]) => [y, new THREE.Color(v)]);
  for (let i = 0; i < P.count; i++) { const y = P.getY(i) / 50; let k = 1; while (k < stop.length - 1 && y > stop[k][0]) k++; c.lerpColors(stop[k - 1][1], stop[k][1], Math.min(1, Math.max(0, (y - stop[k - 1][0]) / (stop[k][0] - stop[k - 1][0])))); const a = Math.atan2(P.getZ(i), P.getX(i)), glow = 1 + (y > 0 ? 0.9 * Math.max(0, Math.cos(a - 0.9)) ** 3 * (1 - y) : 0); C.set([c.r * glow, c.g * glow, c.b * glow], i * 3); }
  g.setAttribute('color', new THREE.BufferAttribute(C, 3)); s.add(new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.BackSide })));
  const pm = new THREE.PMREMGenerator(renderer), was = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; const t = pm.fromScene(s, 0.01).texture; renderer.toneMapping = was; pm.dispose(); g.dispose(); airs.set(renderer, t); return t;
}

// Paint as on a well-made miniature: clean, rich colours in crisp fields of camouflage, lighter where a plate faces the sky and
// deeper towards the ground, a pale brushed line along every edge, a dark wash in every corner, a few chips, mud and snow in
// shapes one can read. All of it is worked out in the model's own frame, so it stays put as the vehicle moves.
export const COATS = {
  SU: { base: '#566636', a: '#43532c', b: '#6f7a44', mix: 0.6 }, US: { base: '#6b6a34', a: '#565729', b: '#807a42', mix: 0.45 }, DE: { base: '#c0a057', a: '#5f7035', b: '#86482a', mix: 1 },
  AIR_SU: { base: '#5d7f63', a: '#3a5247', b: '#7f9a83', mix: 1, under: '#8fc0d8' }, AIR_US: { base: '#b4bcc2', a: '#a5adb5', b: '#c6ccd0', mix: 0.4, metal: 0.55 }, AIR_DE: { base: '#5f7468', a: '#38493f', b: '#4c5f5a', mix: 1, under: '#94b9c9' },
  // the first years of the war: Polish greens and sand, French three-colour, British khaki green, German gray
  PL: { base: '#7a7440', a: '#4d5a30', b: '#9a7f4c', mix: 1 }, FR: { base: '#66794a', a: '#7d5c36', b: '#b9a468', mix: 1 }, GB: { base: '#74703c', a: '#46532f', b: '#8a8148', mix: 0.8 }, DE40: { base: '#606b75', a: '#4c5660', b: '#737c83', mix: 0.45 },
  AIR_PL: { base: '#77743f', a: '#676436', b: '#858149', mix: 0.4, under: '#9cc3d2' }, AIR_FR: { base: '#76836a', a: '#6b5238', b: '#4b5b45', mix: 1, under: '#a5bcc8' }, AIR_GB: { base: '#5f7043', a: '#74573a', b: '#5f7043', mix: 1, under: '#b9d2d2' }, AIR_DE40: { base: '#5a6e58', a: '#3f5046', b: '#6d7f69', mix: 0.8, under: '#94b9c9' },
  SHIP: { base: '#6a8095', a: '#33465c', b: '#a0b3c0', mix: 1, unit: 8, ship: 1 }, BOAT: { base: '#7f918f', a: '#6b7e7f', b: '#93a4a0', mix: 0.4, unit: 1, ship: 0.35 },
};
// which paint a type wears
export const coatOf = (id, t) => (id === 'u_dd' ? 'SHIP' : id === 'lcvp' ? 'BOAT' : (t.mc === 'air' ? 'AIR_' : '') + (t.coat || t.nat));
export function coat(key, season, env = null) {
  const C = COATS[key], air = key.startsWith('AIR'), m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.0, envMap: env, envMapIntensity: 0.7 }), col = (v) => ({ value: new THREE.Color(v) });
  const u = { cBase: col(C.base), cA: col(C.a), cB: col(C.b), cMix: { value: C.mix }, cSnow: { value: season === 'snow' ? 1 : 0 }, cAir: { value: air ? 1 : 0 }, cMetal: { value: C.metal || 0 }, cUnit: { value: C.unit || 1 }, cShip: { value: C.ship || 0 }, cUnder: col(C.under || C.base), cDust: col(season === 'snow' ? '#a39b90' : '#b0925c'), cMud: col(season === 'snow' ? '#6b5f52' : '#5a4026') };
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float paint; attribute vec3 edge; uniform float cUnit; varying float vPaint, vHigh, vGlass, vCloth; varying vec3 vObj, vObjN, vEdge;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvCloth = step(7.5, paint); vPaint = paint - 8.0 * vCloth; vGlass = step(3.5, vPaint); vPaint -= 4.0 * vGlass; vHigh = step(1.5, vPaint); vPaint -= 2.0 * vHigh; vObj = position / cUnit; vObjN = normal; vEdge = edge;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying float vPaint, vHigh, vGlass, vCloth; varying vec3 vObj, vObjN, vEdge; uniform vec3 cBase, cA, cB, cDust, cMud, cUnder; uniform float cMix, cSnow, cAir, cMetal, cUnit, cShip; float gChip, gDirt, gRise = 0.0, gNear, gPix, gSnow;
float h3(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float n3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(h3(i), h3(i + vec3(1, 0, 0)), f.x), mix(h3(i + vec3(0, 1, 0)), h3(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(h3(i + vec3(0, 0, 1)), h3(i + vec3(1, 0, 1)), f.x), mix(h3(i + vec3(0, 1, 1)), h3(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
float f3(vec3 p) { return n3(p) * 0.6 + n3(p * 2.3 + 7.0) * 0.28 + n3(p * 5.1 + 3.0) * 0.12; }
float side3(vec3 d) { return min(d.x, min(d.y, d.z)); }
vec3 up3(float h, vec3 p, vec3 n) { vec3 a = dFdx(p), b = dFdy(p), r1 = cross(b, n), r2 = cross(n, a); float t = dot(a, r1); return (dFdx(h) * r1 + dFdy(h) * r2) * sign(t) / max(abs(t), 1e-9); }`).replace('#include <color_fragment>', `#include <color_fragment>
{ vec3 q = vObj + 40.0; gPix = length(fwidth(vObj)); float near = gNear = 1.0 - smoothstep(0.03, 0.12, gPix), close = 1.0 - smoothstep(0.005, 0.025, gPix), soft = max(0.012, gPix * 0.5);
  float outer = side3(vEdge), inner = side3(vEdge + 1000.0 * step(vEdge, vec3(50.0))) - 100.0;
  float fine = n3(q * 27.0), mid = n3(q * 5.0), big = f3(q * 0.8 + 3.0), brush = n3(vec3(q.x * 2.2, q.y * 9.0, q.z * 2.2) + n3(q * 1.7) * 2.0), sky = vObjN.y;
  // camouflage in fields with an edge one could have masked
  float w1 = f3(q * vec3(0.95, 0.8, 0.95)), w2 = f3(q.zxy * 0.9 + 11.0); vec3 c = cBase; c = mix(c, cA, smoothstep(0.515 - soft, 0.515 + soft, w1) * cMix); c = mix(c, cB, smoothstep(0.555 - soft, 0.555 + soft, w2) * cMix);
  if (cAir > 0.5) c = mix(c, cUnder, 1.0 - smoothstep(-0.3, -0.16, vObjN.y));
  // brushed light from above, deeper colour low down
  float tall = clamp(vObj.y / 2.6, 0.0, 1.0); c *= mix(0.8, 1.1, mix(tall, 0.8, max(cAir, vHigh))); c = mix(c, c * vec3(1.2, 1.17, 1.06) + 0.018, smoothstep(0.35, 0.9, sky)); c = mix(c, c * vec3(0.7, 0.74, 0.86), smoothstep(0.2, 0.9, -sky) * (1.0 - cAir));
  c *= 0.93 + 0.14 * smoothstep(0.35, 0.65, brush);
  if (cShip > 0.0) { // plates, a few runs of rust, and the red lead under the waterline
    float up = vObj.y * cUnit, k = n3(vec3(q.x * 9.0, q.y * 1.1, q.z * 9.0)), side = 1.0 - abs(sky); c *= 0.95 + 0.1 * h3(floor(vec3(q.x * 1.35, q.y * 3.2 + 0.4, step(0.0, vObj.z)))); c = mix(c, vec3(0.36, 0.14, 0.05), cShip * side * smoothstep(0.7, 0.76, k) * 0.55); c = mix(c, vec3(0.3, 0.075, 0.045), step(1.5, cUnit) * (1.0 - smoothstep(0.55, 0.62, up / sqrt(cUnit)))); }
  if (cAir > 0.5) { // skin in panels, each a little different, with inked joints
    vec2 g = vec2(vObj.x / 0.98 + 0.31, abs(vObj.z) > 0.62 ? vObj.z / 1.05 : atan(vObj.y, vObj.z) * 0.9), k = fract(g), w = max(vec2(0.011), fwidth(g) * 0.8), e = min(k, 1.0 - k);
    float line = max(1.0 - smoothstep(w.x * 0.6, w.x * 1.5, e.x), 1.0 - smoothstep(w.y * 0.6, w.y * 1.5, e.y)) * (1.0 - smoothstep(0.03, 0.09, gPix)); c *= 0.95 + (0.08 + 0.14 * cMetal) * h3(vec3(floor(g), step(0.0, vObjN.y)) + 7.0); c *= 1.0 - 0.5 * line * vPaint; gRise = -0.005 * line; }
  // the pale line along an edge, broken here and there, and the wash in the corners
  float wide = max(0.026, gPix * 1.25), edge = (1.0 - smoothstep(wide * 0.75, wide * 1.15, outer)) * smoothstep(0.2, 0.42, fine * 0.4 + mid * 0.6) * (1.0 - 0.45 * cAir); c = mix(c, c * 1.55 + vec3(0.075, 0.07, 0.05), edge * 0.8);
  float rub = n3(q * 6.0 + 5.0) * 0.7 + fine * 0.3, worn = step(0.66, rub) * (1.0 - smoothstep(0.03, 0.075, outer)); gChip = worn * near * vPaint * (1.0 - 0.7 * cAir); c = mix(c, vec3(0.12, 0.075, 0.05), gChip * 0.85);
  diffuseColor.rgb = mix(diffuseColor.rgb * (0.94 + 0.12 * brush), c * diffuseColor.rgb, vPaint); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * 1.5 + 0.02, edge * 0.45 * (1.0 - vPaint) * (1.0 - vCloth));
  float seam = 1.0 - smoothstep(0.0, max(0.05, gPix * 1.2), inner); diffuseColor.rgb *= mix(vec3(1.0), vec3(0.42, 0.38, 0.4), seam * 0.8);
  // mud with a wavy rim low down, a dusting on top, snow in caps
  float dirt = (1.0 - cAir) * step(-0.05, vObj.y) * (1.0 - cShip), shade = 0.35 + 0.65 * vColor.g / max(0.35, max(vColor.r, max(vColor.g, vColor.b))), rim = vObj.y + (big - 0.5) * 1.3 + (mid - 0.5) * 0.45, low = (1.0 - smoothstep(0.52 - soft * 2.0, 0.56 + soft * 2.0, rim)) * (1.0 - vHigh) * dirt;
  diffuseColor.rgb = mix(diffuseColor.rgb, cDust * shade, smoothstep(0.6, 0.95, sky) * smoothstep(0.5, 0.62, big) * 0.2 * dirt); diffuseColor.rgb = mix(diffuseColor.rgb, mix(cMud, cDust, 0.25 + 0.35 * smoothstep(0.45, 0.6, mid)) * shade, low * (0.42 + 0.28 * vPaint)); gDirt = low;
  gSnow = cSnow * smoothstep(0.5, 0.62, sky) * smoothstep(0.42, 0.47, big + (fine - 0.5) * 0.06) * (1.0 - 0.6 * cAir); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.91, 0.98), gSnow * 0.94); gDirt = max(gDirt, gSnow);
  if (vGlass > 0.5) { float glint = smoothstep(0.08, 0.1, abs(fract((vObj.x + vObj.y + vObj.z) * 1.1) - 0.5)); diffuseColor.rgb = mix(vColor.rgb * 1.6 + vec3(0.1, 0.16, 0.2), vColor.rgb, glint); gDirt = gChip = gRise = 0.0; }
  else if (vCloth > 0.5) { float fold = n3(vObj * vec3(15.0, 7.0, 15.0) + 5.0); diffuseColor.rgb *= 0.86 + 0.28 * smoothstep(0.38, 0.6, fold); diffuseColor.rgb *= 1.0 + 0.16 * smoothstep(0.1, 0.7, sky); gChip = 0.0; gRise = near * fold * 0.008; }
  else gRise += near * (gSnow * 0.03 + low * 0.012) - close * gChip * 0.002; }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + (1.0 - vPaint) * 0.12 + 0.22 * vCloth + 0.3 * gDirt - 0.22 * gChip - 0.36 * cMetal * vPaint - 0.72 * vGlass, 0.08, 1.0);').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = max(gChip * 0.7, cMetal * vPaint) * (1.0 - gDirt);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{ vec3 p = -vViewPosition, n0 = normal, lean = vec3(0.0); float r = clamp(gPix * 1.4, 0.028, 0.07);
  for (int i = 0; i < 3; i++) { float d = vEdge[i]; vec3 g = up3(d, p, n0); float l = length(g); if (d < 50.0 && l > 1e-5) lean -= g / l * pow(1.0 - clamp(d / r, 0.0, 1.0), 1.5); }
  normal = normalize(n0 + lean * 0.62 - clamp(up3(gRise * cUnit, p, n0) * 1.0, -0.7, 0.7)); }`);
    s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', 'outgoingLight += diffuseColor.rgb * vec3(0.75, 0.9, 1.1) * smoothstep(0.62, 0.78, 1.0 - max(dot(normal, normalize(vViewPosition)), 0.0)) * (0.3 + 0.7 * smoothstep(-0.2, 0.6, vObjN.y)) * 0.42;\n#include <opaque_fragment>');
  };
  return m;
}
