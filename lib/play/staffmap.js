// The battlefield as a staff map: a printed topographic sheet (heights, woods, water, roads, a kilometre grid) and the situation drawn
// over it with coloured pencil. Our own side is blue and the enemy red, as FM 21-30 (October 1943) has it, whichever army you lead.
import { SCENARIOS, TYPES } from '../game/data.js';
import * as E from '../game/engine.js';
import { BOARD, HEX, center, hexAt } from '../three/land.js';
import { ICONS } from './symbols.js';
import { ARMS, FRAME, armOf, scaleOf, sizeMark, sizeOf } from './mapsigns.js';

export const BLUE = '#1f4e8c', RED = '#b3261e';
const PAPER = [231, 225, 205], SNOW = [236, 236, 230], WOOD = [187, 203, 158], WATER = [164, 194, 207], MARSH = [198, 212, 200], BUILT = [206, 186, 168];
const font = (px, w = 600) => `${w} ${px}px ${getComputedStyle(document.body).getPropertyValue('--body') || 'sans-serif'}, sans-serif`;
const nice = (range) => [2, 5, 10, 20, 50, 100].find((s) => range / s <= 14) || 200;

// lines of equal height through a field of nx by ny points, joined into runs of points
export function contour(f, nx, ny, level) {
  const ends = new Map(), key = (p) => Math.round(p[0] * 1000) + '_' + Math.round(p[1] * 1000), add = (a, b) => {
    const ka = key(a), kb = key(b); if (ka === kb) return; const p = ends.get(ka), q = ends.get(kb);
    if (p && p === q) { p.push(p[0] === p.at(-1) ? a : p[0]); ends.delete(ka); ends.delete(kb); return; }
    if (!p && !q) { const l = [a, b]; ends.set(ka, l); ends.set(kb, l); all.add(l); return; }
    if (p && !q) { key(p.at(-1)) === ka ? p.push(b) : p.unshift(b); ends.delete(ka); ends.set(kb, p); return; }
    if (q && !p) { key(q.at(-1)) === kb ? q.push(a) : q.unshift(a); ends.delete(kb); ends.set(ka, q); return; }
    const l = key(p.at(-1)) === ka ? p : p.reverse(), r = key(q[0]) === kb ? q : q.reverse(); l.push(...r); all.delete(q); ends.delete(ka); ends.delete(kb); ends.set(key(l.at(-1)), l); ends.set(key(l[0]), l);
  }, all = new Set();
  for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const v = [f[j * nx + i], f[j * nx + i + 1], f[(j + 1) * nx + i + 1], f[(j + 1) * nx + i]].map((n) => (n === level ? n + 1e-6 : n) - level), P = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], cut = [];
    for (let e = 0; e < 4; e++) { const a = v[e], b = v[(e + 1) % 4]; if (a > 0 !== b > 0) { // always worked out from the same end, so that neighbouring squares meet exactly
      const [p, q, s, t] = e < 2 ? [P[e], P[(e + 1) % 4], a, b] : [P[(e + 1) % 4], P[e], b, a], k = s / (s - t); cut.push([p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k]); } }
    if (cut.length === 2) add(cut[0], cut[1]); else if (cut.length === 4) { add(cut[0], cut[1]); add(cut[2], cut[3]); }
  }
  return [...all];
}
const soft = (l, n = 2) => { for (; n-- > 0;) { const o = [l[0]]; for (let i = 1; i < l.length; i++) { const [a, b] = l[i - 1], [c, d] = l[i]; o.push([a * 0.75 + c * 0.25, b * 0.75 + d * 0.25], [a * 0.25 + c * 0.75, b * 0.25 + d * 0.75]); } o.push(l.at(-1)); l = o; } return l; };
const trace = (g, l) => { g.beginPath(); l.forEach(([x, y], i) => g[i ? 'lineTo' : 'moveTo'](x, y)); };

