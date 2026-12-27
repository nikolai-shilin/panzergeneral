// How each vehicle and each man gets to his place. The unit goes from hex to hex (stage.js); its members follow, each by himself: a
// tank turns on its tracks and then drives, a lorry steers, a man gets up, runs and goes down again. Everything here is worked out from
// where the member is and where it should be, so losses, a step forward in an attack and a wreck in the way need no rules of their own.
import { POSES, STRIDE } from './poses.js';

export const near = (a, b) => { let d = (b - a) % (2 * Math.PI); if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; return d; };
const cap = (v, k) => Math.max(-k, Math.min(k, v)), PACE = 3.3; // world units to one full stride of a run
// lag: how many seconds ahead he looks for his place in the formation; turn: radians a second; push: how fast the speed can change;
// close: how far the formation draws in while the unit is on its way
export const KINDS = { track: { lag: 0.24, turn: 3.6, push: 60, half: 0.8, close: 0.84 }, wheel: { lag: 0.24, turn: 4.4, push: 55, half: 0.5, close: 0.84 }, gun: { lag: 0.3, turn: 4, push: 45, half: 0.5, close: 0.8 }, horse: { lag: 0.26, turn: 5, push: 60, half: 0, close: 0.72 }, man: { lag: 0.2, turn: 9, push: 70, half: 0, close: 0.66 } };

export function start(x, z, a, r) { return { x, z, a, r, v: 0, l: r * 9, q: r * 9, steer: 0, tip: 0, tv: 0, far: 0, hold: 0, pose: null, to: null, k: 0, run: -1 }; }
// one step towards (x, z), to end up facing a. go: the unit is on its way. lead: how fast its place
// moves over the ground [x, z], so that it steers for where the place will be and does not trail behind. Returns whether it is still moving.
export function drive(m, kind, x, z, a, go, dt, lead = [0, 0]) {
  const K = KINDS[kind]; m.late = Math.hypot(x - m.x, z - m.z); if (go) { x += lead[0] * K.lag; z += lead[1] * K.lag; } const dx = x - m.x, dz = z - m.z, D = Math.hypot(dx, dz), was = m.v; if (D > 24) { Object.assign(m, { x, z, a, v: 0 }); return false; }
  if (go && !m.go) m.hold = (kind === 'man' ? 0.16 : 0.08) * m.r; m.go = go; if (m.hold > 0) { m.hold -= dt; return true; }
  const there = !go && D < (kind === 'man' ? 0.35 : 0.6); let e, want = 0;
  if (there) { e = near(m.a, a); const k = 1 - Math.exp(-dt * 7); m.x += dx * k; m.z += dz * k; }
  else { const way = Math.atan2(-dz, dx); e = near(m.a, way); let s = 1; if (!go && D < 4 && Math.abs(e) > 1.7 && kind !== 'man') { s = -1; e = near(m.a, way + Math.PI); } want = s * D / K.lag * Math.max(0, Math.cos(e)) ** 2; if (kind === 'wheel' && go && s > 0) want = Math.max(want, 5); } // a short way back is done in reverse
  if (kind === 'man' && low(m) > 0.5) want = 0; // first on his feet, then off
  m.v += cap(want - m.v, K.push * dt); const slow = kind === 'wheel' && !there ? Math.min(1, 0.4 + Math.abs(m.v) / 8) : 1, da = cap(e * Math.min(1, dt * 9), K.turn * slow * dt); m.a += da;
  const ds = there ? 0 : cap(m.v * dt, D); if (!there) { const c = Math.cos(m.a), s = -Math.sin(m.a), along = dx * c + dz * s, k = 1 - Math.exp(-dt * 3.2); m.x += c * ds + (dx - along * c) * k; m.z += s * ds + (dz - along * s) * k; }
  m.l += ds - da * K.half; m.q += ds + da * K.half; if (Math.abs(m.l) > 900) { m.l = 0; m.q = 0; } m.far += Math.abs(ds);
  m.steer += ((there ? 0 : cap(e * 1.6, 0.55) * Math.sign(m.v || 1)) - m.steer) * Math.min(1, dt * 9);
  // the body rocks back on its springs when it sets off and nods when it stops
  const acc = (m.v - was) / Math.max(dt, 1e-3); m.tv += (-m.tip * 170 - m.tv * 11 + cap(acc, 60) * 0.045) * dt; m.tip += m.tv * dt;
  const live = !there || Math.abs(e) > 0.01 || D > 0.02 || Math.abs(m.tip) > 0.002; if (!live) { m.x = x; m.z = z; m.a = a; m.v = m.tip = m.tv = 0; } return live;
}

