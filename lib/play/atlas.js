// The maps of the menu: what is drawn on them and where, for a window of a given size. Only numbers and text, drawn by components/Atlas.jsx.
import { ATLAS } from '../game/atlas.js';
import { THEATRES } from '../game/theatres.js';
import { CAMPAIGNS, MENU, SCENARIOS } from '../game/data.js';

// short forms, for signs and buttons
export const shortSeason = (s) => s.replace(/(\d{4}) to \d\d(\d\d)/, '$1/$2').replace(/ and (\w+) (\d)/, ', $1 $2');
// A map is one of the menu's own (Europe, or a campaign for its small picture) or a sheet of the campaign maps, which shows a few chapters close by.
const sheets = new Map();
function mapOf(m) {
  if (ATLAS[m]) return ATLAS[m]; if (!sheets.has(m)) { const t = THEATRES[m], p = t.pad; sheets.set(m, { high: t.high + 2 * p, box: t.box, at: Object.fromEntries(Object.entries(t.at).map(([b, [x, y]]) => [b, [x, y + p]])), towns: t.towns.map(([n, x, y, k]) => [n, x, y + p, k]), names: t.names.map(([n, x, y, k]) => [n, x, y + p, k]) }); } return sheets.get(m);
}
export const sheetOf = (id, chapter) => { const b = CAMPAIGNS[id].chapters[chapter].battles[0]; return Object.keys(THEATRES).find((k) => k.replace(/-\d+$/, '') === id && THEATRES[k].at[b]); };
const plain = (b) => SCENARIOS[b].title.replace(/^The /, '').replace(/^./, (l) => l.toUpperCase());

// the way of an army: its first battle, a point amid the battles of each chapter, its last battle. The point is the median, so that one battle
// far away (Narvik, Keren) does not pull the way off to where nobody fought.
const median = (l) => { const v = [...l].sort((a, b) => a - b), k = v.length >> 1; return v.length % 2 ? v[k] : (v[k - 1] + v[k]) / 2; };
export function road(id, m) { const { at } = mapOf(m), c = CAMPAIGNS[id], own = c.battles.map((b) => at[b]).filter(Boolean); return [own[0], ...c.chapters.map((q) => q.battles.map((b) => at[b]).filter(Boolean)).filter((p) => p.length).map((p) => [0, 1].map((i) => median(p.map((q) => q[i])))), own.at(-1)]; }
// the same way without its small turns: a point that lies less than `slack` off the straight line between its neighbours is left out
export function direct(points, slack) {
  const P = points; if (P.length < 3) return P; const [a, b] = [P[0], P.at(-1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]); let far = 0, at = 0;
  P.forEach((p, i) => { const t = l ? Math.max(0, Math.min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / l ** 2)) : 0, d = Math.hypot(p[0] - a[0] - t * (b[0] - a[0]), p[1] - a[1] - t * (b[1] - a[1])); if (d > far) { far = d; at = i; } });
  return far > slack ? [...direct(P.slice(0, at + 1), slack), ...direct(P.slice(at), slack).slice(1)] : [a, b];
}
const n1 = (v) => v.toFixed(1), line = (P) => (P.length > 1 ? `M${P.map((p) => p.map(n1).join(' ')).join('L')}` : '');
// an arrow head of a given size with its tip at b, coming from a
const tip = (a, b, size) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, x = (b[0] - a[0]) / l * size, y = (b[1] - a[1]) / l * size; return `M${line([b, [b[0] - x - y * 0.6, b[1] - y + x * 0.6], [b[0] - x + y * 0.6, b[1] - y - x * 0.6]]).slice(1)}Z`; };
// arrow heads in the middle of the longer parts of a way, so that one sees which way it goes
const heads = (P, size) => P.slice(1).map((b, i) => { const a = P[i], l = Math.hypot(b[0] - a[0], b[1] - a[1]), t = 0.5 + size / 2 / l; return l > size * 4 ? tip(a, [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t], size) : ''; }).join('');
// the part of a map that shows all the points in a window of W by H, with some room round them: x, y, width, height
// If the map is not large enough for that, `mind` stays in the middle.
export function region(m, points, W, H, room, mind = points) {
  const { high } = mapOf(m), [x0, x1, y0, y1] = [0, 1].flatMap((i) => { const v = points.map((p) => p[i]); return [Math.min(...v), Math.max(...v)]; }); let w = Math.max(40, (x1 - x0) * (1 + room)), h = Math.max(40, (y1 - y0) * (1 + room));
  if (w / h < W / H) w = h * W / H; else h = w * H / W; const k = Math.min(1, 1600 / w, high / h), fit = (v, most) => Math.max(0, Math.min(most, v)); w *= k; h *= k;
  const mid = [0, 1].map((i) => { const all = points.map((p) => p[i]), few = mind.map((p) => p[i]), a = Math.min(...all) - 20, b = Math.max(...all) + 20, size = [w, h][i]; return b - a <= size ? (a + b) / 2 : Math.max(a + size / 2, Math.min(b - size / 2, (Math.min(...few) + Math.max(...few)) / 2)); }); return [fit(mid[0] - w / 2, 1600 - w), fit(mid[1] - h / 2, high - h), w, h];
}
// a small map for a list: only the way, from the first place to the last
export function small(id, W, H) {
  const way = road(id, id), R = region(id, way, W, H, 0.5), u = R[2] / W, P = direct(way, 7 * u); return { R, u, d: line(P), from: P[0], to: P.at(-1) };
}

