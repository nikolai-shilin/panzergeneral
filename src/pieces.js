// Unit miniatures seen from above, painted once per type in code and cached as sprites.
import { SIDES, TYPES, CLASSES } from './data.js';

const PAINT = { R: { base: '#66743f', light: '#95a262', dark: '#333d22', patch: '#4b5a30', cloth: '#94875a', helmet: '#56633a' }, G: { base: '#bda465', light: '#e2cd8e', dark: '#54462a', patch: '#76713e', cloth: '#77847c', helmet: '#4c5a55' } };
const LINE = 'rgba(18,20,12,.85)';

// Small painting helpers. A shape is filled with a top-left to bottom-right light ramp.
function plate(c, P, pts, o = {}) {
  c.beginPath(); pts.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x, y)); c.closePath();
  fill(c, P, o);
}
function fill(c, P, o = {}) {
  const g = c.createLinearGradient(-14, -14, 14, 14); g.addColorStop(0, o.light || P.light); g.addColorStop(0.45, o.base || P.base); g.addColorStop(1, o.dark || P.patch);
  c.fillStyle = g; c.fill(); if (o.camo) { c.save(); c.clip(); c.fillStyle = P.patch; c.globalAlpha = 0.7; for (const [x, y, r] of [[-12, -5, 6], [-1, 6, 6], [9, -4, 5]]) { c.beginPath(); c.ellipse(x, y, r, r * 0.55, 0.8, 0, 7); c.fill(); } c.restore(); }
  c.strokeStyle = LINE; c.lineWidth = o.line || 0.8; c.stroke();
}
const box = (c, P, x, y, w, h, r, o) => { c.beginPath(); c.roundRect(x, y, w, h, r); fill(c, P, o); };
function track(c, L, y, h) {
  c.fillStyle = '#26251f'; c.beginPath(); c.roundRect(-L / 2, y, L, h, 2); c.fill(); c.strokeStyle = '#77705c'; c.lineWidth = 0.7;
  c.beginPath(); for (let x = -L / 2 + 2; x < L / 2 - 1; x += 2.2) { c.moveTo(x, y + 0.7); c.lineTo(x, y + h - 0.7); } c.stroke();
}
function barrel(c, x, L, w, brake) {
  c.lineCap = 'butt'; c.strokeStyle = LINE; c.lineWidth = w + 1.3; c.beginPath(); c.moveTo(x, 0); c.lineTo(x + L, 0); c.stroke();
  c.strokeStyle = '#8b8a72'; c.lineWidth = w * 0.55; c.beginPath(); c.moveTo(x, -w * 0.2); c.lineTo(x + L, -w * 0.2); c.stroke();
  if (brake) { c.fillStyle = '#25261e'; c.fillRect(x + L - 1, -w * 0.95, 4, w * 1.9); }
}
function hull(c, P, L, W, o) {
  track(c, L, -W / 2, 5); track(c, L, W / 2 - 5, 5);
  plate(c, P, [[-L / 2 + 1, -W / 2 + 3.4], [L / 2 - 7, -W / 2 + 3.4], [L / 2, -W / 2 + 6], [L / 2, W / 2 - 6], [L / 2 - 7, W / 2 - 3.4], [-L / 2 + 1, W / 2 - 3.4]], o);
  c.strokeStyle = 'rgba(20,20,12,.6)'; c.lineWidth = 0.8; c.beginPath(); for (let i = 0; i < 4; i++) { c.moveTo(-L / 2 + 4 + i * 2, -4.5); c.lineTo(-L / 2 + 4 + i * 2, 4.5); } c.moveTo(L / 2 - 7, -W / 2 + 4); c.lineTo(L / 2 - 7, W / 2 - 4); c.stroke();
  if (o?.skirt) for (const y of [-W / 2 - 1.6, W / 2 - 0.4]) box(c, P, -L / 2 + 3, y, L - 9, 2, 0.6, { line: 0.6 });
}
const hatch = (c, P, x, y, r = 2.5) => { c.beginPath(); c.arc(x, y, r, 0, 7); fill(c, P, { line: 0.7 }); };
function soldier(c, P, x, y, an, kit) {
  c.save(); c.translate(x, y); c.rotate(an); c.strokeStyle = '#2b2119'; c.lineWidth = 1.3; c.beginPath(); c.moveTo(0, 3); c.lineTo(10, 1.6); c.stroke();
  c.fillStyle = P.cloth; c.strokeStyle = LINE; c.lineWidth = 0.7; c.beginPath(); c.ellipse(-0.6, 0, 3, 5, 0, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.ellipse(3, 3, 3, 1.5, -0.4, 0, 7); c.fill();
  c.fillStyle = kit ? '#7a5a35' : P.patch; c.fillRect(-4.8, -2.4, 3, 4.8);
  const g = c.createRadialGradient(-0.8, -1, 0.3, 0, 0, 3.2); g.addColorStop(0, P.light); g.addColorStop(1, P.helmet); c.fillStyle = g; c.beginPath(); c.arc(0.4, 0, 2.9, 0, 7); c.fill(); c.stroke(); c.restore();
}
function wheels(c, xs, w) { c.fillStyle = '#23231e'; for (const x of xs) for (const y of [-w / 2 - 1.4, w / 2 - 1.6]) { c.beginPath(); c.roundRect(x - 3.2, y, 6.4, 3, 1); c.fill(); } }
function gunWheels(c, y = 7) { for (const s of [-1, 1]) { c.fillStyle = '#25231d'; c.beginPath(); c.roundRect(-5, s * y - 1.7, 11, 3.4, 1.4); c.fill(); c.fillStyle = '#7d7557'; c.fillRect(-3, s * y - 0.5, 7, 1); } }
function trails(c, P, L, a) { for (const s of [-1, 1]) { c.save(); c.rotate(Math.PI + s * a); box(c, P, 0, -1.3, L, 2.6, 1, { line: 0.7 }); c.restore(); } }
const crew = (c, P, l) => l.forEach(([x, y, a]) => soldier(c, P, x, y, a));

const DRAW = {
  inf(c, P) { crew(c, P, [[12, -10, 0], [15, 4, 0.1], [1, -4, -0.1], [3, 11, 0.15], [-11, -11, 0.1], [-13, 5, -0.1]]); },
  eng(c, P) { [[12, -10], [14, 5], [-1, -5], [1, 11], [-13, -10], [-14, 6]].forEach(([x, y], i) => soldier(c, P, x, y, i % 2 * 0.15, true)); c.strokeStyle = '#d0b47a'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(-23, -2); c.lineTo(-23, 15); c.moveTo(-19, -2); c.lineTo(-19, 15); for (let y = 0; y < 15; y += 3.4) { c.moveTo(-23, y); c.lineTo(-19, y); } c.stroke(); },
  r_ba64(c, P) { wheels(c, [-10, 10], 17); plate(c, P, [[-16, -5], [-11, -8], [6, -8], [17, -4], [17, 4], [6, 8], [-11, 8], [-16, 5]]); plate(c, P, [[-9, -5], [4, -5], [9, 0], [4, 5], [-9, 5]], { light: P.light }); barrel(c, 2, 12, 1.5); hatch(c, P, -2, 0, 4); },
  g_222(c, P) { wheels(c, [-11, 10], 19); plate(c, P, [[-18, -5], [-13, -9], [9, -9], [18, -5], [18, 5], [9, 9], [-13, 9], [-18, 5]], { camo: true }); barrel(c, 3, 15, 1.6); plate(c, P, [[-9, -4], [-5, -7], [3, -6], [7, 0], [3, 6], [-5, 7], [-9, 4]]); c.strokeStyle = 'rgba(20,20,12,.7)'; c.lineWidth = 0.6; c.beginPath(); for (let i = -6; i < 5; i += 2.4) { c.moveTo(i, -5); c.lineTo(i, 5); } c.stroke(); },
  r_t34(c, P) { hull(c, P, 40, 24); barrel(c, 8, 15, 2.6); plate(c, P, [[-8, -6], [4, -7], [11, -3.6], [11, 3.6], [4, 7], [-8, 6]]); hatch(c, P, -2, -2.8, 2.7); hatch(c, P, -2, 2.8, 2.7); },
  r_t3485(c, P) { hull(c, P, 41, 25); barrel(c, 11, 20, 2.9); plate(c, P, [[-12, -5.5], [-6, -8], [6, -8], [13, -3.6], [13, 3.6], [6, 8], [-6, 8], [-12, 5.5]]); hatch(c, P, -1, -3.4, 3.2); hatch(c, P, 0, 3.8, 2.3); },
  g_pz4(c, P) { hull(c, P, 40, 25, { camo: true, skirt: true }); barrel(c, 8, 20, 2.6, true); box(c, P, -15, -6, 7, 12, 1, {}); plate(c, P, [[-9, -7], [5, -7], [10, -4], [10, 4], [5, 7], [-9, 7]], { camo: true }); hatch(c, P, -4, 0, 3.4); },
  g_pz5(c, P) { hull(c, P, 45, 28, { camo: true, skirt: true }); barrel(c, 10, 25, 2.9, true); plate(c, P, [[-13, -6], [8, -8], [12, -5], [12, 5], [8, 8], [-13, 6]], { camo: true }); hatch(c, P, -6, -2.4, 3.3); hatch(c, P, -9, 3.2, 1.7); },
  r_su85(c, P) { hull(c, P, 40, 24); barrel(c, 13, 19, 3); plate(c, P, [[-6, -8], [9, -7.5], [15, -4], [15, 4], [9, 7.5], [-6, 8]]); hatch(c, P, 2, 4.6, 3); hatch(c, P, -2, -3, 2.2); },
  g_stug(c, P) { hull(c, P, 39, 25, { camo: true, skirt: true }); barrel(c, 10, 18, 2.9, true); plate(c, P, [[-9, -8], [7, -8], [12, -5], [12, 5], [7, 8], [-9, 8]], { camo: true }); hatch(c, P, -4, -4, 2.8); hatch(c, P, -4, 4, 2.2); },
  r_zis(c, P) { trails(c, P, 24, 0.42); gunWheels(c); barrel(c, 0, 24, 2.3, true); plate(c, P, [[3, -9], [6, -8], [6, 8], [3, 9]]); crew(c, P, [[-13, -1, 0], [-7, 13, -0.3]]); },
  g_pak(c, P) { trails(c, P, 23, 0.45); gunWheels(c, 7.5); barrel(c, 0, 25, 2.2, true); plate(c, P, [[1, -11], [6, -5], [6, 5], [1, 11]], { camo: true }); crew(c, P, [[-13, 1, 0], [-7, -13, 0.3]]); },
  r_m30(c, P) { trails(c, P, 22, 0.5); gunWheels(c, 8); barrel(c, -3, 21, 4.4); plate(c, P, [[1, -8], [5, -7], [5, 7], [1, 8]]); crew(c, P, [[-13, 0, 0], [-4, 15, -0.4], [-17, -15, 0.5]]); },
  g_lefh(c, P) { trails(c, P, 22, 0.5); gunWheels(c, 8); barrel(c, -3, 21, 3.4, true); plate(c, P, [[0, -9], [5, -6], [5, 6], [0, 9]], { camo: true }); crew(c, P, [[-13, 0, 0], [-4, -15, 0.4], [-17, 15, -0.5]]); },
  g_sfh(c, P) { trails(c, P, 25, 0.44); gunWheels(c, 9); box(c, P, -10, -3, 14, 6, 2, { camo: true }); barrel(c, 2, 24, 4.6, true); crew(c, P, [[-13, 0, 0], [-3, 16, -0.4], [-3, -16, 0.4]]); },
  r_bm13(c, P) { DRAW.truck(c, P, true); for (let y = -7; y <= 7; y += 2.8) { c.fillStyle = '#4c4d3f'; c.fillRect(-20, y - 0.5, 28, 1); c.fillStyle = '#c9c4a6'; c.beginPath(); c.roundRect(-15, y - 1.1, 19, 2.2, 1); c.fill(); c.fillStyle = '#8b3d2c'; c.fillRect(1, y - 1.1, 3, 2.2); } },
  r_61k(c, P) { wheels(c, [-12, 12], 13); box(c, P, -14, -3, 28, 6, 2); c.beginPath(); c.arc(0, 0, 8.5, 0, 7); fill(c, P); barrel(c, 0, 25, 1.9, true); box(c, P, -6, -3.4, 9, 6.8, 1.5); crew(c, P, [[-5, -7.5, 0.3], [-5, 7.5, -0.3]]); },
  g_88(c, P) { for (const a of [0.78, 2.36, 3.93, 5.5]) { c.save(); c.rotate(a); box(c, P, 0, -1.7, 21, 3.4, 1); c.restore(); } c.beginPath(); c.arc(0, 0, 8, 0, 7); fill(c, P, { camo: true }); barrel(c, 0, 31, 2.9); plate(c, P, [[3, -10], [7, -8], [7, 8], [3, 10]], { camo: true }); crew(c, P, [[-9, -6, 0], [-9, 6, 0]]); },
  truck(c, P, bare) { wheels(c, [-15, -8, 13], 16); box(c, P, 7, -7, 8, 14, 1.5); box(c, P, 15, -5, 7, 10, 2); c.fillStyle = '#a9c4c6'; c.fillRect(13, -5.6, 2, 11.2); box(c, P, -21, -8, 27, 16, 1.5, bare ? {} : { base: P.cloth }); if (!bare) { c.strokeStyle = 'rgba(20,20,12,.4)'; c.lineWidth = 0.8; c.beginPath(); for (let x = -16; x < 5; x += 5) { c.moveTo(x, -8); c.quadraticCurveTo(x + 1.5, 0, x, 8); } c.stroke(); } },
  plane(c, P, o) {
    const wing = (s) => { c.beginPath(); c.moveTo(8, 0); c.lineTo(o.sweep[0], s * o.span); c.quadraticCurveTo(o.sweep[0] - 4, s * (o.span + 2), o.sweep[1], s * o.span); if (o.crank) c.lineTo(-7, s * 9); c.lineTo(-4, 0); c.closePath(); fill(c, P, { camo: true }); };
    wing(-1); wing(1); for (const s of [-1, 1]) { c.beginPath(); c.moveTo(-17, 0); c.lineTo(-19, s * 9); c.lineTo(-23, s * 9); c.lineTo(-23, 0); c.closePath(); fill(c, P); }
    c.beginPath(); c.moveTo(22, 0); c.bezierCurveTo(20, -o.body, 2, -o.body, -25, -1); c.lineTo(-25, 1); c.bezierCurveTo(2, o.body, 20, o.body, 22, 0); fill(c, P, { camo: true });
    c.fillStyle = '#a9d2dc'; c.strokeStyle = LINE; c.lineWidth = 0.7; c.beginPath(); c.ellipse(1, 0, o.glass, 2, 0, 0, 7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(1, -2); c.lineTo(1, 2); c.stroke();
    c.fillStyle = 'rgba(230,240,240,.35)'; c.beginPath(); c.ellipse(23, 0, 1.6, 10, 0, 0, 7); c.fill(); c.fillStyle = o.nose; c.beginPath(); c.arc(21.5, 0, 2.3, 0, 7); c.fill();
    if (o.guns) for (const s of [-1, 1]) { c.fillStyle = '#2b2b22'; c.fillRect(4, s * 12 - 0.7, 9, 1.4); }
  },
  r_la5(c, P) { DRAW.plane(c, P, { span: 24, sweep: [3, -4], body: 5.4, glass: 5, nose: '#b5382c' }); },
  r_il2(c, P) { DRAW.plane(c, P, { span: 30, sweep: [1, -6], body: 6, glass: 8, nose: '#7d2a20', guns: true }); },
  g_109(c, P) { DRAW.plane(c, P, { span: 23, sweep: [2, -4], body: 4.4, glass: 4.6, nose: '#e7e2cf' }); },
  g_87(c, P) { DRAW.plane(c, P, { span: 29, sweep: [-1, -8], body: 5, glass: 9, nose: '#d9b33c', crank: true, guns: true }); },
};

const cache = {}, SZ = 84, Q = 3, BIG = 122; // sprite canvas, its resolution, and its size on the map
function sprite(type, mounted) {
  const id = type + (mounted ? '+' : ''); if (cache[id]) return cache[id];
  const t = TYPES[type], P = PAINT[t.side], make = () => { const v = document.createElement('canvas'); v.width = v.height = SZ * Q; return v; };
  const art = make(), a = art.getContext('2d'); a.translate(SZ * Q / 2, SZ * Q / 2); a.scale(Q * (t.side === 'G' ? -1 : 1), Q); a.rotate(t.mc === 'air' ? -0.5 : -0.16); a.lineJoin = 'round';
  (mounted ? DRAW.truck : DRAW[type] || DRAW[t.cls])(a, P);
  const dark = make(), d = dark.getContext('2d'); d.drawImage(art, 0, 0); d.globalCompositeOperation = 'source-in'; d.fillStyle = '#0a130f'; d.fillRect(0, 0, SZ * Q, SZ * Q);
  return (cache[id] = { art, dark });
}
export function drawPiece(c, u, x, y, o = {}) {
  const t = TYPES[u.type], S = SIDES[t.side], air = t.mc === 'air', sp = sprite(u.type, u.mounted), stamp = (im, dx, dy) => c.drawImage(im, dx - BIG / 2, dy - BIG / 2, BIG, BIG);
  c.save(); c.translate(x, y); if (o.scale) c.scale(o.scale, o.scale);
  if (!air) { c.beginPath(); c.ellipse(0, 3, 33, 26, 0, 0, 7); c.fillStyle = o.selected ? 'rgba(255,196,84,.5)' : S.color + '55'; c.fill(); c.lineWidth = o.selected ? 3.6 : 2.2; c.strokeStyle = o.selected ? '#ffb02e' : S.color; c.stroke(); }
  else if (o.selected) { c.beginPath(); c.ellipse(0, 0, 36, 31, 0, 0, 7); c.lineWidth = 3.6; c.strokeStyle = '#ffb02e'; c.stroke(); }
  c.globalAlpha = 0.42; if (air) stamp(sp.dark, 13, 19); else stamp(sp.dark, 3.4, 4.2);
  c.globalAlpha = 1; stamp(sp.art, 0, 0); if (o.done) { c.globalAlpha = 0.38; stamp(sp.dark, 0, 0); c.globalAlpha = 1; }
  if (!o.plain) {
    c.beginPath(); c.roundRect(-13, 17, 26, 16, 3); c.fillStyle = 'rgba(8,16,16,.5)'; c.fill(); c.beginPath(); c.roundRect(-14, 15.5, 26, 16, 3); c.fillStyle = u.supp > 0 ? '#d56a0c' : o.done ? S.dark : S.color; c.fill(); c.strokeStyle = '#fff'; c.lineWidth = 1.2; c.stroke();
    c.fillStyle = '#fff'; c.font = '800 14px "Alegreya Sans", "Trebuchet MS", sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(Math.round(u.str), -1, 24.2);
    const n = Math.min(5, Math.floor(u.exp / 100)); c.lineWidth = 0.9;
    for (let i = 0; i < n; i++) { c.beginPath(); c.arc(-24, 17 - i * 6.4, 2.6, 0, 7); c.fillStyle = '#ffe9a6'; c.fill(); c.strokeStyle = '#3a2c0c'; c.stroke(); }
    if (u.leader) { c.fillStyle = '#ffc83d'; c.strokeStyle = '#3a2c0c'; c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? 3.2 : 7; c.lineTo(-21 + Math.cos(a) * r, -21 + Math.sin(a) * r); } c.closePath(); c.fill(); c.stroke(); }
    if (o.ready) { c.fillStyle = '#35c274'; c.strokeStyle = '#fff'; c.lineWidth = 1.3; c.beginPath(); c.arc(19, 23.5, 4, 0, 7); c.fill(); c.stroke(); }
    if (o.low) { c.fillStyle = '#ffe14d'; c.strokeStyle = '#3a2c0c'; c.lineWidth = 1.1; c.beginPath(); c.moveTo(18, -14); c.lineTo(27, -14); c.lineTo(22.5, -23); c.closePath(); c.fill(); c.stroke(); }
  }
  c.restore();
}
export function drawWreck(c, type, x, y, angle) {
  const sp = sprite(type, false); c.save(); c.translate(x, y); c.rotate(angle); c.drawImage(sp.art, -BIG / 2, -BIG / 2, BIG, BIG);
  c.globalAlpha = 0.76; c.drawImage(sp.dark, -BIG / 2, -BIG / 2, BIG, BIG); c.globalAlpha = 0.6; c.fillStyle = '#7b4524'; for (const [a, b, r] of [[-9, 4, 5], [7, -5, 4], [1, 8, 3]]) { c.beginPath(); c.ellipse(a, b, r, r * 0.6, 0.5, 0, 7); c.fill(); }
  c.restore();
}
export function icon(type, size = 56) {
  const cv = document.createElement('canvas'); cv.width = cv.height = size * 2; cv.style.width = cv.style.height = size + 'px'; cv.style.flex = 'none'; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', CLASSES[TYPES[type].cls].name);
  const c = cv.getContext('2d'); c.scale(size * 2 / 76, size * 2 / 76); drawPiece(c, { type, str: 10, supp: 0, exp: 0 }, 38, 37, { plain: true }); return cv;
}
