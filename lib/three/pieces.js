// The units on the ground. A unit is drawn as a small formation that thins out as it loses strength; everything is instanced, and
// the instance matrices are written afresh whenever something has moved.
import * as THREE from 'three';
import { TYPES } from '../game/data.js';
import { model, built, dressed, shade, MODELS, coat, coatOf } from './models.js';
import { flagsOf } from './dress.js';
import { soldier } from './soldiers.js';
import { center, SEASON, rng } from './land.js';

const V = 0.64, MAN = 0.82, FLY = 8.5; // world units to a metre of vehicle and of soldier; height of aircraft over the ground
const SMALL = { u_dd: 0.115, lcvp: 0.5, r_la5: 0.5, r_il2: 0.46, u_p47: 0.48, g_109: 0.5, g_87: 0.46, p_11: 0.56, p_23: 0.46, f_ms: 0.5, b_hur: 0.5, r_i16: 0.6, g_109e: 0.5, g_87b: 0.46, b_kit: 0.49, b_typ: 0.47, i_mc: 0.52, g_190: 0.5 }, FOOT = new Set(Object.keys(TYPES).filter((k) => !MODELS[k] && TYPES[k].mc === 'leg'));
const WEDGE = [[2.1, 0], [-1.5, -2.5], [-1.5, 2.5]], PAIR = [[0.9, -1.9], [-0.9, 1.9]];
const SQUAD = [[2.2, 0.2], [1.1, -1.7], [0.9, 1.9], [-0.7, -0.1], [-1.5, -2.2], [-1.7, 1.7], [-2.8, -0.3]];
const spread = (n) => WEDGE.slice(0, n); // those that are left keep their places
export const turnTo = (dx, dz) => Math.atan2(-dz, dx);