// ---- the printed sheet, drawn once for a battle and a width
export function sheet(L, scn, W, H) {
  const sc = SCENARIOS[scn], m = E.getMap(scn), n = L.near, c = document.createElement('canvas'), k = W / BOARD[0], u = W / 1000; c.width = W; c.height = H; const g = c.getContext('2d'), at = (x, z) => [x * k, z * k], hex = ([x, y]) => at(...center(x, y));
  // tints, from the land cover and the height
  const pw = 480, ph = Math.round(pw * H / W), im = new ImageData(pw, ph), ground = L.snow ? SNOW : PAPER;
  for (let j = 0; j < ph; j++) for (let i = 0; i < pw; i++) {
    const x = (i + 0.5) / pw * BOARD[0], z = (j + 0.5) / ph * BOARD[1], v = L.coverAt(x, z), q = hexAt(x, z), t = q && m.t(...q);
    const col = (L.sea && L.ground(x, z) < 0.02) || v === 80 || t === 'w' ? WATER : v === 10 || t === 'f' ? WOOD : v === 90 || t === 'm' ? MARSH : v === 50 || t === 't' ? BUILT : ground, o = (j * pw + i) * 4; im.data.set([...col, 255], o);
  }
  const t = document.createElement('canvas'); t.width = pw; t.height = ph; t.getContext('2d').putImageData(im, 0, 0); g.imageSmoothingQuality = 'high'; g.drawImage(t, 0, 0, W, H);
  g.lineJoin = g.lineCap = 'round';
  // contour lines in metres, every fifth one heavier and numbered
  const gx = 180, gz = Math.round(gx * H / W), F = new Float32Array(gx * gz); let lo = 1e9, hi = -1e9;
  for (let j = 0; j < gz; j++) for (let i = 0; i < gx; i++) { const y = L.ground(i / (gx - 1) * BOARD[0], j / (gz - 1) * BOARD[1]) / L.k + L.base; F[j * gx + i] = y; lo = Math.min(lo, y); hi = Math.max(hi, y); }
  const step = nice(hi - lo), tags = [];
  for (let a = Math.max(L.sea ? step : -1e9, Math.ceil(lo / step) * step); a < hi; a += step) {
    const main = Math.round(a / step) % 5 === 0; g.strokeStyle = main ? '#9a6a3c' : '#b08a5ccc'; g.lineWidth = (main ? 1.5 : 0.8) * u;
    for (const l of contour(F, gx, gz, a)) { if (l.length < 8) continue; const P = soft(l.map(([i, j]) => [i / (gx - 1) * W, j / (gz - 1) * H]), 1); trace(g, P); g.stroke(); if (main && P.length > 90) tags.push([P, a]); }
  }
  // water, rails, roads
  g.strokeStyle = '#5e93ad'; g.lineWidth = 3.4 * u; for (const r of L.rivers || []) { trace(g, r.map(([x, , z]) => at(x, z))); g.stroke(); }
  for (const r of sc.rails || []) { const P = soft(r.map(hex)); g.strokeStyle = '#2b2a28'; g.lineWidth = 1.5 * u; trace(g, P); g.stroke(); g.lineWidth = 5 * u; g.lineCap = 'butt'; g.setLineDash([1.3 * u, 9 * u]); trace(g, P); g.stroke(); g.setLineDash([]); g.lineCap = 'round'; }
  for (const [w, col] of [[4.2, '#4a4038'], [2.4, '#d98f6a']]) { g.strokeStyle = col; g.lineWidth = w * u; g.beginPath(); for (const [a, b, x, y] of m.links) { g.moveTo(...hex([a, b])); g.lineTo(...hex([x, y])); } g.stroke(); }
  g.font = font(11 * u); g.textAlign = 'center'; g.textBaseline = 'middle';
  for (const [P, a] of tags.slice(0, 40)) { const [x, y] = P[P.length >> 1]; g.lineWidth = 4 * u; g.strokeStyle = '#e7e1cd'; g.strokeText(a, x, y); g.fillStyle = '#80552d'; g.fillText(a, x, y); }
  // the kilometre grid, numbered along the edges
  const km = HEX / sc.hexKm, every = [1, 2, 5, 10].find((e) => BOARD[0] / km / e <= 14) || 20, G = every * km * k; g.strokeStyle = '#3a3f4570'; g.lineWidth = 1 * u; g.beginPath(); for (let x = G; x < W; x += G) { g.moveTo(x, 0); g.lineTo(x, H); } for (let y = H - G; y > 0; y -= G) { g.moveTo(0, y); g.lineTo(W, y); } g.stroke();
  g.font = font(13 * u, 700); const num = (s, x, y) => { g.lineWidth = 4 * u; g.strokeStyle = '#e7e1cd'; g.strokeText(s, x, y); g.fillStyle = '#3a3f45'; g.fillText(s, x, y); }, two = (v) => String(v % 100).padStart(2, '0');
  for (let x = G, i = 1; x < W - 8 * u; x += G, i++) num(two(10 + i * every), x, H - 11 * u); for (let y = H - G, i = 1; y > 24 * u; y -= G, i++) num(two(40 + i * every), 13 * u, y);
  for (const [q, name] of Object.entries(sc.names)) { if (sc.objectives.includes(q)) continue; const [x, y] = hex(E.unkey(q)); g.font = font(14 * u); g.lineWidth = 3.5 * u; g.strokeStyle = '#efead9e0'; const X = Math.min(W - g.measureText(name).width / 2 - 4 * u, Math.max(g.measureText(name).width / 2 + 24 * u, x)); g.strokeText(name, X, y + 17 * u); g.fillStyle = '#1d1c1a'; g.fillText(name, X, y + 17 * u); }
  return { c, every };
}

