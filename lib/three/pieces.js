// The units on the ground. A unit is drawn as a small formation that thins out as it loses strength; everything is instanced, and
// the instance matrices are written afresh whenever something has moved.
import * as THREE from 'three';
import { TYPES } from '../game/data.js';
import { model, built, dressed, shade, MODELS, coat, coatOf, glazing } from './models.js';
import { flagsOf, SHOW } from './dress.js';
import { soldierTo, madeSoldier, rigged, blend } from './soldiers.js';
import { BAKED, baked, loadBaked, told, rowOf } from './baked.js';
import { KINDS, start, drive, act, shapeOf, hold, falling, muzzleOf, recoil } from './motion.js';
import { center, SEASON, rng } from './land.js';

const V = 0.64, MAN = 0.82, FLY = 8.5; // world units to a metre of vehicle and of soldier; height of aircraft over the ground
const GALLOP = new THREE.Matrix4();
export const SMALL = { u_dd: 0.115, lcvp: 0.5, r_la5: 0.5, r_il2: 0.46, u_p47: 0.48, g_109: 0.5, g_87: 0.46, p_11: 0.56, p_23: 0.46, f_ms: 0.5, b_hur: 0.5, r_i16: 0.6, g_109e: 0.5, g_87b: 0.46, b_kit: 0.49, b_typ: 0.47, i_mc: 0.52, g_190: 0.5, b_spit: 0.5, u_p51: 0.5, r_yak9: 0.52, f_d520: 0.51, i_g50: 0.53, e_24: 0.56, r_pe2: 0.42, g_110: 0.42, y_109: 0.5, t_il2: 0.46, i_87: 0.46, g_87g: 0.45, g_190f: 0.5, g_ju188: 0.36, g_he177: 0.3, g_hs126: 0.5, g_he162: 0.56, g_109f: 0.5, g_ju52: 0.32, g_fw200: 0.28, g_ar196: 0.46, g_fi156: 0.5, g_ta152: 0.46, g_me163: 0.58, g_190d: 0.5, g_me410: 0.42, g_ar234: 0.42, g_do217: 0.38, g_fw189: 0.38, g_he111: 0.36, g_ju88: 0.38, g_do17: 0.4, g_hs129: 0.46, g_hs123: 0.54, g_me262: 0.48 }, FOOT = new Set(Object.keys(TYPES).filter((k) => !MODELS[k] && TYPES[k].mc === 'leg'));
const WEDGE = [[2.1, 0], [-1.5, -2.5], [-1.5, 2.5]], PAIR = [[0.9, -1.9], [-0.9, 1.9]];
const SQUAD = [[2.2, 0.2], [1.1, -1.7], [0.9, 1.9], [-0.7, -0.1], [-1.5, -2.2], [-1.7, 1.7], [-2.8, -0.3]];
const spread = (n) => WEDGE.slice(0, n); // those that are left keep their places
// how the members of a unit get about (motion.js)
const gait = (u) => { const t = TYPES[u.type]; return t.mounts ? 'horse' : u.mounted || t.mc === 'wheel' ? 'wheel' : t.mc === 'track' ? 'track' : FOOT.has(u.type) ? 'man' : 'gun'; };
export const turnTo = (dx, dz) => Math.atan2(-dz, dx);

