// The 3D view of a battle: renderer, camera, picking, labels, and the moves and shots as they are played. It knows nothing of
// whose turn it is; lib/play/session.js tells it what to show.
import * as THREE from 'three';
import { TYPES, SCENARIOS } from '../game/data.js';
import { stars } from '../game/engine.js';
import { Land, loadLand, center, hexAt, BOARD } from './land.js';
import { Sky, AIR, PLACES } from './sky.js';
import { Sea } from './sea.js';
import { Pieces, Flags, turnTo } from './pieces.js';
import { loadFigures } from './soldiers.js';
import { Effects } from './effects.js';
import { signSvg } from '../play/symbols.js';
import { built, model, MODELS, coat, coatOf, outdoors } from './models.js';
import { soldier } from './soldiers.js';
import { tone, hull, ink, inkSize } from './paint.js';

const FACE = { e: Math.PI, w: 0, n: -Math.PI / 2, s: Math.PI / 2 }, el = (cls, text) => { const d = document.createElement('div'); d.className = cls; if (text != null) d.textContent = text; return d; };
const near = (a, b) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return d; };
let figures;

// how high the bulk of a model reaches, aerials aside
const solidTop = (g) => { const ys = []; g.traverse((o) => { if (o.isMesh) { const a = o.geometry.attributes.position.array; for (let i = 1; i < a.length; i += 9) ys.push(a[i] + o.position.y); } }); ys.sort((a, b) => a - b); return ys[Math.floor(ys.length * 0.996)]; };
export class Stage {
  constructor(canvas, labels, { phone = false } = {}) {
    this.cv = canvas; this.labels = labels; this.phone = phone; this.calm = matchMedia('(prefers-reduced-motion: reduce)').matches; this.auto = true;
    const r = this.r = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); tone(r, 0.92); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.shadowMap.autoUpdate = false;
    this.ratio = Math.min(2, devicePixelRatio || 1); r.setPixelRatio(this.ratio);
    this.cam = new THREE.PerspectiveCamera(33, 1, 1, 1800); this.view = { x: 160, z: 95, d: 110, yaw: 0, tilt: 0.92 }; this.to = null; this.tags = new Map(); this.subs = []; this.time = 0; this.marks = []; this.slow = 0;
    this.last = performance.now(); this.frame = this.frame.bind(this); this.raf = requestAnimationFrame(this.frame);
    this.ro = new ResizeObserver(() => this.size()); this.ro.observe(canvas.parentElement); this.size();
  }
  size() { const p = this.cv.parentElement, w = this.w = p.clientWidth || 800, h = this.h = p.clientHeight || 600; this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); }
  async load(scn) {
    this.clear(); this.scn = scn; const [L, F] = await Promise.all([loadLand(scn), figures || loadFigures()]); figures = F; if (this.scn !== scn || this.gone) return false;
    const sc = SCENARIOS[scn], s = this.scene = new THREE.Scene(); this.sc = sc; this.snow = !!sc.snow; this.sky = new Sky(s, this.r, { shadow: this.phone ? 1024 : 2048 }); this.land = new Land(L, { quality: this.phone ? 0.45 : 1 }); s.add(this.land.group);
    this.sea = sc.sea ? new Sea(s, this.r, L) : null; this.pieces = new Pieces(this.land, F, outdoors(this.r)); s.add(this.pieces.group); this.fx = new Effects(s, this.land);
    const marked = [...new Set([...sc.owned.A, ...sc.owned.G].filter((k) => sc.names[k]))]; this.flags = new Flags(this.land, marked, sc.nation); s.add(this.flags.group);
    this.places = Object.entries(sc.names).map(([k, n]) => { const e = el('place' + (sc.objectives.includes(k) ? ' goal' : ''), n), [x, z] = center(...k.split(',').map(Number)); this.labels.append(e); return { e, p: new THREE.Vector3(x, L.ground(x, z) + 0.3, z + 4.6), goal: sc.objectives.includes(k) }; });
    return true;
  }
  clear() {
    if (!this.scene) return; this.land.dispose(); this.pieces.dispose(); this.fx.dispose(); this.sky.sun.shadow.map?.dispose(); this.labels.replaceChildren(); this.tags.clear(); this.marks = []; this.scene.traverse((o) => { o.geometry?.dispose?.(); }); this.scene = null;
  }
  dispose() { this.gone = true; cancelAnimationFrame(this.raf); this.ro.disconnect(); this.clear(); this.r.dispose(); }
  weather(turn, sky) { this.sky.set(this.scn, turn, sky); this.wet = sky === 'rain'; }

  // ---- camera
  frameAll() { this.view.d = this.far(); this.view.x = BOARD[0] / 2; this.view.z = BOARD[1] / 2; }
  far() { const f = Math.tan(this.cam.fov * Math.PI / 360); return Math.min(470, Math.max(BOARD[1] * 0.56 / f, BOARD[0] * 0.53 / f / this.cam.aspect)); }
  clampView() { const v = this.view; v.d = Math.max(16, Math.min(this.far(), v.d)); v.x = Math.max(0, Math.min(BOARD[0], v.x)); v.z = Math.max(-2, Math.min(BOARD[1] + 4, v.z)); v.tilt = Math.max(0.38, Math.min(1.35, v.tilt)); }
  place() {
    this.clampView(); const v = this.view, g = this.land.L.ground(v.x, v.z), low = v.tilt - 0.34 * THREE.MathUtils.smoothstep(70 - v.d, 0, 54), c = Math.cos(low), y = Math.max(g, 0);
    this.cam.position.set(v.x + Math.sin(v.yaw) * c * v.d, y + Math.sin(low) * v.d, v.z + Math.cos(v.yaw) * c * v.d); const floor = this.land.L.ground(this.cam.position.x, this.cam.position.z) + 3; if (this.cam.position.y < floor) this.cam.position.y = floor;
    if (this.fx.jolt > 0.01 && !this.calm) { this.cam.position.x += Math.sin(this.time * 61) * this.fx.jolt; this.cam.position.y += Math.cos(this.time * 53) * this.fx.jolt; } this.cam.lookAt(v.x, y, v.z); this.cam.updateMatrixWorld();
  }
  ray(px, py) { const q = new THREE.Vector3(px / this.w * 2 - 1, 1 - py / this.h * 2, 0.5).unproject(this.cam).sub(this.cam.position).normalize(); return q; }
  // march down the ray to the ground
  hit(px, py) {
    const d = this.ray(px, py), o = this.cam.position; let a = 0, step = 1.5; for (let t = 5; t < 900; t += step) { const x = o.x + d.x * t, y = o.y + d.y * t, z = o.z + d.z * t, g = Math.max(this.sc.sea ? 0 : -9, this.land.L.ground(x, z)); if (y < g) { let lo = a, hi = t; for (let i = 0; i < 12; i++) { const m = (lo + hi) / 2, X = o.x + d.x * m, Z = o.z + d.z * m; if (o.y + d.y * m < Math.max(this.sc.sea ? 0 : -9, this.land.L.ground(X, Z))) hi = m; else lo = m; } return [o.x + d.x * hi, o.z + d.z * hi]; } a = t; } return null;
  }
  pick(px, py) { const p = this.scene && this.hit(px, py); return p && hexAt(...p); }
  pan(ax, ay, bx, by) { const a = this.hit(ax, ay), b = this.hit(bx, by); if (!a || !b) return; const l = Math.hypot(a[0] - b[0], a[1] - b[1]), k = Math.min(1, 40 / (l || 1)); this.view.x += (a[0] - b[0]) * k; this.view.z += (a[1] - b[1]) * k; this.to = null; this.place(); }
  zoom(px, py, k) { const a = this.hit(px, py); this.view.d *= k; this.to = null; this.place(); const b = a && this.hit(px, py); if (b && Math.hypot(a[0] - b[0], a[1] - b[1]) < 90) { this.view.x += a[0] - b[0]; this.view.z += a[1] - b[1]; this.place(); } }
  turn(dx, dy) { this.view.yaw -= dx * 0.006; this.view.tilt += dy * 0.005; this.to = null; }
  nudge(dx, dz) { const v = this.view, c = Math.cos(v.yaw), s = Math.sin(v.yaw), k = v.d * 0.12; v.x += (dx * c + dz * s) * k; v.z += (dz * c - dx * s) * k; this.to = null; }
  // bring a hex into view; margins in pixels keep it clear of the panels
  look(x, y, { force = false, d = null, clear = { top: 70, bottom: 80, side: 60 } } = {}) {
    const [a, b] = center(x, y); if (!force) { const s = this.spot(new THREE.Vector3(a, this.land.L.ground(a, b), b)); if (s && s[0] > clear.side && s[0] < this.w - clear.side && s[1] > clear.top && s[1] < this.h - clear.bottom) return; }
    const f = Math.tan(this.cam.fov * Math.PI / 360) * 2 * (d || this.view.d) / this.h, lift = (clear.bottom - clear.top) / 2 * f; this.to = { x: a + Math.sin(this.view.yaw) * lift, z: b + Math.cos(this.view.yaw) * lift, d: d || this.view.d }; if (this.calm) { Object.assign(this.view, this.to); this.to = null; }
  }
  spot(p) { const q = p.clone().project(this.cam); return q.z > 1 ? null : [(q.x + 1) / 2 * this.w, (1 - q.y) / 2 * this.h]; }
  hexSpot(x, y) { const [a, b] = center(x, y); return this.spot(new THREE.Vector3(a, this.land.L.ground(a, b) + 1, b)); }

  orbit(scn) { const { show } = SCENARIOS[scn], [x, z] = center(...show[0]), V = [x, z, show[1], show[2]]; Object.assign(this.view, { x: V[0], z: V[1], d: V[2], yaw: V[3], tilt: 0.62 }); this.to = null; this.spin = !this.calm; this.labels.classList.add('off'); }
  stopOrbit() { this.spin = false; this.view.yaw = 0; this.view.tilt = 0.92; this.labels.classList.remove('off'); }
  // a picture of one type, for the panels: drawn in a corner of the canvas and copied out before anyone sees it
  portrait(type) {
    this.shots ||= {}; const fine = !MODELS[type] || built(type), key = type + this.snow + fine, W = 300, H = 176; if (this.shots[key]) return this.shots[key]; if (!this.scene || !figures) return null;
    const S = (this.studio ||= (() => { const s = new THREE.Scene(), k = new THREE.DirectionalLight('#fff2dc', 3.4), f = new THREE.DirectionalLight('#a9c4e0', 1.2);  k.position.set(4, 7, 6); f.position.set(-5, 3, -4); s.add(k, f, new THREE.HemisphereLight('#dfe8ef', '#6d6a55', 1.0)); return s; })()), t = TYPES[type], season = this.snow ? 'snow' : 'summer', line = (this.thin ||= ink({ width: 0.03, least: 0.9, most: 1.8 })), g = new THREE.Group(), m = coat(coatOf(type, t), season, outdoors(this.r));
    if (MODELS[type]) { const q = model(type, !fine), b = new THREE.Mesh(q.body, m); g.add(b); if (q.turret) { const u = new THREE.Mesh(q.turret, m); u.position.set(...q.pivot); u.rotation.y = -0.18; g.add(u); } }
    else for (const [x, z, a, pose, arm] of type === 'g_mg' ? [[0, 0, 0, 'prone', 'mg'], [-0.2, 0.8, 0.1, 'kneel', 'rifle']] : [[0.35, 0.2, 0.1, 'advance', 'smg'], [-0.4, -0.55, -0.1, 'stand', 'rifle'], [-0.45, 0.85, 0.2, 'kneel', 'rifle']]) { const b = new THREE.Mesh(soldier(figures, t.nat, season, pose, 'near', arm), m); b.position.set(x, 0, z); b.rotation.y = a; g.add(b); }
    const box = new THREE.Box3().setFromObject(g); if (MODELS[type] && !t.mounts) box.max.y = Math.min(box.max.y, solidTop(g)); const c = box.getCenter(new THREE.Vector3()), l = box.getSize(new THREE.Vector3()), R = Math.max(l.x * 0.42, l.z * 0.42, l.y * 0.62) * (t.mc === 'air' ? 0.9 : t.mounts ? 1.12 : 1), cam = new THREE.PerspectiveCamera(24, W / H, 0.5, 900); cam.position.copy(c).add(new THREE.Vector3(1.6, t.mc === 'air' ? 1.5 : 0.85, 2.3).normalize().multiplyScalar(R / Math.tan(0.2094) / 1.28)); cam.lookAt(c); S.background = this.backdrop(t.nat); S.add(g); g.updateMatrixWorld(); const lines = []; g.traverse((o) => { if (o.isMesh) { const l = new THREE.Mesh(hull(o.geometry), line); l.applyMatrix4(o.matrixWorld); lines.push(l); } }); S.add(...lines);
    const px = this.r.getPixelRatio(), k = Math.min(1, this.w / W, this.h / H), sh = this.r.shadowMap.enabled; this.r.setViewport(0, 0, W * k, H * k); this.r.setScissor(0, 0, W * k, H * k); this.r.setScissorTest(true); this.r.shadowMap.enabled = false; line.userData.size.value.set(W * k * px, H * k * px); line.userData.ratio.value = px; this.r.render(S, cam); this.r.shadowMap.enabled = sh; this.r.setScissorTest(false); this.r.setViewport(0, 0, this.w, this.h);
    const out = document.createElement('canvas'); out.width = W * 2; out.height = H * 2; out.getContext('2d').drawImage(this.cv, 0, this.cv.height - H * k * px, W * k * px, H * k * px, 0, 0, W * 2, H * 2); S.remove(g, ...lines); m.dispose(); return (this.shots[key] = out.toDataURL('image/jpeg', 0.85));
  }

  // rays in the colours of the army, behind every portrait
  backdrop(nat) {
    this.drops ||= {}; if (this.drops[nat]) return this.drops[nat]; const c = document.createElement('canvas'), g = c.getContext('2d'), [a, b, low] = { SU: ['#7f5a54', '#8d6860', '#41312e'], US: ['#697061', '#767d6d', '#363a32'], DE: ['#5f6a74', '#6d7983', '#2f353b'], PL: ['#80586a', '#8e6577', '#402c35'], FR: ['#666187', '#737096', '#333146'], GB: ['#7b6c55', '#8a7a61', '#3f372b'] }[nat]; c.width = 512; c.height = 300;
    g.fillStyle = a; g.fillRect(0, 0, 512, 300); g.fillStyle = b; for (let i = 0; i < 16; i++) { const q = i / 8 * Math.PI; g.beginPath(); g.moveTo(256, 190); g.lineTo(256 + Math.cos(q) * 600, 190 + Math.sin(q) * 600); g.lineTo(256 + Math.cos(q + 0.196) * 600, 190 + Math.sin(q + 0.196) * 600); g.fill(); }
    g.fillStyle = low; g.beginPath(); g.ellipse(256, 340, 420, 130, 0, 0, 7); g.fill(); const t = this.drops[nat] = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
  }

  // ---- what stands where. list: units to show, with flags { done, ready, low, own }
  sync(list) {
    const V = this.pieces.views, keep = new Set(), sc = SCENARIOS[this.scn];
    for (const { u, ...f } of list) {
      keep.add(u.id); let v = V.get(u.id); const [x, z] = center(u.x, u.y);
      if (!v) { let a = FACE[sc.edge[u.side]], d = 1e9; for (const [, ex, ey] of sc.units[u.side === 'A' ? 'G' : 'A']) { const [cx, cz] = center(ex, ey), q = Math.hypot(cx - x, cz - z); if (q > 1 && q < d) { d = q; a = turnTo(cx - x, cz - z); } } /* towards the nearest enemy of the first morning */ if (TYPES[u.type].cls === 'nav') a = Math.PI + 0.35; v = { a }; V.set(u.id, v); }
      Object.assign(v, f, { u: { ...u } }); if (!v.moving) { v.x = x; v.z = z; }
    }
    for (const id of V.keys()) if (!keep.has(id)) V.delete(id); this.pair();
  }
  pair() { const at = new Map(); for (const v of this.pieces.views.values()) { const k = v.u.x + ',' + v.u.y; if (at.has(k)) at.get(k).shared = v.shared = true; else { v.shared = false; at.set(k, v); } } }
  drop(id) { this.pieces.views.delete(id); }
  get(id) { return this.pieces.views.get(id); }
  remark(marks) { this.land.paintAgain(); this.marks = marks; for (const m of marks) if (m.k !== 'wreck') this.land.mark(m, false); this.land.mask.needsUpdate = true; this.pieces.wrecks = marks.filter((m) => m.k === 'wreck'); }
  addMark(m) { if (m.k === 'wreck') this.pieces.wrecks = this.marks.filter((q) => q.k === 'wreck'); else this.land.mark(m); }

  // ---- time
  frame(now) {
    this.raf = requestAnimationFrame(this.frame); if (!this.auto || !this.scene || document.hidden) { this.last = now; return; } const real = now - this.last; if (this.idle && real < 30) return; this.last = now; // ambient motion runs at half rate
    if (real > 55 && real < 500) this.slow++; else this.slow = Math.max(0, this.slow - 0.5); if (this.slow > 40 && this.ratio > 0.75) { this.ratio = Math.max(0.75, this.ratio * 0.8); this.r.setPixelRatio(this.ratio); this.size(); this.slow = 0; } // too slow: fewer pixels
    this.step(Math.min(0.1, real / 1000));
  }
  step(dt, draw = true) {
    this.time += dt; const fast = dt * (this.rate || 1); if (this.spin) this.view.yaw += dt * 0.025; for (const s of [...this.subs]) if (s.f(fast)) { this.subs.splice(this.subs.indexOf(s), 1); s.ok(); } this.idle = !this.subs.length && !this.to && !this.spin && this.fx.jolt < 0.01;
    if (this.to) { const k = 1 - Math.exp(-dt * 6), v = this.view; v.x += (this.to.x - v.x) * k; v.z += (this.to.z - v.z) * k; v.d += (this.to.d - v.d) * k; if (Math.hypot(this.to.x - v.x, this.to.z - v.z) < 0.1) this.to = null; }
    this.burn(dt); this.fx.update(dt, this.h * this.ratio, this.cam.fov, PLACES[this.scn].wind.map((w) => w * 1.4)); this.place(); this.sky.update(dt, this.view, this.view.d * 0.72, this.cam); if (!draw) return;
    this.land.distance(this.view.d); this.flags.u.value = this.time; this.sea?.update(this.time, Math.min(1, this.sky.sun.intensity * 0.22 + 0.25)); this.pieces.plain = this.view.d > (this.phone ? 62 : 80); this.pieces.d = this.view.d; this.pieces.cam = this.cam; this.pieces.level = this.view.d < (this.phone ? 26 : 48) ? 'near' : 'far'; this.pieces.inked = this.view.d < (this.phone ? 90 : 130); inkSize(this.pieces.line, this.r); this.pieces.draw(this.time); this.n = (this.n || 0) + 1; if (!this.idle || this.n % 4 === 0 || this.was !== this.view.x + this.view.z + this.view.d) this.r.shadowMap.needsUpdate = true; this.was = this.view.x + this.view.z + this.view.d; this.r.render(this.scene, this.cam); this.label();
  }
  burn(dt) { this.puff = (this.puff || 0) - dt; if (this.puff > 0) return; this.puff = this.phone ? 0.3 : 0.17; for (const w of this.pieces.wrecks) { const age = this.turnNo - w.turn; if (age < 3 && Math.random() < [1, 0.7, 0.4][age]) this.fx.column({ x: w.x, y: this.land.L.ground(w.x, w.z) + 1, z: w.z }, [1, 0.7, 0.45][age]); } }
  run(f) { return new Promise((ok) => this.subs.push({ f, ok })); }
  wait(ms) { let t = 0; const lim = (this.calm ? Math.min(ms, 60) : ms) / 1000; return this.run((dt) => (t += dt) >= lim); }

  // ---- labels
  label() {
    const seen = new Set(), wide = this.view.d; const list = [...this.pieces.views.values()].map((v) => ({ v, y: 0 }));
    for (const { v } of list) {
      const u = v.u, id = u.id, t = TYPES[u.type], air = t.mc === 'air'; seen.add(id); let tag = this.tags.get(id);
      if (!tag) { const e = el('tag'), n = el('n'), c = el('sym'), m = el('m'); e.append(c, n, m); this.labels.append(e); tag = { e, n, c, m, was: '' }; this.tags.set(id, tag); }
      const cls = `tag ${t.nat}${air ? ' air' : ''}${v.done ? ' done' : ''}${v.ready ? ' ready' : ''}${v.low ? ' low' : ''}${v.selected ? ' on' : ''}${wide > 150 ? ' small' : ''}`, rank = stars(u), sig = cls + u.str + '/' + u.supp + t.cls + rank + (u.leader ? 'L' : '');
      if (sig !== tag.was) { tag.was = sig; tag.e.className = cls; tag.n.textContent = u.str; tag.c.innerHTML = signSvg(t.cls); tag.e.classList.toggle('pinned', u.supp > 0); tag.m.className = 'm' + (u.leader ? ' led' : ''); tag.m.textContent = (u.leader ? '★' : '') + '•'.repeat(rank); tag.e.style.setProperty('--str', Math.min(1, u.str / 10)); tag.e.style.setProperty('--pin', Math.min(1, u.supp / 10)); }
      const y = air ? v.y - 1.4 : Math.max(this.land.L.ground(v.x, v.z), this.sea ? 0 : -9) + 0.2, off = air ? 0 : 3.9, p = this.spot(new THREE.Vector3(v.x + Math.sin(this.view.yaw) * off, y, v.z + Math.cos(this.view.yaw) * off));
      if (p && p[0] > -40 && p[1] > -20 && p[0] < this.w + 40 && p[1] < this.h + 20) { tag.e.style.transform = `translate(${p[0].toFixed(1)}px,${p[1].toFixed(1)}px) translate(-50%,-50%)`; tag.e.style.visibility = ''; } else tag.e.style.visibility = 'hidden';
    }
    for (const [id, tag] of this.tags) if (!seen.has(id)) { tag.e.remove(); this.tags.delete(id); }
    for (const q of this.places) { const p = this.spot(q.p), hide = !p || (wide > 175 && !q.goal) || p[0] < -80 || p[0] > this.w + 80; q.e.style.visibility = hide ? 'hidden' : ''; if (!hide) q.e.style.transform = `translate(${p[0].toFixed(1)}px,${p[1].toFixed(1)}px) translate(-50%,0)`; }
  }
  say(x, z, text, kind = '') { const e = el('say ' + kind, text), p = new THREE.Vector3(x, this.land.L.ground(x, z) + 4.5, z); this.labels.append(e); let t = 0; this.run((dt) => { t += dt; const s = this.spot(p); if (s) e.style.transform = `translate(${s[0]}px,${s[1] - 26 * Math.min(1, t)}px) translate(-50%,-50%)`; e.style.opacity = Math.min(1, (1.5 - t) * 3); if (t > 1.5 || !this.scene) { e.remove(); return true; } return false; }); }

  // ---- things that happen
  async move(id, path, { quick = false, onStep } = {}) {
    const v = this.get(id); if (!v) return; const t = TYPES[v.u.type], air = t.mc === 'air', sea = t.mc === 'sea', wheels = !air && !sea && (v.u.mounted || t.mc !== 'leg'), P = path.map((h) => center(...h)); let i = 0, q = 0, puff = 0; v.moving = true; v.aim = null;
    const speed = (air ? 46 : wheels || sea ? 24 : 17) * (quick ? 1.6 : 1) * (this.calm ? 40 : 1) * Math.max(1, P.length / 6);
    await this.run((dt) => {
      q += dt * speed / Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]);
      while (q >= 1) { i++; q -= 1; v.u.x = path[i][0]; v.u.y = path[i][1]; onStep?.(i); if (i >= P.length - 1) { [v.x, v.z] = P[P.length - 1]; v.moving = false; v.bank = 0; return true; } }
      const a = P[i], b = P[i + 1], want = turnTo(b[0] - a[0], b[1] - a[1]), turn = near(v.a, want); v.a += turn * Math.min(1, dt * 10); v.bank = air ? Math.max(-0.7, Math.min(0.7, -turn)) : 0; v.x = a[0] + (b[0] - a[0]) * q; v.z = a[1] + (b[1] - a[1]) * q;
      if ((puff -= dt) < 0 && !air) { puff = 0.06; const p = { x: v.x - Math.cos(v.a) * 2, y: Math.max(0, this.land.L.ground(v.x, v.z)) + 0.2, z: v.z + Math.sin(v.a) * 2 }; if (this.land.m.t(v.u.x, v.u.y) === 's' || sea) this.fx.splash(p); else if (wheels) { this.fx.dust(p, this.snow, this.wet); this.fx.dust(p, this.snow, this.wet); } } return false;
    }); this.pair();
  }
  async face(v, x, z) { const want = turnTo(x - v.x, z - v.z), t = TYPES[v.u.type]; v.aim ??= v.a; if (t.mc === 'air') { v.aim = want; let k = 0; await this.run((dt) => { k += dt; v.a += near(v.a, want) * Math.min(1, dt * 12); return k > 0.25; }); return; } let k = 0; await this.run((dt) => { k += dt; v.aim += near(v.aim, want) * Math.min(1, dt * 11); return k > 0.3 || Math.abs(near(v.aim, want)) < 0.03; }); v.aim = want; }
  // one side's fire; resolves as it lands. from or to may be out of sight
  async fire(a, b, { onShot, onHit } = {}) {
    const va = this.get(a), vb = this.get(b), cls = va && TYPES[va.u.type].cls, light = ['inf', 'eng', 'rec', 'ftr', 'aa'].includes(cls), heavy = ['art', 'atk', 'nav'].includes(cls); if (!va && !vb) return;
    if (va && vb) await this.face(va, vb.x, vb.z);
    const air = vb && TYPES[vb.u.type].mc === 'air', aim = (k) => { const p = new THREE.Vector3(vb.x + (Math.random() - 0.5) * k, 0, vb.z + (Math.random() - 0.5) * k); p.y = air ? vb.y : Math.max(0, this.land.L.ground(p.x, p.z)) + 0.7; return p; };
    if (va) {
      const bore = this.pieces.muzzles(va), dir = [Math.cos(va.aim ?? va.a), -Math.sin(va.aim ?? va.a)];
      if (light) { for (let n = 0; n < 4; n++) { for (const m of bore) if (Math.random() < 0.7) { this.fx.spawn(m, [dir[0] * 2, 0, dir[1] * 2], 0.09, 3, 0.3, 0.8, 0, '#fff', 1); if (vb) this.fx.tracer(m, aim(4), 130); } onShot?.('burst'); await this.wait(95); } }
      else { for (const m of bore) { va.fired = this.time; this.fx.flash(m, dir, cls === 'nav' ? 2.4 : heavy ? 1.4 : 1); if (vb && cls === 'tank' || cls === 'at') vb && this.fx.tracer(m, aim(2.5), 110); onShot?.(heavy ? 'gun' : 'shot'); await this.wait(heavy ? 130 : 90); } await this.wait(heavy ? 420 : 70); }
    }
    if (!vb) return; const wet = 'sw'.includes(this.land.m.t(vb.u.x, vb.u.y)), snow = this.snow, n = heavy ? 5 : light ? 3 : 2;
    for (let i = 0; i < n; i++) { const p = aim(heavy ? 7 : 4); if (light && !air) { this.fx.spawn(p, [0, 1.6, 0], 0.7, 2, 0.4, 1.5, 0, snow ? '#e8edf2' : '#8b7752'); } else this.fx.blast(p, light ? 0.35 : heavy ? (cls === 'nav' ? 1.5 : 1.15) : 0.7, { water: wet, snow, air }); onHit?.(p, light, heavy, wet, air); if (heavy) await this.wait(95); }
  }
  async destroy(id, how) {
    const v = this.get(id); if (!v) return null; const t = TYPES[v.u.type], y = t.mc === 'air' ? v.y : Math.max(0, this.land.L.ground(v.x, v.z)) + 0.8;
    if (t.mc === 'air') { let k = 0; const y0 = v.y; await this.run((dt) => { k += dt * 1.1; v.x += Math.cos(v.a) * dt * 14; v.z -= Math.sin(v.a) * dt * 14; v.pitch = -k * 0.7; v.bank = k; v.u.str = 1; this.fx.column({ x: v.x, y: this.land.L.ground(v.x, v.z) + 8, z: v.z }, 0.5); return k > 0.75; }); void y0; }
    if (how !== 'surrendered') for (const [dx, dz, r] of [[0, 0, 1.5], [-1.8, 1.4, 0.9], [2, -1.2, 1]]) this.fx.blast({ x: v.x + dx, y, z: v.z + dz }, r, { water: 'sw'.includes(this.land.m.t(v.u.x, v.u.y)), snow: this.snow, air: t.mc === 'air' });
    this.drop(id); return v;
  }
}
export { center, AIR };
