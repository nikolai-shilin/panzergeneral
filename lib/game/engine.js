// Rules engine. State is plain JSON; no DOM. Functions that change state return a list of events for display.
import { TERRAIN, TYPES, TRUCK, SCENARIOS, other } from './data.js';
import { LEVELS, doubled, levelOf } from './levels.js';
import { added, fittable, suits } from './fittings.js';
import { TOP_EXP, starsAt, learnable, newLeader } from './skills.js';

export const key = (x, y) => `${x},${y}`;
export const unkey = (k) => k.split(',').map(Number);
const DIRS = [[[1, 0], [0, -1], [-1, -1], [-1, 0], [-1, 1], [0, 1]], [[1, 0], [1, -1], [0, -1], [-1, 0], [0, 1], [1, 1]]];
const cube = (x, y) => { const q = x - (y - (y & 1)) / 2; return [q, y, -q - y]; };
export function dist(ax, ay, bx, by) {
  const a = cube(ax, ay), b = cube(bx, by);
  return Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]), Math.abs(a[2] - b[2]));
}
const maps = {};
export function getMap(id) {
  if (maps[id]) return maps[id];
  const sc = SCENARIOS[id], h = sc.map.length, w = sc.map[0].length;
  const m = { w, h, t: (x, y) => sc.map[y][x], inside: (x, y) => x >= 0 && y >= 0 && x < w && y < h, road: new Set(), links: [] };
  m.nb = (x, y) => DIRS[y & 1].map(([a, b]) => [x + a, y + b]).filter(([a, b]) => m.inside(a, b));
  for (const line of sc.roads) for (let i = 1; i < line.length; i++) {
    let [x, y] = line[i - 1]; const [tx, ty] = line[i];
    m.road.add(key(x, y));
    while (x !== tx || y !== ty) {
      const d = dist(x, y, tx, ty);
      const n = m.nb(x, y).filter(([a, b]) => dist(a, b, tx, ty) < d)
        .sort((p, q) => line_off(p, line[i - 1], line[i]) - line_off(q, line[i - 1], line[i]))[0];
      m.links.push([x, y, n[0], n[1]]); [x, y] = n; m.road.add(key(x, y));
    }
  }
  return (maps[id] = m);
}
const flat = ([x, y]) => [x + (y & 1) / 2, y * 0.866];
function line_off(p, a, b) {
  const [px, py] = flat(p), [ax, ay] = flat(a), [bx, by] = flat(b);
  return Math.abs((bx - ax) * (ay - py) - (ax - px) * (by - ay));
}

