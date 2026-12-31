// The 3D view of a battle: renderer, camera, picking, labels, and the moves and shots as they are played. It knows nothing of
// whose turn it is; lib/play/session.js tells it what to show.
import * as THREE from 'three';
import { TYPES, SCENARIOS } from '../game/data.js';
import { stars } from '../game/engine.js';
import { Land, loadLand, center, hexAt, BOARD, SEASON } from './land.js';
import { Sky, AIR, PLACES } from './sky.js';
import { Sea } from './sea.js';
import { Pieces, Flags, turnTo } from './pieces.js';
import { AirSigns } from './airfields.js';
import { loadFigures, blend, crewDress } from './soldiers.js';
import { baked, loadBaked, saving } from './baked.js';
import { Effects } from './effects.js';
import { scaleOf, signSvg } from '../play/mapsigns.js';
import { built, dressed, model, MODELS, coat, coatOf, outdoors, glazing } from './models.js';
import { soldier } from './soldiers.js';
import { near, fallOf } from './motion.js';

const FACE = { e: Math.PI, w: 0, n: -Math.PI / 2, s: Math.PI / 2 }, el = (cls, text) => { const d = document.createElement('div'); d.className = cls; if (text != null) d.textContent = text; return d; };
let figures;

// how high the bulk of a model reaches, aerials aside
const solidTop = (g) => { const ys = []; g.traverse((o) => { if (o.isMesh) { const { position: { array: a }, index: x } = { ...o.geometry.attributes, index: o.geometry.index }, n = x ? x.count : a.length / 3; for (let i = 0; i < n; i += 3) ys.push(a[(x ? x.array[i] : i) * 3 + 1] + o.position.y); } }); ys.sort((a, b) => a - b); return ys[Math.floor(ys.length * 0.996)]; };
// how far a point lies from a line between two others
const offLine = (x, y, [ax, ay], [bx, by]) => { const dx = bx - ax, dy = by - ay, k = Math.max(0, Math.min(1, ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x - ax - dx * k, y - ay - dy * k); };
export class Stage {
  constructor(canvas, labels, { phone = false } = {}) {
    this.cv = canvas; this.labels = labels; this.phone = saving.on = phone; this.calm = matchMedia('(prefers-reduced-motion: reduce)').matches; this.auto = true;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 0.95; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.shadowMap.autoUpdate = false;
    this.ratio = Math.min(2, devicePixelRatio || 1); r.setPixelRatio(this.ratio);
    this.cam = new THREE.PerspectiveCamera(33, 1, 1, 1800); this.view = { x: 160, z: 95, d: 110, yaw: 0, tilt: 0.92 }; this.to = null; this.tags = new Map(); this.subs = []; this.time = 0; this.marks = []; this.slow = 0;
    this.last = performance.now(); this.frame = this.frame.bind(this); this.raf = requestAnimationFrame(this.frame);
    this.ro = new ResizeObserver(() => this.size()); this.ro.observe(canvas.parentElement); this.size();
  }
  size() { const p = this.cv.parentElement, w = this.w = p.clientWidth || 800, h = this.h = p.clientHeight || 600; this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); }
  async load(scn) {
    this.clear(); this.scn = scn; const kinds = Object.values(SCENARIOS[scn].units).flat().flatMap(([t]) => [t, blend(TYPES[t].dress || TYPES[t].nat), ...(dressed(t) ? [blend(crewDress(TYPES[t].dress || TYPES[t].nat))] : [])]); // models that take longer than this are shown as soon as they are there
    const [L, F] = await Promise.all([loadLand(scn), figures || loadFigures(), Promise.race([loadBaked(kinds), new Promise((r) => setTimeout(r, 2500))])]); figures = F; if (this.scn !== scn || this.gone) return false;
    const sc = SCENARIOS[scn], s = this.scene = new THREE.Scene(); this.sc = sc; this.snow = !!sc.snow; this.sky = new Sky(s, this.r, { shadow: this.phone ? 1024 : 2048 }); this.land = new Land(L, { quality: this.phone ? 0.45 : 1, renderer: this.r }); s.add(this.land.group);
    this.sea = sc.sea ? new Sea(s, this.r, L) : null; this.pieces = new Pieces(this.land, F, outdoors(this.r)); s.add(this.pieces.group); this.fx = new Effects(s, this.land, { phone: this.phone }); this.pieces.calm = this.calm;
    const marked = [...new Set([...sc.owned.A, ...sc.owned.G].filter((k) => sc.names[k]))]; this.flags = new Flags(this.land, marked, sc.nation); s.add(this.flags.group); this.signs = new AirSigns(this.land); s.add(this.signs.group);
    this.places = Object.entries(sc.names).map(([k, n]) => { const e = el('place', n), [x, z] = center(...k.split(',').map(Number)); this.labels.append(e); return { e, k, x, z, p: new THREE.Vector3(), goal: sc.objectives.includes(k) }; });
    return true;
  }
  clear() {
    if (!this.scene) return; this.land.dispose(); this.signs.dispose(); this.pieces.dispose(); this.fx.dispose(); this.sky.sun.shadow.map?.dispose(); this.labels.replaceChildren(); this.tags.clear(); this.marks = []; this.scene.traverse((o) => { o.geometry?.dispose?.(); }); this.scene = null;
  }
  dispose() { this.gone = true; cancelAnimationFrame(this.raf); this.ro.disconnect(); this.clear(); this.r.dispose(); }
  weather(turn, sky) { this.sky.set(this.scn, turn, sky); this.wet = sky === 'rain'; }

  // ---- camera
  frameAll() { this.view.d = this.far(); this.view.x = BOARD[0] / 2; this.view.z = BOARD[1] / 2; }
  far() { const f = Math.tan(this.cam.fov * Math.PI / 360); return Math.min(470, Math.max(BOARD[1] * 0.56 / f, BOARD[0] * 0.53 / f / this.cam.aspect)); }
  clampView() { const v = this.view; v.d = Math.max(16, Math.min(this.far(), v.d)); v.x = Math.max(0, Math.min(BOARD[0], v.x)); v.z = Math.max(-2, Math.min(BOARD[1] + 4, v.z)); v.tilt = Math.max(0.38, Math.min(1.35 + this.droop(v.d), v.tilt)); }
  droop(d) { return 0.34 * THREE.MathUtils.smoothstep(70 - d, 0, 54); } // close to the ground the camera looks flatter by itself
  place() {
    this.clampView(); const v = this.view, g = this.land.L.ground(v.x, v.z), low = v.tilt - this.droop(v.d), c = Math.cos(low), y = Math.max(g, 0);
    this.cam.position.set(v.x + Math.sin(v.yaw) * c * v.d, y + Math.sin(low) * v.d, v.z + Math.cos(v.yaw) * c * v.d); const floor = this.land.L.ground(this.cam.position.x, this.cam.position.z) + 3; if (this.cam.position.y < floor) this.cam.position.y = floor;
    if (this.fx.jolt > 0.01 && !this.calm) { this.cam.position.x += Math.sin(this.time * 61) * this.fx.jolt; this.cam.position.y += Math.cos(this.time * 53) * this.fx.jolt; } this.cam.lookAt(v.x, y, v.z); this.cam.updateMatrixWorld();
  }
  ray(px, py) { const q = new THREE.Vector3(px / this.w * 2 - 1, 1 - py / this.h * 2, 0.5).unproject(this.cam).sub(this.cam.position).normalize(); return q; }
  // march down the ray to the ground
  hit(px, py) {
    const d = this.ray(px, py), o = this.cam.position; let a = 0, step = 1.5; for (let t = 5; t < 900; t += step) { const x = o.x + d.x * t, y = o.y + d.y * t, z = o.z + d.z * t, g = Math.max(this.sc.sea ? 0 : -9, this.land.L.ground(x, z)); if (y < g) { let lo = a, hi = t; for (let i = 0; i < 12; i++) { const m = (lo + hi) / 2, X = o.x + d.x * m, Z = o.z + d.z * m; if (o.y + d.y * m < Math.max(this.sc.sea ? 0 : -9, this.land.L.ground(X, Z))) hi = m; else lo = m; } return [o.x + d.x * hi, o.z + d.z * hi]; } a = t; } return null;
  }
  pick(px, py) { const p = this.scene && this.hit(px, py); return p && hexAt(...p); }
  // the aircraft whose model or tag is under the pointer; they fly high above their hex, so on the screen they stand over another one
  planeAt(px, py, near = 5) {
    if (!this.scene) return null; let best = null, least = 1; const tip = (x, y, z) => this.spot(new THREE.Vector3(x, y, z));
    for (const v of this.pieces.views.values()) {
      if (TYPES[v.u.type].mc !== 'air' || v.y == null) continue;
      const tag = tip(v.x, v.y - 1.4, v.z); if (tag && Math.abs(px - tag[0]) < 18 && Math.abs(py - tag[1]) < 10) return v.u.id;
      for (const { x, z, a, more, span: [front, back, wing, thick] } of this.pieces.outline(v)) {
        const y = v.y + (more.lift || 0), c = Math.cos(a), s = Math.sin(a), at = (l, w) => tip(x + c * l + s * w, y, z - s * l + c * w), nose = at(front, 0), tail = at(back, 0), left = at(0, -wing), right = at(0, wing); if (!nose || !tail || !left || !right) continue;
        const r = Math.max(near, thick / Math.max(1, front - back) * Math.hypot(nose[0] - tail[0], nose[1] - tail[1])), d = Math.min(offLine(px, py, nose, tail), offLine(px, py, left, right)) / r; if (d < least) { least = d; best = v.u.id; }
      }
    }
    return best;
  }
  pan(ax, ay, bx, by) { const a = this.hit(ax, ay), b = this.hit(bx, by); if (!a || !b) return; const l = Math.hypot(a[0] - b[0], a[1] - b[1]), k = Math.min(1, 40 / (l || 1)); this.view.x += (a[0] - b[0]) * k; this.view.z += (a[1] - b[1]) * k; this.to = null; this.place(); }
  zoom(px, py, k) { const a = this.hit(px, py); this.view.d *= k; this.to = null; this.place(); const b = a && this.hit(px, py); if (b && Math.hypot(a[0] - b[0], a[1] - b[1]) < 90) { this.view.x += a[0] - b[0]; this.view.z += a[1] - b[1]; this.place(); } }
  turn(dx, dy) { this.view.yaw -= dx * 0.006; this.view.tilt += dy * 0.005; this.to = null; }
  // back to north at the top and the usual angle
  north() { const v = this.view; this.to = { x: v.x, z: v.z, d: v.d, yaw: 0, tilt: 0.92 }; v.yaw = near(0, v.yaw); if (this.calm) { Object.assign(v, this.to); this.to = null; } }
  get turned() { return Math.abs(near(0, this.view.yaw)) > 0.05 || Math.abs(this.view.tilt - 0.92) > 0.05; }
  nudge(dx, dz) { const v = this.view, c = Math.cos(v.yaw), s = Math.sin(v.yaw), k = v.d * 0.12; v.x += (dx * c + dz * s) * k; v.z += (dz * c - dx * s) * k; this.to = null; }
  // bring a hex into view; margins in pixels keep it clear of the panels
  look(x, y, { force = false, d = null, clear = { top: 70, bottom: 80, side: 60 } } = {}) {
    const [a, b] = center(x, y); if (!force) { const s = this.spot(new THREE.Vector3(a, this.land.L.ground(a, b), b)); if (s && s[0] > clear.side && s[0] < this.w - clear.side && s[1] > clear.top && s[1] < this.h - clear.bottom) return; }
    const f = Math.tan(this.cam.fov * Math.PI / 360) * 2 * (d || this.view.d) / this.h, lift = (clear.bottom - clear.top) / 2 * f; this.to = { x: a + Math.sin(this.view.yaw) * lift, z: b + Math.cos(this.view.yaw) * lift, d: d || this.view.d }; if (this.calm) { Object.assign(this.view, this.to); this.to = null; }
  }
  spot(p) { const q = p.clone().project(this.cam); return q.z > 1 ? null : [(q.x + 1) / 2 * this.w, (1 - q.y) / 2 * this.h]; }
  hexSpot(x, y) { const [a, b] = center(x, y); return this.spot(new THREE.Vector3(a, this.land.L.ground(a, b) + 1, b)); }
  // how many pixels from the middle of a hex a panel has to stay to leave the unit there in sight
  beside(x, y) { const p = this.hexSpot(x, y), q = p && this.hexSpot(x + 1, y); return q ? Math.min(150, Math.max(46, Math.hypot(q[0] - p[0], q[1] - p[1]) * 0.7)) : 46; }

  orbit(scn) { const { show } = SCENARIOS[scn], [x, z] = center(...show[0]), V = [x, z, show[1], show[2]]; Object.assign(this.view, { x: V[0], z: V[1], d: V[2], yaw: V[3], tilt: 0.62 }); this.to = null; this.spin = !this.calm; this.labels.classList.add('off'); }
  stopOrbit() { this.spin = false; this.view.yaw = 0; this.view.tilt = 0.92; this.labels.classList.remove('off'); }
  // a picture of one type, for the panels: drawn in a corner of the canvas and copied out before anyone sees it
  portrait(type) {
    this.shots ||= {}; const fine = !MODELS[type] || built(type), season = SEASON[this.scn], man = blend(TYPES[type].dress || TYPES[type].nat), own = baked(MODELS[type] ? type : man), key = type + season + fine + !!own, W = 300, H = 176; if (this.shots[key]) return this.shots[key]; if (!this.scene || !figures) return null;
    const S = (this.studio ||= (() => { const s = new THREE.Scene(), k = new THREE.DirectionalLight('#fff2dc', 3.4), f = new THREE.DirectionalLight('#a9c4e0', 1.2);  k.position.set(4, 7, 6); f.position.set(-5, 3, -4); s.add(k, f, new THREE.HemisphereLight('#dfe8ef', '#6d6a55', 1.0)); return s; })()), t = TYPES[type], g = new THREE.Group(), m = coat(coatOf(type, t), season, outdoors(this.r), own?.sheet, own?.tint, false, own?.worn, own?.low);
    if (MODELS[type]) { const q = model(type, !fine), b = new THREE.Mesh(q.body, m); g.add(b); if (q.glass) g.add(new THREE.Mesh(q.glass, this.clear ||= glazing(outdoors(this.r)))); if (q.turret) { const u = new THREE.Mesh(q.turret, m); u.position.set(...q.pivot); u.rotation.y = -0.18; g.add(u); } }
    else for (const [x, z, a, pose, arm] of type === 'g_mg' ? [[0, 0, 0, 'prone', 'mg'], [-0.2, 0.8, 0.1, 'kneel', 'rifle']] : [[0.35, 0.2, 0.1, 'advance', 'smg'], [-0.4, -0.55, -0.1, 'stand', 'rifle'], [-0.45, 0.85, 0.2, 'kneel', 'rifle']]) { const b = new THREE.Mesh(soldier(figures, t.dress || t.nat, season, pose, 'near', arm), m); b.position.set(x, 0, z); b.rotation.y = a; g.add(b); }
    const box = new THREE.Box3().setFromObject(g); if (MODELS[type] && !t.mounts) box.max.y = Math.min(box.max.y, solidTop(g)); const c = box.getCenter(new THREE.Vector3()), l = box.getSize(new THREE.Vector3()), R = Math.max(l.x * 0.42, l.z * 0.42, l.y * 0.62) * (t.mc === 'air' ? 0.9 : t.mounts ? 1.12 : 1), cam = new THREE.PerspectiveCamera(24, W / H, 0.5, 900); cam.position.copy(c).add(new THREE.Vector3(1.6, t.mc === 'air' ? 1.5 : 0.85, 2.3).normalize().multiplyScalar(R / Math.tan(0.2094) / 1.28)); cam.lookAt(c); S.background = this.backdrop(t.nat); S.add(g); g.updateMatrixWorld();
    const px = this.r.getPixelRatio(), k = Math.min(1, this.w / W, this.h / H), sh = this.r.shadowMap.enabled; this.r.setViewport(0, 0, W * k, H * k); this.r.setScissor(0, 0, W * k, H * k); this.r.setScissorTest(true); this.r.shadowMap.enabled = false; this.r.render(S, cam); this.r.shadowMap.enabled = sh; this.r.setScissorTest(false); this.r.setViewport(0, 0, this.w, this.h);
    const out = document.createElement('canvas'); out.width = W * 2; out.height = H * 2; out.getContext('2d').drawImage(this.cv, 0, this.cv.height - H * k * px, W * k * px, H * k * px, 0, 0, W * 2, H * 2); S.remove(g); m.dispose(); return (this.shots[key] = out.toDataURL('image/jpeg', 0.85));
  }

  // a plain studio wall behind every portrait, with a trace of the army's colour
  backdrop(nat) {
    this.drops ||= {}; if (this.drops[nat]) return this.drops[nat]; const c = document.createElement('canvas'), g = c.getContext('2d'), hue = { SU: '#6f6058', US: '#666a5e', DE: '#5f666c', PL: '#6c5f64', FR: '#60646e', GB: '#6a6459', IT: '#5f6a63', FI: '#65727c', GR: '#5f6c7a', YU: '#666a72', YP: '#6e605d', CS: '#5f6876' }[nat]; c.width = 512; c.height = 300;
    const w = g.createRadialGradient(256, 130, 20, 256, 150, 330); w.addColorStop(0, '#a3a5a3'); w.addColorStop(0.45, hue); w.addColorStop(1, '#2b2d2f'); g.fillStyle = w; g.fillRect(0, 0, 512, 300);
    const t = this.drops[nat] = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }

  // ---- what stands where. list: units to show, with flags { done, ready, low, own }
  sync(list) {
    const V = this.pieces.views, keep = new Set(), sc = SCENARIOS[this.scn];
    for (const { u, ...f } of list) {
      keep.add(u.id); let v = V.get(u.id); const [x, z] = center(u.x, u.y);
      if (!v) { let a = FACE[sc.edge[u.side]], d = 1e9; for (const [, ex, ey] of sc.units[u.side === 'A' ? 'G' : 'A']) { const [cx, cz] = center(ex, ey), q = Math.hypot(cx - x, cz - z); if (q > 1 && q < d) { d = q; a = turnTo(cx - x, cz - z); } } /* towards the nearest enemy of the first morning */ if (TYPES[u.type].cls === 'nav') a = Math.PI + 0.35; v = { a }; V.set(u.id, v); }
      Object.assign(v, f, { u: { ...u } }); if (!v.moving) { v.x = x; v.z = z; }
    }
    this.pieces.fallen = this.pieces.fallen.filter((f) => this.turnNo - f.turn < 2);
    for (const id of V.keys()) if (!keep.has(id)) V.delete(id); this.pair();
  }
  pair() { const at = new Map(); for (const v of this.pieces.views.values()) { const k = v.u.x + ',' + v.u.y; if (at.has(k)) at.get(k).shared = v.shared = true; else { v.shared = false; at.set(k, v); } } }
  drop(id) { this.pieces.views.delete(id); }
  get(id) { return this.pieces.views.get(id); }
  remark(marks) { this.land.paintAgain(); this.marks = marks; for (const m of marks) if (m.k !== 'wreck') this.land.mark(m, false); this.land.mask.needsUpdate = true; this.pieces.wrecks = marks.filter((m) => m.k === 'wreck'); }
  addMark(m) { if (m.k === 'wreck') this.pieces.born.set(m, this.time); if (m.k === 'wreck') this.pieces.wrecks = this.marks.filter((q) => q.k === 'wreck'); else this.land.mark(m); }

  // ---- time
  frame(now) {
    this.raf = requestAnimationFrame(this.frame); if (!this.auto || this.rest || !this.scene || document.hidden) { this.last = now; return; } const real = now - this.last; if (this.idle && real < 30) return; this.last = now; // ambient motion runs at half rate
    if (real > 55 && real < 500) this.slow++; else this.slow = Math.max(0, this.slow - 0.5); if (this.slow > 40 && this.ratio > 0.75) { this.ratio = Math.max(0.75, this.ratio * 0.8); this.r.setPixelRatio(this.ratio); this.size(); this.slow = 0; } // too slow: fewer pixels
    this.step(Math.min(0.1, real / 1000));
  }
  step(dt, draw = true) {
    this.time += dt; const fast = dt * (this.rate || 1); if (this.spin) this.view.yaw += dt * 0.025; for (const s of [...this.subs]) if (s.f(fast)) { this.subs.splice(this.subs.indexOf(s), 1); s.ok(); } this.pieces.tick(Math.min(fast, 0.12), this.time, this.trail ||= this.wake.bind(this)); this.idle = !this.subs.length && !this.pieces.busy && !this.to && !this.spin && this.fx.jolt < 0.01;
    if (this.to) { const k = 1 - Math.exp(-dt * 6), v = this.view; v.x += (this.to.x - v.x) * k; v.z += (this.to.z - v.z) * k; v.d += (this.to.d - v.d) * k; let left = Math.hypot(this.to.x - v.x, this.to.z - v.z); if (this.to.yaw != null) { v.yaw += (this.to.yaw - v.yaw) * k; v.tilt += (this.to.tilt - v.tilt) * k; left += (Math.abs(this.to.yaw - v.yaw) + Math.abs(this.to.tilt - v.tilt)) * 30; } if (left < 0.1) { if (this.to.yaw != null) v.yaw = this.to.yaw; this.to = null; } }
    this.burn(dt); this.fx.update(dt, this.h * this.ratio, this.cam.fov, PLACES[this.scn].wind.map((w) => w * 1.4)); this.place(); this.sky.update(dt, this.view, this.view.d * 0.72, this.cam); if (!draw) return;
    this.land.distance(this.view.d, this.cam); this.land.grass.update(this.view.x, this.view.z, this.view.d); this.land.grain?.update(this.view.x, this.view.z, this.view.d); this.flags.face(this.cam, this.view.yaw, this.view.d); this.signs.group.visible = this.labels.classList.contains('off') === false && this.flags.group.visible; this.signs.face(this.cam, this.view.yaw, this.view.d, this.me); this.pieces.plain = this.view.d > (this.phone ? 62 : 80); this.pieces.d = this.view.d; this.pieces.cam = this.cam; this.pieces.level = this.view.d < (this.phone ? 26 : 48) ? 'near' : 'far'; this.pieces.draw(this.time); this.n = (this.n || 0) + 1; if (!this.idle || this.n % 4 === 0 || this.was !== this.pose()) this.r.shadowMap.needsUpdate = true; this.was = this.pose(); this.r.render(this.scene, this.cam); this.label();
  }
  pose() { const v = this.view; return v.x + v.z + v.d + v.yaw * 7 + v.tilt * 11; } // changes whenever the camera moves
  // wrecks burn: fiercely in the turn they were hit, then less, and by the third turn they only smoke
  burn(dt) { this.puff = (this.puff || 0) - dt; if (this.puff > 0) return; this.puff = this.phone ? 0.24 : 0.15; const near = this.pieces.wrecks.filter((w) => this.turnNo - w.turn < 3), few = Math.min(1, 12 / near.length); for (const w of near) { const age = this.turnNo - w.turn; if (Math.random() >= few) continue; const p = { x: w.x, y: this.land.L.ground(w.x, w.z) + 1, z: w.z }; if (age < 2) this.fx.burn(p, age ? 0.65 : 1); else if (Math.random() < 0.4) this.fx.column(p, 0.45); } }
  // what the members of a unit leave behind them on their way: dust or spray from both tracks, exhaust, a little dust from boots
  wake(m, kind, what) {
    const c = Math.cos(m.a), s = -Math.sin(m.a), hex = hexAt(m.x, m.z), wet = hex && this.land.m.t(...hex) === 's', y = Math.max(0, this.land.L.ground(m.x, m.z)) + 0.15; if (this.view.d > 150) return;
    if (kind === 'man' || kind === 'horse') { if (wet) this.fx.splash({ x: m.x, y, z: m.z }); else if (Math.random() < 0.35) this.fx.dust({ x: m.x, y, z: m.z }, this.snow, this.wet, 0.4); return; } if (what === 'lcvp') { this.fx.splash({ x: m.x + c * 3, y: 0.2, z: m.z + s * 3 }); return; }
    for (const q of [-1, 1]) { const p = { x: m.x - c * 1.5 - s * q * 0.75, y, z: m.z - s * 1.5 + c * q * 0.75 }; if (wet) this.fx.splash(p); else if (kind !== 'gun' || Math.random() < 0.3) this.fx.dust(p, this.snow, this.wet, 0.8); } if (kind !== 'gun' && m.v > 4 && m.far % 3 < 1) this.fx.puff({ x: m.x - c * 1.7, y: y + 0.8, z: m.z - s * 1.7 }, [c, s], kind === 'track');
  }
  run(f) { return new Promise((ok) => this.subs.push({ f, ok })); }
  wait(ms) { let t = 0; const lim = (this.calm ? Math.min(ms, 60) : ms) / 1000; return this.run((dt) => (t += dt) >= lim); }

  // ---- labels
  label() {
    const seen = new Set(), wide = this.view.d; const list = [...this.pieces.views.values()].map((v) => ({ v, y: 0 }));
    for (const { v } of list) {
      const u = v.u, id = u.id, t = TYPES[u.type], air = t.mc === 'air', flag = !air && !v.moving && this.flags.edge(u.x + ',' + u.y, 1, new THREE.Vector3()); seen.add(id); let tag = this.tags.get(id);
      if (!tag) { const e = el('tag'), n = el('n'), c = el('sym'), m = el('m'); e.append(c, n, m); this.labels.append(e); tag = { e, n, c, m, was: '' }; this.tags.set(id, tag); }
      const cls = `tag ${t.side === this.me ? 'own' : 'foe'}${air ? ' air' : ''}${v.done ? ' done' : ''}${v.ready ? ' ready' : ''}${v.low ? ' low' : ''}${v.selected ? ' on' : ''}${wide > 150 ? ' small' : ''}`, rank = stars(u), sig = cls + u.str + '/' + u.supp + t.cls + rank + (u.leader ? 'L' : '');
      if (sig !== tag.was) { tag.was = sig; tag.e.className = cls; tag.n.textContent = u.str; tag.c.innerHTML = signSvg(u.type, scaleOf(this.scn, u.type)); tag.e.classList.toggle('pinned', u.supp > 0); tag.m.className = 'm' + (u.leader ? ' led' : ''); tag.m.textContent = (u.leader ? '◆' : '') + '★'.repeat(rank); tag.e.style.setProperty('--str', Math.min(1, u.str / 10)); tag.e.style.setProperty('--pin', Math.min(1, u.supp / 10)); }
      const y = air ? v.y - 1.4 : Math.max(this.land.L.ground(v.x, v.z), this.sea ? 0 : -9) + 0.2, off = air ? 0 : 3.5, p = this.spot(flag || new THREE.Vector3(v.x + Math.sin(this.view.yaw) * off, y, v.z + Math.cos(this.view.yaw) * off));
      if (p && p[0] > -40 && p[1] > -20 && p[0] < this.w + 40 && p[1] < this.h + 20) { tag.e.style.transform = `translate(${p[0].toFixed(1)}px,${p[1].toFixed(1)}px) translate(-50%,${flag ? 'calc(-100% - 2px)' : '-50%'})`; tag.e.style.visibility = ''; } else tag.e.style.visibility = 'hidden';
    }
    for (const [id, tag] of this.tags) if (!seen.has(id)) { tag.e.remove(); this.tags.delete(id); }
    for (const q of this.places) { q.e.classList.toggle('goal', q.goal && !!this.goals); const flag = this.flags.edge(q.k, -1, q.p); if (!flag) { const x = q.x + Math.sin(this.view.yaw) * 4.6, z = q.z + Math.cos(this.view.yaw) * 4.6; q.p.set(x, this.land.L.ground(x, z) + 0.3, z); } q.e.classList.toggle('under', !!flag); const p = this.spot(q.p), hide = !p || (wide > 175 && !q.goal) || p[0] < -80 || p[0] > this.w + 80; q.e.style.visibility = hide ? 'hidden' : ''; if (!hide) q.e.style.transform = `translate(${p[0].toFixed(1)}px,${p[1].toFixed(1)}px) translate(-50%,0)`; }
  }
  say(x, z, text, kind = '') { const e = el('say ' + kind, text), p = new THREE.Vector3(x, this.land.L.ground(x, z) + 4.5, z); this.labels.append(e); let t = 0; this.run((dt) => { t += dt; const s = this.spot(p); if (s) e.style.transform = `translate(${s[0]}px,${s[1] - 26 * Math.min(1, t)}px) translate(-50%,-50%)`; e.style.opacity = Math.min(1, (1.5 - t) * 3); if (t > 1.5 || !this.scene) { e.remove(); return true; } return false; }); }

  // ---- things that happen
  async move(id, path, { quick = false, onStep } = {}) {
    const v = this.get(id); if (!v) return; const t = TYPES[v.u.type], air = t.mc === 'air', sea = t.mc === 'sea', wheels = !air && !sea && (v.u.mounted || t.mc !== 'leg'), P = path.map((h) => center(...h)), last = P.length - 1; let i = 0, puff = 0, pace = 0; v.moving = true; v.aim = null; [v.ox, v.oz] = [0, 0]; v.want = null; if (last < 1) { v.moving = false; return; }
    // the way is a smooth line through the middle of the edges between hexes, not a zigzag from centre to centre
    const way = new THREE.CatmullRomCurve3(P.length > 2 ? [P[0], ...P.slice(0, -1).map((a, k) => [(a[0] + P[k + 1][0]) / 2, (a[1] + P[k + 1][1]) / 2]), P[last]].map(([x, z]) => new THREE.Vector3(x, 0, z)) : P.map(([x, z]) => new THREE.Vector3(x, 0, z)), false, 'centripetal'), long = way.getLength(), p = new THREE.Vector3(), g = new THREE.Vector3(); let at = 0;
    const top = (air ? 40 : sea ? 20 : wheels ? 21 : t.mounts ? 17 : 11.5) * (quick ? 1.6 : 1) * (this.calm ? 40 : 1) * Math.max(1, P.length / 6), push = top * (air || this.calm ? 9 : 2.6);
    await this.run((dt) => {
      const left = long - at; pace = Math.min(top * (air || sea || this.calm ? 1 : Math.max(0.25, Math.min(1, 1.3 - (v.late || 0) / 5))), pace + push * dt, Math.sqrt(2 * push * 1.3 * left) + top * 0.12); at = Math.min(long, at + pace * dt); v.pace = pace; const k = at / long, n = Math.min(last, Math.floor(k * last + 0.5)); // it picks up speed and brakes, and does not leave its own people behind
      way.getPointAt(k, p); way.getTangentAt(k, g); const turn = near(v.a, turnTo(g.x, g.z)); v.a += turn * Math.min(1, dt * 7); v.bank = air ? Math.max(-0.7, Math.min(0.7, -turn * 1.6)) : 0; v.x = p.x; v.z = p.z; while (i < n) { i++; v.u.x = path[i][0]; v.u.y = path[i][1]; onStep?.(i); }
      if (k >= 1) { while (i < last) { i++; onStep?.(i); } v.u.x = path[last][0]; v.u.y = path[last][1]; [v.x, v.z] = P[last]; v.moving = false; v.bank = 0; return true; }
      if (sea && (puff -= dt) < 0) { puff = 0.06; this.fx.splash({ x: v.x - Math.cos(v.a) * 2, y: 0.2, z: v.z + Math.sin(v.a) * 2 }); } return false;
    }); this.pair();
  }
  async face(v, x, z) { const want = turnTo(x - v.x, z - v.z), t = TYPES[v.u.type]; v.aim ??= v.a; if (t.mc === 'air') { v.aim = want; let k = 0; await this.run((dt) => { k += dt; v.a += near(v.a, want) * Math.min(1, dt * 12); return k > 0.25; }); return; } let k = 0; await this.run((dt) => { k += dt; v.aim += near(v.aim, want) * Math.min(1, dt * 11); return k > 0.3 || Math.abs(near(v.aim, want)) < 0.03; }); v.aim = want; }
  // one side's fire; resolves as it lands. from or to may be out of sight. lost: what it will cost the target, which decides what
  // strikes home. close: the two are side by side. answer: the target is going to fire back, so it turns to meet it.
  async fire(a, b, { onShot, onHit, lost = 1, close = false, answer = false } = {}) {
    const va = this.get(a), vb = this.get(b), cls = va && TYPES[va.u.type].cls, light = ['inf', 'eng', 'rec', 'ftr', 'aa'].includes(cls), heavy = ['art', 'atk', 'nav'].includes(cls); if (!va && !vb) return;
    const air = vb && TYPES[vb.u.type].mc === 'air', flies = va && TYPES[va.u.type].mc === 'air', wet = vb && 'sw'.includes(this.land.m.t(vb.u.x, vb.u.y)), snow = this.snow, gun = va && !light && !heavy;
    const type = va && va.u.type, rockets = type === 'r_bm13' ? 14 : type === 'g_werfer' ? 6 : 0, soft = vb && ['inf', 'eng'].includes(TYPES[vb.u.type].cls);
    const aim = (k) => { const p = new THREE.Vector3(vb.x + (Math.random() - 0.5) * k, 0, vb.z + (Math.random() - 0.5) * k); p.y = air ? vb.y : Math.max(0, this.land.L.ground(p.x, p.z)) + 0.7; return p; };
    // the vehicles in the target, each to be struck in its turn, and how many of them are going to be knocked out
    const marks = vb && !air ? this.pieces.team(vb).filter((q) => q.what !== 'man' && TYPES[vb.u.type].cls !== 'inf').map(({ x, z }) => new THREE.Vector3(x, Math.max(0, this.land.L.ground(x, z)) + 0.9, z)) : [], hard = marks.length && TYPES[vb.u.type].body === 'hard';
    if (flies && vb && !this.calm) return this.pass(va, vb, { aim, onShot, onHit, heavy, air, wet, snow });
    if (va && vb) { if (answer && !air) this.face(vb, va.x, va.z); await this.face(va, vb.x, vb.z); } if (va && !flies && !this.calm && !va.u.mounted && TYPES[va.u.type].mc === 'leg') await this.wait(light ? 240 : 160); // they get down to it
    if (va) {
      if (close && vb && !this.calm && !TYPES[va.u.type].fixed && cls !== 'at' && cls !== 'art') { this.lean(va, vb, light ? 2.4 : 0.7); await this.wait(light ? 520 : 300); va.going = false; }
      const bore = this.pieces.muzzles(va), dir = [Math.cos(va.aim ?? va.a), -Math.sin(va.aim ?? va.a)], y = this.land.L.ground(va.x, va.z); va.fired = this.time;
      if (light) { // every man fires in his own time; machine guns in bursts, with tracer among the rounds
        if (vb && !air) vb.under = this.time; const T = this.calm ? 0.15 : 1.15, strike = (p) => { if (air) return; if (hard && Math.random() < 0.45) this.fx.spark(marks[Math.floor(Math.random() * marks.length)].clone().add(new THREE.Vector3(Math.random() - 0.5, 0, Math.random() - 0.5))); else if (!wet) this.fx.dirt(p); else this.fx.splash(p); };
        for (const m of bore) {
          const auto = m.arm !== 'rifle', burst = m.arm === 'smg' ? 4 : auto ? 6 : 1, n = m.arm === 'smg' ? 2 : auto ? 2 : 2, big = m.arm ? 1 : 1.7, gap = m.arm === 'smg' ? 0.075 : 0.06;
          for (let i = 0; i < n; i++) { const t0 = (i + Math.random() * 0.85) / n * T * (auto ? 0.8 : 1), spot = vb && aim(air ? 3 : 4); for (let k = 0; k < burst; k++) this.later(t0 + k * gap, () => {
            (va.shots ||= {})[m.slot] = this.time; const q = m.clone(); this.fx.pop(q, dir, big); if (k === 0 && big > 1) this.fx.glow(q, 3); if (!spot) return; const p = spot.clone().add(new THREE.Vector3((Math.random() - 0.5) * 1.3, 0, (Math.random() - 0.5) * 1.3)), ms = 70 + q.distanceTo(p) * 4;
            if (auto ? k % 2 === 0 : Math.random() < 0.3) this.fx.tracer(q, p, ms); if (k % 2 === 0) this.later(ms / 1000, () => strike(p)); }); }
        }
        for (let n = 0; n < 4; n++) { onShot?.('burst'); await this.wait(T * 250 + Math.random() * 60); }
      }
      else if (rockets) { // the whole salvo, one after another, each on its own trail of smoke
        const wait = this.calm ? 0.01 : 0.085, up = vb ? Math.hypot(vb.x - va.x, vb.z - va.z) * 0.3 + 3 : 9; let hits = 0;
        for (let i = 0; i < rockets; i++) { for (const [k, m] of bore.entries()) this.later(i * wait + k * 0.04, () => { (va.shots ||= {})[m.slot] = this.time; const q = m.clone().add(new THREE.Vector3((Math.random() - 0.5) * 1.1, Math.random() * 0.25, (Math.random() - 0.5) * 1.1)); this.fx.flash(q, [-dir[0], -dir[1]], 0.55); if (!i) this.fx.kickUp(q, [-dir[0], -dir[1]], y, snow, this.wet, 1.8);
          const p = vb ? aim(8) : q.clone().add(new THREE.Vector3(dir[0] * 60, 10, dir[1] * 60)); this.fx.throw(q, p, { rocket: true, top: up, d: this.calm ? 0.1 : 1.05, size: 0.75, done: () => { if (!vb || !this.scene) return; this.fx.blast(p, 0.75, { water: wet, snow, fire: 0.8 }); if (soft) vb.under = this.time; if (hits++ % 3 === 0) onHit?.(p, false, true, wet, air); } }); if (i % 3 === 0) onShot?.('gun'); }); }
        await this.wait((rockets * wait + 1.15) * 1000); return;
      }
      else {
        let k = 0; const homes = lost > 0 ? Math.max(1, vb ? this.pieces.losses(vb, Math.max(0, vb.u.str - lost)).filter((q) => q.what !== 'man').length : 1) : 0;
        for (const m of [...bore].sort(() => Math.random() - 0.5)) {
          (va.shots ||= {})[m.slot] = this.time; this.fx.flash(m, dir, cls === 'nav' ? 2.4 : heavy ? 1.5 : 1.1); if (cls !== 'nav') this.fx.kickUp(m, dir, y, snow, this.wet, heavy ? 1.35 : 1.05); this.fx.jolt = Math.max(this.fx.jolt, heavy ? 0.06 : 0.035); onShot?.(heavy ? 'gun' : 'shot');
          if (vb && gun) { // the last vehicles of the target are the ones that go: strike them first
            const n = k++, home = n < homes, p = hard && marks.length ? marks[(marks.length * 9 - 1 - n) % marks.length] : aim(3.5), ms = 60 + m.distanceTo(p) * 5; this.fx.tracer(m, p, ms);
            this.later(ms / 1000, () => { if (!hard) { this.fx.blast(p, 0.62, { water: wet, snow, air, fire: 0.35 }); if (soft) vb.under = this.time; onHit?.(p, light, heavy, wet, air); } else if (home) { this.fx.pierce(p); onShot?.('strike'); } else { this.fx.bounce(p, dir); onShot?.('ping'); } });
          }
          await this.wait((heavy ? 120 : 90) + Math.random() * 190);
        }
        await this.wait(heavy ? 420 : 200);
      }
    }
    if (!vb || (va && (gun || (light && !air)))) return; const n = cls === 'aa' && air ? 9 : heavy ? 6 : 3; if (soft) vb.under = this.time;
    for (let i = 0; i < n; i++) { const p = aim(air ? 5 : heavy ? 7.5 : 4); if (air) p.y += (Math.random() - 0.5) * 3; this.fx.blast(p, light ? 0.35 : heavy ? (cls === 'nav' ? 1.5 : 1.1) * (0.8 + Math.random() * 0.4) : 0.7, { water: wet, snow, air, fire: 0.4 }); onHit?.(p, light, heavy, wet, air); if (heavy || air) await this.wait(80 + Math.random() * 90); }
  }
  later(s, f) { let t = 0; this.run((dt) => { if ((t += dt) < s) return false; if (this.scene) f(); return true; }); }
  // a step towards the enemy, taken back once the fight is over (regroup)
  lean(v, to, by) { const d = Math.hypot(to.x - v.x, to.z - v.z) || 1; v.want = [(to.x - v.x) / d * by, (to.z - v.z) / d * by]; v.going = true; this.ease(v); }
  ease(v) { if (v.easing) return; v.easing = true; this.run((dt) => { const [x, z] = v.want, k = 1 - Math.exp(-dt * 7); v.ox = (v.ox || 0) + (x - (v.ox || 0)) * k; v.oz = (v.oz || 0) + (z - (v.oz || 0)) * k; if (Math.hypot(x - v.ox, z - v.oz) > 0.04) return false; [v.ox, v.oz] = v.want; v.easing = false; v.going = false; return true; }); }
  regroup() { for (const v of this.pieces.views.values()) if (v.want && (v.want[0] || v.want[1])) { v.want = [0, 0]; v.going = true; this.ease(v); } }
  // an aircraft's attack: in over the target, down, and round again to where it was
  async pass(va, vb, { aim, onShot, onHit, heavy, air, wet, snow }) {
    const x0 = va.x, z0 = va.z, d = Math.hypot(vb.x - x0, vb.z - z0) || 1, ux = (vb.x - x0) / d, uz = (vb.z - z0) / d, out = d + 9, side = Math.random() < 0.5 ? -1 : 1, drop = air ? 0 : heavy ? 4.6 : 5.2, T = 1.9; let k = 0, n = 0, bombs = false;
    const at = (q) => { const a = q * 2 * Math.PI, f = (1 - Math.cos(a)) / 2 * out, s = Math.sin(a) * -side * (q > 0.5 ? 6 : 2.2); return [x0 + ux * f - uz * s, z0 + uz * f + ux * s]; }, reach = Math.acos(1 - 2 * d / out) / (2 * Math.PI);
    await this.run((dt) => {
      k = Math.min(1, k + dt / T); const p = at(k), q = at(Math.min(1, k + 0.01)), was = va.a; if (k < 0.99) va.a += near(va.a, turnTo(q[0] - p[0], q[1] - p[1])) * Math.min(1, dt * 14); [va.x, va.z] = p; va.bank = Math.max(-0.9, Math.min(0.9, -near(was, va.a) / Math.max(dt, 0.001) * 0.22));
      const dip = Math.exp(-(((k - reach) / 0.13) ** 2)); va.dy = -drop * dip; va.pitch = air ? 0 : k < reach ? -0.5 * Math.exp(-(((k - reach + 0.1) / 0.09) ** 2)) : 0.35 * Math.exp(-(((k - reach - 0.1) / 0.09) ** 2)); va.aim = va.a;
      if (k > reach - 0.17 && k < reach - 0.02 && (n += dt) > 0.06) { n = 0; if (vb && !air) vb.under = this.time; const run = (k - reach + 0.17) / 0.15 * 9 - 6; for (const m of this.pieces.muzzles(va)) for (const w of [-0.5, 0.5]) { const t = air ? aim(3) : new THREE.Vector3(vb.x + ux * run - uz * w * 1.6 + (Math.random() - 0.5), 0, vb.z + uz * run + ux * w * 1.6 + (Math.random() - 0.5)), g = m.clone().add(new THREE.Vector3(-uz * w * 2, 0, ux * w * 2)); if (!air) t.y = Math.max(0, this.land.L.ground(t.x, t.z)) + 0.5; this.fx.pop(g, [ux, uz], 1.3); this.fx.tracer(g, t, 110); if (!air) this.later(0.11, () => (wet ? this.fx.splash(t) : this.fx.dirt(t))); } // two lines of fire that run up to the target and over it
        onShot?.('burst'); }
      if (!bombs && k >= reach - (heavy ? 0.07 : 0)) { bombs = true; const from = this.pieces.team(va); for (let i = 0; i < (heavy ? 4 : air ? 2 : 0); i++) { const p2 = aim(heavy ? 5 : 3), hit = () => { if (!this.scene) return; this.fx.blast(p2, heavy ? 1.3 : 0.45, { water: wet, snow, air, fire: 0.55 }); onHit?.(p2, !heavy, heavy, wet, air); }; if (!heavy) { this.later(0.12 + i * 0.09, hit); continue; } const q = from[i % from.length]; this.fx.throw(new THREE.Vector3(q.x, va.y - 0.7, q.z), p2, { d: 0.42 + i * 0.05, delay: i * 0.08, size: 1.1, done: hit }); } }
      return k >= 1;
    }); va.x = x0; va.z = z0; va.dy = va.pitch = va.bank = 0;
  }
  // what a unit has lost: each vehicle burns where it stood, men go down. Returns the vehicles, to be kept as wrecks.
  fall(v, str, bang = true) {
    const t = TYPES[v.u.type], dry = !'sw'.includes(this.land.m.t(v.u.x, v.u.y)), out = []; if (t.mc === 'air' || t.mc === 'sea') return out;
    for (const q of this.pieces.losses(v, str)) {
      if (q.what === 'man' || !MODELS[q.what] || t.mounts) { if (dry) this.pieces.fallen.push({ x: q.x, z: q.z, a: q.a + (Math.random() - 0.5) * 0.9, who: t.dress || t.nat, nat: t.nat, turn: this.turnNo, way: fallOf(q.m), t: this.time + Math.random() * 0.25 }); continue; }
      const p = { x: q.x, y: Math.max(0, this.land.L.ground(q.x, q.z)) + 0.8, z: q.z }; if (bang) this.fx.brew(p, 1.2, { water: !dry, snow: this.snow }); if (dry && q.what !== 'lcvp') out.push(q);
    }
    this.pieces.fallen = this.pieces.fallen.filter((f) => this.turnNo - f.turn < 2).slice(-90); return out;
  }
  async destroy(id, how) {
    const v = this.get(id); if (!v) return null; const t = TYPES[v.u.type], y = t.mc === 'air' ? v.y : Math.max(0, this.land.L.ground(v.x, v.z)) + 0.8;
    if (t.mc === 'air') { let k = 0; await this.run((dt) => { k += dt * 1.1; v.x += Math.cos(v.a) * dt * 14; v.z -= Math.sin(v.a) * dt * 14; v.pitch = -k * 0.7; v.bank = k; v.dy = -5 * k * k; v.u.str = 1; this.fx.column({ x: v.x, y: v.y, z: v.z }, 0.5); this.fx.spawn({ x: v.x, y: v.y, z: v.z }, [0, 0.4, 0], 0.4, 1, 1.4, 0.8, 0.2, '#2b2622', 1.4); return k > 1; }); this.fx.brew({ x: v.x, y: this.land.L.ground(v.x, v.z) + 0.5, z: v.z }, 1.3, { snow: this.snow }); }
    else if (t.mc === 'sea') for (const [dx, dz, r] of [[0, 0, 1.5], [-1.8, 1.4, 0.9], [2, -1.2, 1]]) this.fx.blast({ x: v.x + dx, y, z: v.z + dz }, r, { water: true });
    v.wrecks = how === 'surrendered' ? [] : this.fall(v, 0); this.drop(id); return v;
  }
}
export { center, AIR };
