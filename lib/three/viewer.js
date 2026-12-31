// One model close to, on a stand of its own, lit by low sun. It has its own small renderer, so the battle behind it is left alone.
import * as THREE from 'three';
import { TYPES } from '../game/data.js';
import { model, coat, coatOf, outdoors, shade, glazing, isGun } from './models.js';
import { soldier, figuresReady, blend } from './soldiers.js';
import { baked, loadBaked } from './baked.js';
import { stand } from './stand.js';

// what it needs from the server
export async function prepare(type) { const t = TYPES[type]; await loadBaked([type, isGun(type) ? blend(t.dress || t.nat) : type]); if (baked(type)) await loadBaked([...new Set(model(type).seats.map((s) => blend(s[1])))]); }
export class Viewer {
  constructor(canvas, type, snow) {
    const t = TYPES[type], air = t.mc === 'air', sea = t.mc === 'sea', r = this.r = new THREE.WebGLRenderer({ canvas, antialias: true }); this.cv = canvas; this.cloths = {}; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.setPixelRatio(Math.min(2.5, devicePixelRatio || 1));
    const s = this.scene = new THREE.Scene(), q = model(type), own = baked(type), them = baked(blend(t.dress || t.nat)), m = this.coat = coat(coatOf(type, t), snow ? 'snow' : 'summer', outdoors(r), own?.sheet, null, false, own?.worn, own?.low), cloth = this.cloth = coat(coatOf(type, t), snow ? 'snow' : 'summer', outdoors(r), them?.sheet, them?.tint), g = new THREE.Group(); s.background = new THREE.Color(air ? '#93a6b5' : '#b7bfc1'); s.fog = new THREE.Fog(s.background, 1, 2);
    for (const [geo, at] of [[q.body, [0, 0, 0]], [q.turret, q.pivot]]) if (geo) { const b = new THREE.Mesh(geo, m); b.position.set(...at); b.castShadow = b.receiveShadow = true; b.customDepthMaterial = this.dark ||= shade(); if (geo === q.turret && t.cls === 'tank') b.rotation.y = -0.16; g.add(b); } if (q.glass) g.add(new THREE.Mesh(q.glass, this.clear = glazing(outdoors(r)))); s.add(g);
    const men = (q.seats || []).map(([part, who, pose, arm, x, y, z, a]) => { const nat = who.replace('T_', ''), h = baked(blend(who)), b = new THREE.Mesh(soldier(figuresReady(), who, snow ? 'snow' : 'summer', pose, 'near', arm, false), (this.cloths[who] ||= coat(nat, snow ? 'snow' : 'summer', outdoors(r), h?.sheet, h?.tint))), on = new THREE.Group(); b.position.set(x, y, z); b.rotation.y = a; b.castShadow = b.receiveShadow = true; if (part === 'turret') { on.position.set(...q.pivot); on.rotation.y = t.cls === 'tank' ? -0.16 : 0; } on.add(b); return on; });
    // frame the bulk of it; aerials may stick out
    const X = [[], [], []]; for (const b of g.children) { const a = b.geometry.attributes.position.array, x = b.geometry.index, n = x ? x.count : a.length / 3; for (let i = 0; i < n; i += 3) for (let k = 0; k < 3; k++) X[k].push(a[(x ? x.array[i] : i) * 3 + k] + b.position.getComponent(k)); } for (const l of X) l.sort((a, b) => a - b); const cut = (l, f) => l[Math.floor((l.length - 1) * f)], lo = X.map((l) => cut(l, 0.001)), hi = X.map((l) => cut(l, 0.997)); this.c = new THREE.Vector3(...lo.map((v, k) => (v + hi[k]) / 2)); this.R = Math.hypot(...lo.map((v, k) => hi[k] - v)) / 2;
    if (!air) { this.floor = stand({ sea, snow, R: this.R, length: (hi[0] - lo[0]) / 2, width: (hi[2] - lo[2]) / 2, env: outdoors(r) }); s.add(this.floor); }
    if (men.length) s.add(...men);
    // a gun is shown with its crew
    const F = figuresReady(), aa = /^(r_61k|[pfby]_40|e_aa|c_aa|t_37)$/.test(type); if (F && isGun(type)) for (const [x, z, a, pose, kit] of [[-0.75, 0.85, 0.35, 'crew'], [-1.25, -0.85, -0.3, 'serve'], [-1.9, 0.75, 0.2, 'wait', 'rifle']]) { const b = new THREE.Mesh(soldier(F, t.nat, snow ? 'snow' : 'summer', pose, 'near', kit || 'none', !!kit), cloth); b.position.set(x * (type === 'g_88' ? 2.1 : aa ? 1.7 : 1.25), 0, z * (type === 'g_88' ? 2.1 : aa ? 1.9 : 1.3)); b.rotation.y = a; b.castShadow = b.receiveShadow = true; s.add(b); }
    const k = this.sun = new THREE.DirectionalLight('#fff0d8', 3.5), R = this.R; k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, { left: -R * 1.15, right: R * 1.15, top: R * 1.15, bottom: -R * 1.15, near: 0.1, far: R * 8 }); k.shadow.normalBias = 0.02; k.position.copy(this.c).add(new THREE.Vector3(0.75, 0.95, 0.85).multiplyScalar(R * 2)); k.target.position.copy(this.c); s.add(k, k.target, new THREE.HemisphereLight('#cfe0f0', '#7d7660', 1.2));
    this.cam = new THREE.PerspectiveCamera(26, 1, 0.1, 4000); this.yaw = 0.72; this.pitch = air ? 0.35 : 0.2; this.d = 0.93; this.low = air ? -1.2 : 0.03;
    this.off = new AbortController(); const on = (e, f, o = {}) => canvas.addEventListener(e, f, { signal: this.off.signal, ...o }), P = new Map(); const gap = () => { const [a, b] = [...P.values()]; return Math.hypot(a[0] - b[0], a[1] - b[1]); };
    on('pointerdown', (e) => { canvas.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); });
    on('pointermove', (e) => { const p = P.get(e.pointerId); if (!p) return; const was = P.size === 2 ? gap() : 0, dx = e.clientX - p[0], dy = e.clientY - p[1]; P.set(e.pointerId, [e.clientX, e.clientY]); if (P.size === 2) this.d *= was / (gap() || 1); else { this.yaw += dx * 0.008; this.pitch += dy * 0.006; } this.ask(); });
    for (const e of ['pointerup', 'pointercancel']) on(e, (q2) => P.delete(q2.pointerId));
    on('wheel', (e) => { e.preventDefault(); this.d *= Math.exp(e.deltaY * 0.0012); this.ask(); }, { passive: false });
    on('keydown', (e) => { const K = { ArrowLeft: [-0.12, 0], ArrowRight: [0.12, 0], ArrowUp: [0, 0.08], ArrowDown: [0, -0.08], '+': [0, 0, 0.88], '=': [0, 0, 0.88], '-': [0, 0, 1.14] }[e.key]; if (!K) return; e.preventDefault(); this.yaw += K[0]; this.pitch += K[1]; this.d *= K[2] || 1; this.ask(); });
    this.ro = new ResizeObserver(() => this.draw()); this.ro.observe(canvas.parentElement); this.draw();
  }
  ask() { this.raf ||= requestAnimationFrame(() => { this.raf = 0; this.draw(); }); }
  draw() {
    const p = this.cv.parentElement, w = p.clientWidth || 300, h = p.clientHeight || 200; if (w !== this.w || h !== this.h) { this.w = w; this.h = h; this.r.setSize(w, h, false); this.cam.aspect = w / h; this.cam.updateProjectionMatrix(); }
    this.pitch = Math.max(this.low, Math.min(1.35, this.pitch)); this.d = Math.max(0.3, Math.min(1.5, this.d)); const half = Math.tan(this.cam.fov * Math.PI / 360) * Math.min(1.15, this.cam.aspect), d = this.R / half * 0.86 * this.d, c = Math.cos(this.pitch);
    this.cam.position.set(this.c.x + Math.cos(this.yaw) * c * d, this.c.y + Math.sin(this.pitch) * d, this.c.z + Math.sin(this.yaw) * c * d); this.cam.lookAt(this.c); this.scene.fog.near = d + this.R * 2; this.scene.fog.far = d + this.R * 13; this.r.render(this.scene, this.cam);
  }
  dispose() { this.off.abort(); this.ro.disconnect(); cancelAnimationFrame(this.raf); this.sun.shadow.map?.dispose(); this.floor?.traverse((o) => { o.geometry?.dispose(); o.material?.dispose(); }); this.coat.dispose(); this.cloth.dispose(); for (const c of Object.values(this.cloths)) c.dispose(); this.clear?.dispose(); this.r.dispose(); this.r.forceContextLoss(); }
}