export function rand(s) {
  s.seed = (s.seed + 0x6d2b79f5) | 0;
  let t = Math.imul(s.seed ^ (s.seed >>> 15), 1 | s.seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
}

// ---- unit helpers
export const T = (u) => TYPES[u.type];
// a number of the type with what the workshop has added to it
export const stat = (u, k) => T(u)[k] + added(u, k);
export const isAir = (u) => T(u).mc === 'air';
export const stars = (u) => starsAt(u.exp);
const edge = (u) => stars(u) / 2; // what experience alone adds to attack and defence. Skills add the rest
export const eff = (u) => Math.max(0, u.str - u.supp);
export const has = (u, t) => !!u.leader?.skills.includes(t); // a leader's skill
export const skill = (u, k) => u.skills?.[k] || 0; // how many grades of an ordinary skill
export const points = (u) => Math.max(0, stars(u) - Object.values(u.skills || {}).reduce((a, n) => a + n, 0)); // skills still to choose
export const moveMax = (u) => (u.mounted ? TRUCK.move : stat(u, 'move') + skill(u, 'stride')) + (has(u, 'march') ? 2 : 0);
export const rangeOf = (u) => T(u).range + (has(u, 'reach') ? 1 : 0);
export const spotOf = (u) => stat(u, 'spot') + skill(u, 'scout') + (has(u, 'eyes') ? 2 : 0);
export const ammoMax = (u) => stat(u, 'ammo') + 2 * skill(u, 'rounds');
export const fuelMax = (u) => (T(u).fuel ? stat(u, 'fuel') : 0);
export const strCap = (u) => 10 + stars(u);
export const unitAt = (s, x, y, air) => s.units.find((u) => u.x === x && u.y === y && isAir(u) === !!air);
export const enemiesNear = (s, u) => s.units.filter((e) => e.side !== u.side && isAir(e) === isAir(u) && dist(u.x, u.y, e.x, e.y) === 1).length;
export const terrainAt = (s, x, y) => TERRAIN[getMap(s.scn).t(x, y)];
const onRoad = (s, x, y) => getMap(s.scn).road.has(key(x, y));

export function makeUnit(s, type, x, y, extra = {}) {
  const t = TYPES[type];
  const u = { id: s.nextId++, type, side: t.side, x, y, str: 10, supp: 0, exp: 0, ent: 0, ammo: t.ammo, fuel: t.fuel,
    mp: 0, moved: false, attacked: false, serviced: false, mounted: false, leader: null, skills: {}, name: null, kills: 0, dealt: 0, took: 0, ...extra };
  if (!extra.skills) while (points(u)) learn(u, taste(s, u)); // veterans arrive with their skills
  u.ammo = extra.ammo ?? ammoMax(u); u.fuel = extra.fuel ?? fuelMax(u); u.mp = moveMax(u);
  if (t.mc !== 'air') u.ent = terrainAt(s, x, y).ent;
  s.units.push(u);
  return u;
}

// Skills: one to choose for every star. The computer chooses for its own units.
const TASTE = { inf: ['grit', 'aim', 'storm', 'spade', 'drill'], eng: ['storm', 'aim', 'grit'], tank: ['aim', 'grit', 'drill', 'mend'], at: ['aim', 'drill', 'grit'], rec: ['scout', 'grit'], art: ['aim', 'fire', 'rounds'], nav: ['aim'], aa: ['flak', 'aim'], ftr: ['flak', 'drill', 'grit'], atk: ['aim', 'grit', 'rounds'] };
export function taste(s, u) { const can = learnable(u, T(u).cls), like = TASTE[T(u).cls].filter((k) => can.includes(k)), l = like.length ? like : can; return l[Math.floor(rand(s) * l.length)]; }
export function learn(u, k) {
  if (!points(u) || !learnable(u, T(u).cls).includes(k)) return false;
  const move = moveMax(u); u.skills = { ...u.skills, [k]: skill(u, k) + 1 };
  if (k === 'rounds') u.ammo += 2; if (!u.moved) u.mp += moveMax(u) - move; return true;
}
const NAMES = (s) => [...s.units.map((u) => u.leader?.name), ...(s.officers || [])].filter(Boolean);

// core: the units of a campaign army (campaign.js), which take the places the battle has for their kind. officers: names already taken.
// level: how many more units the player has (levels.js). deploy: the player may place the troops before the first turn.
export function newGame({ scn, human = 'A', seed = 1, core = null, officers = [], level = 'hard', deploy = false }) {
  const sc = SCENARIOS[scn];
  const s = { v: 3, scn, human, seed: seed | 0, turn: 1, side: sc.start, units: [], owner: {}, nextId: 1, supply: { ...sc.supply }, sky: 'clear', mud: false, wet: sc.wet || 0, officers, result: null, lost: { A: 0, G: 0 }, moved: true };
  if (LEVELS[level]?.more) s.level = level;
  for (const side of ['A', 'G']) {
    for (const k of sc.owned[side]) s.owner[k] = side;
    const list = sc.units[side].map(([type, x, y, o]) => ({ type, x, y, o: { ...o } }));
    const here = core && side === human ? muster(s, side, list, core) : list; if (side === human) here.push(...bolster(s, side, list, here, !!core));
    for (const { type, x, y, o } of here) { const u = makeUnit(s, type, x, y, o); if (!isAir(u) && T(u).mc !== 'sea') u.ent += sc.dug?.[side] || 0; }
  }
  if (core) s.core = true;
  setSky(s, []); if (deploy) s.deploy = groundFor(s, human);
  return s;
}
// ---- the level: more units for the player, each beside the one it takes after
const landed = (t) => !'wsmdr'.includes(t), MORE = ({ type }) => TYPES[type].mc !== 'sea' && type !== 'g_mg';
function bolster(s, side, list, here, lent) {
  const m = getMap(s.scn), foes = SCENARIOS[s.scn].units[other(side)], theirs = new Set(SCENARIOS[s.scn].owned[other(side)]), used = new Set([...here, ...foes.map(([type, x, y]) => ({ type, x, y }))].map((q) => key(q.x, q.y) + (TYPES[q.type].mc === 'air'))), out = [];
  for (const q of doubled(list, levelOf(s), MORE)) {
    const air = TYPES[q.type].mc === 'air', surf = !air && m.t(q.x, q.y) === 's'; let best = null;
    for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) {
      if (used.has(key(x, y) + air) || (!air && (surf ? m.t(x, y) !== 's' : !landed(m.t(x, y)) || theirs.has(key(x, y))))) continue;
      const d = dist(q.x, q.y, x, y) + (!air && foes.some((f) => dist(f[1], f[2], x, y) < 3) ? 6 : 0) + edgeDist(s, side, x, y) * 0.02; if (!best || d < best.d) best = { x, y, d };
    }
    if (best) { used.add(key(best.x, best.y) + air); out.push({ type: q.type, x: best.x, y: best.y, o: { ...q.o, ...(lent && { lent: true }) } }); } else (s.due ||= []).push([q.type, q.x, q.y, { ...q.o }]); // a full beach: they land when there is room
  }
  return out;
}

