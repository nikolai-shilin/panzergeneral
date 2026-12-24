// Unit pieces: painted wooden blocks carrying a plan-view silhouette. All drawn in code.
import { SIDES, TYPES, CLASSES } from './data.js';

const rr = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };
function tracks(c, w, h, ink) { c.fillStyle = ink; rr(c, -w / 2, -h / 2, w, 5, 2); c.fill(); rr(c, -w / 2, h / 2 - 5, w, 5, 2); c.fill(); }
const SHAPES = {
  inf(c, ink, tone) { for (const [x, y] of [[-10, -6], [0, -9], [10, -5], [-6, 5], [5, 6]]) { c.strokeStyle = ink; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y + 2); c.lineTo(x + 9, y - 1); c.stroke(); c.fillStyle = ink; c.beginPath(); c.ellipse(x, y, 4.6, 3.8, 0, 0, 7); c.fill(); c.fillStyle = tone; c.beginPath(); c.arc(x - 1, y - 1, 1.6, 0, 7); c.fill(); } },
  eng(c, ink, tone) { SHAPES.inf(c, ink, tone); c.strokeStyle = ink; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-17, 11); c.lineTo(17, 11); for (let x = -14; x < 18; x += 7) { c.moveTo(x, 8.5); c.lineTo(x, 13.5); } c.stroke(); },
  rec(c, ink, tone) { c.fillStyle = ink; for (const x of [-9, 8]) for (const y of [-9, 6]) { rr(c, x - 4, y, 8, 3.5, 1); c.fill(); } c.beginPath(); c.moveTo(-15, -5); c.lineTo(8, -7); c.lineTo(16, -3); c.lineTo(16, 3); c.lineTo(8, 7); c.lineTo(-15, 5); c.fill(); c.fillStyle = tone; c.beginPath(); c.arc(-2, 0, 4.4, 0, 7); c.fill(); c.strokeStyle = tone; c.lineWidth = 1.8; c.beginPath(); c.moveTo(0, 0); c.lineTo(10, 0); c.stroke(); },
  tank(c, ink, tone, big) { const w = big ? 34 : 30; tracks(c, w, 23, ink); c.fillStyle = ink; c.globalAlpha = 0.82; rr(c, -w / 2 + 1, -7, w - 2, 14, 2); c.fill(); c.globalAlpha = 1; c.fillStyle = tone; c.strokeStyle = ink; c.lineWidth = 1.6; rr(c, -9, -6, 15, 12, big ? 2 : 5); c.fill(); c.stroke(); c.lineWidth = big ? 3.4 : 2.8; c.beginPath(); c.moveTo(6, 0); c.lineTo(big ? 23 : 20, 0); c.stroke(); c.lineWidth = 1.2; c.beginPath(); c.arc(-4, -2, 2, 0, 7); c.stroke(); },
  gunCarrier(c, ink, tone) { tracks(c, 30, 22, ink); c.fillStyle = tone; c.strokeStyle = ink; c.lineWidth = 1.8; c.beginPath(); c.moveTo(-14, -6); c.lineTo(5, -6); c.lineTo(13, 0); c.lineTo(5, 6); c.lineTo(-14, 6); c.closePath(); c.fill(); c.stroke(); c.lineWidth = 3; c.beginPath(); c.moveTo(4, 0); c.lineTo(22, 0); c.stroke(); },
  gun(c, ink, tone, long) { c.strokeStyle = ink; c.lineWidth = 2.6; c.beginPath(); c.moveTo(0, 0); c.lineTo(-17, -8); c.moveTo(0, 0); c.lineTo(-17, 8); c.stroke(); c.fillStyle = ink; rr(c, -4, -12, 9, 4.5, 2); c.fill(); rr(c, -4, 7.5, 9, 4.5, 2); c.fill(); c.lineWidth = 2.8; c.beginPath(); c.moveTo(4, -9); c.lineTo(4, 9); c.stroke(); c.lineWidth = long ? 2.6 : 4.4; c.beginPath(); c.moveTo(0, 0); c.lineTo(long ? 21 : 16, 0); c.stroke(); void tone; },
  rockets(c, ink, tone) { SHAPES.truck(c, ink, tone); c.strokeStyle = ink; c.lineWidth = 1.5; for (let y = -6; y <= 6; y += 3) { c.beginPath(); c.moveTo(-15, y); c.lineTo(7, y); c.stroke(); } },
  aa(c, ink, tone) { c.strokeStyle = ink; c.lineWidth = 2.4; c.beginPath(); for (const [x, y] of [[-14, -10], [14, -10], [-14, 10], [14, 10]]) { c.moveTo(0, 0); c.lineTo(x, y); } c.stroke(); c.fillStyle = tone; c.beginPath(); c.arc(0, 0, 6.5, 0, 7); c.fill(); c.stroke(); c.lineWidth = 2.6; c.beginPath(); c.moveTo(0, -1.6); c.lineTo(19, -1.6); c.moveTo(0, 1.6); c.lineTo(19, 1.6); c.stroke(); },
  truck(c, ink, tone) { c.fillStyle = ink; for (const x of [-10, 9]) for (const y of [-10, 6.5]) { rr(c, x - 4, y, 8, 3.5, 1); c.fill(); } c.fillStyle = tone; c.strokeStyle = ink; c.lineWidth = 1.7; rr(c, -17, -8, 24, 16, 2); c.fill(); c.stroke(); c.fillStyle = ink; rr(c, 8, -6.5, 9, 13, 3); c.fill(); },
  ftr(c, ink, tone) { c.fillStyle = ink; c.beginPath(); c.moveTo(19, 0); c.quadraticCurveTo(12, -4.5, -16, -1.6); c.lineTo(-16, 1.6); c.quadraticCurveTo(12, 4.5, 19, 0); c.fill(); c.beginPath(); c.moveTo(9, 0); c.lineTo(4, -19); c.lineTo(-1, -19); c.lineTo(-3, 0); c.lineTo(-1, 19); c.lineTo(4, 19); c.fill(); c.beginPath(); c.moveTo(-11, 0); c.lineTo(-14, -7); c.lineTo(-17, -7); c.lineTo(-17, 7); c.lineTo(-14, 7); c.fill(); c.fillStyle = tone; c.beginPath(); c.ellipse(3, 0, 4, 1.8, 0, 0, 7); c.fill(); },
  atk(c, ink, tone) { c.fillStyle = ink; c.beginPath(); c.moveTo(20, 0); c.quadraticCurveTo(14, -6, -18, -2); c.lineTo(-18, 2); c.quadraticCurveTo(14, 6, 20, 0); c.fill(); c.beginPath(); c.moveTo(11, 0); c.lineTo(8, -10); c.lineTo(1, -22); c.lineTo(-5, -21); c.lineTo(-4, 0); c.lineTo(-5, 21); c.lineTo(1, 22); c.lineTo(8, 10); c.fill(); rr(c, -19, -9, 5, 18, 2); c.fill(); c.fillStyle = tone; c.beginPath(); c.ellipse(4, 0, 6, 2, 0, 0, 7); c.fill(); c.fillRect(1, -11, 6, 1.6); c.fillRect(1, 9.4, 6, 1.6); },
};
export function silhouette(c, type, mounted, ink, tone) {
  const t = TYPES[type];
  if (mounted) return SHAPES.truck(c, ink, tone);
  if (t.cls === 'tank') return SHAPES.tank(c, ink, tone, t.cost > 300);
  if (t.cls === 'at') return t.armored ? SHAPES.gunCarrier(c, ink, tone) : SHAPES.gun(c, ink, tone, true);
  if (t.cls === 'art') return t.mc === 'wheel' ? SHAPES.rockets(c, ink, tone) : SHAPES.gun(c, ink, tone, false);
  SHAPES[t.cls](c, ink, tone);
}
export function drawPiece(c, u, x, y, o = {}) {
  const S = SIDES[TYPES[u.type].side], air = TYPES[u.type].mc === 'air', flip = TYPES[u.type].side === 'G' ? -1 : 1;
  c.save(); c.translate(x, y); if (o.scale) c.scale(o.scale, o.scale); if (o.alpha !== undefined) c.globalAlpha = o.alpha;
  const body = (dy) => { if (air) { c.beginPath(); c.ellipse(0, dy, 27, 23, 0, 0, 7); } else rr(c, -26, -20 + dy, 52, 39, 5); };
  c.fillStyle = 'rgba(12,34,38,.38)'; if (air) { c.beginPath(); c.ellipse(7, 15, 25, 18, 0, 0, 7); } else rr(c, -23, -14, 54, 40, 6); c.fill();
  body(5); c.fillStyle = S.dark; c.fill();
  body(0); const g = c.createLinearGradient(-20, -20, 20, 20); g.addColorStop(0, '#fff'); g.addColorStop(0.25, S.light); g.addColorStop(1, S.light); c.fillStyle = g; c.fill();
  c.lineWidth = 2.6; c.strokeStyle = o.selected ? '#ff8a1f' : S.color; if (o.selected) c.lineWidth = 4; c.stroke();
  c.save(); c.translate(-2, -3); c.scale(flip * 0.96, 0.96); silhouette(c, u.type, u.mounted, S.dark, S.light); c.restore();
  // strength tab
  c.fillStyle = u.supp > 0 ? '#e07b16' : S.color; rr(c, 7, 7, 21, 15, 3); c.fill();
  c.fillStyle = '#fff'; c.font = '700 13px "Alegreya Sans", "Trebuchet MS", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(Math.round(u.str), 17.5, 15.3);
  const n = Math.min(5, Math.floor(u.exp / 100));
  for (let i = 0; i < n; i++) { c.fillStyle = S.dark; c.beginPath(); c.arc(-21 + i * 6, 14.5, 2.1, 0, 7); c.fill(); }
  if (u.leader) { c.fillStyle = '#ffc83d'; c.strokeStyle = S.dark; c.lineWidth = 1; c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 3 : 6.5; c.lineTo(-19 + Math.cos(a) * r, -13 + Math.sin(a) * r); } c.closePath(); c.fill(); c.stroke(); }
  if (o.done) { c.fillStyle = 'rgba(30,48,52,.34)'; body(0); c.fill(); }
  if (o.ready) { c.fillStyle = '#2fae66'; c.strokeStyle = '#fff'; c.lineWidth = 1.4; c.beginPath(); c.arc(20, -14, 4.2, 0, 7); c.fill(); c.stroke(); }
  if (o.low) { c.fillStyle = '#ffe14d'; c.strokeStyle = '#4a3a00'; c.lineWidth = 1.2; c.beginPath(); c.moveTo(-24, 3); c.lineTo(-17, 3); c.lineTo(-20.5, -4); c.closePath(); c.fill(); c.stroke(); }
  c.restore();
}
export function icon(type, size = 56) {
  const cv = document.createElement('canvas'); cv.width = cv.height = size * 2; cv.style.width = cv.style.height = size + 'px'; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', CLASSES[TYPES[type].cls].name);
  const c = cv.getContext('2d'); c.scale(size * 2 / 64, size * 2 / 64); drawPiece(c, { type, str: 10, supp: 0, exp: 0 }, 31, 29); return cv;
}