export class Pieces {
  constructor(land, figures, env = null) {
    told.add(this.renew = this.renew.bind(this));
    this.env = env; this.land = land; this.F = figures; this.season = SEASON[land.L.scn]; this.group = new THREE.Group(); this.pools = new Map(); this.level = 'far'; this.views = new Map(); this.wrecks = []; this.fallen = []; this.born = new WeakMap(); this.busy = false;
    this.coats = {}; this.o = new THREE.Matrix4(); this.under = new THREE.Matrix4(); this.seat = new THREE.Matrix4(); this.t = new THREE.Matrix4(); this.f = new THREE.Vector3(); this.r = new THREE.Vector3(); this.n = new THREE.Vector3(); this.p = new THREE.Vector3(); this.c = new THREE.Color();
    this.disc = new THREE.MeshBasicMaterial({ color: '#d8dde0', transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false }); this.shade = shade(); this.footprint(); this.discG = new THREE.CircleGeometry(1.6, 24).rotateY(Math.PI / 2);
  }
  // the dark where a heavy thing meets the ground, softer and wider than the sun's own shadow
  footprint() {
    const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = c.height = 64; const d = g.createImageData(64, 64); for (let i = 0; i < 4096; i++) { const x = Math.abs((i % 64) / 31.5 - 1), y = Math.abs((i >> 6) / 31.5 - 1), k = Math.max(0, 1 - (x ** 4 + y ** 4) ** 0.25); d.data[i * 4 + 3] = 255 * Math.min(1, k * 2.6) ** 1.6; } g.putImageData(d, 0, 0);
    this.foot = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), color: '#000', transparent: true, opacity: 0.5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }); this.footG = new THREE.PlaneGeometry(2, 2, 6, 4).rotateX(-Math.PI / 2); this.footG.setAttribute('paint', new THREE.Float32BufferAttribute(new Float32Array(this.footG.attributes.position.count), 1));
  }
  mat(k, id = null, man = false) { const b = id && baked(id); return (this.coats[b ? k + ':' + id : k] ||= coat(k, this.season, this.env, b?.sheet, b?.tint, man, b?.worn, b?.low)); }
  // the shapes made in Blender come one by one from the server (baked.js); until one is here the old shape stands in for it
  call(id) { if (BAKED.has(id) && !baked(id)) loadBaked([id]); }
  renew(id) { for (const [k, q] of this.pools) if (k.split(':')[1] === id) { this.group.remove(q.m); q.m.dispose(); this.pools.delete(k); } }
  put(id, geo, mat, col, show = 0, mo = null) { // one more of this shape, at this.o; show: which of its extra parts (dress.js); mo: how far its wheels, barrel and limbs have moved (models.js)
    let q = this.pools.get(id);
    if (!q || q.n >= q.cap) { const cap = q ? q.cap * 2 : 12, g = geo(), m = new THREE.InstancedMesh(g, mat, cap), motion = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4); motion.setUsage(THREE.DynamicDrawUsage); g.setAttribute('motion', motion); m.castShadow = mat !== this.disc && mat !== this.foot && mat !== this.clear; m.customDepthMaterial = mat.defines?.MAN !== undefined ? (this.shadeMan ||= shade(true)) : this.shade; m.receiveShadow = true; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.setColorAt(0, this.c.set('#fff'));
      if (q) { m.instanceMatrix.array.set(q.m.instanceMatrix.array); m.instanceColor.array.set(q.m.instanceColor.array); motion.array.set(q.motion.array); this.group.remove(q.m); q.m.dispose(); } q = { m, cap, n: q ? q.n : 0, geo, motion }; this.pools.set(id, q); this.group.add(m); }
    q.m.setMatrixAt(q.n, this.o); q.m.setColorAt(q.n, col); if (show) q.m.instanceColor.array[q.n * 3] += 4 * show; for (let i = 0; i < 4; i++) q.motion.array[q.n * 4 + i] = mo ? mo[i] : 0; q.n++;
  }
  // the finely detailed models are made one at a time in quiet moments; until one is ready its plain version stands in
  fine(id) {
    if (built(id)) return true;
    if (!this.making && !this.gone) { this.making = true; setTimeout(() => { if (!this.gone) model(id); this.making = false; }, 160); }
    return false;
  }
  ground(x, z) { return this.land.L.ground(x, z); }
  // a matrix at x, z facing a, lying on the slope
  stand(x, z, a, s, { y = null, lift = 0, tilt = true, pitch = 0, roll = 0 } = {}) {
    const g = y ?? this.ground(x, z); this.n.set(0, 1, 0); if (tilt && y === null) { const e = 0.8, on = this.land.onBridge(x, z, 0), at = (a, b) => (this.land.onBridge(a, b, 0) === on ? this.ground(a, b) : g); this.n.set(at(x - e, z) - at(x + e, z), 2 * e, at(x, z - e) - at(x, z + e)).normalize(); } // the drop beside a bridge is no slope
    this.f.set(Math.cos(a), 0, -Math.sin(a)); this.r.crossVectors(this.f, this.n).normalize(); this.f.crossVectors(this.n, this.r).normalize(); this.o.makeBasis(this.f, this.n, this.r);
    if (pitch || roll) this.o.multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(roll, 0, pitch))); this.o.scale(this.p.set(s, s, s)); this.o.setPosition(x, g + lift, z); return this.o;
  }
  // the place of a member in the formation: a little forward in an attack, and round a wreck if one is there
  spot(v, dx, dz, w = v.a) {
    if (v.close) { dx *= v.close; dz *= v.close; } // drawn in while it is on its way
    let x = v.x + (v.ox || 0) + Math.cos(w) * dx + Math.sin(w) * dz, z = v.z + (v.oz || 0) - Math.sin(w) * dx + Math.cos(w) * dz; if (v.y != null) return [x, z];
    for (const q of this.wrecks) { const a = x - q.x, b = z - q.z, d = Math.hypot(a, b); if (d < 2.3) { const k = d > 0.05 ? 2.3 / d : 0; x = q.x + (k ? a * k : 2.3); z = q.z + b * k; } } return [x, z];
  }
  // the members of a unit as they are now: [{ what, x, z, a, slot, x: extras, m: its state (motion.js), none for aircraft and ships }]
  team(v) {
    const { u } = v, t = TYPES[u.type], free = t.mc === 'air' || t.mc === 'sea', key = [u.type, u.str, u.mounted, u.x, u.y].join(); if (v.key !== key) { v.key = key; v.list = this.crew(u); }
    if (free) return v.list.map(([what, dx, dz, more = {}], i) => { const [x, z] = this.spot(v, dx, dz); return { what, x, z, a: v.a, slot: i + 1, more }; });
    const gun = t.truck && MODELS[u.type] && !u.mounted, W = gun && v.aim != null ? v.aim : v.a; v.men ||= []; v.men.length = Math.min(v.men.length, v.list.length); const count = {};
    return v.list.map(([what, dx, dz, more = {}], i) => {
      const man = what === 'man', r = rng(u.id * 7919 + i * 131 + 13)(), j = r - 0.5, n = (count[what] = (count[what] || 0) + 1), [x, z] = this.spot(v, dx + (man ? j * 0.5 : 0), dz + (man ? ((r * 7.3) % 1 - 0.5) * 0.5 : 0), W);
      const f = man ? (v.aim ?? W) + j * (more.pose === 'crew' ? 0.2 : v.aim != null ? 0.25 : 0.9) : v.aim != null && !model(what, true).turret && what !== 'lcvp' && what === u.type ? v.aim : W + j * 0.12;
      let m = v.men[i]; if (!m || m.what !== what) { m = v.men[i] = start(x, z, f, r); m.what = what; } m.goal = [x, z, f]; return { what, x: m.x, z: m.z, a: m.a, slot: i + 1, n, more, m };
    });
  }
  // everybody takes a step. trail(m, kind, dir): something that leaves dust, spray or exhaust behind it has come a little further
  tick(dt, time, trail) {
    this.busy = false; this.time = time;
    for (const v of this.views.values()) {
      const { u } = v, t = TYPES[u.type]; if (t.mc === 'air' || t.mc === 'sea') continue; const under = time - (v.under ?? -99) < 4, tight = v.moving ? KINDS[gait(u)].close : 1; if ((v.close ??= 1) !== tight) { v.close += (tight - v.close) * (1 - Math.exp(-dt * (v.moving ? 6 : 3))); if (this.calm || Math.abs(tight - v.close) < 0.005) v.close = tight; } const sign = [v.x, v.z, v.a, v.aim, v.ox, v.oz, u.str, u.mounted, u.supp, u.ent, v.moving, under, this.wrecks.length, time - (v.fired ?? -99) < 3.5, v.close].join(); if (v.rest === sign) continue; let live = false, late = 0; const pace = v.moving ? v.pace || 0 : 0, lead = [Math.cos(v.a) * pace, -Math.sin(v.a) * pace];
      for (const q of this.team(v)) {
        const { m, what } = q, man = what === 'man', kind = man ? 'man' : what === 'lcvp' ? 'gun' : gait(u), was = m.far;
        if (this.calm) { Object.assign(m, { x: m.goal[0], z: m.goal[1], a: m.goal[2], v: 0, tip: 0, to: null, run: -1 }); if (man) m.pose = this.posture(v, q, under); continue; }
        if (drive(m, kind, ...m.goal, !!v.moving, dt, lead)) live = true; late = Math.max(late, m.late); if (man && act(m, v.moving ? 'run0' : this.posture(v, q, under), dt)) live = true;
        const gap = man ? 2.6 : 0.9; if (Math.floor(was / gap) !== Math.floor(m.far / gap)) trail?.(m, kind, what);
      }
      v.late = late; if (live) { v.rest = null; this.busy = true; } else v.rest = sign;
    }
  }
  // how a man holds himself when he has nowhere to go
  posture(v, { more, slot }, under) {
    const { u } = v, i = more.i ?? slot; if (more.pose === 'crew') { const s = (this.time - (v.fired ?? -99)) * 1.1; return s < 3 && more.load ? (s % 1.5 < 0.75 ? 'stoop' : 'carry') : 'crew'; }
    if (more.pose) return more.pose; if (more.arm === 'mg' && (v.aim != null || u.ent > 1)) return 'prone'; if (u.supp >= Math.max(2, u.str * 0.4)) return 'prone';
    if (under) return i % 3 === 1 ? 'kneel' : 'prone'; if (u.ent > 1) return ['prone', 'kneel', 'prone'][i % 3]; return v.aim != null ? ['kneel', 'stand', 'prone', 'kneel'][i % 4] : ['rest', 'watch', 'rest', 'kneel'][i % 4];
  }
  // who is gone when a unit falls to this strength, and where they were: [{ what, x, z, a, m }]
  losses(v, str) {
    const left = {}, out = []; if (str > 0) for (const [what] of this.crew({ ...v.u, str })) left[what] = (left[what] || 0) + 1;
    for (const q of this.team(v)) if (!(left[q.what]-- > 0)) out.push(q); return out;
  }
  // who stands where in a unit: [what, dx, dz, extras] in the unit's own frame
  crew(u) {
    const t = TYPES[u.type], out = [], full = u.str >= 8 ? 3 : u.str >= 4 ? 2 : 1, afloat = this.land.m.t(u.x, u.y) === 's', foot = FOOT.has(u.type), men = Math.min(7, Math.max(1, Math.ceil(u.str * 0.7)));
    if (t.mc === 'sea') return [[u.type, 0, 0]];
    if (t.mc === 'air') return u.str >= 5 ? [[u.type, 1.2, -2.0], [u.type, -2.0, 2.2, { lift: -1 }]] : [[u.type, 0, 0]];
    if (afloat && (foot || t.truck || !MODELS[u.type])) return PAIR.slice(0, u.str >= 5 ? 2 : 1).map(([a, b]) => ['lcvp', a * 1.3, b * 1.1]);
    if (u.mounted) return spread(full).map(([a, b]) => ['truck_' + t.nat, a * 1.05, b]);
    if (u.type === 'g_mg') { out.push(['man', 1.6, 0, { pose: 'prone', arm: 'mg' }], ['man', 1.0, 0.9, { pose: 'prone' }]); if (men > 3) out.push(['man', 0.4, -2.4, { pose: 'prone', arm: 'mg' }], ['man', -0.3, -1.6, { pose: 'kneel' }]); if (men > 5) out.push(['man', -1.7, 1.2, { pose: 'kneel' }]); return out; }
    if (foot) return SQUAD.slice(0, men).map(([a, b], i) => ['man', a, b, { i, arm: i === 3 ? 'mg' : i % 5 === 0 ? 'smg' : 'rifle' }]);
    if (t.truck) { for (const [a, b] of PAIR.slice(0, u.str >= 5 ? 2 : 1)) out.push([u.type, a, b], ['man', a - 0.75, b + 0.95, { pose: 'crew', arm: 'none' }], ['man', a - 1.25, b - 0.75, { pose: 'crew', arm: 'none', load: true }]); return out; }
    if (t.mounts) return SQUAD.slice(0, Math.min(5, men)).map(([a, b]) => [u.type, a * 1.15, b * 1.1]);
    if (t.cls === 'inf') { for (const [a, b] of PAIR.slice(0, full)) out.push([u.type, a * 1.4, b]); for (const [a, b] of [[-2.8, -2.8], [-2.6, 0.1], [2.7, 2.6], [3.0, -0.2]].slice(0, Math.max(0, men - 3))) out.push(['man', a, b, { i: Math.round(a * 3 + 9), arm: a > 0 ? 'smg' : 'rifle' }]); return out; }
    if (u.type === 'g_karl' || u.type === 'g_emil') return PAIR.slice(0, u.str >= 5 ? 2 : 1).map(([a, b]) => [u.type, a, b * 1.1]); // two mortars to a battery; two Sturer Emil in all
    const k = ['g_tiger', 'g_pz5', 'g_tig2', 'g_jpth', 'r_is2'].includes(u.type) ? 1.08 : 0.98; return spread(full).map(([a, b]) => [u.type, a * k, b * k]);
  }
  // where a formation's muzzles are, for flashes and tracers; each knows whose it is (slot) and what it is (arm)
  muzzles(v) {
    const out = [], a = v.aim ?? v.a, t = TYPES[v.u.type];
    for (const { what, x, z, slot, more, m: q } of this.team(v)) {
      if (what === 'man' && v.u.type !== 'g_mg' && !FOOT.has(v.u.type) && (t.cls !== 'inf' || more.arm === 'none')) continue; const m = what === 'man' ? null : model(what, true), s = m ? (SMALL[what] || V) : MAN, c = Math.cos(a), n = Math.sin(a);
      const mz = m ? m.muzzle : muzzleOf(q), y = (v.y ?? Math.max(this.ground(x, z), what === 'u_dd' ? 0 : -9)) + ((m?.pivot?.[1] || 0) + mz[1]) * s, l = ((m?.pivot?.[0] || 0) + mz[0]) * s, w = m ? 0 : mz[2] * s; out.push(Object.assign(new THREE.Vector3(x + c * l + n * w, y, z - n * l + c * w), { slot, arm: m ? null : more.arm || 'rifle' })); }
    return out;
  }
  // the models of a unit with the size of each, in world units: [nose, tail, half the wings, half the body]. For picking aircraft
  outline(v) {
    return this.team(v).map((q) => { const m = model(q.what, true), s = SMALL[q.what] || V, b = (m.size ||= new THREE.Box3().setFromBufferAttribute(m.body.attributes.position)); return { ...q, span: [b.max.x * s, b.min.x * s, b.max.z * s, (b.max.y - b.min.y) * s * 0.4] }; });
  }
  // a soldier in the shape he has just now; the plainer figure stands in while the fine one is being made
  man(who, nat, [from, to, k], arm, col, self = 0) { // self: which man it is, for his face
    const id = blend(who); this.call(id); if (baked(id)) return this.put(`r:${who}:${this.level}:${arm}`, () => rigged(who, this.season, this.level, arm), this.mat(nat, id, true), col, 0, [rowOf(from), rowOf(to), k, 0.05 + ((self * 0.618) % 1) * 0.95]);
    let L = this.level; if (L === 'near' && !madeSoldier(who, this.season, from, to, L, arm) && this.budget-- <= 0) L = 'far';
    this.put(`m:${who}:${from}>${to}:${L}:${arm}`, () => soldierTo(this.F, who, this.season, from, to, L, arm), this.mat(nat), col, 0, [k, 0, 0, 0]);
  }
  // the men in a vehicle, each in his place (seats.js); this.o is where that part of the vehicle stands
  crewed(m, part, show, tone, self) {
    const was = this.o; m.places ||= m.seats.map(([, , , , x, y, z, a]) => new THREE.Matrix4().makeRotationY(a).setPosition(x, y, z));
    m.seats.forEach(([p, who, pose, arm, , , , , leads], i) => { if (p !== part || (leads && !(show & SHOW.commander))) return; this.o = this.seat.copy(was).multiply(m.places[i]); this.man(who, who.replace('T_', ''), [pose, pose, 0], arm, tone, self + i * 3); });
    this.o = was;
  }
  draw(time) {
    for (const q of this.pools.values()) q.n = 0; this.budget = 2; const white = new THREE.Color(1, 1, 1), dim = new THREE.Color(0.6, 0.62, 0.66), burnt = new THREE.Color(0.13, 0.115, 0.1), col = new THREE.Color(), away = (x, z) => { if (!this.cam) return false; const e = this.p.set(x, this.ground(x, z), z).project(this.cam); return e.z > 1 || Math.abs(e.x) > 1.3 || Math.abs(e.y) > 1.45; };
    for (const v of this.views.values()) {
      if (TYPES[v.u.type].mc === 'air') v.y = this.ground(v.x, v.z) + FLY + (v.dy || 0); if (away(v.x, v.z)) continue; // out of sight
      const { u } = v, t = TYPES[u.type], tone = v.done ? dim : white, air = t.mc === 'air', sea = t.mc === 'sea', aim = v.aim ?? v.a, r = rng(u.id * 7919 + 13);
      for (const { what, x: px, z: pz, a, slot, more, m: q } of this.team(v)) {
        const j = r() - 0.5, shot = time - (v.shots?.[slot] ?? -9); if (what !== 'man') this.call(what);
        if (what === 'man') { this.stand(px, pz, a, MAN, { tilt: q.pose === 'prone', pitch: shot < 0.5 && more.pose !== 'crew' ? 0.07 * recoil(shot * 2.4) : 0 }); col.copy(tone).multiplyScalar(0.92 + 0.16 * r()); this.man(t.dress || t.nat, t.nat, q.pose ? shapeOf(q) : hold('rest'), more.load ? 'shell' : more.arm || 'rifle', col, u.id * 5 + slot); continue; }
        const far = this.plain || (what === 'lcvp' && this.d > 46) || !this.fine(what), L = far ? ':far' : '', m = model(what, far), s = SMALL[what] || V, boat = what === 'lcvp', back = recoil(shot), rock = shot < 1 ? (m.turret || t.mc === 'track' ? 0.05 : 0.03) * Math.exp(-shot * 5) * Math.cos(shot * 13) * Math.min(1, shot * 20) : 0, kick = m.turret ? 0 : back * 0.1;
        const bob = sea || boat ? Math.sin(time * 0.9 + slot * 1.7 + u.id) : 0, jolt = q && Math.abs(q.v) > 1 && t.mc !== 'leg' ? Math.sin(q.far * 2.1 + slot) * 0.012 + Math.sin(q.far * 0.9) * 0.012 : 0, opt = air ? { y: v.y + (more.lift || 0) + Math.sin(time * 1.1 + slot * 2 + u.id) * 0.18, roll: (v.bank || 0) + Math.sin(time * 0.8 + slot) * 0.04, pitch: v.pitch || 0 } : sea || boat ? { y: boat ? -0.12 + bob * 0.06 : -0.1, pitch: bob * (boat ? 0.05 : 0.006), roll: Math.cos(time * 0.7 + slot) * (boat ? 0.05 : 0.012) } : { pitch: (q.tip || 0) + jolt + rock * Math.cos(aim - a), roll: rock * Math.sin(aim - a) + jolt * 0.5 };
        this.stand(px - Math.cos(a) * kick, pz + Math.sin(a) * kick, a + (air ? 0 : 0), s, opt); const show = L || !dressed(what) ? 0 : flagsOf(u.id * 7 + slot, { crew: !v.done && v.aim == null && u.supp < 3, green: this.season === 'summer' }), mo = air ? [0, 0, 0, time * 34 + slot] : [(q?.l || 0) / s, (q?.q || 0) / s, back * (t.cls === 'art' ? 0.7 : 0.42), q?.steer || 0]; if (t.mounts && q) { const go = Math.min(1, Math.abs(q.v) / 9), w = (q.l / s) * 1.7 + slot * 2; mo[0] = Math.sin(w) * go; this.o.multiply(GALLOP.makeRotationZ(Math.cos(w) * 0.07 * go).setPosition(0, (1 - Math.cos(2 * w)) * 0.07 * go, 0)); } // the legs reach out and gather, the body rocks
        this.put('v:' + what + L, () => m.body, this.mat(coatOf(what, t), what), tone, show, mo);
        if (m.seats?.length) this.crewed(m, 'body', show, tone, u.id * 5 + slot);
        if (m.glass) this.put('g:' + what, () => m.glass, (this.clear ||= glazing(this.env)), white);
        if (!air && !sea && !boat) { const b = (m.size ||= new THREE.Box3().setFromBufferAttribute(m.body.attributes.position)); this.under.copy(this.o).multiply(this.t.makeTranslation((b.min.x + b.max.x) / 2, 0.1, 0).scale(this.p.set((b.max.x - b.min.x) / 2 + 0.5, 1, b.max.z + 0.5))); const k = this.o; this.o = this.under; this.put('foot', () => this.footG, this.foot, white); this.o = k; }
        if (m.turret) { const T = new THREE.Matrix4().makeRotationY(aim - a - j * 0.12).setPosition(...m.pivot); this.o.multiply(T); this.put('t:' + what + L, () => m.turret, this.mat(coatOf(what, t), what), tone, show, mo); if (m.seats?.length) this.crewed(m, 'turret', show, tone, u.id * 5 + slot); }
        if (m.prop) { const at = this.o.clone(); for (const [z, y] of m.props ? [m.props, [-m.props[0], m.props[1]]] : [[0, 0]]) { this.o.copy(at).multiply(this.t.makeTranslation(m.prop, y, z)); this.put('prop', () => this.discG, this.disc, white); } }
      }
    }
    for (const f of this.fallen) { if (away(f.x, f.z)) continue; this.stand(f.x, f.z, f.a, MAN, { lift: 0.02 }); this.man(f.who, f.nat, falling(f.way, time - (f.t ?? -99)), 'none', dim, Math.abs(f.x * 7 + f.z * 3)); }
    for (const w of this.wrecks) { if (!away(w.x, w.z)) this.wreck(w, time, burnt); }
    for (const q of this.pools.values()) { q.m.count = q.n; q.m.visible = q.n > 0; if (q.n) { q.m.instanceMatrix.needsUpdate = true; q.m.instanceColor.needsUpdate = true; q.motion.needsUpdate = true; } }
  }
  // a wreck: down on its springs, burnt out. In some the ammunition went up, and the turret lies upside down beside the hull
  wreck(w, time, burnt) {
    const m = model(w.type, true), T = TYPES[w.of || w.type], s = SMALL[w.type] || V, chance = Math.abs(w.r * 37.7 + w.x * 1.37) % 1, off = chance < 0.38 && T.cls === 'tank', side = chance * 100 % 1 < 0.5 ? -1 : 1, age = time - (this.born.get(w) ?? -99), heave = age < 0.6 ? Math.sin(age * 5.2) * 0.12 * (1 - age / 0.6) : 0;
    this.stand(w.x, w.z, w.a, s, { lift: -0.12 + heave, roll: w.r * Math.min(1, age * 3) }); this.put('v:' + w.type + ':far', () => m.body, this.mat(coatOf(w.type, T), w.type), burnt); if (!m.turret) return; const [x, y] = m.pivot, M = this.t;
    if (!off) M.makeRotationY(w.r * 9).setPosition(x - 0.3, y - 0.1, 0.3).multiply(new THREE.Matrix4().makeRotationX(0.16));
    else { const k = Math.min(1, age / 1.25), q = k * (2 - k * 0.0) / 2; M.makeRotationFromEuler(new THREE.Euler(side * 2.95 * k + side * 6.2832 * (k < 1 ? k : 0), chance * 9 * k, 0)); M.setPosition(x - 2.2 * q, y + (0.85 - y) * k * k + 4 * 4.6 * k * (1 - k), side * 3.3 * q); }
    this.o.multiply(M); this.put('t:' + w.type + ':far', () => m.turret, this.mat(coatOf(w.type, T), w.type), burnt);
  }
  dispose() { this.gone = true; told.delete(this.renew); for (const q of this.pools.values()) q.m.dispose(); for (const m of Object.values(this.coats)) m.dispose(); this.clear?.dispose(); }
}