// ---- before the first turn: the ground the player's troops stand on and the hexes round it, not within three hexes of the enemy
const settled = (u) => isAir(u) || T(u).mc === 'sea' || u.type === 'g_mg'; // these stay where they are
function groundFor(s, side) {
  const m = getMap(s.scn), own = s.units.filter((u) => u.side === side && !settled(u)), foes = s.units.filter((u) => u.side !== side && !isAir(u)), out = new Set(own.map((u) => key(u.x, u.y)));
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) if (landed(m.t(x, y)) && s.owner[key(x, y)] !== other(side) && own.some((u) => dist(u.x, u.y, x, y) <= 2) && !foes.some((e) => dist(e.x, e.y, x, y) <= 3)) out.add(key(x, y));
  return [...out];
}
// Where a unit may go before the battle begins: an empty hex, or the place of another unit, which then takes this one's.
// Troops in the surf change places only with each other.
export function posts(s, u) {
  if (!s.deploy || u.side !== s.human || settled(u)) return [];
  const m = getMap(s.scn), wet = (x, y) => m.t(x, y) === 's';
  return s.deploy.filter((k) => { const [x, y] = unkey(k), v = unitAt(s, x, y, false); return v !== u && wet(x, y) === wet(u.x, u.y) && !(v && settled(v)) && (v || landed(m.t(x, y)) || wet(x, y)); });
}
export function post(s, u, x, y) {
  if (!posts(s, u).includes(key(x, y))) return false; const v = unitAt(s, x, y, false), from = [u.x, u.y], dug = SCENARIOS[s.scn].dug?.[u.side] || 0;
  [u.x, u.y] = [x, y]; if (v) [v.x, v.y] = from; for (const q of v ? [u, v] : [u]) q.ent = terrainAt(s, q.x, q.y).ent + dug; return true;
}
// Puts a campaign army into the places the battle has for that side: first units of the same class, then of a related one, then
// wherever there is room. Places nobody fills keep the battle's own unit, which is only on loan.
const MASSED = ['inf', 'eng', 'tank', 'rec'];
const KIN = { inf: 'eng', eng: 'inf', tank: 'at', at: 'tank rec', rec: 'tank at', art: 'aa', aa: 'art', ftr: 'atk', atk: 'ftr', nav: '' };
function muster(s, side, list, core) {
  const free = [...list], out = [], left = [], take = (c, i) => { const q = free.splice(i, 1)[0]; out.push({ type: c.type, x: q.x, y: q.y, o: { ...c } }); }, cls = (t) => TYPES[t].cls;
  const wait = core.filter((c) => { const i = free.findIndex((q) => cls(q.type) === cls(c.type)); if (i < 0) return true; take(c, i); return false; });
  const next = []; for (const c of wait) { const i = free.findIndex((q) => KIN[cls(c.type)].split(' ').includes(cls(q.type))); if (i < 0) next.push(c); else take(c, i); }
  for (const c of next) { const i = MASSED.includes(cls(c.type)) ? free.findIndex((q) => MASSED.includes(cls(q.type)) && q.type !== 'g_mg') : -1; if (i < 0) left.push(c); else take(c, i); } // any other place for men or tanks, so that the numbers stay true
  const m = getMap(s.scn), used = new Set([...list, ...out].map((q) => key(q.x, q.y) + (TYPES[q.type].mc === 'air'))), foes = SCENARIOS[s.scn].units[other(side)];
  for (const c of left) {
    const air = TYPES[c.type].mc === 'air', near = list.filter((q) => (TYPES[q.type].mc === 'air') === air && TYPES[q.type].mc !== 'sea'); let best = null;
    for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) {
      if (used.has(key(x, y) + air) || (!air && 'wsmdr'.includes(m.t(x, y)))) continue; const d = air && !near.length ? edgeDist(s, side, x, y) : Math.min(...near.map((q) => dist(q.x, q.y, x, y))) + (foes.some((f) => dist(f[1], f[2], x, y) < 3) ? 6 : 0) + edgeDist(s, side, x, y) * 0.05;
      if (!best || d < best.d) best = { x, y, d };
    }
    if (best) { used.add(key(best.x, best.y) + air); out.push({ type: c.type, x: best.x, y: best.y, o: { ...c } }); }
  }
  return [...out, ...free.map((q) => ({ ...q, o: { ...q.o, lent: true } }))];
}
const SKY = { c: 'clear', o: 'cloud', r: 'rain' };
function setSky(s, ev) {
  const was = s.sky, row = SCENARIOS[s.scn].sky; s.sky = SKY[row[Math.min(s.turn, row.length) - 1]];
  s.wet = Math.max(0, Math.min(3, s.wet + (s.sky === 'rain' ? 1 : -1))); s.mud = s.wet >= 1;
  if (s.sky !== was) ev.push({ t: 'weather', sky: s.sky });
}
// Reinforcements that history sent on this turn. They take the nearest free hex when their own is occupied.
function arrivals(s, ev) {
  const come = (list) => { // the ids of those who found a place, and the entries of those who did not
    const ids = [], left = [];
    for (const q of list) {
      const [type, x, y, o] = q, m = getMap(s.scn), air = TYPES[type].mc === 'air', wet = m.t(x, y) === 's';
      let best = null;
      for (let b = 0; b < m.h; b++) for (let a = 0; a < m.w; a++) {
        const d = dist(a, b, x, y); if (d > 4 || (best && d >= best.d) || unitAt(s, a, b, air)) continue;
        if (!air && (wet ? m.t(a, b) !== 's' : 'wsmdr'.includes(m.t(a, b)))) continue;
        best = { a, b, d };
      }
      if (best) ids.push(makeUnit(s, type, best.a, best.b, { ...o, ...(s.core && s.side === s.human && { lent: true }) }).id); else left.push(q);
    }
    return { ids, left };
  };
  for (const w of SCENARIOS[s.scn].waves || []) {
    if (w.turn !== s.turn || w.side !== s.side) continue;
    const more = w.side === s.human ? doubled(w.units, levelOf(s), ([type]) => MORE({ type })) : []; if (w.supply) s.supply[w.side] += w.supply;
    ev.push({ t: 'arrive', side: w.side, text: w.text, ids: come([...w.units, ...more]).ids });
  }
  if (s.due && s.side === s.human) { const { ids, left } = come(s.due); if (left.length) s.due = left; else delete s.due; if (ids.length) ev.push({ t: 'arrive', side: s.side, text: 'More of your troops have landed', ids }); }
}

// ---- sight
export function visibleHexes(s, side) {
  const m = getMap(s.scn), v = new Set();
  const add = (cx, cy, r) => {
    for (let y = Math.max(0, cy - r); y <= Math.min(m.h - 1, cy + r); y++)
      for (let x = Math.max(0, cx - r); x <= Math.min(m.w - 1, cx + r); x++) if (dist(cx, cy, x, y) <= r) v.add(key(x, y));
  };
  for (const u of s.units) if (u.side === side) add(u.x, u.y, spotOf(u));
  for (const k in s.owner) if (s.owner[k] === side) add(...unkey(k), 1);
  return v;
}
export function canSee(s, side, e, vis = visibleHexes(s, side)) {
  if (e.side === side) return true;
  if (!vis.has(key(e.x, e.y))) return false;
  if (isAir(e) || e.attacked || !terrainAt(s, e.x, e.y).hide) return true;
  return s.units.some((u) => u.side === side && dist(u.x, u.y, e.x, e.y) <= 2) || // cover hides units from distant eyes
    Object.keys(s.owner).some((k) => s.owner[k] === side && dist(...unkey(k), e.x, e.y) <= 1);
}
export function seenEnemies(s, side) {
  const vis = visibleHexes(s, side);
  return s.units.filter((e) => e.side !== side && canSee(s, side, e, vis));
}

