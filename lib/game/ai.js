// Computer opponent. It only uses enemies its own units can see, plus the public objective list. Before the units move it makes a plan for
// the turn (plan): which places the attack goes for and who takes part, and which of the defender's units wait behind the line as a reserve.
import { SCENARIOS, TYPES, other } from './data.js';
import * as E from './engine.js';
import { roadTo } from './ways.js';

const ORDER = { nav: 0, art: 0, atk: 1, ftr: 2, eng: 3, tank: 4, inf: 5, at: 6, rec: 7, aa: 8 };

// Yields event lists so the interface can animate one order at a time.
export function* aiTurn(s) {
  const side = s.side, sc = SCENARIOS[s.scn], attacking = sc.attacker === side;
  shop(s, side, attacking);
  const P = attacking ? assault(s, side, sc) : defence(s, side, sc);
  const turn = (u) => (attacking && E.T(u).cls === 'rec' ? -1 : ORDER[E.T(u).cls]); // an attack begins with a look at the enemy
  const ids = s.units.filter((u) => u.side === side).sort((a, b) => turn(a) - turn(b)).map((u) => u.id);
  for (const id of ids) {
    const u = s.units.find((q) => q.id === id);
    if (!u || s.result) continue;
    for (const ev of act(s, u, attacking, P)) yield ev;
  }
  // what the others have opened up: a second look for everyone who has not fired yet
  for (const id of ids) {
    const u = s.units.find((q) => q.id === id);
    if (!u || s.result || E.isAir(u) || u.attacked || u.serviced) continue;
    for (const ev of shoot(s, u, attacking)) yield ev;
  }
}

// how far it is to a place, in hexes: straight, or by the way round where rivers and woods make that longer
const leg = (s, u, k, x, y) => Math.max(E.dist(x, y, ...E.unkey(k)), Math.min(99, roadTo(s, u, k, x, y)) / 2);

// The attack goes for no more places than it still needs, the ones that lie nearest to its troops and are held most thinly, with everything it has.
function assault(s, side, sc) {
  const men = s.units.filter((u) => u.side === side && !E.isAir(u) && E.T(u).mc !== 'sea'), foes = E.seenEnemies(s, side).filter((e) => !E.isAir(e));
  const want = sc.objectives.filter((k) => s.owner[k] !== side), missing = Math.max(1, E.goal(sc) - (sc.objectives.length - want.length));
  const cost = (k) => { const l = men.map((u) => leg(s, u, k, u.x, u.y)).sort((a, b) => a - b).slice(0, 12), [x, y] = E.unkey(k); return l.reduce((a, d) => a + d, 0) / (l.length || 1) + foes.filter((e) => E.dist(e.x, e.y, x, y) <= 2).length * 1.2; };
  const pick = want.map((k) => ({ k, c: cost(k) })).sort((a, b) => a.c - b.c).slice(0, missing).map((q) => q.k);
  return { stay: new Set(), wait: new Set(), goals: new Map(men.map((u) => [u.id, pick])) };
}

// The defender leaves its garrisons where they are. The rest goes where the enemy is coming, as many to each place as the danger there asks for;
// a fifth of the mobile troops stays back between the places until the enemy is close to one of them.
function defence(s, side, sc) {
  const goals = new Map(), stay = new Set(), wait = new Set(), foes = E.seenEnemies(s, side).filter((e) => !E.isAir(e));
  const own = sc.objectives.filter((k) => s.owner[k] === side), lost = sc.objectives.filter((k) => s.owner[k] !== side);
  for (const k of sc.objectives) { const [x, y] = E.unkey(k), u = E.unitAt(s, x, y, false); if (u?.side === side) stay.add(u.id); }
  const men = s.units.filter((u) => u.side === side && !E.isAir(u) && E.T(u).mc !== 'sea' && !stay.has(u.id));
  const danger = [...own, ...lost].map((k) => { const [x, y] = E.unkey(k); return { k, near: Math.min(99, ...foes.map((e) => E.dist(e.x, e.y, x, y))), d: 0.2 + foes.reduce((a, e) => { const q = E.dist(e.x, e.y, x, y); return a + (q <= 8 ? E.eff(e) / 10 * (9 - q) / 9 : 0); }, 0) }; });
  const all = danger.reduce((a, q) => a + q.d, 0), pressed = danger.some((q) => q.near <= 3), mobile = men.filter((u) => ['tank', 'rec', 'inf'].includes(E.T(u).cls) && E.T(u).move > 2 && !foes.some((e) => E.dist(e.x, e.y, u.x, u.y) <= 4)).sort((a, b) => E.T(b).move - E.T(a).move || a.id - b.id);
  if (!pressed) for (const u of mobile.slice(0, Math.floor(men.length / 5))) wait.add(u.id);
  const share = new Map(danger.map((q) => [q.k, Math.ceil(q.d / all * men.length) + 1]));
  for (const u of men.sort((a, b) => a.id - b.id)) {
    const l = danger.filter((q) => share.get(q.k) > 0).map((q) => [q.k, leg(s, u, q.k, u.x, u.y)]).sort((a, b) => a[1] - b[1]); if (!l.length) continue;
    share.set(l[0][0], share.get(l[0][0]) - 1); goals.set(u.id, [l[0][0]]);
  }
  return { stay, goals, wait };
}