export class Pieces {
  constructor(land, figures, env = null) {
    this.env = env; this.land = land; this.F = figures; this.season = SEASON[land.L.scn]; this.group = new THREE.Group(); this.pools = new Map(); this.level = 'far'; this.views = new Map(); this.wrecks = []; this.fallen = [];
    this.coats = {}; this.o = new THREE.Matrix4(); this.under = new THREE.Matrix4(); this.t = new THREE.Matrix4(); this.f = new THREE.Vector3(); this.r = new THREE.Vector3(); this.n = new THREE.Vector3(); this.p = new THREE.Vector3(); this.c = new THREE.Color();
    this.disc = new THREE.MeshBasicMaterial({ color: '#d8dde0', transparent: true, opacity: 0.16, side: THREE.DoubleSide, depthWrite: false }); this.shade = shade(); this.footprint(); this.discG = new THREE.CircleGeometry(1.6, 24).rotateY(Math.PI / 2);
  }
  // the dark where a heavy thing meets the ground, softer and wider than the sun's own shadow
  footprint() {
    const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = c.height = 64; const d = g.createImageData(64, 64); for (let i = 0; i < 4096; i++) { const x = Math.abs((i % 64) / 31.5 - 1), y = Math.abs((i >> 6) / 31.5 - 1), k = Math.max(0, 1 - (x ** 4 + y ** 4) ** 0.25); d.data[i * 4 + 3] = 255 * Math.min(1, k * 2.6) ** 1.6; } g.putImageData(d, 0, 0);
    this.foot = new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), color: '#000', transparent: true, opacity: 0.5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }); this.footG = new THREE.PlaneGeometry(2, 2, 6, 4).rotateX(-Math.PI / 2); this.footG.setAttribute('paint', new THREE.Float32BufferAttribute(new Float32Array(this.footG.attributes.position.count), 1));
  }
  mat(k) { return (this.coats[k] ||= coat(k, this.season, this.env)); }
  put(id, geo, mat, col, show = 0) { // one more of this shape, at this.o; show: which of its extra parts (dress.js)
    let q = this.pools.get(id);
    if (!q || q.n >= q.cap) { const cap = q ? q.cap * 2 : 12, m = new THREE.InstancedMesh(geo(), mat, cap); m.castShadow = mat !== this.disc && mat !== this.foot; m.customDepthMaterial = this.shade; m.receiveShadow = true; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.setColorAt(0, this.c.set('#fff'));
      if (q) { m.instanceMatrix.array.set(q.m.instanceMatrix.array); m.instanceColor.array.set(q.m.instanceColor.array); this.group.remove(q.m); q.m.dispose(); } q = { m, cap, n: q ? q.n : 0, geo }; this.pools.set(id, q); this.group.add(m); }
    q.m.setMatrixAt(q.n, this.o); q.m.setColorAt(q.n, col); if (show) q.m.instanceColor.array[q.n * 3] += 4 * show; q.n++;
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
    const g = y ?? this.ground(x, z); this.n.set(0, 1, 0); if (tilt && y === null) { const e = 0.8; this.n.set(this.ground(x - e, z) - this.ground(x + e, z), 2 * e, this.ground(x, z - e) - this.ground(x, z + e)).normalize(); }
    this.f.set(Math.cos(a), 0, -Math.sin(a)); this.r.crossVectors(this.f, this.n).normalize(); this.f.crossVectors(this.n, this.r).normalize(); this.o.makeBasis(this.f, this.n, this.r);
    if (pitch || roll) this.o.multiply(new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(roll, 0, pitch))); this.o.scale(this.p.set(s, s, s)); this.o.setPosition(x, g + lift, z); return this.o;
  }
  // where a member of a unit is just now: in its place in the formation, a little forward in an attack, and round a wreck if one is there
  spot(v, dx, dz) {
    const w = v.a; let x = v.x + (v.ox || 0) + Math.cos(w) * dx + Math.sin(w) * dz, z = v.z + (v.oz || 0) - Math.sin(w) * dx + Math.cos(w) * dz; if (v.y != null) return [x, z];
    for (const q of this.wrecks) { const a = x - q.x, b = z - q.z, d = Math.hypot(a, b); if (d < 2.3) { const k = d > 0.05 ? 2.3 / d : 0; x = q.x + (k ? a * k : 2.3); z = q.z + b * k; } } return [x, z];
  }
  // who is gone when a unit falls to this strength, and where they were: [{ what, x, z, a }]
  losses(v, str) {
    const was = this.crew(v.u), left = {}, out = []; if (str > 0) for (const [what] of this.crew({ ...v.u, str })) left[what] = (left[what] || 0) + 1;
    for (const [what, dx, dz] of was) { if (left[what]-- > 0) continue; const [x, z] = this.spot(v, dx, dz); out.push({ what, x, z, a: v.a }); } return out;
  }
  // who stands where in a unit: [what, dx, dz, extras] in the unit's own frame
  crew(u) {
    const t = TYPES[u.type], out = [], full = u.str >= 8 ? 3 : u.str >= 4 ? 2 : 1, afloat = this.land.m.t(u.x, u.y) === 's', foot = FOOT.has(u.type), men = Math.min(7, Math.max(1, Math.ceil(u.str * 0.7)));
    if (t.mc === 'sea') return [[u.type, 0, 0]];
    if (t.mc === 'air') return u.str >= 5 ? [[u.type, 1.2, -2.0], [u.type, -2.0, 2.2, { lift: -1 }]] : [[u.type, 0, 0]];
    if (afloat && (foot || t.truck || !MODELS[u.type])) return PAIR.slice(0, u.str >= 5 ? 2 : 1).map(([a, b]) => ['lcvp', a * 1.3, b * 1.1]);
    if (u.mounted) return spread(full).map(([a, b]) => ['truck_' + t.nat, a * 1.05, b]);
    if (u.type === 'g_mg') { out.push(['man', 1.6, 0, { pose: 'prone', arm: 'mg' }], ['man', 1.0, 0.9, { pose: 'prone' }]); if (men > 3) out.push(['man', 0.4, -2.4, { pose: 'prone', arm: 'mg' }], ['man', -0.3, -1.6, { pose: 'kneel' }]); if (men > 5) out.push(['man', -1.7, 1.2, { pose: 'kneel' }]); return out; }
    if (foot) return SQUAD.slice(0, men).map(([a, b], i) => ['man', a, b, { i, arm: i % 3 === 0 ? 'smg' : 'rifle' }]);
    if (t.truck) { for (const [a, b] of PAIR.slice(0, u.str >= 5 ? 2 : 1)) out.push([u.type, a, b], ['man', a - 0.75, b + 0.95, { pose: 'crew' }], ['man', a - 1.25, b - 0.75, { pose: u.str > 7 ? 'stand' : 'crew', arm: 'none' }]); return out; }
    if (t.mounts) return SQUAD.slice(0, Math.min(5, men)).map(([a, b]) => [u.type, a * 1.15, b * 1.1]);
    if (t.cls === 'inf') { for (const [a, b] of PAIR.slice(0, full)) out.push([u.type, a * 1.4, b]); for (const [a, b] of [[-2.8, -2.8], [-2.6, 0.1], [2.7, 2.6], [3.0, -0.2]].slice(0, Math.max(0, men - 3))) out.push(['man', a, b, { i: Math.round(a * 3 + 9), arm: a > 0 ? 'smg' : 'rifle' }]); return out; }
    const k = ['g_tiger', 'g_pz5', 'g_tig2', 'r_is2'].includes(u.type) ? 1.08 : 0.98; return spread(full).map(([a, b]) => [u.type, a * k, b * k]);
  }
  // where a formation's muzzles are, for flashes and tracers; each knows whose it is (slot)
  muzzles(v) {
    const out = [], a = v.aim ?? v.a; let slot = 0;
    for (const [what, dx, dz] of this.crew(v.u)) { slot++; const m = what === 'man' ? null : model(what, true), s = m ? (SMALL[what] || V) : MAN, [x, z] = this.spot(v, dx, dz); if (what === 'man' && v.u.type !== 'g_mg' && !FOOT.has(v.u.type)) continue;
      const mz = m ? m.muzzle : [0.9, 1.25, 0], y = (v.y ?? Math.max(this.ground(x, z), what === 'u_dd' ? 0 : -9)) + ((m?.pivot?.[1] || 0) + mz[1]) * s, l = ((m?.pivot?.[0] || 0) + mz[0]) * s; out.push(Object.assign(new THREE.Vector3(x + Math.cos(a) * l, y, z - Math.sin(a) * l), { slot })); }
    return out;
  }
  draw(time) {
    for (const q of this.pools.values()) q.n = 0; const white = new THREE.Color(1, 1, 1), dim = new THREE.Color(0.6, 0.62, 0.66), burnt = new THREE.Color(0.13, 0.115, 0.1), col = new THREE.Color();
    for (const v of this.views.values()) {
      if (TYPES[v.u.type].mc === 'air') v.y = this.ground(v.x, v.z) + FLY + (v.dy || 0);
      if (this.cam) { const e = this.p.set(v.x, this.ground(v.x, v.z), v.z).project(this.cam); if (e.z > 1 || Math.abs(e.x) > 1.3 || Math.abs(e.y) > 1.45) continue; } // out of sight
      const { u } = v, t = TYPES[u.type], tone = v.done ? dim : white, air = t.mc === 'air', sea = t.mc === 'sea', w = v.a, aim = v.aim ?? w, moving = v.moving || v.going, since = v.surge ? time - v.surge.t : 9, surge = since < 1.2 ? v.surge.k * Math.exp(-since * 4) * Math.cos(since * 11) : 0;
      let slot = 0; const r = rng(u.id * 7919 + 13);
      for (const [what, dx, dz, x = {}] of this.crew(u)) {
        const [px, pz] = this.spot(v, dx, dz), j = r() - 0.5; slot++; const shot = time - (v.shots?.[slot] ?? -9), kick = Math.max(0, 1 - shot * 5), rock = shot < 1 ? 0.045 * Math.exp(-shot * 5) * Math.cos(shot * 13) : 0;
        if (what === 'man') {
          const dug = u.ent > 1, pose = moving ? 'advance' : u.supp >= Math.max(2, u.str * 0.4) && x.pose !== 'crew' ? 'prone' : x.pose || (dug ? ['prone', 'kneel', 'prone'][x.i % 3] : v.aim != null ? ['kneel', 'stand', 'prone'][x.i % 3] : ['stand', 'kneel', 'advance', 'stand'][x.i % 4]), arm = x.arm || 'rifle', L = this.level, who = t.dress || t.nat, id = `m:${who}:${pose}:${L}:${arm}`;
          this.stand(px + j * 0.5, pz + (r() - 0.5) * 0.5, (x.arm === 'mg' || v.aim != null ? aim : w) + j * (x.pose === 'crew' ? 0.2 : 0.9), MAN, { tilt: pose === 'prone', lift: moving ? Math.abs(Math.sin(time * 9 + slot * 2)) * 0.09 : 0 });
          col.copy(tone).multiplyScalar(0.92 + 0.16 * r()); this.put(id, () => soldier(this.F, who, this.season, pose, L, arm), this.mat(t.nat), col); continue;
        }
        const far = this.plain || (what === 'lcvp' && this.d > 46) || !this.fine(what), L = far ? ':far' : '', m = model(what, far), s = SMALL[what] || V, boat = what === 'lcvp', gunny = t.truck && !u.mounted && !boat, face = gunny && v.aim != null ? aim : !m.turret && !sea && !boat && !air && v.aim != null && what === u.type ? aim : w;
        const bob = sea || boat ? Math.sin(time * 0.9 + slot * 1.7 + u.id) : 0, opt = air ? { y: v.y + (x.lift || 0) + Math.sin(time * 1.1 + slot * 2 + u.id) * 0.18, roll: (v.bank || 0) + Math.sin(time * 0.8 + slot) * 0.04, pitch: v.pitch || 0 } : sea || boat ? { y: boat ? -0.12 + bob * 0.06 : -0.1, pitch: bob * (boat ? 0.05 : 0.006), roll: Math.cos(time * 0.7 + slot) * (boat ? 0.05 : 0.012) } : { pitch: surge + rock * Math.cos(aim - face), roll: rock * Math.sin(aim - face) };
        this.stand(px - (m.turret ? 0 : Math.cos(face) * kick * 0.25), pz + (m.turret ? 0 : Math.sin(face) * kick * 0.25), face + (air || sea ? 0 : j * 0.12), s, opt); const show = L || !dressed(what) ? 0 : flagsOf(u.id * 7 + slot, { crew: !v.done && v.aim == null && u.supp < 3, green: this.season === 'summer' }); this.put('v:' + what + L, () => m.body, this.mat(coatOf(what, t)), tone, show);
        if (!air && !sea && !boat) { const b = (m.size ||= new THREE.Box3().setFromBufferAttribute(m.body.attributes.position)); this.under.copy(this.o).multiply(this.t.makeTranslation((b.min.x + b.max.x) / 2, 0.1, 0).scale(this.p.set((b.max.x - b.min.x) / 2 + 0.5, 1, b.max.z + 0.5))); const k = this.o; this.o = this.under; this.put('foot', () => this.footG, this.foot, white); this.o = k; }
        if (m.turret) { const T = new THREE.Matrix4().makeRotationY(aim - face - j * 0.12).setPosition(...m.pivot); this.o.multiply(T).multiply(new THREE.Matrix4().makeTranslation(-kick * 0.28, 0, 0)); this.put('t:' + what + L, () => m.turret, this.mat(coatOf(what, t)), tone, show); }
        if (m.prop) { this.o.multiply(new THREE.Matrix4().makeTranslation(m.prop, 0, 0)); this.put('prop', () => this.discG, this.disc, white); }
      }
    }
    for (const f of this.fallen) { this.stand(f.x, f.z, f.a, MAN, { lift: 0.1, roll: 1.2 }); this.put(`m:${f.who}:prone:${this.level}:none`, () => soldier(this.F, f.who, this.season, 'prone', this.level, 'none'), this.mat(f.nat), dim); }
    for (const w of this.wrecks) { const m = model(w.type, true), T = TYPES[w.of || w.type]; this.stand(w.x, w.z, w.a, SMALL[w.type] || V, { lift: -0.12, roll: w.r }); this.put('v:' + w.type + ':far', () => m.body, this.mat(coatOf(w.type, T)), burnt); if (m.turret) { this.o.multiply(new THREE.Matrix4().makeRotationY(w.r * 9).setPosition(m.pivot[0] - 0.3, m.pivot[1] - 0.1, 0.3).multiply(new THREE.Matrix4().makeRotationX(0.16))); this.put('t:' + w.type + ':far', () => m.turret, this.mat(coatOf(w.type, T)), burnt); } }
    for (const q of this.pools.values()) { q.m.count = q.n; q.m.visible = q.n > 0; if (q.n) { q.m.instanceMatrix.needsUpdate = true; q.m.instanceColor.needsUpdate = true; } }
  }
  dispose() { this.gone = true; for (const q of this.pools.values()) q.m.dispose(); for (const m of Object.values(this.coats)) m.dispose(); }
}

