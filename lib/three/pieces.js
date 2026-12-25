// The units on the ground. A unit is drawn as a small formation that thins out as it loses strength; everything is instanced, and
// the instance matrices are written afresh whenever something has moved.
import * as THREE from 'three';
import { TYPES } from '../game/data.js';
import { model, built, MODELS, coat, coatOf } from './models.js';
import { solid, box, join, tube } from './build.js';
import { soldier } from './soldiers.js';
import { center, SEASON, rng } from './land.js';
import { hull, ink } from './paint.js';

const V = 0.64, MAN = 0.82, FLY = 8.5; // world units to a metre of vehicle and of soldier; height of aircraft over the ground
const SMALL = { u_dd: 0.115, lcvp: 0.5, r_la5: 0.5, r_il2: 0.46, u_p47: 0.48, g_109: 0.5, g_87: 0.46, p_11: 0.56, p_23: 0.46, f_ms: 0.5, b_hur: 0.5, r_i16: 0.6, g_109e: 0.5, g_87b: 0.46 }, FOOT = new Set(Object.keys(TYPES).filter((k) => !MODELS[k] && TYPES[k].mc === 'leg'));
const WEDGE = [[2.1, 0], [-1.5, -2.5], [-1.5, 2.5]], PAIR = [[0.9, -1.9], [-0.9, 1.9]], ONE = [[0, 0]];
const WHITE = new THREE.Color(1, 1, 1), SQUAD = [[2.2, 0.2], [1.1, -1.7], [0.9, 1.9], [-0.7, -0.1], [-1.5, -2.2], [-1.7, 1.7], [-2.8, -0.3]];
const spread = (n) => (n > 2 ? WEDGE : n > 1 ? PAIR : ONE);
export const turnTo = (dx, dz) => Math.atan2(-dz, dx);

