// Paints the ground as a sunlit landscape seen from the air. Each battle has its own season. Light comes from the top left.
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
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const pal = (o) => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, Array.isArray(v) ? v.map(hex) : hex(v)]));
const SEASONS = {
  causeway: { ...pal({ land: '#a08c58', dry: '#8b7c4c', soil: '#75603f', wood: '#75683d', wet: '#6f744a', shoal: '#8ea68b', sea: '#3f7376', deep: '#234e5b', shore: '#bba877', fields: ['#b59a58', '#8b7444', '#6f5a3c', '#9c9857', '#c0a868'] }), trees: ['#8a5a2a', '#a8752f', '#6b6a34', '#4e5c34'], roofs: ['#8d4b38', '#74584a', '#9b6246'], snow: 0 },
  kurgans: { ...pal({ land: '#dfe5e6', dry: '#cbd3d3', soil: '#a89f8d', wood: '#a9b5b0', wet: '#a5b7b8', shoal: '#b5cdd0', sea: '#7ba1ae', deep: '#517f92', shore: '#eef3f3', fields: ['#e9eeee', '#cdd2cd', '#d8d6c8', '#c2cacb', '#eff3f2'] }), trees: ['#34504a', '#3e5d50', '#2c443f', '#56645a'], roofs: ['#e4eaeb', '#d3dcde', '#a5695a'], snow: 1 },
  harbour: { ...pal({ land: '#8fa254', dry: '#a3a45c', soil: '#846b45', wood: '#5f7c3f', wet: '#6b8c52', shoal: '#74b5a4', sea: '#2f8391', deep: '#175a72', shore: '#ddcd96', fields: ['#a9b555', '#7b9a48', '#8a7048', '#b9ae5c', '#6d8c43'] }), trees: ['#4c7538', '#5e8a40', '#3c6233', '#d8a9b0'], roofs: ['#b9573c', '#a34a35', '#c77a52'], snow: 0 },
};

