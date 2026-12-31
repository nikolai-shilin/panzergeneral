// The vehicles, guns, aircraft and ships, built from published dimensions in metres. x forward, y up, z right, ground at 0.
// Each entry gives { body, turret?, pivot?, muzzle }: turret geometry turns about pivot; muzzle is where the shot leaves.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { TYPES } from '../game/data.js';
import { lod } from './build.js';
import { dress, SHOW } from './dress.js';
import { finish } from './finish.js';
import { TANKS as TANKS_43 } from './tanks.js';
import { CARS as CARS_43 } from './cars.js';
import { GUNS as GUNS_43 } from './guns.js';
import { PLANES as PLANES_43 } from './planes.js';
import { MORE, CREWS } from './more.js';
import { EARLY } from './early.js';
import { LATE } from './late.js';
import { LORRIES } from './lorries.js';
import { BALKANS } from './balkans.js';
import { SHIPS } from './ships.js';
import { SEATS } from './seats.js';
import { baked, shape, plain, bones, told, SHEET, SAME } from './baked.js';

const TANKS = { ...TANKS_43, ...EARLY.tanks, ...LATE.tanks, ...MORE.tanks, ...BALKANS.tanks }, CARS = { ...CARS_43, ...EARLY.cars, ...LATE.cars, ...LORRIES, ...BALKANS.cars }, GUNS = { ...GUNS_43, ...EARLY.guns, ...LATE.guns, ...BALKANS.guns }, PLANES = { ...PLANES_43, ...MORE.planes, ...BALKANS.planes };
export const isGun = (id) => id in GUNS;
export const MODELS = { ...TANKS, ...CARS, ...GUNS, ...PLANES, ...SHIPS };
const cache = {};
// far: the plainer build, for when the camera is high up
export function model(id, far = false) {
  const key = far ? id + ':far' : id; if (cache[key]) return cache[key];
  if (baked(id)) return (cache[key] = blender(id, far));
  lod.far = far; lod.hatches = []; let m; try { m = MODELS[id](); } finally { lod.far = false; } const fly = id in PLANES; m.body = finish(m.body, { ground: !fly, lift: id in SHIPS ? 2 : 0, dry: id in GUNS ? 0.55 : Infinity, unit: id === 'u_dd' ? 8 : 1, detail: far ? 1.4 : 0.6 }); if (m.turret) m.turret = finish(m.turret, { ground: false, detail: far ? 1.4 : 0.6, lift: /^(g_88e?|r_61k|[pfby]_40|e_aa|t_37)$/.test(id) ? 0 : 2 });
  if (!far && dressed(id)) { const on = dress(id, m, lod.hatches, TYPES[id].dress || TYPES[id].nat); for (const k of ['body', 'turret']) if (on[k].length) { const g = mergeGeometries([m[k], ...on[k].map((q) => finish(q, { ground: false, detail: 9 }))]); g.computeBoundingSphere(); m[k] = g; } }
  return (cache[key] = m);
}
// a model made in Blender (baked.js); what its crew adds is still made here
function blender(id, far) {
  const m = shape(id, far); m.seats = SAME[id] ? [...(SEATS[SAME[id]] || []), ...(CREWS[SAME[id]] || [])].map(([part, , ...at]) => [part, TYPES[id].nat, ...at]) : [...(SEATS[id] || []), ...(CREWS[id] || [])]; if (far || !dressed(id)) return m;
  const flat = (g) => g && g.toNonIndexed(), on = dress(id, { body: flat(m.body), turret: flat(m.turret) }, m.hatches, TYPES[id].dress || TYPES[id].nat, { stowage: !!m.stow, seats: m.seats });
  for (const k of ['body', 'turret']) if (on[k].length) { const g = mergeGeometries([m[k], ...on[k].map((q) => plain(finish(q, { ground: false, detail: 9 })))]); g.computeBoundingSphere(); m[k] = g; }
  return m;
}
told.add((id) => { delete cache[id]; delete cache[id + ':far']; }); // its file has come: the stand-in goes
export const dressed = (id) => !!TYPES[id] && (id in TANKS || (id in CARS && TYPES[id].mc === 'track'));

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