// ---- movement
export function stepCost(s, u, x, y) {
  if (isAir(u)) return 1;
  const t = terrainAt(s, x, y), mc = u.mounted ? 'wheel' : T(u).mc;
  if (onRoad(s, x, y) && mc !== 'sea') return 1;
  const c = t.cost[mc];
  if (!c) return Infinity;
  if (c === 'all') return 'all';
  if (has(u, 'guide')) return 1;
  return c + (s.mud && mc !== 'leg' ? 1 : 0);
}
const usesFuel = (u) => T(u).fuel > 0;
export function canMove(u) {
  if (u.serviced || u.mp <= 0) return false;
  if (T(u).fixed && u.attacked) return false;
  if (u.moved && T(u).cls !== 'rec') return false;
  return !usesFuel(u) || u.fuel > 0;
}
export function reachable(s, u, foes = seenEnemies(s, u.side)) {
  const out = new Map(), m = getMap(s.scn), air = isAir(u);
  if (!canMove(u)) return out;
  const mp = usesFuel(u) ? Math.min(u.mp, u.fuel) : u.mp, full = !u.moved;
  const same = foes.filter((e) => isAir(e) === air);
  const block = new Set(same.map((e) => key(e.x, e.y))), zoc = new Set();
  for (const e of same) for (const [a, b] of m.nb(e.x, e.y)) zoc.add(key(a, b));
  const mates = new Set(s.units.filter((f) => f.side === u.side && f !== u && isAir(f) === air).map((f) => key(f.x, f.y)));
  const start = key(u.x, u.y), best = new Map([[start, { left: mp, prev: null }]]), open = [start];
  while (open.length) {
    open.sort((a, b) => best.get(a).left - best.get(b).left);
    const k = open.pop(), n = best.get(k), [x, y] = unkey(k);
    if (n.left <= 0) continue;
    for (const [a, b] of m.nb(x, y)) {
      const nk = key(a, b);
      if (block.has(nk)) continue;
      const c = stepCost(s, u, a, b);
      if (c === Infinity) continue;
      let left;
      if (c === 'all') { if (k !== start || !full) continue; left = 0; }
      else { left = n.left - c; if (left < 0) { if (k === start && full) left = 0; else continue; } }
      if (zoc.has(nk) && !air && !has(u, 'ghost')) left = T(u).cls === 'rec' ? Math.max(0, left - 2) : 0;
      if (best.has(nk) && best.get(nk).left >= left) continue;
      best.set(nk, { left, prev: k }); open.push(nk);
    }
  }
  for (const [k, n] of best) {
    if (k === start || mates.has(k)) continue;
    const path = []; let p = k;
    while (p) { path.unshift(unkey(p)); p = best.get(p).prev; }
    out.set(k, { path, left: n.left });
  }
  return out;
}
export function canMount(u) { return !!T(u).truck && !u.moved && !u.attacked && !u.serviced; }
export function toggleMount(u) { if (!canMount(u)) return false; u.mounted = !u.mounted; u.mp = moveMax(u); return true; }

// Who falls on a unit that comes past: an enemy beside it that nobody had seen and that can hurt it. Aircraft only fear fighters and
// anti-air guns. Of several the one with the most fire does it.
function lurker(s, u, known) {
  const air = isAir(u), fire = (e) => attackValue(e, u) * eff(e);
  return s.units.filter((e) => e.side !== u.side && !known.has(e.id) && dist(e.x, e.y, u.x, u.y) === 1 && e.ammo > 0 && fire(e) > 0 &&
    (air ? T(e).cls === 'aa' || (T(e).cls === 'ftr' && (s.sky !== 'rain' || has(e, 'weather'))) : !isAir(e))).sort((a, b) => fire(b) - fire(a))[0] || null;
}
export function moveUnit(s, u, x, y) {
  const r = reachable(s, u).get(key(x, y)), ev = [];
  if (!r) return null;
  const before = new Set(seenEnemies(s, u.side).map((e) => e.id)), air = isAir(u), path = [[u.x, u.y]];
  let ambush = null, halted = false;
  for (let i = 1; i < r.path.length; i++) {
    const [a, b] = r.path[i], foe = s.units.find((e) => e.side !== u.side && e.x === a && e.y === b && isAir(e) === air);
    if (foe) { ambush = foe; break; }
    u.x = a; u.y = b; path.push([a, b]);
    if (usesFuel(u)) u.fuel = Math.max(0, u.fuel - 1);
    if (s.units.some((f) => f !== u && f.x === a && f.y === b && isAir(f) === air)) continue; // no room to stop here
    if (!has(u, 'ghost') && (ambush = lurker(s, u, before))) break;
    // Hidden enemies next to the route who cannot hurt a ground unit still stop it.
    if (!air && i < r.path.length - 1 && T(u).cls !== 'rec' && !has(u, 'ghost') &&
      s.units.some((e) => e.side !== u.side && !isAir(e) && !before.has(e.id) && dist(e.x, e.y, a, b) === 1)) { halted = true; break; }
  }
  while (path.length > 1 && s.units.some((f) => f !== u && f.x === u.x && f.y === u.y && isAir(f) === air)) { // never stop on a friend
    path.pop(); [u.x, u.y] = path[path.length - 1];
  }
  u.moved = true; u.mp = T(u).cls === 'rec' && !ambush ? r.left : 0;
  if (!air) u.ent = Math.min(terrainAt(s, u.x, u.y).ent, 2);
  ev.push({ t: 'move', id: u.id, path });
  if (halted) ev.push({ t: 'note', id: u.id, text: 'Contact' });
  if (!air) capture(s, u, ev);
  if (ambush) {
    ambush.attacked = true; u.mp = 0; u.attacked = true; // who has fired can be seen from afar until its own next turn
    ev.push({ t: 'note', id: u.id, text: 'Ambush', by: ambush.id });
    if (ambush.ammo > 0 && attackValue(ambush, u) > 0) fight(s, ambush, u, ev, { surprise: true });
  }
  ev.revealed = !!ambush || halted || seenEnemies(s, u.side).some((e) => !before.has(e.id));
  checkEnd(s, ev);
  return ev;
}
function capture(s, u, ev) {
  const k = key(u.x, u.y);
  if (!s.owner[k] || s.owner[k] === u.side) return;
  s.owner[k] = u.side;
  const obj = SCENARIOS[s.scn].objectives.includes(k), gain = obj ? 100 : 40;
  s.supply[u.side] += gain;
  u.caps = (u.caps || 0) + 1;
  ev.push({ t: 'capture', id: u.id, k, side: u.side, gain });
}

