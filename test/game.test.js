import test from 'node:test';
import assert from 'node:assert/strict';
import { SCENARIOS, TYPES, TERRAIN } from '../src/data.js';
import * as E from '../src/engine.js';
import { aiTurn } from '../src/ai.js';

const field = (seed = 1) => { const s = E.newGame({ scn: 'kurgans', seed }); s.units = []; return s; };

test('battle data is consistent', () => {
  for (const [id, sc] of Object.entries(SCENARIOS)) {
    assert.equal(sc.map.length, 14);
    for (const r of sc.map) { assert.equal(r.length, 22, `${id}: ${r}`); for (const c of r) assert.ok(TERRAIN[c]); }
    const seen = new Set(), owned = [...sc.owned.R, ...sc.owned.G];
    for (const side of ['R', 'G']) for (const [t, x, y] of sc.units[side]) {
      assert.equal(TYPES[t].side, side);
      const k = E.key(x, y) + (TYPES[t].mc === 'air');
      assert.ok(!seen.has(k), `${id} stack at ${k}`); seen.add(k);
      if (TYPES[t].mc !== 'air') assert.ok(!'ws'.includes(sc.map[y][x]), `${id} ${t} in water at ${x},${y}`);
    }
    for (const k of Object.keys(sc.names)) assert.equal(E.getMap(id).t(...E.unkey(k)), 't', `${id} ${k}`);
    for (const k of owned) assert.ok('ta'.includes(E.getMap(id).t(...E.unkey(k))), `${id} ${k}`);
    for (const k of sc.objectives) assert.ok(sc.owned.G.includes(k));
  }
});

test('hex distance and neighbours agree', () => {
  const m = E.getMap('causeway');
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

test('shallows take a whole turn, the causeway does not', () => {
  const s = E.newGame({ scn: 'causeway' }); s.units = [];
  const inf = E.makeUnit(s, 'r_rifle', 3, 3), tank = E.makeUnit(s, 'r_t34', 10, 3);
  const r = [...E.reachable(s, inf).keys()].filter((k) => E.unkey(k)[1] >= 4);
  assert.ok(r.length > 0 && r.every((k) => E.unkey(k)[1] === 4));
  assert.ok([...E.reachable(s, tank).keys()].some((k) => E.unkey(k)[1] >= 7));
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
  s.units = [u]; const p = s.prestige.R; assert.ok(E.reinforce(s, u));
  assert.equal(u.str, 10); assert.ok(u.exp < 200); assert.ok(s.prestige.R < p); assert.equal(E.canMove(u), false);
});

test('hidden units ambush movers', () => {
  const s = field(4), t = E.makeUnit(s, 'r_t34', 2, 5), d = E.makeUnit(s, 'g_pak', 8, 6);
  E.makeUnit(s, 'r_rifle', 1, 1);
  assert.ok(!E.seenEnemies(s, 'R').includes(d));
  const ev = E.moveUnit(s, t, 8, 5) || E.moveUnit(s, t, 7, 6);
  assert.ok(ev.revealed); assert.ok(E.dist(t.x, t.y, 8, 6) >= 1);
});

test('anti-tank guns cover neighbours against armour only', () => {
  const s = field(), d = E.makeUnit(s, 'g_gren', 5, 6), pak = E.makeUnit(s, 'g_pak', 6, 6);
  const t = E.makeUnit(s, 'r_t34', 4, 6), i = E.makeUnit(s, 'r_rifle', 4, 7);
  assert.deepEqual(E.supporters(s, t, d), [pak]); assert.deepEqual(E.supporters(s, i, d), []);
});

test('taking every objective wins, running out of time loses', () => {
  const s = E.newGame({ scn: 'causeway' }); s.units = s.units.filter((u) => u.side === 'R' || u.type === 'g_222');
  s.owner['9,8'] = s.owner['15,9'] = 'R';
  const r = E.makeUnit(s, 'r_rifle', 11, 12); E.moveUnit(s, r, 10, 12);
  assert.deepEqual(s.result, { winner: 'R', grade: 'Decisive' });
  const q = E.newGame({ scn: 'causeway' }); for (let i = 0; i < 40 && !q.result; i++) E.endTurn(q);
  assert.equal(q.result.winner, 'G');
});

test('veterans carry over to the next battle', () => {
  const s = E.newGame({ scn: 'causeway', campaign: true }), t = s.units.find((u) => u.type === 'r_t34'); t.exp = 250; t.leader = { name: 'X', trait: 'quick' };
  const n = E.newGame({ scn: 'kurgans', core: E.coreOf(s), campaign: true });
  assert.ok(n.units.some((u) => u.type === 'r_t34' && u.exp === 250 && u.leader.trait === 'quick'));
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
        if (!E.isAir(u)) assert.ok(E.getMap(scn).t(u.x, u.y) !== 'w' || E.getMap(scn).road.has(E.key(u.x, u.y)));
      }
      E.endTurn(s);
    }
    assert.ok(s.result); return s;
  };
  for (const scn of Object.keys(SCENARIOS)) assert.deepEqual(run(scn, 7), run(scn, 7));
});
