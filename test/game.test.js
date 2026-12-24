import test from 'node:test';
import assert from 'node:assert/strict';
import { SCENARIOS, TYPES, TERRAIN } from '../lib/game/data.js';
import * as E from '../lib/game/engine.js';
import { aiTurn } from '../lib/game/ai.js';

const field = (seed = 1) => { const s = E.newGame({ scn: 'prokhorovka', seed }); s.units = []; return s; };

test('battle data is consistent', () => {
  for (const [id, sc] of Object.entries(SCENARIOS)) {
    assert.equal(sc.map.length, 14); assert.equal(sc.sky.length, sc.turns);
    for (const r of sc.map) { assert.equal(r.length, 22, `${id}: ${r}`); for (const c of r) assert.ok(TERRAIN[c]); }
    const seen = new Set(), owned = [...sc.owned.A, ...sc.owned.G], other = { A: 'G', G: 'A' };
    for (const side of ['A', 'G']) for (const [list, start] of [[sc.units[side], true], ...sc.waves.filter((w) => w.side === side).map((w) => [w.units, false])]) for (const [t, x, y] of list) {
      const T = TYPES[t], c = sc.map[y][x]; assert.equal(T.side, side, t); assert.equal(T.nat, sc.nation[side], t);
      const k = E.key(x, y) + (T.mc === 'air');
      if (start) { assert.ok(!seen.has(k), `${id} stack at ${k}`); seen.add(k); }
      if (T.mc === 'sea') assert.equal(c, 'w'); else if (T.mc !== 'air') assert.ok(c !== 'w' && (c !== 's' || sc.ports), `${id} ${t} in water at ${x},${y}`);
    }
    for (const t of [...sc.pool.A, ...sc.pool.G]) assert.ok(TYPES[t], t);
    for (const k of owned) assert.ok('th'.includes(E.getMap(id).t(...E.unkey(k))), `${id} ${k}`);
    for (const k of sc.objectives) { assert.ok(sc.owned[other[sc.attacker]].includes(k), k); assert.ok(sc.names[k]); }
    for (const k of sc.ports?.A || []) assert.equal(E.getMap(id).t(...E.unkey(k)), 's');
    for (const line of sc.roads) for (const [x, y] of line) assert.ok(x < 22 && y < 14);
    for (const k of E.getMap(id).road) assert.ok(!'sw'.includes(E.getMap(id).t(...E.unkey(k))), `${id} road in water ${k}`);
  }
});

test('hex distance and neighbours agree', () => {
  const m = E.getMap('omaha');
  for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) for (const [a, b] of m.nb(x, y)) assert.equal(E.dist(x, y, a, b), 1);
  assert.equal(E.dist(0, 0, 0, 2), 2);
  assert.equal(E.dist(0, 0, 5, 0), 5);
});

test('zones of control stop tanks', () => {
  const s = field(), t = E.makeUnit(s, 'r_t34', 3, 6);
  const far = Math.max(...[...E.reachable(s, t).keys()].map((k) => E.dist(3, 6, ...E.unkey(k))));
  assert.equal(far, 6);
  E.makeUnit(s, 'g_gren', 5, 6);
  assert.equal(E.reachable(s, t).get('4,6').left, 0);
  assert.ok(!E.reachable(s, t).has('5,6'));
});

test('troops wade one hex of surf a turn, and destroyers stay at sea', () => {
  const s = E.newGame({ scn: 'omaha' }), foes = [], inf = s.units.find((u) => u.x === 14 && u.y === 8), dd = s.units.find((u) => u.type === 'u_dd');
  for (const k of E.reachable(s, inf, foes).keys()) if (E.getMap('omaha').t(...E.unkey(k)) === 's') assert.equal(E.dist(14, 8, ...E.unkey(k)), 1);
  for (const k of E.reachable(s, dd, foes).keys()) assert.ok('ws'.includes(E.getMap('omaha').t(...E.unkey(k))));
});

test('history sends its reinforcements and its weather', () => {
  const s = E.newGame({ scn: 'bastogne' }), n = s.units.length; assert.equal(s.sky, 'cloud'); let came = 0;
  while (s.turn < 14 || s.side !== 'A') for (const e of E.endTurn(s)) if (e.t === 'arrive') came += e.ids.length;
  assert.equal(came, 4 + 2 + 3 + 3); assert.equal(s.units.length, n + came); assert.equal(s.sky, 'clear');
});

test('entrenchment protects, and engineers get around it', () => {
  const s = field(), a = E.makeUnit(s, 'r_rifle', 3, 6), sap = E.makeUnit(s, 'r_sap', 4, 5), d = E.makeUnit(s, 'g_gren', 4, 6);
  d.ent = 0; const open = E.forecast(s, a, d).dmg, sapOpen = E.forecast(s, sap, d).dmg;
  d.ent = 6; const dug = E.forecast(s, a, d).dmg, sapDug = E.forecast(s, sap, d).dmg;
  assert.ok(dug < open * 0.7); assert.ok(sapDug > sapOpen * 0.7);
  assert.ok(E.ruggedChance(a, d, false) > E.ruggedChance(sap, d, false));
});

test('artillery pins from range without reply and supports neighbours', () => {
  const s = field(), g = E.makeUnit(s, 'r_m30', 3, 6), scout = E.makeUnit(s, 'r_ba64', 4, 6), d = E.makeUnit(s, 'g_gren', 6, 6);
  assert.ok(E.canAttack(s, g, d));
  const f = E.forecast(s, g, d); assert.equal(f.loss, 0); assert.ok(f.pin > f.dmg);
  assert.deepEqual(E.supporters(s, d, scout).map((u) => u.id), [g.id].filter(() => E.dist(4, 6, 6, 6) <= 1));
  d.x = 5; d.side = 'G';
  assert.deepEqual(E.supporters(s, d, scout).map((u) => u.id), [g.id]);
  g.moved = true; assert.ok(!E.canAttack(s, g, d));
});