// Flags of the places that matter: plates that float over the edge of the town's hex nearest the viewer, and always face the viewer.
export const FLAG_H = 1.7, FLAG_OUT = 4.7, FLAG_UP = 1.7, RIM = 0.09;
export const flagSize = (d) => Math.max(0.45, Math.min(1, d / 70)); // d: how far the camera is. The airfield signs follow it too
export class Flags {
  constructor(land, keys, nations, base = './flags/') { // nations: which flag each side flies, { A: 'SU', G: 'DE' }
    this.L = land.L; this.group = new THREE.Group(); this.by = {}; this.looks = {}; const flat = new THREE.PlaneGeometry(1, 1), slab = new THREE.BoxGeometry(1, 1, 0.12), rim = new THREE.MeshBasicMaterial({ color: '#1f2325', transparent: true, depthTest: false, fog: false }); // drawn last: no tree, house or shadow covers them
    for (const s in nations) { // drawn as it is, without sun or shade, so that a flag looks the same from every side; its shape follows the real proportions
      const look = this.looks[s] = { wide: 1.6, mat: null }, map = new THREE.TextureLoader().load(`${base}${nations[s].toLowerCase()}.png`, (t) => { look.wide = t.image.width / t.image.height; for (const k in this.by) this.fit(this.by[k]); }); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 8;
      look.mat = new THREE.MeshBasicMaterial({ map, color: '#e4e4e0', toneMapped: false, transparent: true, depthTest: false, fog: false });
    }
    for (const k of keys) { const g = new THREE.Group(), back = new THREE.Mesh(slab, rim), front = new THREE.Mesh(flat, rim); back.castShadow = true; back.renderOrder = 5; front.renderOrder = 6; front.position.z = 0.07; g.add(back, front); g.userData = { mid: center(...k.split(',').map(Number)), back, front, look: null }; this.group.add(g); this.by[k] = g; }
  }
  fit(g) { const { back, front, look } = g.userData; if (!look) return; front.material = look.mat; front.scale.set(FLAG_H * look.wide, FLAG_H, 1); back.scale.set(FLAG_H * look.wide + RIM * 2, FLAG_H + RIM * 2, 1); }
  // turn them to the camera; from far away they get smaller with the map, and close by they are held back so that they do not hide the troops
  face(cam, yaw, d) {
    const size = flagSize(d), sx = Math.sin(yaw) * FLAG_OUT, sz = Math.cos(yaw) * FLAG_OUT;
    for (const g of this.group.children) { const [a, b] = g.userData.mid, x = a + sx, z = b + sz; g.position.set(x, Math.max(0, this.L.ground(a, b), this.L.ground(x, z)) + FLAG_UP * size, z); g.quaternion.copy(cam.quaternion); g.scale.setScalar(size); }
  }
  // the middle of a plate's lower edge (-1), where its name goes, or of its upper edge (1), where the tag of a unit goes
  edge(k, side, out) { const g = this.by[k]; return g && out.set(0, side * (FLAG_H / 2 + RIM), 0).applyQuaternion(g.quaternion).multiplyScalar(g.scale.x).add(g.position); }
  set(owner) { for (const k in this.by) { const g = this.by[k]; g.userData.look = this.looks[owner[k]]; this.fit(g); } }
}