// Paint and weather, worked out in the model's own frame so that they stay put as the vehicle moves: sprayed camouflage, faded
// and streaked by rain, worn to primer and steel along the edges, with dirt in the corners, dust on what faces up, mud low
// down, and snow in winter. The same functions raise the surface: rounded edges, weld beads, rolled and cast grain, caked mud.
export const COATS = {
  SU: { base: '#4c4c33', a: '#42432b', b: '#59573d', mix: 0.4 }, US: { base: '#4d4933', a: '#433f2b', b: '#59533c', mix: 0.4 }, DE: { base: '#94835a', a: '#4d553a', b: '#5b4233', mix: 0.9 },
  AIR_SU: { base: '#5d6a66', a: '#3f4a48', b: '#6f7d78', mix: 0.9, under: '#8fa9b8', cut: 1 }, AIR_US: { base: '#c3c5c6', a: '#b9bbbc', b: '#cbccca', mix: 0.4, metal: 0.92 }, AIR_DE: { base: '#59615e', a: '#3d4643', b: '#4b5450', mix: 0.9, under: '#93a5ad', cut: 2 },
  // the first years of the war: Polish greens and sand, French three-colour, British khaki green, German gray
  PL: { base: '#5d583a', a: '#40472e', b: '#75664a', mix: 0.9 }, FR: { base: '#525b41', a: '#5c4a35', b: '#85795a', mix: 0.95, patch: 1 }, GB: { base: '#57533a', a: '#3c442f', b: '#666046', mix: 0.75 }, DE40: { base: '#4d5358', a: '#43494e', b: '#575d61', mix: 0.4 },
  AIR_PL: { base: '#5b583c', a: '#504d35', b: '#656246', mix: 0.4, under: '#93a9b2' }, AIR_FR: { base: '#5f665c', a: '#544637', b: '#434c40', mix: 0.9, under: '#98a7af' }, AIR_GB: { base: '#434c34', a: '#65513a', b: '#434c34', mix: 1, under: '#a3b4b4', cut: 1 }, AIR_DE40: { base: '#4c5a4d', a: '#3c473f', b: '#5b685b', mix: 0.9, under: '#93a5ad', cut: 2 },
  IT: { base: '#9c8a5f', a: '#5d6242', b: '#7d6a48', mix: 0.55 }, AIR_IT: { base: '#93825c', a: '#4b5639', b: '#6f6243', mix: 0.9, under: '#a3afb2', cut: 3 },
  // what the armies wore in the desert, in place of the coat they wore elsewhere
  DESERT_GB: { base: '#ab9566', a: '#7d7053', b: '#b8a578', mix: 0.45 }, DESERT_DE40: { base: '#a08c62', a: '#8a7a58', b: '#ae9b70', mix: 0.4 }, DESERT_DE: { base: '#a08c62', a: '#8a7a58', b: '#ae9b70', mix: 0.4 },
  DESERT_AIR_GB: { base: '#8f7a50', a: '#5a4a34', b: '#8f7a50', mix: 1, under: '#7f9bb0', cut: 1 }, DESERT_AIR_DE40: { base: '#a18c62', a: '#8f7d57', b: '#a99569', mix: 0.5, under: '#8aa3b4' },
  AIR_GREEN: { base: '#4d5438', a: '#2e332b', b: '#4d5438', mix: 0.95, under: '#8fa9b8', cut: 1 }, // Soviet ground attack aircraft and bombers, and the fighters of 1941
  AIR_GREY: { base: '#434c34', a: '#697175', b: '#434c34', mix: 1, under: '#98a3a6', cut: 1 }, // the RAF over Europe from late 1941
  FI: { base: '#5a615a', a: '#4c534d', b: '#676d64', mix: 0.4 },
  // the Balkan armies: Greek brown green, Yugoslav brown, and whatever paint the captured vehicles of the Partisans came in
  GR: { base: '#5c5840', a: '#4c4b37', b: '#69644a', mix: 0.4 }, YU: { base: '#56503b', a: '#474432', b: '#665c44', mix: 0.55 }, YP: { base: '#4d4a35', a: '#403f2c', b: '#5a563f', mix: 0.45 },
  HU: { base: '#4a5036', a: '#66563a', b: '#85764f', mix: 0.85 }, // Hungarian green with brown and ochre patches
  CS: { base: '#4f5136', a: '#444a30', b: '#5d5a3f', mix: 0.45 }, // Czechoslovak green
  AIR_GR: { base: '#5b5d40', a: '#6f6446', b: '#474b36', mix: 0.9, under: '#9aabb4' }, AIR_YU: { base: '#4f5a44', a: '#6a6048', b: '#3f4a3a', mix: 0.9, under: '#93a5ad' }, AIR_YP: { base: '#5d6a66', a: '#3f4a48', b: '#6f7d78', mix: 0.9, under: '#8fa9b8', cut: 1 },
  SHIP: { base: '#8b969c', a: '#7d888f', b: '#98a2a7', mix: 0.35, unit: 8, ship: 1 }, BOAT: { base: '#7b8683', a: '#6d7876', b: '#8a9491', mix: 0.35, unit: 1, ship: 0.35 },
};
// cut: how an aircraft's colours meet. 1 broad bands with firm edges, 2 straight-edged splinters with soft spots down the sides,
// 3 small green spots on sand; none: clouds of colour, as on the vehicles
// Parts that only some vehicles show (dress.js) fold up to nothing on the others. What each vehicle shows is packed above its
// tone, in the red of the instance colour; a model drawn by itself shows its first number, its commander and its stowage.
const FLAGS = `${SHEET}attribute float paint;
#ifdef USE_INSTANCING_COLOR
#define SHOWN floor(instanceColor.r / 4.0)
#else
#define SHOWN ${(SHOW.commander + SHOW.stowage).toFixed(1)}
#endif
float bitOf(float f, float b) { return mod(floor(f / b), 2.0); }
// Wheels, tracks, barrels and limbs (mark() in build.js). motion: metres rolled on the left and on the right, metres of recoil, and
// how far the front wheels are turned; for an aircraft the last is the propeller's angle, for a soldier the first is the step.
#ifdef MAN
attribute vec4 bone, weight; uniform highp sampler2D cBones;
#else
attribute vec4 move;
#endif
#ifdef USE_INSTANCING
attribute vec4 motion;
#else
const vec4 motion = vec4(0.0);
#endif
vec2 spin(vec2 v, float a) { float c = cos(a), s = sin(a); return vec2(v.x * c - v.y * s, v.x * s + v.y * c); }
#ifdef MAN
// a soldier (rig() in baked.js). motion: the row of the pose he comes from, of the one he goes to, and how far he is
vec4 limb0 = vec4(0.0), limb1 = vec4(0.0), limb2 = vec4(0.0); bool bent = false;
// every man has a face of his own (motion.w): how broad, how long in the jaw, what nose
vec3 lots() { return fract(motion.w * vec3(7.13, 13.7, 3.31)) * 2.0 - 1.0; }
void face(inout vec3 p) {
  if (motion.w == 0.0 || bone[0] != 3.0 || p.y > 0.72) return; vec3 q = lots(); float up = 1.0 - smoothstep(0.69, 0.72, p.y), jaw = 1.0 - smoothstep(0.6, 0.665, p.y), neck = smoothstep(0.545, 0.59, p.y);
  p.z *= 1.0 + up * neck * (0.05 * q.x + 0.09 * jaw * q.y); p.y -= 0.007 * jaw * neck * q.z; p.x += neck * (0.006 * jaw * q.y + 0.005 * q.z * smoothstep(0.095, 0.115, p.x) * smoothstep(0.65, 0.66, p.y) * up);
}
void act(inout vec3 p, bool dir) {
  if (!dir) face(p);
  if (!bent) { bent = true; for (int i = 0; i < 4; i++) { float w = weight[i]; if (w == 0.0) continue; int x = int(bone[i] + 0.5) * 3, a = int(motion.x + 0.5), b = int(motion.y + 0.5);
    limb0 += w * mix(texelFetch(cBones, ivec2(x, a), 0), texelFetch(cBones, ivec2(x, b), 0), motion.z); limb1 += w * mix(texelFetch(cBones, ivec2(x + 1, a), 0), texelFetch(cBones, ivec2(x + 1, b), 0), motion.z); limb2 += w * mix(texelFetch(cBones, ivec2(x + 2, a), 0), texelFetch(cBones, ivec2(x + 2, b), 0), motion.z); } }
  vec4 q = vec4(p, dir ? 0.0 : 1.0); p = vec3(dot(limb0, q), dot(limb1, q), dot(limb2, q));
}
#else
void act(inout vec3 p, bool dir) {
  float w = move.w, d = position.z > 0.0 ? motion.y : motion.x;
  if (w < -2.5) { if (!dir) p += move.xyz * motion.x; }
  else if (w < -1.5) { vec2 o = dir ? vec2(0.0) : move.yz; p.yz = o + spin(p.yz - o, motion.w); }
  else if (w < -0.5) { if (!dir) p += move.xyz * motion.z; }
  else if (w > 1.95) { if (!dir) p += move.xyz * fract(-d / (w - 2.0)); }
  else if (w > 0.5) { vec2 o = dir ? vec2(0.0) : move.xy; p.xy = o + spin(p.xy - o, -d / move.z);
    if (w > 1.1) { vec2 q = dir ? vec2(0.0) : vec2(move.x, sign(position.z) * (w - 1.2) * 4.0); p.xz = q + spin(p.xz - q, -motion.w); } }
}
#endif`;
const part = (v) => v.replace('#include <common>', '#include <common>\n' + FLAGS).replace('#include <begin_vertex>', `#include <begin_vertex>
{ float code = floor((paint + 0.01) / 16.0), f = SHOWN, on = code < 0.5 ? 1.0 : code < 4.5 ? step(abs(mod(f, 4.0) - code + 1.0), 0.25) : code < 5.5 ? bitOf(f, ${SHOW.commander}.0) : code < 6.5 ? bitOf(f, ${SHOW.stowage}.0) : bitOf(f, ${SHOW.foliage}.0); transformed *= on; act(transformed, false); }`);
const TONE = `vColor = vec4(color.rgb, 1.0);
#ifdef USE_INSTANCING_COLOR
vColor.rgb *= vec3(mod(instanceColor.r, 4.0), instanceColor.gb);
#endif
#ifdef MAN
if (motion.w != 0.0 && abs(paint - 12.0) < 0.1) { vec3 q = lots(); vColor.rgb *= mix(vec3(0.88, 0.83, 0.80), vec3(1.05, 1.04, 1.04), q.x * 0.5 + 0.5); // weather and birth; and some have not shaved
  float beard = (1.0 - smoothstep(0.645, 0.67, position.y)) * smoothstep(0.585, 0.6, position.y) * smoothstep(0.02, 0.05, position.x); if (bone[0] == 3.0) vColor.rgb *= 1.0 - beard * max(0.0, q.y + 0.35) * vec3(0.30, 0.27, 0.23); }
#endif`;
export function shade(man = false) { const m = new THREE.MeshDepthMaterial(); if (man) m.defines = { ...m.defines, MAN: '' }; m.onBeforeCompile = (s) => { if (man) s.uniforms.cBones = { value: bones() }; s.vertexShader = part(s.vertexShader); }; return m; } // the same for the shadows
// the clear hoods of aircraft: seen through from the front, a mirror of the sky at a flat angle
export function glazing(env) {
  const m = new THREE.MeshStandardMaterial({ color: '#a9bcc4', roughness: 0.06, metalness: 0, envMap: env, envMapIntensity: 1.5, transparent: true, opacity: 0.2, depthWrite: false, side: THREE.DoubleSide });
  m.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', '#include <opaque_fragment>\ngl_FragColor.a = clamp(opacity + 0.65 * pow(1.0 - abs(dot(normalize(vViewPosition), normal)), 2.5) + max(0.0, dot(totalSpecular, vec3(0.33)) - 0.25), 0.0, 0.92);'); }; return m;
}
// which paint a type wears
export const coatOf = (id, t) => (id === 'u_dd' ? 'SHIP' : id === 'b_typ' ? 'AIR_GREY' : ['r_il2', 't_il2', 'r_pe2', 'r_i16'].includes(id) ? 'AIR_GREEN' : id === 'lcvp' ? 'BOAT' : id.startsWith('h_') ? 'HU' : (t.mc === 'air' ? 'AIR_' : '') + (t.coat || t.nat));
// sheet: the picture that came with a model from Blender. Its edges, corners and shade are read from there
export function coat(key, season, env = null, sheet = null, tint = null, man = false, worn = null, low = 1) { // man: he is bent on the graphics card; low: how far up the mud comes, less on a gun, which nobody drives through it
  const C = (season === 'desert' && COATS['DESERT_' + key]) || COATS[key], air = key.startsWith('AIR'), m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: air ? 0.56 : 0.74, metalness: 0.0, envMap: env, envMapIntensity: C.metal ? 1.15 : worn && !air ? 0.75 : air ? 0.7 : 0.42 }), col = (v) => ({ value: new THREE.Color(v) });
  const u = { cBase: col(C.base), cA: col(C.a), cB: col(C.b), cMix: { value: C.mix }, cSnow: { value: season === 'snow' ? 1 : 0 }, cAir: { value: air ? 1 : 0 }, cMetal: { value: C.metal || 0 }, cUnit: { value: C.unit || 1 }, cLow: { value: low }, cShip: { value: C.ship || 0 }, cCut: { value: C.cut || 0 }, cPatch: { value: C.patch || 0 }, cUnder: col(C.under || C.base), cDust: col(season === 'snow' ? '#8b8780' : season === 'desert' ? '#b9a479' : season === 'sand' ? '#a8956f' : '#8a7858'), cMud: col(season === 'snow' ? '#6d675e' : season === 'desert' ? '#a08a60' : season === 'sand' ? '#8d7852' : '#463826') };
  if (sheet) { m.defines = { ...m.defines, BAKED: '' }; u.cSheet = { value: sheet }; if (worn) { m.defines.WORN = ''; u.cWorn = { value: worn }; } if (tint) { m.defines.TINT = ''; u.cTint = { value: tint }; } } if (man) { m.defines.MAN = ''; u.cBones = { value: bones() }; }
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = part(s.vertexShader).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\nact(objectNormal, true);').replace('#include <color_vertex>', TONE).replace('#include <common>', '#include <common>\n\n#ifdef BAKED\nvarying vec2 vSheet;\n#else\nattribute vec3 edge; varying vec3 vEdge;\n#endif\nuniform float cUnit; varying float vPaint, vHigh, vGlass, vCloth; varying vec3 vObj, vObjN;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPaint = mod(paint + 0.01, 16.0) - 0.01; vCloth = step(7.5, vPaint); vPaint -= 8.0 * vCloth; vGlass = step(3.5, vPaint); vPaint -= 4.0 * vGlass; vHigh = step(1.5, vPaint); vPaint -= 2.0 * vHigh; vObj = position / cUnit; vObjN = normal;\n#ifdef MAN\nvObj.y += 0.89; vObjN = objectNormal;\n#endif\n#ifdef BAKED\nvSheet = uv * SHEET_UV;\n#else\nvEdge = edge;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
#ifdef BAKED
varying vec2 vSheet; uniform sampler2D cSheet;
#ifdef WORN
uniform sampler2D cWorn; vec3 gWorn;
#endif
#ifdef TINT
uniform sampler2D cTint;
#endif
#else
varying vec3 vEdge;
#endif
varying float vPaint, vHigh, vGlass, vCloth; varying vec3 vObj, vObjN; uniform vec3 cBase, cA, cB, cDust, cMud, cUnder; uniform float cCut, cPatch, cMix, cSnow, cAir, cMetal, cUnit, cShip, cLow; float gChip, gDirt, gRise = 0.0, gMark = 0.0, gNear, gPix, gSnow; vec3 gSheet;
float h3(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
float n3(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(mix(h3(i), h3(i + vec3(1, 0, 0)), f.x), mix(h3(i + vec3(0, 1, 0)), h3(i + vec3(1, 1, 0)), f.x), f.y), mix(mix(h3(i + vec3(0, 0, 1)), h3(i + vec3(1, 0, 1)), f.x), mix(h3(i + vec3(0, 1, 1)), h3(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
float f3(vec3 p) { return n3(p) * 0.6 + n3(p * 2.3 + 7.0) * 0.28 + n3(p * 5.1 + 3.0) * 0.12; }
float side3(vec3 d) { return min(d.x, min(d.y, d.z)); }
vec3 up3(float h, vec3 p, vec3 n) { vec3 a = dFdx(p), b = dFdy(p), r1 = cross(b, n), r2 = cross(n, a); float t = dot(a, r1); return (dFdx(h) * r1 + dFdy(h) * r2) * sign(t) / max(abs(t), 1e-9); }`).replace('#include <color_fragment>', `#include <color_fragment>
{ vec3 q = vObj + 40.0; gPix = length(fwidth(vObj)); float near = gNear = 1.0 - smoothstep(0.02, 0.09, gPix), close = 1.0 - smoothstep(0.004, 0.02, gPix);
#ifdef BAKED
  gSheet = vSheet.x > 1.5 ? vec3(0.5) : texture2D(cSheet, vSheet).rgb; float open = min(1.0, gSheet.b * 2.0), outer = 0.045 * (1.0 - clamp(gSheet.b * 2.0 - 1.0, 0.0, 1.0)), inner = open * 0.24 - 0.02; diffuseColor.rgb *= 0.14 + 0.86 * open * (0.55 + 0.45 * open);
#ifdef WORN
  gWorn = vSheet.x > 1.5 ? vec3(0.12, 0.5, 0.66) : texture2D(cWorn, vSheet).rgb;
#endif
#ifdef TINT
  vec3 tint = vSheet.x > 1.5 ? vec3(1.0) : texture2D(cTint, vSheet).rgb;
#endif
#else
  float outer = side3(vEdge), inner = side3(vEdge + 1000.0 * step(vEdge, vec3(50.0))) - 100.0, open = 1.0;
#endif
  float fine = n3(q * 31.0), grit = n3(q * 90.0), mid = n3(q * 6.0), big = f3(q * 0.8 + 3.0);
  float w1 = f3(q * vec3(1.15, 0.9, 1.15)) + (fine - 0.5) * 0.03, w2 = f3(q.zxy * 1.05 + 11.0) + (fine - 0.5) * 0.03;
  vec3 c = mix(cBase, cA, smoothstep(0.5, 0.57 - 0.045 * step(4.0, cUnit), w1) * cMix * 0.9); c = mix(c, cB, smoothstep(0.54, 0.61 - 0.045 * step(4.0, cUnit), w2) * cMix * 0.85);
#ifdef WORN
  if (cCut < 0.5 && cMix > 0.5 && cUnit < 4.0) { // sprayed by the crew: bands that wander and part, their edges a hand wide at most
    vec3 o = q * vec3(1.0, 1.25, 1.0); o += 0.42 * vec3(n3(q * 1.7), n3(q * 1.7 + 5.0), n3(q * 1.7 + 9.0)); float e = 0.016 + 0.012 * mid, b1 = 0.105 * n3(q * 0.9 + 2.0) + 0.02 - abs(n3(o * 1.05 + 4.0) - 0.5), b2 = 0.10 * n3(q * 0.9 + 17.0) + 0.015 - abs(n3(o.zxy * 0.95 + 23.0) - 0.5); b1 += (fine - 0.5) * 0.016; b2 += (fine - 0.5) * 0.016;
    if (cPatch > 0.5) { b1 = n3(o * 0.95 + 4.0) - 0.56 + (fine - 0.5) * 0.012; b2 = n3(o.zxy * 0.9 + 23.0) - 0.58 + (fine - 0.5) * 0.012; e = 0.007; }
    c = mix(cBase, cB, smoothstep(-e, e, b2) * cMix); c = mix(c, cA, smoothstep(-e, e, b1) * cMix);
    if (cPatch > 0.5) c = mix(c, vec3(0.018, 0.018, 0.016), 0.85 * max(1.0 - smoothstep(0.010, 0.020, abs(b1)), (1.0 - smoothstep(0.010, 0.020, abs(b2))) * step(b1, 0.0))); // the French drew a dark line round each patch
  }
#endif
  if (cCut > 0.5 && cCut < 1.5) c = mix(cBase, cA, cMix * smoothstep(0.485, 0.505, n3(vec3(q.x * 0.85 + q.z * 0.4, q.y * 0.45, q.z * 0.66 - q.x * 0.3)) * 0.8 + n3(q.zxy * 1.3) * 0.2 + (fine - 0.5) * 0.012));
  else if (cCut > 1.5 && cCut < 2.5) { vec2 g = vObj.xz + vec2(vObj.y * 0.6, 0.0), t = abs(fract(vec2(dot(g, vec2(0.21, 0.16)), dot(g, vec2(0.13, -0.27))) + 0.17) - 0.5), u = abs(fract(vec2(dot(g, vec2(0.34, -0.05)), dot(g, vec2(0.05, 0.31))) + 0.4) - 0.5); float k = t.x + t.y - 0.5 + (u.x - u.y) * 0.55;
    c = mix(cBase, cA, cMix * smoothstep(-0.006, 0.006, k)); c = mix(c, mix(cUnder, cB, 0.35), 0.8 * smoothstep(0.35, 0.1, vObj.y) * smoothstep(0.85, 0.6, abs(vObjN.y)) * step(abs(vObj.z), 0.62)); c = mix(c, cA, 0.55 * smoothstep(0.56, 0.66, n3(q * 3.6)) * smoothstep(0.9, 0.7, abs(vObjN.y)) * step(abs(vObj.z), 0.62)); }
  else if (cCut > 2.5) c = mix(mix(cBase, cB, 0.5 * smoothstep(0.55, 0.75, big)), cA, cMix * smoothstep(0.62, 0.68, n3(q * vec3(2.6, 2.2, 2.6)) * 0.85 + fine * 0.15));
  if (cAir > 0.5) c = mix(c, cUnder, 1.0 - smoothstep(-0.35, -0.1, vObjN.y));
#ifdef WORN
  if (cMix < 0.5 && cCut < 0.5) c = mix(cBase, cAir > 0.5 ? cUnder : cBase, 1.0 - smoothstep(-0.35, -0.1, vObjN.y)); // an army with one colour
  c *= 1.0 + (gWorn.g - 0.5) * 1.7; c = mix(c, vec3(dot(c, vec3(0.34, 0.5, 0.16))) * 1.1, 0.25 * smoothstep(0.52, 0.62, gWorn.g)); float side = 1.0 - abs(vObjN.y), streak = 0.0;
#else
  c *= 0.84 + 0.32 * big; c = mix(c, vec3(dot(c, vec3(0.34, 0.5, 0.16))) * 1.15, 0.2 * smoothstep(0.35, 0.75, mid * 0.6 + big * 0.4)); // faded unevenly
  float side = 1.0 - abs(vObjN.y), streak = n3(vec3(q.x * 15.0, q.y * 0.8, q.z * 15.0)) * 0.7 + n3(vec3(q.x * 41.0, q.y * 1.7, q.z * 41.0)) * 0.3;
  float runs = side * (1.0 - cAir) * smoothstep(0.35, 0.65, n3(q * vec3(1.7, 0.6, 1.7) + 4.0)); c *= 1.0 - 0.13 * runs * smoothstep(0.55, 0.85, streak); c = mix(c, cDust, 0.1 * runs * smoothstep(0.45, 0.18, streak)); c = mix(c, cDust, 0.13 * (1.0 - cAir) * smoothstep(0.45, 0.75, f3(q * 1.9 + 21.0))); // rain has run down the plates
#endif
  if (cShip > 0.0) { // plates of a hull, rust running from the seams, and the dark wet band at the waterline
    float up = vObj.y * cUnit, k = n3(vec3(q.x * 9.0, q.y * 1.1, q.z * 9.0)) * 0.6 + n3(vec3(q.x * 26.0, q.y * 2.0, q.z * 26.0)) * 0.4; c *= 0.95 + 0.1 * h3(floor(vec3(q.x * 1.35, q.y * 3.2 + 0.4, step(0.0, vObj.z)))); float foot = 1.0 - smoothstep(0.6, 4.2 * sqrt(cUnit / 8.0), up + (big - 0.5) * 3.0);
    c = mix(c, vec3(0.2, 0.085, 0.04), cShip * side * (smoothstep(0.64, 0.82, k) * 0.3 + foot * smoothstep(0.44, 0.66, k) * 0.6)); c = mix(c, c * vec3(0.5, 0.55, 0.5), (1.0 - smoothstep(0.25, 0.6, up / sqrt(cUnit) + (mid - 0.5) * 0.3)) * 0.7); }
#ifdef WORN
  float rub = 0.4 + 0.4 * fine, worn = vSheet.x > 1.5 ? 0.0 : clamp(gSheet.b * 2.0 - 1.0, 0.0, 1.0), spot = 0.0; c = mix(c, c * 1.3 + 0.015, smoothstep(0.0, 0.3, worn) * 0.5);
#else
  float rub = n3(q * 7.0 + 5.0) * 0.6 + fine * 0.4, worn = (1.0 - smoothstep(0.004, 0.034, outer + (fine - 0.35) * 0.022)) * smoothstep(0.42, 0.62, rub);
  c = mix(c, c * 1.45 + 0.02, (1.0 - smoothstep(0.0, max(0.03, gPix * 1.5), outer)) * 0.3 * (1.0 - 0.7 * cAir)); // paint thins and pales at an edge
  float spot = smoothstep(0.79, 0.81, fine * 0.42 + grit * 0.12 + n3(q * 4.0 + 9.0) * 0.46) * (1.0 - cAir * 0.8);
#endif
#ifndef WORN
  if (cAir > 0.5) { // skin in panels, each a little different, with riveted joints between them
    vec2 g = vec2(vObj.x / 0.74 + 0.31, abs(vObj.z) > 0.62 ? vObj.z / 0.82 : atan(vObj.y, vObj.z) * 1.1), k = fract(g), w = max(vec2(0.007), fwidth(g) * 0.7), e = min(k, 1.0 - k); w = min(w, vec2(0.05));
    float line = max(1.0 - smoothstep(w.x * 0.5, w.x * 1.6, e.x), 1.0 - smoothstep(w.y * 0.5, w.y * 1.6, e.y)); line *= 1.0 - smoothstep(0.02, 0.06, gPix);
    vec2 r = vec2(abs(e.x - 0.035) * 0.74, fract(dot(vObj.yz, vec2(1.0)) * 16.0) - 0.5); float rivet = (1.0 - smoothstep(0.004, 0.009, length(vec2(r.x, r.y * 0.06)))) * close;
    c *= 0.92 + (0.1 + 0.16 * cMetal) * h3(vec3(floor(g), step(0.0, vObjN.y)) + 7.0); c *= 1.0 - 0.42 * line * vPaint - 0.2 * rivet; c *= 1.0 - 0.25 * smoothstep(0.55, 0.8, n3(vec3(q.x * 0.9, q.y * 9.0, q.z * 9.0))); gRise = -0.004 * line + 0.0015 * rivet; }
#endif
  if (vPaint > 0.3 && vPaint < 0.7) { float gone = max(smoothstep(0.6, 0.74, fine * 0.42 + mid * 0.34 + n3(q * 2.3 + 1.0) * 0.24) * (0.45 + 0.35 * near), 0.1 + 0.2 * side * smoothstep(0.5, 0.75, streak)); c = mix(diffuseColor.rgb * (0.86 + 0.18 * big), c * dot(vColor.rgb, vec3(0.33)) * 1.6, gone * (1.0 - 0.6 * cAir)); diffuseColor.rgb = vec3(1.0); gMark = 0.5; }
  gChip = max(worn * (1.0 - 0.6 * cAir), spot * 0.8) * near * vPaint; c = mix(c, mix(vec3(0.16, 0.075, 0.04), vec3(0.2, 0.19, 0.18), smoothstep(0.45, 0.7, grit * 0.5 + rub * 0.5)), gChip * 0.75);
  diffuseColor.rgb = mix(diffuseColor.rgb, c * diffuseColor.rgb, min(1.0, vPaint + gMark)); diffuseColor.rgb *= 0.92 + 0.16 * mix(0.5, fine * 0.5 + grit * 0.5, near);
#ifdef WORN
  float seam = 0.0;
#else
  float seam = 1.0 - smoothstep(0.0, 0.09, inner + (mid - 0.5) * 0.06); diffuseColor.rgb *= 1.0 - 0.38 * seam; // grime lies in the corners
#endif
  float low = 1.0 - smoothstep(0.2, 1.3, vObj.y / cLow + (big - 0.5) * 1.1 + (mid - 0.5) * 0.45 + (fine - 0.5) * 0.2), top = smoothstep(0.6, 0.95, vObjN.y) * smoothstep(0.3, 0.75, big * 0.55 + mid * 0.3 + fine * 0.15), shade = 0.35 + 0.65 * open * vColor.g / max(0.35, max(vColor.r, max(vColor.g, vColor.b)));
  float dirt = (1.0 - cAir) * step(-0.05, vObj.y) * (1.0 - 0.75 * cShip); low *= (1.0 - vHigh) * dirt; float cake = low * smoothstep(0.35, 0.65, mid * 0.5 + fine * 0.35 + grit * 0.15);
  diffuseColor.rgb = mix(diffuseColor.rgb, cDust * (0.7 + 0.4 * mid) * shade, 
#ifdef WORN
    smoothstep(0.08, 0.95, gWorn.r + (fine - 0.5) * 0.16 + (grit - 0.5) * 0.14) * 0.52 * step(-0.05, vObj.y) * (1.0 - 0.5 * cAir)
#else
    max(top * 0.4, seam * 0.26) * dirt
#endif
  ); diffuseColor.rgb = mix(diffuseColor.rgb, mix(cMud, cDust, mid * 0.5) * shade * (0.8 + 0.4 * grit), 
#ifdef WORN
    max(low * 0.3, cake * 0.8 * smoothstep(0.2, 0.75, 1.0 - open + 0.55 * mid + 0.25 * (grit - 0.5))) * (0.55 + 0.45 * vPaint)); gDirt = max(low * 0.3, cake * 0.6);
#else
    max(low * 0.5, cake * 0.82) * (0.55 + 0.45 * vPaint)); gDirt = max(low * 0.5, cake);
#endif
  gSnow = cSnow * smoothstep(0.5, 0.8, vObjN.y + (mid - 0.5) * 0.25) * smoothstep(0.42, 0.5, big * 0.7 + mid * 0.24 + fine * 0.06 + 0.16 * seam) * (1.0 - 0.6 * cAir) * (1.0 - step(0.5, vCloth) * 0.35); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.89, 0.93), gSnow * 0.88); gDirt = max(gDirt, gSnow);
  #ifdef BAKED
  float bead = 0.0;
#else
  float bead = (1.0 - smoothstep(0.008, 0.022, abs(inner - 0.012))) * (0.75 + 0.25 * sin(dot(vObj, vec3(210.0, 190.0, 210.0))));
#endif
#ifdef TINT
  diffuseColor.rgb *= tint;
#endif
  if (vCloth * vGlass > 0.5) { diffuseColor.rgb *= (0.93 + 0.14 * mix(mid, grit, 0.4 * close)) * vec3(0.93, 1.0, 1.05); gChip = gRise = 0.0; gDirt = 0.12; } // skin
  else if (vGlass > 0.5) { diffuseColor.rgb = vColor.rgb * (0.9 + 0.2 * big); diffuseColor.rgb = mix(diffuseColor.rgb, cDust, 0.1 * dirt * mid); gDirt = gChip = gRise = 0.0; } else if (vCloth > 0.5) { // woven stuff: a fine grain and soft folds, no rust or welds
    vec3 w = vObj + 0.035 * vec3(n3(vObj * 9.0), n3(vObj * 9.0 + 3.0), n3(vObj * 9.0 + 6.0)); float fold = n3(w * vec3(13.0, 8.0, 13.0) + 5.0), pull = 2.0 * n3(w * vec3(14.0, 21.0, 14.0) + vec3(w.y * 14.0, 0.0, w.y * 9.0)) - 1.0, weave = n3(vObj * 420.0); pull = 1.0 - min(1.0, pull * pull * 3.0);
    diffuseColor.rgb *= 0.84 + 0.2 * fold + 0.09 * (pull - 0.6) * near + 0.12 * (weave - 0.5) * close;
#ifdef TINT
    diffuseColor.rgb = mix(diffuseColor.rgb, cDust * 0.8, 0.9 * smoothstep(-0.42, -0.86, vObj.y + (mid - 0.5) * 0.3) * (0.35 + 0.65 * fine)); // dust of the road on boots and shins
#endif
    gChip = 0.0; gRise = near * (fold * 0.009 + pull * 0.0028) + close * weave * 0.0004; } else gRise += close * ((grit * 0.0003 + fine * 0.0003) * (1.0 - cAir) * (0.4 + 0.6 * vPaint) + cake * (0.002 + 0.0014 * grit + 0.002 * fine) - gChip * 0.0012 + bead * 0.006 * vPaint * (1.0 - cAir)) + near * (mid * 0.0018 * (1.0 - cAir) + gSnow * 0.02); }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n#ifdef WORN\nif (vCloth < 0.5) roughnessFactor = mix(roughnessFactor, gWorn.b - 0.13, 0.85);\n#endif\nroughnessFactor = clamp(roughnessFactor + (1.0 - vPaint) * 0.12 + 0.22 * vCloth + 0.3 * gDirt - 0.22 * gChip - 0.36 * cMetal * vPaint - 0.9 * vGlass * (1.0 - vCloth) - 0.3 * vGlass * vCloth, 0.08, 1.0);').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor = max(gChip * 0.7, cMetal * vPaint) * (1.0 - gDirt);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{ vec3 p = -vViewPosition, n0 = normal, lean = vec3(0.0); float r = clamp(gPix * 1.3, 0.016, 0.05);
#ifdef BAKED
  if (vSheet.x < 1.5) { vec2 a = dFdx(vSheet), b = dFdy(vSheet); vec3 q0 = dFdx(p), q1 = dFdy(p), u1 = cross(q1, n0), u0 = cross(n0, q0), T = u1 * a.x + u0 * b.x, B = u1 * a.y + u0 * b.y, t = vec3((gSheet.rg * 2.0 - 1.0) * (vCloth > 0.5 && vGlass < 0.5 ? 1.75 : 1.0), 0.0); t.xy *= min(1.0, 0.95 / max(0.001, length(t.xy))); t.z = sqrt(max(0.05, 1.0 - dot(t.xy, t.xy))); float k = max(dot(T, T), dot(B, B)); if (k > 0.0) n0 = normalize((T * t.x + B * t.y) * inversesqrt(k) * float(gl_FrontFacing ? 1 : -1) + n0 * t.z); }
#else
  for (int i = 0; i < 3; i++) { float d = vEdge[i]; vec3 g = up3(d, p, n0); float l = length(g); if (d < 50.0 && l > 1e-5) lean -= g / l * pow(1.0 - clamp(d / r, 0.0, 1.0), 1.5); }
#endif
  normal = normalize(n0 + lean * 0.62 - clamp(up3(gRise * cUnit, p, n0) * 1.0, -0.7, 0.7)); }`);
  };
  return m;
}