function value(s, u, d, attacking) {
  const f = E.forecast(s, u, d);
  let v = (f.dmg + f.pin * (attacking ? 0.6 : 0.45)) * E.T(d).cost / 10 - f.loss * E.T(u).cost / 10 * (attacking ? 0.65 : 1) - f.rugged * 25;
  if (f.overrun) v += 80;
  if (d.str - f.dmg < 1) v += 40;
  if (SCENARIOS[s.scn].objectives.includes(E.key(d.x, d.y))) v += attacking ? 45 : 15;
  if (f.loss > u.str * 0.6) v -= 60;
  return v;
}

function* act(s, u, attacking, P) {
  const t = E.T(u), air = E.isAir(u);
  // Rest first when badly hurt or empty.
  const plan = E.reinforcePlan(s, u);
  if (plan && !plan.elite && u.str <= 5 && E.supplyRate(s, u) >= 0.5) { E.reinforce(s, u); return; }
  if (u.ammo <= 1 && E.canSupply(s, u)) { E.supply(s, u); return; }

  const goals = P.goals.get(u.id) || SCENARIOS[s.scn].objectives, stay = P.stay.has(u.id) || P.wait.has(u.id);
  const foes = E.seenEnemies(s, u.side), ground = foes.filter((e) => !E.isAir(e));
  const guns = s.units.filter((q) => q.side === u.side && !E.isAir(q));
  const danger = ground.length ? Math.min(...ground.map((e) => E.dist(e.x, e.y, u.x, u.y))) : 99;
  const toGoal = (x, y) => Math.min(...goals.map((k) => leg(s, u, k, x, y)));
  const old = { x: u.x, y: u.y };

  if (t.mc === 'sea') { yield* shell(s, u, foes, attacking); return; }
  if (air) { yield* flySortie(s, u, foes); return; }

  if (E.canMount(u) && !stay && danger > 5 && toGoal(u.x, u.y) > 5) E.toggleMount(u);
  const opts = [{ x: u.x, y: u.y }];
  if (!stay) for (const [k] of E.reachable(s, u, foes)) { const [x, y] = E.unkey(k); opts.push({ x, y }); }
  let best = null;
  const ringed = (x, y) => ground.filter((e) => E.dist(e.x, e.y, x, y) <= 1).length;
  for (const o of opts) {
    const moved = o.x !== old.x || o.y !== old.y, ter = E.terrainAt(s, o.x, o.y), k = E.key(o.x, o.y);
    let v = 0;
    const d = toGoal(o.x, o.y);
    if (t.cls === 'art' || t.cls === 'aa') {
      v -= Math.max(0, d - 2) * (attacking ? 9 : 3); v -= ringed(o.x, o.y) * 45;
      v += Math.min(2, guns.filter((q) => q !== u && E.dist(q.x, q.y, o.x, o.y) === 1).length) * 8;
    } else {
      v -= d * (attacking ? 14 : 6) * (t.cls === 'rec' ? 0.7 : 1);
      v += ter.ent * (t.body === 'soft' ? 6 : 0); v -= ter.wet && !attacking ? 40 : 0;
      if (t.body === 'hard' && ter.close && ringed(o.x, o.y)) v -= 15;
    }
    if (u.mounted) v -= ground.filter((e) => E.dist(e.x, e.y, o.x, o.y) <= 4).length * 18;
    if (moved && s.owner[k] === other(u.side)) v += SCENARIOS[s.scn].objectives.includes(k) ? 160 : 60;
    if (!attacking && !moved) v += 14; // a dug-in defender prefers to stay put
    let tgt = null, tv = 0;
    u.x = o.x; u.y = o.y; const m0 = u.moved; u.moved = m0 || moved;
    for (const e of foes) if (E.canAttack(s, u, e)) { const q = value(s, u, e, attacking); if (q > tv) { tv = q; tgt = e; } }
    u.x = old.x; u.y = old.y; u.moved = m0;
    v += tv * 1.7;
    if (!best || v > best.v) best = { ...o, v, tgt, moved };
  }
  if (best.moved) {
    const ev = E.moveUnit(s, u, best.x, best.y); if (ev) yield ev;
    if (!s.units.includes(u) || s.result) return;
  }
  yield* shoot(s, u, attacking, best.tgt);
  if (s.units.includes(u) && !u.moved && !u.attacked && !u.serviced) {
    const p = E.reinforcePlan(s, u);
    if (p && !p.elite && u.str <= 8) E.reinforce(s, u); else if (u.ammo <= E.T(u).ammo / 2 && E.canSupply(s, u)) E.supply(s, u);
  }
}