export class Pieces {
  constructor(land, figures, env = null) {
    this.env = env; this.land = land; this.F = figures; this.season = SEASON[land.L.scn]; this.group = new THREE.Group(); this.pools = new Map(); this.level = 'far'; this.views = new Map(); this.wrecks = [];
    this.coats = {}; this.line = ink({ width: 0.04 }); this.inked = true; this.o = new THREE.Matrix4(); this.f = new THREE.Vector3(); this.r = new THREE.Vector3(); this.n = new THREE.Vector3(); this.p = new THREE.Vector3(); this.c = new THREE.Color();
    this.disc = new THREE.MeshBasicMaterial({ color: '#d8dde0', transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false }); this.discG = new THREE.CircleGeometry(1.6, 24).rotateY(Math.PI / 2);
  }
  mat(k) { return (this.coats[k] ||= coat(k, this.season, this.env)); }
  put(id, geo, mat, col) { // one more of this shape, at this.o
    let q = this.pools.get(id);
    if (!q || q.n >= q.cap) { const cap = q ? q.cap * 2 : 12, m = new THREE.InstancedMesh(geo(), mat, cap); m.castShadow = mat !== this.disc && mat !== this.line; m.receiveShadow = mat !== this.line; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.setColorAt(0, this.c.set('#fff'));
      if (q) { m.instanceMatrix.array.set(q.m.instanceMatrix.array); m.instanceColor.array.set(q.m.instanceColor.array); this.group.remove(q.m); q.m.dispose(); } q = { m, cap, n: q ? q.n : 0, geo }; this.pools.set(id, q); this.group.add(m); }
    q.m.setMatrixAt(q.n, this.o); q.m.setColorAt(q.n, col); q.n++;
  }
  // a shape and the ink line round it; the line is always drawn after the plainer shape
  lined(id, geo, plain, mat, col) { this.put(id, geo, mat, col); if (this.inked) this.put('ink:' + id.replace(/:(near|far)/, ''), () => hull(plain()), this.line, WHITE); }
  // the finely detailed models are made one at a time in quiet moments; until one is ready its plain version stands in
  fine(id) {
    if (built(id)) return true;
    if (!this.making && !this.gone) { this.making = true; setTimeout(() => { if (!this.gone) model(id); this.making = false; }, 160); }
    return false;
  }
  ground(x, z) { return this.land.L.ground(x, z); }
  // a matrix at x, z facing a, lying on the slope
  stand(x, z, a, s, { y = null, lift = 0, tilt = true, pitch = 0, roll = 0 } = {}) {
    const g = y ?? this.ground(x, z); this.n.set(0, 1, 0); if (tilt && y === null) { const e = 0.8; this.n.set(this.ground(x - e, z) - this.ground(x + e, z), 2 * e, this.ground(x, z - e) - this.ground(x, z + e)).normalize(); }
    this.f.set(Math.cos(a), 0, -Math.sin(a)); this.r.crossVectors(this.f, this.n).normalize(); this.f.crossVectors(this.n, this.r).normalize(); this.o.makeBasis(this.f, this.n, this.r);
    if (pitch || roll) this.o.multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(roll, 0, pitch))); this.o.scale(this.p.set(s, s, s)); this.o.setPosition(x, g + lift, z); return this.o;
  }
  // who stands where in a unit: [what, dx, dz, extras] in the unit's own frame
  crew(u) {
    const t = TYPES[u.type], out = [], full = u.str >= 8 ? 3 : u.str >= 4 ? 2 : 1, afloat = this.land.m.t(u.x, u.y) === 's', foot = FOOT.has(u.type), men = Math.min(7, Math.max(1, Math.ceil(u.str * 0.7)));
    if (t.mc === 'sea') return [[u.type, 0, 0]];
    if (t.mc === 'air') return u.str >= 5 ? [[u.type, 1.2, -2.0], [u.type, -2.0, 2.2, { lift: -1 }]] : [[u.type, 0, 0]];
    if (afloat && (foot || t.truck || !MODELS[u.type])) return (u.str >= 5 ? PAIR : ONE).map(([a, b]) => ['lcvp', a * 1.3, b * 1.1]);
    if (u.mounted) return spread(full).map(([a, b]) => ['truck_' + t.nat, a * 1.05, b]);
    if (u.type === 'g_mg') { out.push(['man', 1.6, 0, { pose: 'prone', arm: 'mg' }], ['man', 1.0, 0.9, { pose: 'prone' }]); if (men > 3) out.push(['man', 0.4, -2.4, { pose: 'prone', arm: 'mg' }], ['man', -0.3, -1.6, { pose: 'kneel' }]); if (men > 5) out.push(['man', -1.7, 1.2, { pose: 'kneel' }]); return out; }
    if (foot) return SQUAD.slice(0, men).map(([a, b], i) => ['man', a, b, { i, arm: i % 3 === 0 ? 'smg' : 'rifle' }]);
    if (t.truck) { for (const [a, b] of u.str >= 5 ? PAIR : ONE) out.push([u.type, a, b], ['man', a - 0.75, b + 0.95, { pose: 'crew' }], ['man', a - 1.25, b - 0.75, { pose: u.str > 7 ? 'stand' : 'crew', arm: 'none' }]); return out; }
    if (t.mounts) return SQUAD.slice(0, Math.min(5, men)).map(([a, b]) => [u.type, a * 1.15, b * 1.1]);
    if (t.cls === 'inf') { for (const [a, b] of full > 1 ? PAIR : ONE) out.push([u.type, a * 1.4, b]); for (const [a, b] of [[-2.8, -2.8], [-2.6, 0.1], [2.7, 2.6], [3.0, -0.2]].slice(0, Math.max(0, men - 3))) out.push(['man', a, b, { i: Math.round(a * 3 + 9), arm: a > 0 ? 'smg' : 'rifle' }]); return out; }
    const k = ['g_tiger', 'g_pz5'].includes(u.type) ? 1.08 : 0.98; return spread(full).map(([a, b]) => [u.type, a * k, b * k]);
  }
  // where a formation's muzzles are, for flashes and tracers
  muzzles(v) {
    const out = [], a = v.aim ?? v.a, w = v.a;
    for (const [what, dx, dz] of this.crew(v.u)) { const m = what === 'man' ? null : model(what, true), s = m ? (SMALL[what] || V) : MAN, x = v.x + Math.cos(w) * dx + Math.sin(w) * dz, z = v.z - Math.sin(w) * dx + Math.cos(w) * dz; if (what === 'man' && v.u.type !== 'g_mg' && !FOOT.has(v.u.type)) continue;
      const mz = m ? m.muzzle : [0.9, 1.25, 0], y = (v.y ?? Math.max(this.ground(x, z), what === 'u_dd' ? 0 : -9)) + ((m?.pivot?.[1] || 0) + mz[1]) * s, l = ((m?.pivot?.[0] || 0) + mz[0]) * s; out.push(new THREE.Vector3(x + Math.cos(a) * l, y, z - Math.sin(a) * l)); }
    return out;
  }
  draw(time) {
    for (const q of this.pools.values()) q.n = 0; const white = new THREE.Color(1, 1, 1), dim = new THREE.Color(0.6, 0.62, 0.66), burnt = new THREE.Color(0.13, 0.115, 0.1), col = new THREE.Color();
    for (const v of this.views.values()) {
      if (TYPES[v.u.type].mc === 'air') v.y = this.ground(v.x, v.z) + FLY;
      if (this.cam) { const e = this.p.set(v.x, this.ground(v.x, v.z), v.z).project(this.cam); if (e.z > 1 || Math.abs(e.x) > 1.3 || Math.abs(e.y) > 1.45) continue; } // out of sight
      const { u } = v, t = TYPES[u.type], tone = v.done ? dim : white, air = t.mc === 'air', sea = t.mc === 'sea', w = v.a, aim = v.aim ?? w, moving = v.moving, kick = v.fired ? Math.max(0, 1 - (time - v.fired) * 5) : 0;
      let slot = 0; const r = rng(u.id * 7919 + 13);
      for (const [what, dx, dz, x = {}] of this.crew(u)) {
        const px = v.x + Math.cos(w) * dx + Math.sin(w) * dz, pz = v.z - Math.sin(w) * dx + Math.cos(w) * dz, j = r() - 0.5; slot++;
        if (what === 'man') {
          const dug = u.ent > 1, pose = moving ? 'advance' : x.pose || (dug ? ['prone', 'kneel', 'prone'][x.i % 3] : v.aim != null ? ['kneel', 'stand', 'prone'][x.i % 3] : ['stand', 'kneel', 'advance', 'stand'][x.i % 4]), arm = x.arm || 'rifle', L = this.level, id = `m:${t.nat}:${pose}:${L}:${arm}`;
          this.stand(px + j * 0.5, pz + (r() - 0.5) * 0.5, (x.arm === 'mg' || v.aim != null ? aim : w) + j * (x.pose === 'crew' ? 0.2 : 0.9), MAN, { tilt: pose === 'prone', lift: moving ? Math.abs(Math.sin(time * 9 + slot * 2)) * 0.09 : 0 });
          col.copy(tone).multiplyScalar(0.92 + 0.16 * r()); this.lined(id, () => soldier(this.F, t.nat, this.season, pose, L, arm), () => soldier(this.F, t.nat, this.season, pose, 'far', arm), this.mat(t.nat), col); continue;
        }
        const far = this.plain || (what === 'lcvp' && this.d > 46) || !this.fine(what), L = far ? ':far' : '', m = model(what, far), s = SMALL[what] || V, boat = what === 'lcvp', gunny = t.truck && !u.mounted && !boat, face = gunny && v.aim != null ? aim : !m.turret && !sea && !boat && !air && v.aim != null && what === u.type ? aim : w;
        const bob = sea || boat ? Math.sin(time * 0.9 + slot * 1.7 + u.id) : 0, opt = air ? { y: v.y + (x.lift || 0) + Math.sin(time * 1.1 + slot * 2 + u.id) * 0.18, roll: (v.bank || 0) + Math.sin(time * 0.8 + slot) * 0.04, pitch: v.pitch || 0 } : sea || boat ? { y: boat ? -0.12 + bob * 0.06 : -0.1, pitch: bob * (boat ? 0.05 : 0.006), roll: Math.cos(time * 0.7 + slot) * (boat ? 0.05 : 0.012) } : {};
        this.stand(px - (m.turret ? 0 : Math.cos(face) * kick * 0.25), pz + (m.turret ? 0 : Math.sin(face) * kick * 0.25), face + (air || sea ? 0 : j * 0.12), s, opt); this.lined('v:' + what + L, () => m.body, () => model(what, true).body, this.mat(coatOf(what, t)), tone);
        if (m.turret) { const T = new THREE.Matrix4().makeRotationY(aim - face - j * 0.12).setPosition(...m.pivot); this.o.multiply(T).multiply(new THREE.Matrix4().makeTranslation(-kick * 0.28, 0, 0)); this.lined('t:' + what + L, () => m.turret, () => model(what, true).turret, this.mat(coatOf(what, t)), tone); }
        if (m.prop) { this.o.multiply(new THREE.Matrix4().makeTranslation(m.prop, 0, 0)); this.put('prop', () => this.discG, this.disc, white); }
      }
    }
    for (const w of this.wrecks) { const m = model(w.type, true); this.stand(w.x, w.z, w.a, SMALL[w.type] || V, { lift: -0.12, roll: w.r }); this.put('v:' + w.type + ':far', () => m.body, this.mat(coatOf(w.type, TYPES[w.type])), burnt); if (m.turret) { this.o.multiply(new THREE.Matrix4().makeRotationY(w.r * 9).setPosition(m.pivot[0] - 0.3, m.pivot[1] - 0.1, 0.3).multiply(new THREE.Matrix4().makeRotationX(0.16))); this.put('t:' + w.type + ':far', () => m.turret, this.mat(coatOf(w.type, TYPES[w.type])), burnt); } }
    for (const q of this.pools.values()) { q.m.count = q.n; q.m.visible = q.n > 0; if (q.n) { q.m.instanceMatrix.needsUpdate = true; q.m.instanceColor.needsUpdate = true; } }
  }
  dispose() { this.gone = true; for (const q of this.pools.values()) q.m.dispose(); for (const m of Object.values(this.coats)) m.dispose(); this.line.dispose(); }
}

