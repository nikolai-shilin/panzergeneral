// The maps of the menu: what is drawn on them and where, for a window of a given size. Only numbers and text, drawn by components/Atlas.jsx.
import { ATLAS } from '../game/atlas.js';
import { CAMPAIGNS, MENU, SCENARIOS } from '../game/data.js';

// short forms, for signs and buttons
export const shortSeason = (s) => s.replace(/(\d{4}) to \d\d(\d\d)/, '$1/$2').replace(/ and (\w+) (\d)/, ', $1 $2');
const plain = (b) => SCENARIOS[b].title.replace(/^The /, '').replace(/^./, (l) => l.toUpperCase());

// the way of an army: one point in the middle of the battles of each chapter, null for a chapter that is off the map
export const road = (id, m) => CAMPAIGNS[id].chapters.map((c) => { const p = c.battles.map((b) => ATLAS[m].at[b]).filter(Boolean); return p.length ? [0, 1].map((i) => p.reduce((a, q) => a + q[i], 0) / p.length) : null; });
export function curve(points) {
  const P = points.filter(Boolean).filter((p, i, a) => !i || Math.hypot(p[0] - a[i - 1][0], p[1] - a[i - 1][1]) > 6), n = (v) => v.toFixed(1); if (P.length < 2) return ''; let d = `M${P[0].map(n).join(' ')}`;
  for (let i = 0; i < P.length - 1; i++) { const a = P[i - 1] || P[i], b = P[i], c = P[i + 1], e = P[i + 2] || c, t = 0.15; d += `C${[b[0] + (c[0] - a[0]) * t, b[1] + (c[1] - a[1]) * t, c[0] - (e[0] - b[0]) * t, c[1] - (e[1] - b[1]) * t, c[0], c[1]].map(n).join(' ')}`; }
  return d;
}
// the part of a map that shows all the points in a window of W by H, with some room round them: x, y, width, height
// If the map is not large enough for that, `mind` stays in the middle.
export function region(m, points, W, H, room, mind = points) {
  const { high } = ATLAS[m], [x0, x1, y0, y1] = [0, 1].flatMap((i) => { const v = points.map((p) => p[i]); return [Math.min(...v), Math.max(...v)]; }); let w = Math.max(40, (x1 - x0) * (1 + room)), h = Math.max(40, (y1 - y0) * (1 + room));
  if (w / h < W / H) w = h * W / H; else h = w * H / W; const k = Math.min(1, 1600 / w, high / h), fit = (v, most) => Math.max(0, Math.min(most, v)); w *= k; h *= k;
  const mid = [0, 1].map((i) => { const all = points.map((p) => p[i]), few = mind.map((p) => p[i]), a = Math.min(...all) - 20, b = Math.max(...all) + 20, size = [w, h][i]; return b - a <= size ? (a + b) / 2 : Math.max(a + size / 2, Math.min(b - size / 2, (Math.min(...few) + Math.max(...few)) / 2)); }); return [fit(mid[0] - w / 2, 1600 - w), fit(mid[1] - h / 2, high - h), w, h];
}
// a small map for a list: only the way and its battles
export function small(id, W, H) {
  const at = Object.values(ATLAS[id].at), R = region(id, at, W, H, 0.32), way = road(id, id).filter(Boolean); return { R, u: R[2] / W, at, d: curve(way), from: way[0], to: way.at(-1) };
}

const lonOf = (x, [x0, , w]) => (x0 + x / 1600 * w) * 360 - 180, latOf = (y, [, y0, w]) => Math.atan(Math.sinh(Math.PI * (1 - 2 * (y0 + y / 1600 * w)))) * 180 / Math.PI;
const xOf = (lon, [x0, , w]) => ((lon + 180) / 360 - x0) / w * 1600, yOf = (lat, [, y0, w]) => ((1 - Math.asinh(Math.tan(lat * Math.PI / 180)) / Math.PI) / 2 - y0) / w * 1600;
const steps = (from, to, by) => { const out = []; for (let v = Math.ceil(from / by) * by; v <= to; v += by) out.push(v); return out; };

