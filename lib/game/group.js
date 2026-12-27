// Orders for several units at once. Each order gives them one after the other the order the player could have given by hand, by the same rules.
import * as E from './engine.js';
import { roadTo } from './ways.js';

const ground = (u) => !E.isAir(u) && E.T(u).mc !== 'sea';
// Who belongs together: units of the same formation that stand near each other, or, for a unit without one, its neighbours.
export function mates(s, u) {
  const own = s.units.filter((q) => q.side === u.side && (ground(u) ? ground(q) : E.T(q).mc === E.T(u).mc)), out = [u];
  for (let i = 0; i < out.length; i++) for (const q of own) if (!out.includes(q) && u.name && q.name === u.name && E.dist(q.x, q.y, out[i].x, out[i].y) <= 4) out.push(q);
  return out.length > 1 ? out : own.filter((q) => E.dist(q.x, q.y, u.x, u.y) <= 2);
}

// March: whoever is nearest goes first, so that nobody stands in the way. Guns stop two hexes short. Those who have far to go and no enemy near
// take their trucks. When somebody runs into the enemy the rest stay where they are.
const behind = (u) => ['art', 'aa'].includes(E.T(u).cls);
export function* march(s, list, x, y) {
  const k = E.key(x, y), far = (u, a = u.x, b = u.y) => (ground(u) ? roadTo(s, u, k, a, b) : E.dist(a, b, x, y)), score = (u, a, b) => { const d = far(u, a, b); return behind(u) ? Math.abs(d - 3) + (d < 3 ? 2 : 0) : d; };
  for (const u of [...list].sort((a, b) => far(a) - far(b) || a.id - b.id)) {
    if (!s.units.includes(u) || !E.canMove(u)) continue;
    const foes = E.seenEnemies(s, u.side), on = u.mounted, load = !on && E.canMount(u) && far(u) > E.moveMax(u) * 2 && !foes.some((e) => !E.isAir(e) && E.dist(e.x, e.y, u.x, u.y) <= 6); if (load) E.toggleMount(u);
    const pick = () => { let best = { v: score(u, u.x, u.y) }; for (const at of E.reachable(s, u, foes).keys()) { const [a, b] = E.unkey(at), v = score(u, a, b); if (v < best.v) best = { v, a, b }; } return best; };
    let best = pick(); if (load && (best.a == null || foes.some((e) => !E.isAir(e) && E.dist(e.x, e.y, best.a, best.b) <= 5))) { E.toggleMount(u); best = pick(); } // not on trucks into the enemy's fire
    const ev = best.a == null ? null : E.moveUnit(s, u, best.a, best.b); if (!ev) continue;
    yield ev; if (ev.revealed || s.result) return;
  }
}

// Attack: guns first, then aircraft, then engineers, tanks and men, until the target is gone. Who would lose much more than it does stays out of it.
const FIRST = ['nav', 'art', 'atk', 'ftr', 'eng', 'tank', 'inf', 'at', 'rec', 'aa'];
const able = (s, list, d) => list.filter((u) => s.units.includes(u) && E.canAttack(s, u, d)).sort((a, b) => FIRST.indexOf(E.T(a).cls) - FIRST.indexOf(E.T(b).cls) || E.eff(b) - E.eff(a));
const worth = (f) => f.overrun || f.loss <= f.dmg * 1.5 + 0.8;
export function* assault(s, list, d) {
  for (const u of able(s, list, d)) {
    if (!s.units.includes(d) || s.result) return;
    if (!E.canAttack(s, u, d) || !worth(E.forecast(s, u, d))) continue;
    const ev = E.attack(s, u, d); if (ev) yield ev;
  }
}
// what such an attack does on average, for the panel: one after the other on what the ones before have left
export function outlook(s, list, d) {
  const was = { str: d.str, supp: d.supp, ent: d.ent }; let loss = 0, n = 0;
  for (const u of able(s, list, d)) { if (d.str < 0.5) break; const f = E.forecast(s, u, d); if (!worth(f)) continue; n++; loss += f.loss; d.str -= f.dmg; d.supp = Math.min(d.str, d.supp + f.pin); d.ent = Math.max(0, d.ent - 1); }
  const f = { n, loss, dmg: was.str - Math.max(0, d.str), pin: Math.max(0, d.supp - was.supp) }; Object.assign(d, was); return f;
}