// ---- soldiers: every change of posture goes through poses that lie next to each other
const PAIRS = [['rest', 'stand'], ['stand', 'kneel'], ['watch', 'kneel'], ['kneel', 'dive'], ['dive', 'prone'], ['rest', 'run0'], ['stand', 'run0'], ['kneel', 'run0'], ['crew', 'run0'], ['crew', 'stand'], ['crew', 'stoop'], ['stoop', 'carry'], ['carry', 'crew'], ['serve', 'crew'],
  ['stand', 'back1'], ['rest', 'back1'], ['kneel', 'back2'], ['back1', 'back2'], ['back2', 'back3'], ['run0', 'face1'], ['kneel', 'face1'], ['face1', 'face2'], ['face2', 'face3'], ['prone', 'face3'], ...Array.from({ length: STRIDE }, (_, i) => ['run' + i, 'run' + (i + 1) % STRIDE])];
const LINK = {}; for (const [a, b] of PAIRS) { (LINK[a] ||= {})[b] = 0; (LINK[b] ||= {})[a] = 1; }
const HEIGHT = { rest: 0, stand: 0, carry: 0, serve: 0, crew: 0, stoop: 0, kneel: 0.4, watch: 0.4, dive: 0.8, prone: 1 }, low = (m) => (m.to ? HEIGHT[m.pose] * (1 - m.k) + (HEIGHT[m.to] ?? 0) * m.k : HEIGHT[m.pose] ?? 0);
const TIME = { dive: 0.2, prone: 0.24, kneel: 0.24, run0: 0.13, back1: 0.16, back2: 0.2, back3: 0.24, face1: 0.18, face2: 0.24, face3: 0.24, stoop: 0.35, carry: 0.4 };
const ways = {}; // the next pose on the shortest way from a to b
function next(a, b) {
  const id = a + '>' + b; if (id in ways) return ways[id]; const from = { [b]: null }, q = [b]; while (q.length) { const p = q.shift(); if (p === a) break; for (const n in LINK[p]) if (!(n in from) && (n === a || !/^(run[1-9]|back|face)/.test(n) || /^(back|face)/.test(b))) { from[n] = p; q.push(n); } }
  return (ways[id] = from[a] ?? b);
}
// want: the pose he should be in. Returns true while he is still changing.
export function act(m, want, dt) {
  m.pose ||= want; const runs = want === 'run0' || m.v > 2.2; if (runs) want = 'run0';
  if (m.run >= 0) { // in his stride: steps by the distance covered, and stops only on the right foot
    const was = m.run; m.run += Math.max(Math.abs(m.v) * dt / PACE * STRIDE, runs ? 0 : dt * 26); if (!runs && Math.floor(was / STRIDE) !== Math.floor(m.run / STRIDE)) { m.run = -1; m.pose = 'run0'; } else return true;
  }
  if (!m.to && m.pose !== want) { m.to = next(m.pose, want); m.k = 0; }
  if (m.to) { m.k += dt / (TIME[m.to] || 0.26); if (m.k >= 1) { m.pose = m.to; m.to = null; m.k = 0; } }
  if (m.pose === 'run0' && runs && !m.to) m.run = 0; return m.pose !== want || !!m.to || m.run >= 0;
}
// which shape to draw and how far along it is: [from, to, 0..1]
export function shapeOf(m) {
  if (m.run >= 0) { const i = Math.floor(m.run) % STRIDE; return ['run' + i, 'run' + (i + 1) % STRIDE, m.run % 1]; }
  if (m.to) { const k = m.k * m.k * (3 - 2 * m.k); return LINK[m.pose]?.[m.to] ? [m.to, m.pose, 1 - k] : [m.pose, m.to, k]; } return hold(m.pose);
}
const homes = {}; export const hold = (p) => (homes[p] ||= (() => { const n = PAIRS.find((q) => q[0] === p || q[1] === p); return n[0] === p ? [...n, 0] : [...n, 1]; })());
// a man going down for good, so many seconds after he was hit
const FALLS = { back: ['stand', 'back1', 'back2', 'back3'], knee: ['kneel', 'back2', 'back3'], face: ['run0', 'face1', 'face2', 'face3'], flat: ['prone', 'face3'] };
export const fallOf = (m) => { const p = m?.run >= 0 ? 'run0' : m?.pose; return p === 'prone' || p === 'dive' ? 'flat' : p === 'run0' ? 'face' : p === 'kneel' || p === 'watch' || p === 'crew' ? 'knee' : 'back'; };
export function falling(way, t) { const L = FALLS[way] || FALLS.flat; for (let i = 1; i < L.length; i++) { const d = (TIME[L[i]] || 0.25) * 1.15; if (t < d) return [L[i - 1], L[i], Math.max(0, t / d) ** (i === L.length - 1 ? 1.7 : 1)]; t -= d; } return [L.at(-2), L.at(-1), 1]; }
// where the muzzle of his weapon is, in metres in his own frame
export function muzzleOf(m) { const P = POSES[m?.run >= 0 ? 'run0' : m?.pose] || POSES.stand, k = 1.9; return [P.grip.x + (P.fore.x - P.grip.x) * k, P.grip.y + (P.fore.y - P.grip.y) * k, P.grip.z + (P.fore.z - P.grip.z) * k]; }
// a barrel jumps back at once and is let forward slowly
export const recoil = (t) => (t < 0 || t > 1.1 ? 0 : t < 0.05 ? t / 0.05 : (1 - (t - 0.05) / 1.05) ** 2);