// ---- the situation over it
// The front line runs where our nearest unit or place is as near as the enemy's nearest known one.
export function front(own, foe, k, W, H, land = () => true) {
  if (!own.length || !foe.length) return []; const nx = 110, ny = Math.round(nx * H / W), F = new Float32Array(nx * ny), D = new Float32Array(nx * ny), hex = HEX * k;
  const near = (P, x, y) => { let s = 0; for (const [a, b] of P) s += Math.exp(-Math.hypot(a - x, b - y) / hex * 2.2); return -Math.log(s + 1e-30) / 2.2; }; // a soft minimum, so that the line does not zigzag
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = i / (nx - 1) * W, y = j / (ny - 1) * H, a = near(own, x, y), b = near(foe, x, y); F[j * nx + i] = b - a; D[j * nx + i] = Math.min(a, b); }
  const out = []; for (const l of contour(F, nx, ny, 0)) { let run = []; for (const p of l) { if (D[Math.round(p[1]) * nx + Math.round(p[0])] < 4.2 && land(p[0] / (nx - 1) * W, p[1] / (ny - 1) * H)) run.push([p[0] / (nx - 1) * W, p[1] / (ny - 1) * H]); else { if (run.length > 5) out.push(run); run = []; } } if (run.length > 5) out.push(run); }
  return out.map((l) => { l = soft(l, 2); const i = l.length >> 1, [x, y] = l[i], [a, b] = l[i + 1] || l[i - 1], nx2 = -(b - y), ny2 = a - x, q = Math.hypot(nx2, ny2) || 1, X = x + nx2 / q * hex * 0.4, Y = y + ny2 / q * hex * 0.4; return near(own, X, Y) < near(foe, X, Y) ? l : l.reverse(); }); // our side on the left hand of travel
}
function hatched(g, l, side, col, w, gap) {
  // the line stands off a little to its own side, with its strokes behind it
  const P = l.map(([x, y], i) => { const [a, b] = l[Math.max(0, i - 1)], [c, d] = l[Math.min(l.length - 1, i + 1)], q = Math.hypot(c - a, d - b) || 1; return [x - (d - b) / q * gap * side, y + (c - a) / q * gap * side, -(d - b) / q * side, (c - a) / q * side]; });
  g.strokeStyle = col; g.lineWidth = w; trace(g, P); g.stroke(); g.lineWidth = w * 0.7; g.beginPath(); let run = 0;
  for (let i = 1; i < P.length; i++) { const [a, b] = P[i - 1], [x, y, nx, ny] = P[i]; run += Math.hypot(x - a, y - b); if (run < w * 3.2) continue; run = 0; g.moveTo(x, y); g.lineTo(x + (nx + ny * 0.45 * side) * w * 3, y + (ny - nx * 0.45 * side) * w * 3); } g.stroke();
}
function arrow(g, [ax, ay], [bx, by], col, w) {
  const l = Math.hypot(bx - ax, by - ay) || 1, ux = (bx - ax) / l, uy = (by - ay) / l, nx = -uy, ny = ux, head = Math.min(l * 0.5, w * 2.4), bend = l * 0.1, p = (t, o) => { const s = Math.sin(t * Math.PI) * bend + o; return [ax + ux * l * t + nx * s, ay + uy * l * t + ny * s]; }, q = 1 - head / l;
  const L1 = [], R1 = []; for (let i = 0; i <= 10; i++) { const t = i / 10 * q, r = w * (0.62 - 0.22 * i / 10); L1.push(p(t, r)); R1.unshift(p(t, -r)); }
  trace(g, [...L1, p(q, w * 1.05), [bx, by], p(q, -w * 1.05), ...R1]); g.closePath(); g.fillStyle = col + '59'; g.fill(); g.strokeStyle = col; g.lineWidth = w * 0.17; g.stroke();
}
export function unitBox(g, type, x, y, w, col, scale, paper = '#f3efe2') {
  const s = w / 32, a = ARMS[armOf(type)], m = sizeMark(sizeOf(type, scale)); g.save(); g.translate(x - 18 * s, y - 12 * s); g.scale(s, s); g.lineJoin = g.lineCap = 'round'; g.fillStyle = paper; const f = new Path2D(FRAME); g.fill(f);
  if (m.line || m.fill) { g.strokeStyle = paper; g.lineWidth = 6; g.stroke(new Path2D(m.line)); g.strokeStyle = col; g.lineWidth = 2.6; g.stroke(new Path2D(m.line)); }
  g.strokeStyle = g.fillStyle = col; g.lineWidth = 2.6; g.stroke(f); g.lineWidth = 2.2; if (a.line) g.stroke(new Path2D(a.line)); g.fill(new Path2D((a.fill || '') + m.fill)); g.restore();
}
export function situation(g, play, W, H, big) {
  const st = play.stage, { L } = st.land, b = play.s, sc = SCENARIOS[b.scn], k = W / BOARD[0], u = W / 1000, at = (x, y) => center(x, y).map((n) => n * k), col = (side) => (side === b.human ? BLUE : RED), vis = play.vis || E.visibleHexes(b, b.human), units = b.units.filter((q) => E.canSee(b, b.human, q, vis));
  const line = (side) => [...units.filter((q) => q.side === side && !E.isAir(q) && TYPES[q.type].mc !== 'sea').map((q) => at(q.x, q.y)), ...sc.objectives.filter((o) => b.owner[o] === side).map((o) => at(...E.unkey(o)))];
  for (const l of front(line(b.human), line(b.human === 'A' ? 'G' : 'A'), k, W, H, L.sea ? (x, y) => L.ground(x / k, y / k) > 0.02 : undefined)) { hatched(g, l, -1, BLUE, (big ? 3 : 5) * u, (big ? 2.6 : 4) * u); hatched(g, l, 1, RED, (big ? 3 : 5) * u, (big ? 2.6 : 4) * u); }
  for (const o of sc.objectives) { // an objective: a ring in the colour of who holds it, and its name
    const [x, y] = at(...E.unkey(o)), r = W / BOARD[0] * HEX * 0.78; g.strokeStyle = col(b.owner[o]); g.lineWidth = (big ? 3 : 6) * u; g.fillStyle = col(b.owner[o]) + '24'; g.beginPath(); g.ellipse(x, y, r * 1.15, r, 0, 0, 7); g.fill(); g.stroke();
  }
  const attacks = big ? (play.arrows || []).filter((a) => a.turn >= b.turn - 1).map((a) => { // from behind the start to the edge of the hex that was struck
    const p = at(...a.from), q = at(...a.to), l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, back = HEX * k * (l > HEX * k * 1.5 ? 0.3 : 0.75), n = HEX * k * 0.3; return [[p[0] - (q[0] - p[0]) / l * back, p[1] - (q[1] - p[1]) / l * back], [q[0] - (q[0] - p[0]) / l * n, q[1] - (q[1] - p[1]) / l * n], col(a.side)]; }) : [];
  for (const [p, q, c] of attacks) arrow(g, p, q, c, 12 * u);
  const w = HEX * k * (big ? 0.84 : 0.95); for (const q of [...units].sort((p, r) => p.y - r.y || E.isAir(p) - E.isAir(r))) { const [x, y] = at(q.x, q.y); if (!big) { const r = E.isAir(q) ? w * 0.28 : w * 0.4; g.fillStyle = col(q.side); g.strokeStyle = '#f3efe2'; g.lineWidth = 2 * u; g.beginPath(); if (E.isAir(q)) g.arc(x, y - w * 0.3, r, 0, 7); else g.rect(x - r, y - r * 0.68, r * 2, r * 1.36); g.fill(); g.stroke(); continue; } unitBox(g, q.type, x, y - (E.isAir(q) ? HEX * k * 0.3 : 0), w, col(q.side), scaleOf(b.scn, q.type)); }
  for (const f of st.land.fields) if (f.side) { // an airfield: an aircraft in a ring, in the colour of its side
    const r = (big ? 12 : 27) * u, x = f.x * k, y = f.z * k + HEX * k * 0.45; g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = '#f3efe2'; g.fill(); g.strokeStyle = col(f.side); g.lineWidth = r * 0.18; g.stroke(); g.save(); g.translate(x - r * 0.72, y - r * 0.72); g.scale(r * 0.06, r * 0.06); g.fillStyle = col(f.side); g.fill(new Path2D(ICONS.plane.match(/ d="([^"]+)"/)[1])); g.restore();
  }
  for (const [p, q, c] of attacks) { const l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, x = (q[0] - p[0]) / l, y = (q[1] - p[1]) / l, r = 9 * u; trace(g, [q, [q[0] - (x * 1.5 - y * 0.75) * r, q[1] - (y * 1.5 + x * 0.75) * r], [q[0] - (x * 1.5 + y * 0.75) * r, q[1] - (y * 1.5 - x * 0.75) * r]]); g.closePath(); g.lineWidth = 2.5 * u; g.strokeStyle = '#f3efe2'; g.stroke(); g.fillStyle = c; g.fill(); }
  if (big) for (const o of sc.objectives) { const [x, y] = at(...E.unkey(o)), r = HEX * k * 0.78; const n = sc.names[o].toUpperCase(); g.font = font(16 * u, 700); g.textAlign = 'center'; g.textBaseline = 'middle'; const w = g.measureText(n).width / 2 + 5 * u, X = Math.min(W - w, Math.max(w, x)), Y = y + r + 13 * u > H - 14 * u ? y - r - 13 * u : y + r + 13 * u; g.lineWidth = 5 * u; g.strokeStyle = '#efead9'; g.strokeText(n, X, Y); g.fillStyle = col(b.owner[o]); g.fillText(n, X, Y); }
  const P = [[0, 0], [st.w, 0], [st.w, st.h], [0, st.h]].map(([a, d]) => st.hit(a, d)); if (P.every(Boolean)) { g.strokeStyle = '#14161a'; g.lineWidth = (big ? 2.4 : 6) * u; g.setLineDash(big ? [9 * u, 6 * u] : []); g.beginPath(); P.forEach(([x, z], i) => g[i ? 'lineTo' : 'moveTo'](x * k, z * k)); g.closePath(); g.stroke(); g.setLineDash([]); }
}
