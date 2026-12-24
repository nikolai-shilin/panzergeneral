// Draws the ground as a printed coastal chart: smooth shorelines, depth lines and contours, not hex tiles.
import { getMap, unkey } from './engine.js';
import { SCENARIOS } from './data.js';

export const R = 40, W3 = R * Math.sqrt(3), PAD = 46;
export const center = (x, y) => [PAD + W3 * (x + (y & 1) / 2) + W3 / 2, PAD + R * 1.5 * y + R];
export const worldSize = (m) => [PAD * 2 + W3 * (m.w + 0.5), PAD * 2 + R * 1.5 * (m.h - 1) + R * 2];
export function hexAt(m, px, py) {
  let best = null, bd = 1e9; const row = Math.round((py - PAD - R) / (R * 1.5));
  for (let y = row - 1; y <= row + 1; y++) for (let x = Math.floor((px - PAD) / W3) - 1; x <= (px - PAD) / W3 + 1; x++) {
    if (!m.inside(x, y)) continue;
    const [a, b] = center(x, y), d = (a - px) ** 2 + (b - py) ** 2;
    if (d < bd) { bd = d; best = [x, y]; }
  }
  return bd < R * R ? best : null;
}
export function hexPath(c, x, y, r = R) {
  const [a, b] = center(x, y);
  for (let i = 0; i < 6; i++) { const t = Math.PI / 180 * (60 * i - 30); c[i ? 'lineTo' : 'moveTo'](a + r * Math.cos(t), b + r * Math.sin(t)); }
  c.closePath();
}
const hash = (x, y) => { let n = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263); n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967296; };
function noise(x, y) {
  const xi = Math.floor(x), yi = Math.floor(y), f = (t) => t * t * (3 - 2 * t), u = f(x - xi), v = f(y - yi);
  return (hash(xi, yi) * (1 - u) + hash(xi + 1, yi) * u) * (1 - v) + (hash(xi, yi + 1) * (1 - u) + hash(xi + 1, yi + 1) * u) * v;
}
const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const LAND = [221, 222, 180], LOW = [205, 215, 168], HILL = [214, 190, 134], WOOD = [158, 187, 128], WET = [174, 201, 168], SHOAL = [176, 215, 204], SEA = [104, 171, 180], DEEP = [70, 138, 154];