// Flags of the places that matter: plates that float over the edge of the town's hex nearest the viewer, and always face the viewer.
const FLAG_H = 1.7, FLAG_OUT = 4.7, FLAG_UP = 1.7, RIM = 0.09;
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
  // turn them to the camera; they grow from far away and shrink close by, so that they can be told apart and do not hide the troops
  face(cam, yaw, d) {
    const size = d < 70 ? Math.max(0.45, d / 70) : Math.max(1, d / 130), sx = Math.sin(yaw) * FLAG_OUT, sz = Math.cos(yaw) * FLAG_OUT;
    for (const g of this.group.children) { const [a, b] = g.userData.mid, x = a + sx, z = b + sz; g.position.set(x, Math.max(0, this.L.ground(a, b), this.L.ground(x, z)) + FLAG_UP * size, z); g.quaternion.copy(cam.quaternion); g.scale.setScalar(size); }
  }
  // the middle of a plate's lower edge (-1), where its name goes, or of its upper edge (1), where the tag of a unit goes
  edge(k, side, out) { const g = this.by[k]; return g && out.set(0, side * (FLAG_H / 2 + RIM), 0).applyQuaternion(g.quaternion).multiplyScalar(g.scale.x).add(g.position); }
  set(owner) { for (const k in this.by) { const g = this.by[k]; g.userData.look = this.looks[owner[k]]; this.fit(g); } }
}