// m: which map. road: the campaign whose way is lit. chapter: on the map of a campaign, its chapters are numbered and this one is lit.
// pins: battles to name, pin: the one that is chosen. all: the ways of all campaigns and every battle, faintly. corner: pixels at the
// upper left that a switch covers.
export function layout(m, W, H, { id, chapter = -1, pins = [], pin, all, corner = [0, 0] }) {
  const M = ATLAS[m], whole = m === 'all', tight = W < 480, points = Object.values(M.at), mind = (pin ? [pin] : whole && id ? CAMPAIGNS[id].battles : id && chapter >= 0 ? CAMPAIGNS[id].chapters[chapter].battles : []).map((b) => M.at[b]).filter(Boolean), R = region(m, points, W, H, whole ? 0.05 : tight ? 0.36 : 0.3, mind.length ? mind : points), u = R[2] / W, taken = [], out = { R, u, high: M.high, signs: [], nodes: [], leads: [], names: [], towns: [] };
  const free = (x, y, w, h) => !taken.some((b) => Math.abs(b[0] - x) < (b[2] + w) / 2 && Math.abs(b[1] - y) < (b[3] + h) / 2), take = (...b) => taken.push(b), inside = (x, y, w, h) => x - w / 2 > R[0] + 3 * u && x + w / 2 < R[0] + R[2] - 3 * u && y - h / 2 > R[1] + 3 * u && y + h / 2 < R[1] + R[3] - 3 * u;
  const [cw, ch] = corner; if (cw) take(R[0] + cw * u / 2, R[1] + ch * u / 2, cw * u, ch * u);
  // a sign near a point, on the first side where there is room for it
  const sign = (p, text, { year = '', on = false, off = 12, tries = 1, must = false, key = text }) => {
    if (p[0] < R[0] - 1 || p[0] > R[0] + R[2] + 1 || p[1] < R[1] - 1 || p[1] > R[1] + R[3] + 1) return; // off the part of the map on show
    const w = (text.length * 6.9 + (year ? 46 : 16)) * u, h = 21 * u; let at = null;
    for (let k = 0; k < tries && !at; k++) for (const [x, y] of [[p[0], p[1] - off * u - h / 2 - k * 24 * u], [p[0], p[1] + off * u + h / 2 + k * 24 * u], [p[0] + off * u + w / 2, p[1]], [p[0] - off * u - w / 2, p[1]]]) { const X = Math.max(R[0] + w / 2 + 5 * u, Math.min(R[0] + R[2] - w / 2 - 5 * u, x)); if (Math.abs(X - x) < w / 2 && free(X, y, w, h) && inside(X, y, w, h)) { at = [X, y]; break; } }
    if (!at && must) at = [Math.max(R[0] + w / 2 + 5 * u, Math.min(R[0] + R[2] - w / 2 - 5 * u, p[0])), p[1] - off * u - h / 2 > R[1] ? p[1] - off * u - h / 2 : p[1] + off * u + h / 2];
    if (!at) return; take(...at, w, h); if (Math.hypot(at[0] - p[0], (at[1] - p[1])) > off * u + h) out.leads.push([...at, ...p]); out.signs.push({ key, x: at[0], y: at[1], w, h, text, year, on });
  };
  if (all) { out.others = !id ? [] : MENU.filter((k) => k !== id).map((k) => ({ id: k, d: curve(road(k, m)) })); out.dots = points; }
  if (id) {
    const c = CAMPAIGNS[id], way = road(id, m), ends = way.filter(Boolean); out.d = curve(way); out.battles = c.battles.filter((b) => M.at[b]).map((b) => [b, ...M.at[b], !!c.chapters[chapter]?.battles.includes(b)]);
    if (chapter < 0) { out.from = ends[0]; out.to = ends.at(-1); for (const p of [out.from, out.to]) take(...p, 18 * u, 18 * u); const y = (b) => SCENARIOS[b].date.match(/\d{4}(?!.*\d{4})/)[0], first = c.battles.find((b) => M.at[b]), last = c.battles.findLast((b) => M.at[b]); sign(out.to, plain(last), { year: y(last), must: true, key: 'to' }); sign(out.from, plain(first), { year: y(first), must: true, key: 'from' }); }
    else {
      const r = (tight ? 11 : 13) * u, N = way.map((p, i) => p && { i, x: p[0], y: p[1], p }).filter(Boolean); // numbers that would cover each other move apart
      for (let k = 0; k < 300; k++) for (const a of N) for (const b of N) if (a.i < b.i) { const dx = b.x - a.x || 0.1, dy = b.y - a.y || 0.1, l = Math.hypot(dx, dy), q = 2.25 * r - l; if (q > 0) { a.x -= dx / l * q / 2; a.y -= dy / l * q / 2; b.x += dx / l * q / 2; b.y += dy / l * q / 2; } }
      for (const n of N) { n.x = Math.max(R[0] + r * 1.3, Math.min(R[0] + R[2] - r * 1.3, n.x)); n.y = Math.max(R[1] + r * 1.3, Math.min(R[1] + R[3] - r * 1.3, n.y)); take(n.x, n.y, 2.2 * r, 2.2 * r); if (Math.hypot(n.x - n.p[0], n.y - n.p[1]) > r * 0.7) out.leads.push([n.x, n.y, ...n.p]); out.nodes.push({ n: n.i, x: n.x, y: n.y, r, on: n.i === chapter }); }
      for (const n of [...N].sort((a, b) => (b.i === chapter) - (a.i === chapter))) sign([n.x, n.y], shortSeason(c.chapters[n.i].season), { on: n.i === chapter, off: tight ? 14 : 16, key: `chapter ${n.i}` });
    }
  }
  if (pins.length) {
    const list = pins.filter((b) => M.at[b]).sort((a, b) => (b === pin) - (a === pin) || M.at[b][1] - M.at[a][1]); out.pins = list.map((b) => [b, ...M.at[b], b === pin]).reverse(); for (const b of list) take(...M.at[b], 9 * u, 9 * u);
    for (const b of list) if (!tight || b === pin) sign(M.at[b], plain(b), { on: b === pin, off: 9, tries: 4, must: b === pin, key: b });
  }
  for (const [n, x, y, kind] of M.names) { const px = kind === 'sea' ? 14 : tight ? 13.5 : 17, w = n.length * px * 0.82 * u, h = 20 * u; if (!free(x, y, w, h) || !inside(x, y, w, h)) continue; take(x, y, w, h); out.names.push({ n, x, y, kind, px }); }
  for (const [n, x, y, size] of [...M.towns].sort((a, b) => a[3] - b[3])) { if (size > 1 && (tight || whole)) continue; const w = (n.length * 6.6 + 14) * u, h = 16 * u; if (!free(x + w / 2, y, w + 8 * u, h) || !inside(x + w / 2, y, w, h)) continue; take(x + w / 2, y, w, h); out.towns.push({ n, x, y }); }
  // the degrees along the frame
  const by = [1, 2, 5, 10, 20].find((s) => W / ((lonOf(R[0] + R[2], M.box) - lonOf(R[0], M.box)) / s) > 38) || 20;
  out.lons = steps(lonOf(R[0], M.box), lonOf(R[0] + R[2], M.box), by).map((v) => ({ v, x: xOf(v, M.box) })).filter(({ x }) => x > R[0] + 12 * u && x < R[0] + R[2] - 12 * u); out.lats = steps(latOf(R[1] + R[3], M.box), latOf(R[1], M.box), by).map((v) => ({ v, y: yOf(v, M.box) })).filter(({ y }) => y > R[1] + 12 * u && y < R[1] + R[3] - 12 * u); return out;
}
// the nearest of some battles to a point on the map, no further away than `most`
export function nearest(m, battles, x, y, most) { let best = null, far = most; for (const b of battles) { const p = ATLAS[m].at[b], d = p ? Math.hypot(p[0] - x, p[1] - y) : 1e9; if (d < far) { far = d; best = b; } } return best; }