function* shoot(s, u, attacking, first) {
  for (let i = 0; i < 4; i++) {
    if (!s.units.includes(u) || u.attacked || s.result) return;
    const list = E.targets(s, u).map((d) => ({ d, v: value(s, u, d, attacking) + (d === first ? 5 : 0) })).sort((a, b) => b.v - a.v);
    if (!list.length || list[0].v <= 0) return;
    const ev = E.attack(s, u, list[0].d); if (ev) yield ev; else return;
  }
}

// Ships close in until they have something worth shelling.
function* shell(s, u, foes, attacking) {
  const o = { x: u.x, y: u.y }, goals = SCENARIOS[s.scn].objectives.map(E.unkey); let best = null;
  for (const p of [[o.x, o.y], ...[...E.reachable(s, u, foes).keys()].map(E.unkey)]) {
    [u.x, u.y] = p; let v = -Math.min(...goals.map((g) => E.dist(...p, ...g))) * 2 - foes.filter((e) => E.dist(e.x, e.y, ...p) <= 1).length * 60;
    v += Math.max(0, ...foes.filter((e) => E.canAttack(s, u, e)).map((e) => value(s, u, e, attacking)));
    if (!best || v > best.v) best = { p, v };
  }
  u.x = o.x; u.y = o.y;
  if (best.p[0] !== u.x || best.p[1] !== u.y) { const ev = E.moveUnit(s, u, ...best.p); if (ev) yield ev; }
  yield* shoot(s, u, attacking);
}

function* flySortie(s, u, foes) {
  const home = (x, y) => Math.max(0, E.edgeDist(s, u.side, x, y) - 1);
  const reach = E.reachable(s, u, foes);
  const lowFuel = u.fuel < home(u.x, u.y) + E.T(u).move * 1.5 || u.ammo <= 1;
  if (!lowFuel && s.sky !== 'rain') {
    let best = null; const o = { x: u.x, y: u.y };
    for (const p of [[o.x, o.y], ...[...reach.keys()].map(E.unkey)]) {
      [u.x, u.y] = p;
      for (const e of foes) if (E.canAttack(s, u, e)) { const v = value(s, u, e, false) - home(...p); if (v > 10 && (!best || v > best.v)) best = { p, e, v }; }
    }
    u.x = o.x; u.y = o.y;
    if (best) {
      if (best.p[0] !== u.x || best.p[1] !== u.y) { const ev = E.moveUnit(s, u, ...best.p); if (ev) yield ev; }
      yield* shoot(s, u, false, best.e); return;
    }
  }
  const back = [...reach.keys()].map(E.unkey).sort((a, b) => home(...a) - home(...b))[0];
  if (back && home(...back) < home(u.x, u.y)) { const ev = E.moveUnit(s, u, ...back); if (ev) yield ev; }
}

function shop(s, side, attacking) {
  const pool = SCENARIOS[s.scn].pool[side], want = attacking ? ['tank', 'inf', 'eng', 'inf', 'art'] : ['inf', 'at', 'inf', 'tank'];
  const wish = want.map((c) => pool.find((id) => TYPES[id].cls === c)).filter(Boolean);
  for (let i = 0; i < 2; i++) {
    const reserve = attacking ? 0 : 80, type = wish[(s.turn + i) % wish.length];
    if (s.supply[side] < TYPES[type].cost + reserve) return;
    const goals = SCENARIOS[s.scn].objectives.map(E.unkey);
    const spot = E.placesFor(s, side, type).sort((a, b) => Math.min(...goals.map((g) => E.dist(...a, ...g))) - Math.min(...goals.map((g) => E.dist(...b, ...g))))[0];
    if (!spot) return;
    E.buy(s, side, type, ...spot);
  }
  void attacking;
}