export function paintMap(id, scale = 1.8) {
  const m = getMap(id), P = SEASONS[id], [w, h] = worldSize(m), cv = document.createElement('canvas');
  cv.width = Math.round(w * scale); cv.height = Math.round(h * scale);
  const step = 5, gw = Math.ceil(w / step) + 2, gh = Math.ceil(h / step) + 2, F = {};
  for (const k of ['water', 'shoal', 'hill', 'wood', 'wet', 'town', 'work', 'lift', 'sx', 'sy']) F[k] = new Float32Array(gw * gh);
  const at = (x, y) => m.t(Math.max(0, Math.min(m.w - 1, x)), Math.max(0, Math.min(m.h - 1, y)));
  const names = { w: ['water'], s: ['water', 'shoal'], h: ['hill'], f: ['wood'], m: ['wet'], t: ['town'], b: ['work'] };
  for (let j = 0; j < gh; j++) for (let i = 0; i < gw; i++) {
    const px = i * step + (noise(i / 7, j / 7) - 0.5) * 34, py = j * step + (noise(i / 7 + 50, j / 7) - 0.5) * 34, k = j * gw + i;
    const row = Math.round((py - PAD - R) / (R * 1.5)), col = Math.round((px - PAD - W3 / 2) / W3); let sum = 0;
    for (let y = row - 2; y <= row + 2; y++) for (let x = col - 2; x <= col + 2; x++) {
      const [a, b] = center(x, y), g = Math.exp(-((a - px) ** 2 + (b - py) ** 2) / (R * R * 0.85)); sum += g;
      for (const n of names[at(x, y)] || []) F[n][k] += g;
    }
    for (const n of ['water', 'shoal', 'hill', 'wood', 'wet', 'town', 'work']) F[n][k] /= sum;
    F.lift[k] = F.hill[k] * 42 + F.work[k] * 12 + noise(i / 9, j / 9) * 13 + noise(i / 3.4 + 9, j / 3.4) * 4 - Math.max(0, F.water[k] - 0.3) * 26;
  }
  for (let j = 1; j < gh - 1; j++) for (let i = 1; i < gw - 1; i++) { const k = j * gw + i; F.sx[k] = F.lift[k + 1] - F.lift[k - 1]; F.sy[k] = F.lift[k + gw] - F.lift[k - gw]; }

  const c = cv.getContext('2d'), img = c.createImageData(cv.width, cv.height), px = img.data;
  for (let y = 0, q = 0; y < cv.height; y++) for (let x = 0; x < cv.width; x++, q += 4) {
    const X = x / scale, Y = y / scale, gx = X / step, gy = Y / step, i = gx | 0, j = gy | 0, u = gx - i, v = gy - j, k = j * gw + i;
    const a0 = (1 - u) * (1 - v), a1 = u * (1 - v), a2 = (1 - u) * v, a3 = u * v, s = (f) => f[k] * a0 + f[k + 1] * a1 + f[k + gw] * a2 + f[k + gw + 1] * a3;
    const wa = s(F.water), grain = hash(x, y) - 0.5; let col, lit;
    if (wa > 0.5) {
      const sh = Math.min(1, s(F.shoal) / wa), d = Math.min(1, (wa - 0.5) * 2.1), wave = noise(X / 13 + Y / 40, Y / 4.5);
      col = mix(P.sea, P.deep, d); const bar = Math.max(0, Math.min(1, (sh - 0.3 + (noise(X / 22, Y / 14) - 0.5) * 0.35) * 2.6));
      col = mix(col, P.shoal, bar * 0.9);
      lit = (wave - 0.5) * 15 + (wave > 0.83 ? 16 : 0);
      if (wa < 0.55) col = mix(P.shore, col, (wa - 0.5) * 17 + 0.12);
    } else {
      col = mix(P.land, P.dry, noise(X / 55, Y / 55)); const town = s(F.town), wo = s(F.wood), we = s(F.wet), hi = s(F.hill), wk = s(F.work);
      if (town > 0.04 && wo < 0.3 && we < 0.3 && hi < 0.3) { // ploughed strips around settlements
        const rx = X * 0.88 + Y * 0.47 + noise(X / 90, Y / 90) * 30, ry = Y * 0.88 - X * 0.47, cx = Math.floor(rx / 46), cy = Math.floor(ry / 27 + hash(cx, 5) * 3), f = P.fields[Math.floor(hash(cx, cy) * 5)];
        const edge = Math.min(rx / 46 - cx, 1 - rx / 46 + cx) < 0.035; col = mix(col, edge ? P.wood : f, Math.min(0.85, (town - 0.04) * 7));
        if (hash(cy, cx) > 0.4) col = mix(col, P.soil, (Math.sin(ry * 1.9) + 1) * 0.11);
      }
      const soft = (f, lo) => Math.max(0, Math.min(1, (f - lo + (noise(X / 9, Y / 9) - 0.5) * 0.2) * 5));
      col = mix(col, P.wood, soft(wo, 0.3) * 0.85);
      if (we > 0.2) { const pool = noise(X / 11 + 70, Y / 7); col = mix(col, P.wet, soft(we, 0.3)); if (we > 0.4 && pool > 0.62) col = mix(P.sea, P.shoal, 0.35); }
      col = mix(col, P.soil, Math.max(soft(town, 0.55) * 0.4, soft(wk, 0.45) * 0.45));
      if (wa > 0.4) col = mix(col, P.shore, Math.min(1, (wa - 0.4) * 12));
      lit = Math.max(-70, Math.min(48, (s(F.sx) + s(F.sy) * 1.1) * 6.5)) + (noise(X / 2.6, Y / 2.6) - 0.5) * (P.snow ? 8 : 20);
    }
    lit += grain * 9; px[q] = col[0] + lit; px[q + 1] = col[1] + lit; px[q + 2] = col[2] + lit * 0.88; px[q + 3] = 255;
  }
  c.putImageData(img, 0, 0); c.scale(scale, scale); c.lineCap = c.lineJoin = 'round';

  roads(c, m, P);
  c.strokeStyle = P.snow ? 'rgba(40,62,72,.2)' : 'rgba(22,30,18,.2)'; c.lineWidth = 0.9; c.beginPath();
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) hexPath(c, x, y);
  c.stroke();
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) decorate(c, m, P, x, y);

  const sc = SCENARIOS[id]; c.textAlign = 'center'; c.font = '700 13.5px "Alegreya Sans", "Trebuchet MS", sans-serif';
  for (const k in sc.names) { const [a, b] = center(...unkey(k)); c.lineWidth = 3.6; c.strokeStyle = 'rgba(14,26,26,.82)'; c.strokeText(sc.names[k], a, b + 37); c.fillStyle = '#fff'; c.fillText(sc.names[k], a, b + 37); }
  return cv;
}

