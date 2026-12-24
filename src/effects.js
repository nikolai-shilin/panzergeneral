// Battle effects: short-lived flashes and smoke, and lasting marks on the ground (tracks, craters, wrecks).
import { drawWreck } from './pieces.js';

const rnd = (n) => { const v = Math.sin(n * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
const soft = {};
function puff(rgb) { // soft round sprite, tinted once and reused
  if (soft[rgb]) return soft[rgb];
  const v = document.createElement('canvas'); v.width = v.height = 64; const c = v.getContext('2d'), g = c.createRadialGradient(32, 32, 2, 32, 32, 32);
  g.addColorStop(0, `rgba(${rgb},.95)`); g.addColorStop(0.45, `rgba(${rgb},.55)`); g.addColorStop(1, `rgba(${rgb},0)`); c.fillStyle = g; c.fillRect(0, 0, 64, 64); return (soft[rgb] = v);
}
const blob = (c, rgb, x, y, r, a) => { if (a <= 0 || r <= 0) return; c.globalAlpha = Math.min(1, a); c.drawImage(puff(rgb), x - r, y - r, r * 2, r * 2); c.globalAlpha = 1; };

// f: { kind, a: [x, y], b: [x, y], seed }, q: progress from 0 to 1
export function drawFx(c, f, q) {
  const [x, y] = f.a, n = f.seed || 1;
  if (f.kind === 'shot' || f.kind === 'burstfire') {
    const dx = f.b[0] - x, dy = f.b[1] - y, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L, many = f.kind === 'burstfire' ? 6 : 1;
    const mx = x + ux * 27, my = y + uy * 27, glow = Math.max(0, 1 - q * 3.2) || (many > 1 ? (Math.sin(q * 42) > 0 ? 0.6 : 0) : 0), s = many > 1 ? 9 : 19;
    if (glow) { blob(c, '255,170,60', mx + ux * 6, my + uy * 6, s * 1.7, glow); c.save(); c.translate(mx, my); c.rotate(Math.atan2(dy, dx)); c.globalAlpha = glow; c.fillStyle = '#fff4c2'; c.beginPath(); c.moveTo(-3, 0); c.lineTo(3, -s * 0.36); c.lineTo(s * 1.4, 0); c.lineTo(3, s * 0.36); c.closePath(); c.fill(); c.restore(); c.globalAlpha = 1; }
    if (many === 1) for (let i = 0; i < 4; i++) blob(c, '205,200,186', mx + ux * (4 + q * 20) + (rnd(n + i) - 0.5) * 18, my + uy * (4 + q * 20) + (rnd(n + i + 9) - 0.5) * 18, 6 + q * 13, 0.55 * (1 - q));
    for (let i = 0; i < many; i++) {
      const p = many > 1 ? q * 1.7 - i * 0.13 : q; if (p < 0 || p > 1) continue; const lift = f.arc ? Math.sin(p * Math.PI) * 64 : 0, side = many > 1 ? (rnd(n + i) - 0.5) * 13 : 0;
      const sx = mx + (dx - ux * 27) * p - uy * side, sy = my + (dy - uy * 27) * p + ux * side - lift;
      if (f.arc) { c.fillStyle = 'rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(sx, sy + lift, 4, 2.4, 0, 0, 7); c.fill(); c.fillStyle = '#2a2820'; c.beginPath(); c.arc(sx, sy, 3.2, 0, 7); c.fill(); }
      else { c.strokeStyle = '#ffe9a0'; c.lineWidth = many > 1 ? 1.8 : 3.4; c.lineCap = 'round'; c.beginPath(); c.moveTo(sx, sy); c.lineTo(sx - ux * (many > 1 ? 9 : 17), sy - uy * (many > 1 ? 9 : 17)); c.stroke(); }
    }
  } else if (f.kind === 'burst') {
    const r = f.r * 1.55;
    for (let i = 0; i < 8; i++) { const a = rnd(n + i) * 6.28, d = r * (0.2 + q * 1.1) * rnd(n + i + 20); blob(c, i % 2 ? '66,60,54' : '104,96,84', x + Math.cos(a) * d + q * 7, y + Math.sin(a) * d - q * r * 0.8, r * (0.45 + q * 0.7), (1 - q * q) * Math.min(1, q * 5)); }
    const hot = Math.max(0, 1 - q * 1.5); blob(c, '255,120,24', x, y - q * 6, r * (0.7 + q * 1.5), hot); blob(c, '255,236,160', x, y - q * 5, r * (0.45 + q * 0.8), hot * 1.2);
    c.fillStyle = f.snow ? '#eef3f3' : '#4a3a24'; c.globalAlpha = Math.max(0, 1 - q * 1.1);
    for (let i = 0; i < 12; i++) { const a = rnd(n + i + 40) * 6.28, d = r * (0.4 + 1.7 * q) * (0.5 + rnd(n + i + 60)), z = Math.sin(Math.min(1, q * 1.3) * Math.PI) * r * 0.9; c.fillRect(x + Math.cos(a) * d - 1.2, y + Math.sin(a) * d * 0.7 - z - 1.2, 2.6, 2.6); } c.globalAlpha = 1;
  }
}
// A burning wreck: a looping column of smoke that drifts to the upper right.
export function drawSmoke(c, x, y, now, seed, strength) {
  const N = 11;
  for (let i = 0; i < N; i++) { const q = (now / 4600 + i / N + rnd(seed)) % 1; blob(c, i % 3 ? '44,42,40' : '92,88,84', x + q * 48 + Math.sin(q * 6 + i) * 5, y - 4 - q * 92, 13 + q * 30, strength * (1 - q * q) * Math.min(1, q * 9)); }
  const fl = 0.7 + 0.3 * Math.sin(now / 90 + seed); c.globalCompositeOperation = 'lighter';
  blob(c, '255,96,16', x, y, 25 * fl, 0.95 * strength); blob(c, '255,206,96', x + 1, y - 3, 12 * fl, strength); c.globalCompositeOperation = 'source-over';
}

// Marks are plain data kept in the saved game: { k: 'track' | 'crater' | 'wreck', x, y, ... }
export function drawMark(c, m, snow) {
  if (m.k === 'track') {
    const dx = m.x2 - m.x, dy = m.y2 - m.y, L = Math.hypot(dx, dy) || 1, ox = -dy / L * m.w, oy = dx / L * m.w;
    c.strokeStyle = snow ? 'rgba(74,88,98,.42)' : 'rgba(48,34,16,.36)'; c.lineWidth = m.w > 6 ? 4 : 2.2; c.lineCap = 'butt'; c.setLineDash([2.4, 1.5]); c.beginPath(); for (const s of [-1, 1]) { c.moveTo(m.x + ox * s, m.y + oy * s); c.lineTo(m.x2 + ox * s, m.y2 + oy * s); } c.stroke(); c.setLineDash([]);
  } else if (m.k === 'crater') {
    const r = m.r; blob(c, snow ? '70,62,52' : '40,30,18', m.x, m.y, r * 2.1, 0.6);
    c.fillStyle = snow ? '#6d6253' : '#6b5232'; c.beginPath(); c.ellipse(m.x, m.y, r, r * 0.84, 0, 0, 7); c.fill(); c.fillStyle = '#271d11'; c.beginPath(); c.ellipse(m.x - r * 0.12, m.y - r * 0.12, r * 0.68, r * 0.54, 0, 0, 7); c.fill();
    c.strokeStyle = snow ? 'rgba(250,252,252,.8)' : 'rgba(214,184,128,.7)'; c.lineWidth = 1.2; c.beginPath(); c.ellipse(m.x, m.y, r, r * 0.84, 0, 0.1, 1.9); c.stroke();
  } else if (m.k === 'wreck') { blob(c, '16,14,12', m.x, m.y, 62, 0.9); drawWreck(c, m.type, m.x, m.y, m.a); }
}