test('tanks overrun broken units in the open and keep their attack', () => {
  const s = field(), t = E.makeUnit(s, 'r_t34', 3, 7), d = E.makeUnit(s, 'g_gren', 4, 7);
  E.makeUnit(s, 'g_gren', 20, 2); d.str = 2;
  const ev = E.attack(s, t, d);
  assert.ok(ev.some((e) => e.how === 'overrun')); assert.equal(t.attacked, false); assert.equal(s.units.includes(d), false);
});

test('supply falls with enemies next door, recruits dilute experience', () => {
  const s = field(), u = E.makeUnit(s, 'r_rifle', 3, 6); u.ammo = 0; u.str = 5; u.exp = 200;
  assert.equal(E.supplyRate(s, u), 1);
  E.makeUnit(s, 'g_gren', 4, 6); assert.equal(E.supplyRate(s, u), 0.5);
  E.makeUnit(s, 'g_gren', 2, 6); E.makeUnit(s, 'g_gren', 3, 5); assert.equal(E.supplyRate(s, u), 0);
  s.units = [u]; const p = s.supply.A; assert.ok(E.reinforce(s, u));
  assert.equal(u.str, 10); assert.ok(u.exp < 200); assert.ok(s.supply.A < p); assert.equal(E.canMove(u), false);
});

test('hidden units ambush movers', () => {
  const s = field(4), t = E.makeUnit(s, 'r_t34', 2, 5), d = E.makeUnit(s, 'g_pak', 8, 6);
  E.makeUnit(s, 'r_rifle', 1, 1);
  assert.ok(!E.seenEnemies(s, 'A').includes(d));
  const ev = E.moveUnit(s, t, 8, 5) || E.moveUnit(s, t, 7, 6);
  assert.ok(ev.revealed); assert.ok(E.dist(t.x, t.y, 8, 6) >= 1);
});

test('anti-tank guns cover neighbours against armour only', () => {
  const s = field(), d = E.makeUnit(s, 'g_gren', 5, 6), pak = E.makeUnit(s, 'g_pak', 6, 6);
  const t = E.makeUnit(s, 'r_t34', 4, 6), i = E.makeUnit(s, 'r_rifle', 4, 7);
  assert.deepEqual(E.supporters(s, t, d), [pak]); assert.deepEqual(E.supporters(s, i, d), []);
});

test('taking every objective wins, running out of time loses', () => {
  const s = E.newGame({ scn: 'prokhorovka' }); s.units = s.units.filter((u) => u.side === 'A' || u.type === 'g_222');
  s.owner['10,6'] = s.owner['3,4'] = s.owner['5,11'] = 'A';
  const r = E.makeUnit(s, 'r_rifle', 11, 4); E.moveUnit(s, r, 10, 4);
  assert.deepEqual(s.result, { winner: 'A', grade: 'Decisive' });
  const q = E.newGame({ scn: 'prokhorovka' }); for (let i = 0; i < 40 && !q.result; i++) E.endTurn(q);
  assert.equal(q.result.winner, 'G');
});

test('computer against computer finishes legally and repeatably', () => {
  const run = (scn, seed) => {
    const s = E.newGame({ scn, seed });
    for (let i = 0; i < 80 && !s.result; i++) {
      for (const ev of aiTurn(s)) assert.ok(Array.isArray(ev));
      const spots = new Set();
      for (const u of s.units) {
        const k = E.key(u.x, u.y) + E.isAir(u); assert.ok(!spots.has(k), `stack ${k}`); spots.add(k);
        assert.ok(u.str > 0 && u.str <= 15 && u.ammo >= 0 && u.fuel >= 0);
        if (!E.isAir(u)) assert.equal(E.getMap(scn).t(u.x, u.y) === 'w' && E.T(u).mc !== 'sea', false);
      }
      E.endTurn(s);
    }
    assert.ok(s.result); return s;
  };
  for (const scn of Object.keys(SCENARIOS)) assert.deepEqual(run(scn, 7), run(scn, 7));
});

test('a point on the ground finds the hex it lies in', async () => {
  const { center, hexAt, HEX } = await import('../lib/three/land.js');
  for (let y = 0; y < 14; y++) for (let x = 0; x < 22; x++) {
    const [a, b] = center(x, y);
    for (let i = 0; i < 12; i++) assert.deepEqual(hexAt(a + Math.cos(i / 6 * Math.PI) * HEX * 0.48, b + Math.sin(i / 6 * Math.PI) * HEX * 0.48), [x, y]);
  }
  assert.equal(hexAt(-20, 10), null);
});
test('every unit type has a model or is drawn as soldiers, and every battle has its map files', async () => {
  const { MODELS } = await import('../lib/three/models.js'), fs = await import('node:fs'), { TYPES: ALL, SCENARIOS: S, CLASSES: C } = await import('../lib/game/data.js'), { SIGNS } = await import('../lib/play/symbols.js');
  for (const id in ALL) assert.ok(MODELS[id] || ['inf', 'eng'].includes(ALL[id].cls), id);
  for (const c in C) assert.ok(SIGNS[c], c);
  for (const id in S) for (const f of ['.json', '-near.jpg', '-far.jpg']) assert.ok(fs.existsSync(new URL(`../public/terrain/${id}${f}`, import.meta.url)), id + f);
});
