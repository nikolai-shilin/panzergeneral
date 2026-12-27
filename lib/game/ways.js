// The way there: what it costs each kind of movement to get from any hex to one place, over the real ground, its roads and its bridges.
// Units in the way do not count. The computer and the orders for a whole group find their way with it.
import { TERRAIN, TYPES } from './data.js';
import * as E from './engine.js';

const fields = new Map();
export function wayTo(scn, mc, k) {
  const id = `${scn} ${mc} ${k}`; if (fields.has(id)) return fields.get(id);
  if (fields.size > 200) fields.clear();
  const m = E.getMap(scn), far = new Map([[k, 0]]), open = [[k]]; // open[d]: what is reached at cost d
  for (let d = 0; d < open.length; d++) for (const at of open[d] || []) {
    if (far.get(at) !== d) continue; const [x, y] = E.unkey(at), c = m.road.has(at) ? 1 : TERRAIN[m.t(x, y)].cost[mc], step = c === 'all' ? 4 : c || 0; // a step costs what the hex costs it goes into
    if (!step && d) continue;
    for (const [a, b] of m.nb(x, y)) { const n = E.key(a, b), e = d + (step || 1); if (e < (far.get(n) ?? 1e9)) { far.set(n, e); (open[e] ||= []).push(n); } }
  }
  fields.set(id, far); return far;
}
export const roadTo = (s, u, k, x, y) => wayTo(s.scn, TYPES[u.type].mc, k).get(E.key(x, y)) ?? 1000 + E.dist(x, y, ...E.unkey(k));