// ---- combat
export const bodyOf = (u) => (u.mounted ? 'soft' : T(u).body);
export function attackValue(a, d) { const k = bodyOf(d); return a.mounted || !T(a)[k] ? 0 : stat(a, k); } // a fitting never adds a target the type cannot fight
export function canAttack(s, a, d) {
  if (!d || a.side === d.side || a.attacked || a.serviced || a.mounted || a.ammo <= 0) return false;
  if (T(a).fixed && a.moved) return false;
  if (attackValue(a, d) <= 0) return false;
  if (isAir(a) && s.sky === 'rain' && !has(a, 'weather')) return false;
  return dist(a.x, a.y, d.x, d.y) <= (isAir(a) || isAir(d) && T(a).cls !== 'aa' ? 1 : rangeOf(a));
}
export const targets = (s, a) => seenEnemies(s, a.side).filter((d) => canAttack(s, a, d));
const isGun = (u) => T(u).cls === 'art' || T(u).cls === 'nav';

const inspired = (s, u) => s.units.some((q) => q !== u && q.side === u.side && has(q, 'inspire') && dist(q.x, q.y, u.x, u.y) === 1);

// Fire from two sides: a friend beside the target who does not stand next to the attacker.
export const flanked = (s, a, d) => s.units.some((q) => q !== a && q.side === a.side && !isAir(q) && !q.mounted && T(q).mc !== 'sea' && !isGun(q) && eff(q) > 0 && dist(q.x, q.y, d.x, d.y) === 1 && dist(q.x, q.y, a.x, a.y) === 2);
// Armour with infantry or engineers beside it does not go blind into houses and woods.
export const escorted = (s, u) => s.units.some((q) => q !== u && q.side === u.side && (T(q).cls === 'inf' || T(q).cls === 'eng') && !q.mounted && dist(q.x, q.y, u.x, u.y) === 1);

function odds(s, from, to, ctx) {
  const tt = T(to), ft = T(from), ter = terrainAt(s, to.x, to.y), ranged = ctx.ranged;
  const close = !isAir(from) && !isAir(to) && ter.close && !ranged;
  let atk = attackValue(from, to) + edge(from) + skill(from, 'aim') + (inspired(s, from) ? 1 : 0);
  if (!ctx.defending && !ranged && !isAir(from) && !isAir(to) && flanked(s, from, to)) atk += bodyOf(to) === 'hard' ? 3 : 2;
  if (close) atk += 2 * skill(from, 'storm');
  if (isAir(to)) atk += 2 * skill(from, 'flak');
  if (has(from, 'hunter') && bodyOf(to) === 'hard') atk += 3;
  if (close && (ft.cls === 'inf' || ft.cls === 'eng')) atk += 3;
  if (ctx.defending && ft.cls === 'at') atk += 2; // anti-tank guns are better waiting than attacking
  let def = to.mounted ? (isAir(from) ? TRUCK.airdef : TRUCK.def) : isAir(from) ? stat(to, 'airdef') : stat(to, close ? 'close' : 'def');
  def += edge(to) + skill(to, 'grit') + (has(to, 'shield') ? 2 : 0) + (inspired(s, to) ? 1 : 0);
  if (!isAir(to) && !ctx.defending) {
    let e = to.mounted ? 0 : to.ent;
    if (ft.cls === 'eng') e *= 0.25; else if (has(from, 'breaker')) e *= 0.5;
    def += e;
  }
  if (!isAir(to) && tt.mc !== 'sea' && ter.wet && !onRoad(s, to.x, to.y)) def -= 4;
  if (ctx.rugged && ctx.defending) def -= 4;
  if (to.ammo <= 0) def -= 1;
  if (ctx.defending && !ranged && tt.body === 'hard' && !isAir(from) && terrainAt(s, from.x, from.y).close && !escorted(s, to)) def -= 2; // tanks alone among houses or trees
  let hit = Math.min(0.92, Math.max(0.04, 0.42 + 0.045 * (atk - def)));
  if (isAir(from) !== isAir(to) && s.sky === 'cloud' && !has(from, 'weather')) hit *= 0.5;
  if (!isAir(from) && ranged && s.sky === 'rain') hit *= 0.6;
  const killShare = isGun(from) ? 0.3 : ft.cls === 'atk' ? 0.55 : 0.6;
  return { kill: hit * killShare, supp: hit * (1 - killShare) * (isGun(from) ? 1.1 * (1 + 0.2 * skill(from, 'fire')) : 0.7) * (has(to, 'steady') ? 0.5 : 1) };
}
function initiative(s, u, foe, ctx) {
  if (ctx.surprised || (ctx.rugged && !ctx.defending)) return 0;
  let i = stat(u, 'init') + Math.floor(stars(u) / 2) + skill(u, 'drill') + (has(u, 'quick') ? 3 : 0);
  const t = isAir(u) ? null : terrainAt(s, foe.x, foe.y);
  if (t?.close && T(u).body === 'hard') i = Math.min(i, escorted(s, u) ? 6 : 3); // tanks lose their reach in towns and woods
  if (u.mounted) i = 0;
  return i;
}
// One exchange of fire on small tallies {str, supp}. rng === null gives the average outcome.
function volley(s, from, to, fs, ts, ctx, rng) {
  const p = odds(s, from, to, ctx), shots = Math.max(0, fs.str - fs.supp);
  let k = 0, q = 0;
  if (!rng) { k = shots * p.kill; q = shots * p.supp; }
  else for (let i = 0; i < shots; i++) { const r = rng(); if (r < p.kill) k++; else if (r < p.kill + p.supp) q++; }
  k = Math.min(k, ts.str); ts.str -= k; ts.supp = Math.min(ts.str, ts.supp + q);
  return [k, q];
}
export function supporters(s, a, d, viewer = null) {
  if (isGun(a) || dist(a.x, a.y, d.x, d.y) > 1) return [];
  const vis = viewer && visibleHexes(s, viewer);
  return s.units.filter((u) => u !== d && u.side === d.side && !u.mounted && u.ammo > 0 && eff(u) > 0 && dist(u.x, u.y, d.x, d.y) <= 1 &&
    (!viewer || canSee(s, viewer, u, vis)) && attackValue(u, a) > 0 && (isAir(a)
      ? (T(u).cls === 'aa' || (T(u).cls === 'ftr' && (s.sky !== 'rain' || has(u, 'weather'))))
      : !isAir(d) && ((isGun(u) && dist(u.x, u.y, a.x, a.y) <= rangeOf(u)) || (T(u).cls === 'at' && bodyOf(a) === 'hard' && dist(u.x, u.y, a.x, a.y) <= 2))));
}
export function ruggedChance(a, d, ranged) {
  if (ranged || isAir(a) || isAir(d) || d.mounted) return 0;
  const e = T(a).cls === 'eng' || has(a, 'breaker') ? d.ent / 3 : d.ent;
  return Math.min(0.6, 0.05 * e * (stars(d) + 2) / (stars(a) + 2));
}
const isRanged = (a, d) => isGun(a) || dist(a.x, a.y, d.x, d.y) > 1;
function canReply(a, d) { return !isRanged(a, d) && d.ammo > 0 && attackValue(d, a) > 0; }