// what the map of a chapter has to show: its battles, never less than a third of the sheet, and at the top some room for the switch
function around(id, m, chapter, top) {
  const own = CAMPAIGNS[id].chapters[chapter].battles.map((b) => mapOf(m).at[b]), [x, y] = [0, 1].map((i) => own.reduce((a, p) => a + p[i], 0) / own.length), ys = own.map((p) => p[1]), L = 260; return [...own, ...(top ? [[x, Math.min(...ys) - 60 - (Math.max(...ys) - Math.min(...ys)) * 0.12]] : []), [x - L, y - L], [x + L, y + L]];
}

const lonOf = (x, [x0, , w]) => (x0 + x / 1600 * w) * 360 - 180, latOf = (y, [, y0, w]) => Math.atan(Math.sinh(Math.PI * (1 - 2 * (y0 + y / 1600 * w)))) * 180 / Math.PI;
const xOf = (lon, [x0, , w]) => ((lon + 180) / 360 - x0) / w * 1600, yOf = (lat, [, y0, w]) => ((1 - Math.asinh(Math.tan(lat * Math.PI / 180)) / Math.PI) / 2 - y0) / w * 1600;
const steps = (from, to, by) => { const out = []; for (let v = Math.ceil(from / by) * by; v <= to; v += by) out.push(v); return out; };

// m: which map. id: the campaign whose way is lit, from its first battle to its last without the small turns. chapter: on its sheet of the
// campaign maps (sheetOf), only this chapter: its battles, numbered in their order.
// pins: battles to name, pin: the one that is chosen. all: every battle, faintly. corner: pixels at the
// upper left that a switch covers.
export function layout(m, W, H, { id, chapter = -1, pins = [], pin, all, corner = [0, 0] }) {
  const M = mapOf(m), whole = m === 'all', tight = W < 480, part = !whole && id && chapter >= 0, points = part ? around(id, m, chapter, corner[1] && !tight) : Object.values(M.at), mind = (pin ? [pin] : whole && id ? CAMPAIGNS[id].battles : id && chapter >= 0 ? CAMPAIGNS[id].chapters[chapter].battles : []).map((b) => M.at[b]).filter(Boolean), R = region(m, points, W, H, whole ? 0.05 : tight ? 0.4 : 0.34, mind.length ? mind : points), u = R[2] / W, taken = [], out = { src: ATLAS[m] ? `atlas/${m}.webp` : `theatre/${m}.webp`, R, u, high: M.high, signs: [], nodes: [], leads: [], names: [], towns: [] };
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
  if (all) out.dots = points;
  if (part) {
    const c = CAMPAIGNS[id], own = c.chapters[chapter].battles, r = (tight ? 10 : 12) * u, N = own.map((b, i) => M.at[b] && { b, i, x: M.at[b][0], y: M.at[b][1], p: M.at[b] }).filter(Boolean);
    for (let k = 0; k < 400; k++) for (const a of N) for (const b of N) if (a.i < b.i) { const dx = b.x - a.x || 0.1, dy = b.y - a.y || 0.1, l = Math.hypot(dx, dy), q = 3 * r - l; if (q > 0) { a.x -= dx / l * q / 2; a.y -= dy / l * q / 2; b.x += dx / l * q / 2; b.y += dy / l * q / 2; } } // numbers that would cover each other move apart
    for (const n of N) { n.x = Math.max(R[0] + r * 1.3, Math.min(R[0] + R[2] - r * 1.3, n.x)); n.y = Math.max(R[1] + r * 1.3, Math.min(R[1] + R[3] - r * 1.3, n.y)); take(n.x, n.y, 2.2 * r, 2.2 * r); if (Math.hypot(n.x - n.p[0], n.y - n.p[1]) > r * 1.1) out.leads.push([n.x, n.y, ...n.p]); out.nodes.push({ b: n.b, n: n.i, x: n.x, y: n.y, r }); }
    const P = N.map((n) => [n.x, n.y]); out.d = line(P);
    out.tips = P.slice(1).map((b, i) => { const a = P[i], l = Math.hypot(b[0] - a[0], b[1] - a[1]), t = 1 - r * 1.1 / l; return l > 3.6 * r ? tip(a, [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t], 9 * u) : ''; }).join('');
    for (const n of N) sign([n.x, n.y], plain(n.b), { off: tight ? 12 : 14, tries: 3, key: n.b });
  } else if (id) {
    const c = CAMPAIGNS[id], P = direct(road(id, m), 26 * u); out.d = line(P); out.tips = heads(P, 13 * u); out.from = P[0]; out.to = P.at(-1); for (const p of [out.from, out.to]) take(...p, 18 * u, 18 * u);
    const y = (b) => SCENARIOS[b].date.match(/\d{4}(?!.*\d{4})/)[0], first = c.battles.find((b) => M.at[b]), last = c.battles.findLast((b) => M.at[b]); sign(out.to, plain(last), { year: y(last), must: true, key: 'to' }); sign(out.from, plain(first), { year: y(first), must: true, key: 'from' });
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
export function nearest(m, battles, x, y, most) { let best = null, far = most; for (const b of battles) { const p = mapOf(m).at[b], d = p ? Math.hypot(p[0] - x, p[1] - y) : 1e9; if (d < far) { far = d; best = b; } } return best; }