// flags over the places that matter; the wartime flags in public/flags, blowing out from the pole
const FLAG_W = 3.1, POLE = 5.4;
export class Flags {
  constructor(land, keys, nations, base = './flags/') { // nations: which flag each side flies, { A: 'SU', G: 'DE' }
    this.group = new THREE.Group(); this.by = {}; this.cloth = {}; this.u = { value: 0 };
    const pole = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 }), P = join([tube('y', 0.065, POLE, 0, POLE / 2, 0, '#d9d4c5', 0.045, 8), solid(new THREE.SphereGeometry(0.12, 10, 7).translate(0, POLE + 0.06, 0), '#c9a94e', true)]);
    for (const s in nations) this.cloth[s] = this.make(nations[s], base);
    for (const k of keys) { const [x, y] = k.split(',').map(Number), [a, b] = center(x, y), g = new THREE.Group(), f = new THREE.Mesh(), p = new THREE.Mesh(P, pole);
      f.castShadow = p.castShadow = true; g.add(p, f); g.position.set(a - 3.1, land.L.ground(a - 3.1, b - 2.6), b - 2.6); this.group.add(g); this.by[k] = f; }
  }
  make(id, base) {
    const g = new THREE.PlaneGeometry(FLAG_W, 1, 28, 6).translate(FLAG_W / 2, -0.5, 0), m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.9 }), tall = { value: FLAG_W * 0.55 };
    m.map = new THREE.TextureLoader().load(`${base}${id.toLowerCase()}.png`, (t) => { tall.value = FLAG_W * t.image.height / t.image.width; }); m.map.colorSpace = THREE.SRGBColorSpace; m.map.anisotropy = 8;
    m.onBeforeCompile = (s) => { s.uniforms.uT = this.u; s.uniforms.uTall = tall;
      s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
uniform float uT, uTall;
// how far the cloth stands out of its plane: nothing at the pole, more towards the free end
float fold(vec2 p) { float k = p.x / ${FLAG_W.toFixed(1)}; return (sin(p.x * 2.9 - uT * 4.6 + p.y * 0.7) * 0.26 + sin(p.x * 5.3 - uT * 7.1 - p.y * 1.3) * 0.07) * smoothstep(0.0, 0.55, k); }`)
        .replace('#include <beginnormal_vertex>', `vec2 fp = vec2(position.x, position.y * uTall);
vec3 objectNormal = normalize(vec3(fold(fp) - fold(fp + vec2(0.05, 0.0)), fold(fp) - fold(fp + vec2(0.0, 0.05)), 0.05));`)
        .replace('#include <begin_vertex>', `float fk = position.x / ${FLAG_W.toFixed(1)};
vec3 transformed = vec3(fp.x * 0.97, ${(POLE - 0.12).toFixed(2)} + fp.y - fk * fk * 0.3, fold(fp));`); };
    return { g, m };
  }
  set(owner) { for (const k in this.by) { const c = this.cloth[owner[k]]; this.by[k].geometry = c.g; this.by[k].material = c.m; } }
}