export function forecast(s, a, d) {
  const A = { str: a.str, supp: a.supp }, D = { str: d.str, supp: d.supp }, ranged = isRanged(a, d);
  const sup = supporters(s, a, d, a.side);
  for (const g of sup) volley(s, g, a, g, A, { ranged: dist(g.x, g.y, a.x, a.y) > 1, defending: true }, null);
  const A2 = { ...A }, D2 = { ...D };
  exchange(s, a, d, A2, D2, { ranged }, null);
  return { loss: a.str - A2.str, dmg: d.str - D2.str, pin: Math.max(0, D2.supp - d.supp), left: D2.str - D2.supp,
    support: sup, rugged: ruggedChance(a, d, ranged), overrun: canOverrun(s, a, d),
    flank: !ranged && !isAir(a) && !isAir(d) && flanked(s, a, d), alone: !ranged && !isAir(a) && !isAir(d) && T(a).body === 'hard' && !!terrainAt(s, d.x, d.y).close && !escorted(s, a) };
}
function exchange(s, a, d, A, D, ctx, rng) {
  const ca = { ...ctx }, cd = { ...ctx, defending: true, surprised: ctx.surprise }, reply = canReply(a, d);
  const ia = initiative(s, a, d, ca) + (rng ? Math.floor(rng() * 3) : 1), id = initiative(s, d, d, cd) + (rng ? Math.floor(rng() * 3) : 1);
  if (!reply || ia > id) { volley(s, a, d, A, D, ca, rng); if (reply) volley(s, d, a, D, A, cd, rng); }
  else if (id > ia) { volley(s, d, a, D, A, cd, rng); volley(s, a, d, A, D, ca, rng); }
  else { volley(s, a, d, A, D, ca, rng); volley(s, d, a, { str: d.str, supp: d.supp }, A, cd, rng); }
}
export function canOverrun(s, a, d) {
  return T(a).cls === 'tank' && !isAir(d) && !terrainAt(s, d.x, d.y).close && dist(a.x, a.y, d.x, d.y) === 1 && eff(d) <= 2 && d.str <= 5 && eff(a) >= 5;
}
function gainExp(s, u, n, ev) {
  const was = stars(u); u.exp = Math.min(TOP_EXP, u.exp + Math.round(n));
  if (stars(u) === was) return;
  if (u.side !== s.human) while (points(u)) learn(u, taste(s, u));
  ev.push({ t: 'star', id: u.id, n: stars(u) });
  if (!u.leader && rand(s) < 0.3) { promote(s, u); ev.push({ t: 'leader', id: u.id }); }
}
// An officer steps forward, with three superior skills of their own.
export function promote(s, u) { const mp = moveMax(u); u.leader = newLeader(T(u).nat, T(u).cls, () => rand(s), NAMES(s)); if (!u.moved) u.mp += moveMax(u) - mp; }
function remove(s, u, by, ev, how) {
  s.units.splice(s.units.indexOf(u), 1); s.lost[u.side]++; if (u.cid || u.leader) (s.fallen ||= []).push({ ...u, how });
  if (by) { by.kills++; s.supply[by.side] += Math.round(T(u).cost / 10); }
  ev.push({ t: 'gone', id: u.id, x: u.x, y: u.y, how });
  if (!by || isAir(u) || T(u).mc === 'sea') return; // those beside it have seen it happen
  const shaken = s.units.filter((q) => q.side === u.side && !isAir(q) && T(q).mc !== 'sea' && dist(q.x, q.y, u.x, u.y) === 1 && !has(q, 'steady') && eff(q) > 0);
  for (const q of shaken) q.supp = Math.min(q.str, q.supp + (stars(q) >= 2 ? 1 : 2));
  if (shaken.length) ev.push({ t: 'shaken', units: shaken.map((q) => [q.id, q.supp]) });
}
function settle(s, u, tally, foe, ev) {
  const lost = u.str - tally.str;
  u.str = tally.str; u.supp = Math.min(tally.str, tally.supp);
  ev.push({ t: 'hit', id: u.id, lost, str: u.str, supp: u.supp });
  if (lost && foe) { foe.dealt += lost; u.took += lost; gainExp(s, foe, lost * (4 + stars(u) * 2 + T(u).cost / 100), ev); }
  if (u.str <= 0) { remove(s, u, foe, ev, 'destroyed'); return false; }
  return true;
}
function fight(s, a, d, ev, opt = {}) {
  const rng = () => rand(s), ranged = isRanged(a, d);
  if (!opt.surprise) for (const g of supporters(s, a, d)) {
    if (eff(a) <= 0) break;
    const A = { str: a.str, supp: a.supp };
    ev.push({ t: 'fire', id: g.id, to: a.id, support: true });
    volley(s, g, a, g, A, { ranged: dist(g.x, g.y, a.x, a.y) > 1, defending: true }, rng);
    g.ammo--;
    if (!settle(s, a, A, g, ev)) return;
  }
  const rugged = !opt.surprise && rand(s) < ruggedChance(a, d, ranged);
  if (rugged) ev.push({ t: 'note', id: d.id, text: 'Rugged defence' });
  const A = { str: a.str, supp: a.supp }, D = { str: d.str, supp: d.supp }, reply = canReply(a, d);
  exchange(s, a, d, A, D, { ranged, rugged, surprise: opt.surprise }, rng);
  a.ammo--; ev.push({ t: 'fire', id: a.id, to: d.id });
  if (reply) { d.ammo--; ev.push({ t: 'fire', id: d.id, to: a.id }); }
  if (d.ent > 0) d.ent--;
  const da = settle(s, d, D, a, ev), aa = settle(s, a, A, d, ev);
  if (da && aa && !isAir(d) && !ranged && !opt.surprise && eff(d) <= 0) fallBack(s, d, a, ev);
}
function fallBack(s, d, a, ev) {
  const m = getMap(s.scn);
  const spots = m.nb(d.x, d.y).filter(([x, y]) => !unitAt(s, x, y, false) && typeof stepCost(s, d, x, y) === 'number' && stepCost(s, d, x, y) < 9 &&
    dist(x, y, a.x, a.y) > 1).sort((p, q) => dist(q[0], q[1], a.x, a.y) - dist(p[0], p[1], a.x, a.y) || rand(s) - 0.5);
  if (!spots.length) { remove(s, d, a, ev, 'surrendered'); return; }
  const from = [d.x, d.y]; [d.x, d.y] = spots[0]; d.ent = 0;
  ev.push({ t: 'move', id: d.id, path: [from, spots[0]], retreat: true });
}
export function attack(s, a, d) {
  if (!canAttack(s, a, d)) return null;
  const ev = [];
  if (canOverrun(s, a, d) && !supporters(s, a, d).length) {
    a.ammo--; ev.push({ t: 'fire', id: a.id, to: d.id }, { t: 'note', id: a.id, text: 'Overrun' });
    gainExp(s, a, d.str * 6, ev); remove(s, d, a, ev, 'overrun'); // keeps its attack for this turn
  } else {
    const was = [a.exp, d.exp]; a.attacked = true; fight(s, a, d, ev);
    [a, d].forEach((u, i) => { if (u.exp > was[i] && s.units.includes(u)) ev.push({ t: 'exp', id: u.id, n: u.exp - was[i] }); });
    if (has(a, 'again') && !a.again && !s.units.includes(d) && s.units.includes(a)) { a.again = true; a.attacked = false; ev.push({ t: 'note', id: a.id, text: 'Attacks again' }); }
  }
  if (a.ent > 0) a.ent--;
  checkEnd(s, ev);
  return ev;
}