function roads(c, m, P) {
  const lines = [];
  for (const [a, b, d, e] of m.links) { const l = lines[lines.length - 1], z = l?.[l.length - 1]; if (z && z[0] === a && z[1] === b) l.push([d, e]); else lines.push([[a, b], [d, e]]); }
  const curve = (pts) => { const q = pts.map(([x, y]) => center(x, y)); c.moveTo(...q[0]); for (let i = 1; i < q.length - 1; i++) c.quadraticCurveTo(...q[i], (q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2); c.lineTo(...q[q.length - 1]); };
  const draw = (style, width, dx = 0, dy = 0) => { c.save(); c.translate(dx, dy); c.strokeStyle = style; c.lineWidth = width; c.beginPath(); lines.forEach(curve); c.stroke(); c.restore(); };
  // Stone embankment, only where the road crosses water.
  c.save(); c.beginPath(); for (const k of m.road) { const [x, y] = unkey(k); if ('ws'.includes(m.t(x, y))) hexPath(c, x, y, R * 1.22); } c.clip();
  draw('rgba(8,30,36,.45)', 22, 4, 5); draw('#6d675a', 21); draw('#99907c', 16, -1, -1); c.setLineDash([2, 5]); draw('#565145', 19.5); c.setLineDash([]); c.restore();
  draw(P.snow ? 'rgba(92,92,84,.5)' : 'rgba(58,44,24,.5)', 10); draw(P.snow ? '#b9b3a4' : '#bda777', 7.4); draw(P.snow ? '#8f8778' : '#927a50', 3.6); draw(P.snow ? '#c6c1b4' : '#c7b385', 1.7);
}

function decorate(c, m, P, x, y) {
  const t = m.t(x, y), [a, b] = center(x, y), r = (i) => hash(x * 31 + i, y * 17 + i * 7), road = m.road.has(`${x},${y}`);
  const shade = 'rgba(10,20,16,.42)', dot = (px, py, q, f) => { c.fillStyle = f; c.beginPath(); c.arc(px, py, q, 0, 7); c.fill(); };
  if (t === 'f') {
    const l = Array.from({ length: 30 }, (_, i) => { const an = r(i) * 6.28, d = Math.sqrt(r(i + 40)) * 35; return [a + Math.cos(an) * d, b + Math.sin(an) * d, 4 + r(i + 80) * 3.6, i]; }).filter(([px, py]) => !road || Math.abs(py - b) > 9).sort((p, q) => p[1] - q[1]);
    for (const [px, py, q, i] of l) {
      c.fillStyle = shade; c.beginPath(); c.ellipse(px + q * 0.9, py + q * 0.8, q * 1.35, q * 0.85, 0.7, 0, 7); c.fill();
      const f = P.trees[i % (r(3) > 0.6 ? 4 : 3)]; dot(px, py, q, f); c.globalAlpha = 0.3; dot(px + q * 0.25, py + q * 0.3, q * 0.7, '#0c1a10'); c.globalAlpha = 1;
      dot(px - q * 0.12, py - q * 0.15, q * 0.68, f); c.globalAlpha = P.snow ? 0.85 : 0.35; dot(px - q * 0.32, py - q * 0.38, q * 0.42, P.snow ? '#f4f8f8' : '#f6e9a2'); c.globalAlpha = 1;
    }
  }
  if (t === '.' && !road && r(1) > 0.55) for (let i = 0; i < 4; i++) { const px = a - 26 + r(i + 4) * 52, py = b - 24 + r(i + 14) * 46; dot(px + 1.6, py + 1.5, 2.4, 'rgba(20,28,16,.3)'); dot(px, py, 2.1, P.trees[2]); }
  if (t === 'm') for (let i = 0; i < 26; i++) { const px = a - 32 + r(i) * 64, py = b - 29 + r(i + 30) * 58; c.strokeStyle = i % 3 ? (P.snow ? '#8d8a68' : '#58653a') : '#b3a562'; c.lineWidth = 1.1; c.beginPath(); for (const o of [-2.4, 0, 2.4]) { c.moveTo(px, py); c.lineTo(px + o, py - 5 - r(i + 9) * 3); } c.stroke(); }
  if (t === 's') for (let i = 0; i < 4; i++) { c.strokeStyle = 'rgba(255,255,255,.28)'; c.lineWidth = 1; const px = a - 26 + r(i) * 40, py = b - 24 + r(i + 9) * 46; c.beginPath(); c.moveTo(px, py); c.quadraticCurveTo(px + 7, py - 3, px + 14 + r(i) * 6, py); c.stroke(); }
  if (t === 't') {
    const l = Array.from({ length: 13 }, (_, i) => { const an = i * 2.4 + r(0) * 6, d = 9 + Math.sqrt(i / 13) * 23; return [a + Math.cos(an) * d, b + Math.sin(an) * d * 0.92 - 2, 9 + r(i + 18) * 6, 6.5 + r(i + 27) * 2.5, (r(i + 60) > 0.5 ? 0.35 : 1.92) + (r(i + 50) - 0.5) * 0.3, i]; }).sort((p, q) => p[1] - q[1]);
    for (const [px, py, bw, bh, an, i] of l) house(c, px, py, bw, bh, an, P.roofs[Math.floor(r(i + 5) * 3)]);
    c.fillStyle = shade; c.fillRect(a + 1, b - 5, 17, 9); house(c, a, b - 3, 15, 8, 0, '#cfc6ae'); dot(a - 8, b - 3, 4.8, '#43555a'); dot(a - 9, b - 4.2, 2.6, '#7f979b');
  }
  if (t === 'b') {
    const zig = (dx, dy, col, wd) => { c.strokeStyle = col; c.lineWidth = wd; c.beginPath(); for (let i = 0; i <= 8; i++) c.lineTo(a + dx + (i % 2 ? 6 : -6), b + dy - 32 + i * 8); c.stroke(); };
    zig(1.5, 1.5, 'rgba(20,16,8,.35)', 9); zig(0, 0, P.snow ? '#b3a893' : '#a38d63', 8); zig(0.5, 0.5, '#33291c', 4);
    for (const [ox, oy] of [[-3, -17], [2, 13]]) { c.fillStyle = shade; c.fillRect(a + ox - 6, b + oy - 4, 19, 15); c.fillStyle = '#8c8e85'; c.beginPath(); c.roundRect(a + ox - 9, b + oy - 7, 18, 14, 3); c.fill(); c.fillStyle = P.snow ? '#eef2f2' : '#b1b2a7'; c.beginPath(); c.roundRect(a + ox - 8, b + oy - 6, 14, 10, 2); c.fill(); c.fillStyle = '#1c1f1c'; c.fillRect(a + ox - 9, b + oy - 3, 2.5, 6); }
    c.strokeStyle = 'rgba(48,40,32,.75)'; c.lineWidth = 0.8; for (const e of [-23, 22]) { c.beginPath(); for (let i = 0; i < 13; i++) { c.moveTo(a + e - 2.4, b - 30 + i * 5); c.lineTo(a + e + 2.4, b - 26 + i * 5); c.moveTo(a + e + 2.4, b - 30 + i * 5); c.lineTo(a + e - 2.4, b - 26 + i * 5); } c.stroke(); }
  }
  if (t === 'a') { c.save(); c.translate(a, b); c.rotate(-0.45); c.fillStyle = P.snow ? '#aeb2ab' : '#a59a72'; c.beginPath(); c.roundRect(-34, -9, 68, 18, 5); c.fill(); c.strokeStyle = 'rgba(70,62,40,.5)'; c.lineWidth = 1.4; for (const o of [-4, -1.5, 2, 4.5]) { c.beginPath(); c.moveTo(-30, o); c.lineTo(30, o); c.stroke(); } c.restore(); house(c, a + 10, b + 17, 17, 9, -0.45, '#6d7566'); }
}
function house(c, x, y, w, h, an, roof) {
  c.save(); c.translate(x + 2.6, y + 3); c.rotate(an); c.fillStyle = 'rgba(12,16,16,.45)'; c.fillRect(-w / 2 - 0.5, -h / 2 - 0.5, w + 2, h + 2); c.restore();
  c.save(); c.translate(x, y); c.rotate(an); c.fillStyle = roof; c.fillRect(-w / 2, -h / 2, w, h);
  c.fillStyle = 'rgba(255,240,205,.24)'; c.fillRect(-w / 2, -h / 2, w, h / 2); c.fillStyle = 'rgba(16,12,20,.3)'; c.fillRect(-w / 2, 0, w, h / 2);
  c.strokeStyle = 'rgba(255,250,230,.55)'; c.lineWidth = 0.7; c.beginPath(); c.moveTo(-w / 2, 0); c.lineTo(w / 2, 0); c.stroke(); c.fillStyle = '#4b3a34'; c.fillRect(w / 5, -h / 3, 1.8, 1.8); c.restore();
}