export function paintMap(id, scale = 2) {
  const m = getMap(id), [w, h] = worldSize(m), cv = document.createElement('canvas');
  cv.width = Math.round(w * scale); cv.height = Math.round(h * scale);
  const step = 5, gw = Math.ceil(w / step) + 2, gh = Math.ceil(h / step) + 2;
  const F = { water: new Float32Array(gw * gh), shoal: new Float32Array(gw * gh), hill: new Float32Array(gw * gh), wood: new Float32Array(gw * gh), wet: new Float32Array(gw * gh) };
  const at = (x, y) => m.t(Math.max(0, Math.min(m.w - 1, x)), Math.max(0, Math.min(m.h - 1, y)));
  for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) {
    const px = i * step + (noise(i / 7, j / 7) - 0.5) * 34, py = j * step + (noise(i / 7 + 50, j / 7) - 0.5) * 34;
    const row = Math.round((py - PAD - R) / (R * 1.5)), col = Math.round((px - PAD - W3 / 2) / W3);
    let sum = 0, wa = 0, sh = 0, hi = 0, wo = 0, we = 0;
    for (let y = row - 2; y <= row + 2; y++) for (let x = col - 2; x <= col + 2; x++) {
      const [a, b] = center(x, y), g = Math.exp(-((a - px) ** 2 + (b - py) ** 2) / (R * R * 0.85)), t = at(x, y);
      sum += g; if (t === 'w') wa += g; else if (t === 's') { wa += g; sh += g; } else if (t === 'h') hi += g; else if (t === 'f') wo += g; else if (t === 'm') we += g; else if (t === 'b') hi += g * 0.55;
    }
    const k = j * gw + i;
    F.water[k] = wa / sum; F.shoal[k] = sh / sum; F.hill[k] = hi / sum + (noise(i / 16, j / 16) - 0.5) * 0.16; F.wood[k] = wo / sum; F.wet[k] = we / sum;
  }
  F.slope = F.hill.map((v, k) => (k % gw < gw - 1 && k % gw > 0 ? (F.hill[k + 1] - F.hill[k - 1]) / 2 : 0));
  const c = cv.getContext('2d'), img = c.createImageData(cv.width, cv.height), px = img.data;
  const s = (f, i, j, u, v) => { const k = j * gw + i; return (f[k] * (1 - u) + f[k + 1] * u) * (1 - v) + (f[k + gw] * (1 - u) + f[k + gw + 1] * u) * v; };
  for (let y = 0, q = 0; y < cv.height; y++) for (let x = 0; x < cv.width; x++, q += 4) {
    const gx = x / scale / step, gy = y / scale / step, i = gx | 0, j = gy | 0, u = gx - i, v = gy - j;
    const wa = s(F.water, i, j, u, v); let col;
    if (wa > 0.5) {
      const sh = Math.min(1, s(F.shoal, i, j, u, v) / wa), d = Math.min(1, (wa - 0.5) * 2);
      col = mix(mix(SEA, DEEP, d * 0.85), SHOAL, sh > 0.5 ? 0.92 : sh > 0.32 ? 0.5 : 0);
      for (const l of [0.62, 0.76, 0.9]) if (Math.abs(wa - l) < 0.007) col = mix(col, [28, 84, 98], 0.4);
      if (Math.abs(sh - 0.5) < 0.02) col = mix(col, [28, 84, 98], 0.4);
      if (wa < 0.525) col = [38, 82, 90];
    } else {
      const hi = s(F.hill, i, j, u, v), wo = s(F.wood, i, j, u, v), we = s(F.wet, i, j, u, v);
      col = mix(LAND, LOW, noise(x / scale / 60, y / scale / 60));
      if (hi > 0.2) col = mix(col, HILL, Math.min(1, (hi - 0.2) * 1.7));
      const gradx = s(F.slope, i, j, u, v); col = mix(col, gradx > 0 ? [255, 250, 220] : [120, 92, 50], Math.min(0.35, Math.abs(gradx) * 6));
      if (wo > 0.36) col = mix(col, WOOD, 0.85); else if (we > 0.4) col = mix(col, WET, 0.85);
      for (const l of [0.22, 0.36, 0.5, 0.64]) if (Math.abs(hi - l) < 0.008) col = mix(col, [150, 98, 44], 0.55);
      if (wa > 0.43) col = mix(col, [240, 234, 200], 0.6);
    }
    px[q] = col[0]; px[q + 1] = col[1]; px[q + 2] = col[2]; px[q + 3] = 255;
  }
  c.putImageData(img, 0, 0); c.scale(scale, scale); c.lineCap = c.lineJoin = 'round';

  c.strokeStyle = 'rgba(20,56,62,.17)'; c.lineWidth = 0.8; c.beginPath();
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) hexPath(c, x, y);
  c.stroke();
  const line = () => { c.beginPath(); for (const [a, b, d, e] of m.links) { c.moveTo(...center(a, b)); c.lineTo(...center(d, e)); } c.stroke(); };
  c.strokeStyle = '#5b3a2a'; c.lineWidth = 7; line(); c.strokeStyle = '#f0dfae'; c.lineWidth = 4.4; line();
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) decorate(c, m.t(x, y), x, y);

  const sc = SCENARIOS[id]; c.textAlign = 'center'; c.font = '600 13px "Alegreya Sans SC", "Trebuchet MS", sans-serif';
  for (const k in sc.names) { const [a, b] = center(...unkey(k)); c.lineWidth = 3.5; c.strokeStyle = 'rgba(240,241,212,.9)'; c.strokeText(sc.names[k], a, b + 36); c.fillStyle = '#16363c'; c.fillText(sc.names[k], a, b + 36); }
  return cv;
}
function decorate(c, t, x, y) {
  const [a, b] = center(x, y), r = (i) => hash(x * 31 + i, y * 17 + i * 7);
  if (t === 'f') for (let i = 0; i < 11; i++) {
    const an = r(i) * 6.28, d = Math.sqrt(r(i + 40)) * 29, px = a + Math.cos(an) * d, py = b + Math.sin(an) * d, q = 4.5 + r(i + 80) * 3;
    c.fillStyle = 'rgba(38,66,48,.45)'; c.beginPath(); c.arc(px + 1.8, py + 2.2, q, 0, 7); c.fill();
    c.fillStyle = i % 3 ? '#5f8f5a' : '#7aa565'; c.beginPath(); c.arc(px, py, q, 0, 7); c.fill();
    c.fillStyle = 'rgba(226,238,176,.5)'; c.beginPath(); c.arc(px - q * 0.3, py - q * 0.35, q * 0.4, 0, 7); c.fill();
  }
  if (t === 'm') { c.strokeStyle = '#3d7468'; c.lineWidth = 1.3; for (let i = 0; i < 7; i++) { const px = a - 25 + r(i) * 50, py = b - 24 + r(i + 20) * 46; c.beginPath(); c.moveTo(px - 7, py); c.lineTo(px + 7, py); for (const o of [-3, 0, 3]) { c.moveTo(px + o, py); c.lineTo(px + o * 1.6, py - 6); } c.stroke(); } }
  if (t === 's') { c.strokeStyle = 'rgba(38,98,104,.5)'; c.lineWidth = 1.2; for (let i = 0; i < 5; i++) { const px = a - 24 + r(i) * 44, py = b - 22 + r(i + 9) * 44; c.beginPath(); c.arc(px, py, 5, 0.3, 2.8); c.stroke(); } }
  if (t === 'h') { c.strokeStyle = 'rgba(128,80,34,.75)'; c.lineWidth = 1.4; for (let i = 0; i < 16; i++) { const an = i / 16 * 6.28; c.beginPath(); c.moveTo(a + Math.cos(an) * 12, b + Math.sin(an) * 9); c.lineTo(a + Math.cos(an) * (18 + r(i) * 4), b + Math.sin(an) * (14 + r(i) * 3)); c.stroke(); } }
  if (t === 't') for (let i = 0; i < 9; i++) {
    const px = a + ((i % 3) - 1) * 17 + (r(i) - 0.5) * 6, py = b + (Math.floor(i / 3) - 1) * 15 + (r(i + 9) - 0.5) * 5, w = 8 + r(i + 18) * 5, h = 6 + r(i + 27) * 4;
    c.fillStyle = 'rgba(40,40,40,.35)'; c.fillRect(px - w / 2 + 2, py - h / 2 + 2.5, w, h); c.fillStyle = r(i + 5) > 0.5 ? '#c9705a' : '#a9574a'; c.fillRect(px - w / 2, py - h / 2, w, h);
    c.fillStyle = 'rgba(255,226,196,.5)'; c.fillRect(px - w / 2, py - h / 2, w, h / 2);
  }
  if (t === 'b') { c.strokeStyle = '#4a3423'; c.lineWidth = 2.6; c.beginPath(); for (let i = 0; i <= 6; i++) c.lineTo(a + (i % 2 ? 7 : -7), b - 30 + i * 10); c.stroke(); c.lineWidth = 1.2; for (let i = 0; i < 6; i++) { const py = b - 25 + i * 10; c.beginPath(); c.moveTo(a - 16, py - 3); c.lineTo(a - 10, py + 3); c.moveTo(a - 10, py - 3); c.lineTo(a - 16, py + 3); c.stroke(); } }
  if (t === 'a') { c.save(); c.translate(a, b); c.rotate(-0.45); c.fillStyle = '#b9bda4'; c.fillRect(-30, -7, 60, 14); c.strokeStyle = '#5d6a5e'; c.lineWidth = 1; c.strokeRect(-30, -7, 60, 14); c.setLineDash([6, 5]); c.strokeStyle = '#fbfbe8'; c.beginPath(); c.moveTo(-25, 0); c.lineTo(25, 0); c.stroke(); c.restore(); }
}