// ---- supply, replacements, purchases
export function supplyRate(s, u) {
  if (isAir(u)) return airBase(s, u) ? 1 : 0;
  if (has(u, 'store')) return 1;
  return [1, 0.5, 0.25][enemiesNear(s, u)] ?? 0;
}
// Aircraft refit by flying off the map edge their airfields lie behind.
export function edgeDist(s, side, x, y) { const m = getMap(s.scn), e = SCENARIOS[s.scn].edge[side]; return e === 'n' ? y : e === 's' ? m.h - 1 - y : e === 'w' ? x : m.w - 1 - x; }
export const refits = (s, side, x, y) => edgeDist(s, side, x, y) <= 1;
const airBase = (s, u) => refits(s, u.side, u.x, u.y);
const fresh = (u) => !u.moved && !u.attacked && !u.serviced;
export function canSupply(s, u) { return fresh(u) && supplyRate(s, u) > 0 && (u.ammo < ammoMax(u) || u.fuel < fuelMax(u)); }
export function supply(s, u) {
  if (!canSupply(s, u)) return false;
  refill(s, u); u.serviced = true; return true;
}
function refill(s, u) {
  const r = supplyRate(s, u), f = fuelMax(u);
  u.ammo = Math.min(ammoMax(u), u.ammo + Math.ceil(ammoMax(u) * r)); u.fuel = Math.min(f, u.fuel + Math.ceil(f * r));
}
export function reinforcePlan(s, u) {
  const room = strCap(u) - u.str, rate = supplyRate(s, u);
  if (!fresh(u) || room <= 0 || rate <= 0) return null;
  const elite = u.str >= 10, per = Math.max(1, Math.ceil(T(u).cost / 14)) * (elite ? 2 : 1);
  const n = Math.min(elite ? 1 : Math.min(10 - u.str, Math.max(1, Math.floor(6 * rate))), Math.floor(s.supply[u.side] / per));
  return n > 0 ? { n, cost: n * per, elite } : null;
}
export function reinforce(s, u) {
  const p = reinforcePlan(s, u);
  if (!p) return false;
  s.supply[u.side] -= p.cost;
  if (!p.elite) u.exp = Math.round(u.exp * u.str / (u.str + p.n)); // recruits thin out experience
  u.str += p.n; refill(s, u); u.serviced = true; return true;
}
export function placesFor(s, side, type) {
  const m = getMap(s.scn), air = TYPES[type].mc === 'air', out = [];
  if (air) { for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) if (edgeDist(s, side, x, y) === 0 && !unitAt(s, x, y, true)) out.push([x, y]); return out; }
  for (const k of SCENARIOS[s.scn].ports?.[side] || []) { const [x, y] = unkey(k); if (!unitAt(s, x, y, false)) out.push([x, y]); }
  const foes = s.units.filter((e) => e.side !== side && !isAir(e));
  for (const k in s.owner) {
    if (s.owner[k] !== side) continue;
    const [x, y] = unkey(k);
    if (m.t(x, y) !== 't' || foes.some((e) => dist(e.x, e.y, x, y) <= 1)) continue;
    for (const [a, b] of [[x, y], ...m.nb(x, y)])
      if (!unitAt(s, a, b, false) && !'wsmdr'.includes(m.t(a, b)) && !out.some((o) => o[0] === a && o[1] === b)) out.push([a, b]);
  }
  return out;
}
export const UNIT_LIMIT = 72;
export const unitLimit = (s, side) => Math.round(UNIT_LIMIT * (side === s.human ? 1 + LEVELS[levelOf(s)].more : 1));
export function buy(s, side, type, x, y) {
  if (!SCENARIOS[s.scn].pool[side].includes(type) || s.supply[side] < TYPES[type].cost || s.units.filter((u) => u.side === side).length >= unitLimit(s, side)) return null;
  if (!placesFor(s, side, type).some((p) => p[0] === x && p[1] === y)) return null;
  s.supply[side] -= TYPES[type].cost;
  return makeUnit(s, type, x, y, { serviced: true, bought: true });
}
export const upgrades = (s, u) => (upgradeBar(s, u) ? [] : typesFor(s, u));
// what there would be for it, whether or not the workshop can come up now
export function typesFor(s, u) {
  return Object.entries(TYPES).filter(([id, t]) => SCENARIOS[s.scn].pool[u.side].includes(id) && t.cls === T(u).cls && id !== u.type)
    .map(([id, t]) => ({ id, cost: Math.max(20, t.cost - Math.round(T(u).cost / 2)) }));
}
export function upgrade(s, u, id) {
  const o = upgrades(s, u).find((q) => q.id === id);
  if (!o || o.cost > s.supply[u.side]) return false;
  s.supply[u.side] -= o.cost; u.type = id; if (u.fit) u.fit = u.fit.filter((f) => suits(f, id)); u.ammo = ammoMax(u); u.fuel = fuelMax(u); u.mounted = false; u.serviced = true;
  return true;
}
// The workshop comes forward to a unit that has not moved and has no enemy next door.
export const fittingsFor = (u) => fittable(u, stars(u));
export const fittings = (s, u) => (upgradeBar(s, u) ? [] : fittingsFor(u));
export function fitOut(s, u, id) {
  const o = fittings(s, u).find((q) => q.id === id); if (!o || o.cost > s.supply[u.side]) return false;
  s.supply[u.side] -= o.cost; equip(u, id); u.serviced = true; return true;
}
export function equip(u, id) { const a = ammoMax(u), f = fuelMax(u); u.fit = [...(u.fit || []), id]; if (u.ammo != null) u.ammo += ammoMax(u) - a; if (u.fuel != null) u.fuel += fuelMax(u) - f; }
// Why a unit cannot be upgraded just now, or null when it can
export function upgradeBar(s, u) {
  if (T(u).cls === 'nav') return 'Ships are upgraded in port, not here.'; if (!fresh(u)) return 'Upgrades take the whole turn. This unit has already moved, fought or been serviced.';
  if (isAir(u)) return airBase(s, u) ? null : 'Aircraft are upgraded at their airfield, within two hexes of your map edge.';
  return enemiesNear(s, u) ? 'The workshop cannot come up with an enemy next door.' : null;
}
export function disband(s, u) { s.units.splice(s.units.indexOf(u), 1); }

// ---- turn flow
export function endTurn(s) {
  const ev = [];
  if (s.result) return ev;
  for (const u of s.units) u.supp = 0;
  for (const u of s.units.filter((q) => q.side === s.side)) {
    if (isAir(u)) { if (u.fuel <= 0 && !airBase(s, u)) remove(s, u, null, ev, 'out of fuel'); continue; }
    if (!u.moved && !u.mounted) u.ent = Math.min(terrainAt(s, u.x, u.y).ent + 4 + skill(u, 'spade'), u.ent + 1);
    if (skill(u, 'mend') && !u.moved && !u.attacked && !u.serviced && u.str < 10 && !enemiesNear(s, u)) u.str++;
  }
  if (s.side !== SCENARIOS[s.scn].start) {
    s.turn++; if (s.turn <= SCENARIOS[s.scn].turns) setSky(s, ev);
    if (s.turn > SCENARIOS[s.scn].turns) { s.turn--; finish(s, ev, true); return ev; }
  }
  s.side = other(s.side); s.supply[s.side] += SCENARIOS[s.scn].income[s.side];
  for (const u of s.units) if (u.side === s.side) {
    u.moved = u.attacked = u.serviced = u.mounted = u.again = false; u.mp = moveMax(u);
    if (isAir(u) && airBase(s, u)) refill(s, u);
  }
  ev.push({ t: 'turn', side: s.side, turn: s.turn }); arrivals(s, ev);
  return ev;
}
export const goal = (sc) => sc.need ?? sc.objectives.length; // how many of the marked places the attacker has to hold at once
function checkEnd(s, ev) {
  if (s.result) return;
  const sc = SCENARIOS[s.scn], att = sc.attacker, def = other(att);
  if (sc.objectives.filter((k) => s.owner[k] === att).length >= goal(sc) || !s.units.some((u) => u.side === def)) finish(s, ev, false, att);
  else if (!s.units.some((u) => u.side === att && !isAir(u) && T(u).mc !== 'sea') && !(sc.waves || []).some((w) => w.side === att && w.turn > s.turn) && !(s.due && s.human === att)) finish(s, ev, false, def);
}
function finish(s, ev, timeUp, winner) {
  const sc = SCENARIOS[s.scn], def = other(sc.attacker);
  winner = timeUp ? def : winner;
  let grade;
  if (winner === sc.attacker) grade = s.turn <= sc.turns * 0.65 ? 'Decisive' : s.turn <= sc.turns * 0.85 ? 'Clear' : 'Narrow';
  else { const held = sc.objectives.filter((k) => s.owner[k] === def).length / sc.objectives.length; grade = held >= 1 ? 'Decisive' : held >= 0.5 ? 'Clear' : 'Narrow'; }
  s.result = { winner, grade }; ev.push({ t: 'end' });
}
