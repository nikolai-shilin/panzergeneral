import test from 'node:test';
import assert from 'node:assert/strict';
import { BATTLES, CAMPAIGNS, MENU, SEASON_LIST, SCENARIOS, TYPES, TERRAIN, SKY, clock, skyAt } from '../lib/game/data.js';
import { SKILLS, TRAITS, fits, newLeader } from '../lib/game/skills.js';
import * as K from '../lib/game/campaign.js';
import * as E from '../lib/game/engine.js';
import { aiTurn } from '../lib/game/ai.js';
import { carry } from '../lib/game/moved.js';
import { ALIKE, OWN, REAL } from '../lib/game/real.js';
import { BAKED } from '../lib/three/baked.js';
import { FORCES } from '../lib/game/forces.js';
import { THEATRES } from '../lib/game/theatres.js';

const field = (seed = 1) => { const s = E.newGame({ scn: 'prokhorovka', seed }); s.units = []; return s; };

test('battle data is consistent', () => {
  for (const [id, sc] of Object.entries(SCENARIOS)) {
    assert.ok(sc.map.length >= 14 && sc.map[0].length >= 24, id); assert.equal(sc.sky.length, sc.turns, id); assert.ok(sc.sun.lat && clock(id, sc.turns));
    for (const r of sc.map) { assert.equal(r.length, sc.map[0].length, `${id}: ${r}`); for (const c of r) assert.ok(TERRAIN[c]); }
    const seen = new Set(), owned = [...sc.owned.A, ...sc.owned.G], other = { A: 'G', G: 'A' };
    for (const side of ['A', 'G']) for (const [list, start] of [[sc.units[side], true], ...sc.waves.filter((w) => w.side === side).map((w) => [w.units, false])]) for (const [t, x, y] of list) {
      const T = TYPES[t], c = sc.map[y][x]; assert.equal(T.side, side, t); assert.ok(T.nat === sc.nation[side] || sc.allies?.includes(T.nat), t);
      const k = E.key(x, y) + (T.mc === 'air');
      if (start) { assert.ok(!seen.has(k), `${id} stack at ${k}`); seen.add(k); }
      if (T.mc === 'sea') assert.equal(c, 'w'); else if (T.mc !== 'air') assert.ok(!'wr'.includes(c) && (c !== 's' || sc.ports), `${id} ${t} in water at ${x},${y}`);
    }
    for (const t of [...sc.pool.A, ...sc.pool.G]) assert.ok(TYPES[t], t);
    for (const k of owned) assert.ok(!'wsmr'.includes(E.getMap(id).t(...E.unkey(k))), `${id} ${k}`);
    assert.ok(sc.objectives.filter((k) => sc.owned[other[sc.attacker]].includes(k)).length >= 3, id); for (const k of sc.objectives) { assert.ok(owned.includes(k), k); assert.ok(sc.names[k]); }
    for (const k of sc.ports?.A || []) assert.equal(E.getMap(id).t(...E.unkey(k)), 's');
    for (const line of sc.roads) for (const [x, y] of line) assert.ok(E.getMap(id).inside(x, y), `${id} ${x},${y}`);
    for (const k of E.getMap(id).road) assert.ok(!'sw'.includes(E.getMap(id).t(...E.unkey(k))), `${id} road in water ${k}`);
  }
});

const BN = { company: 0.25, half: 0.5, battalion: 1, pair: 2, regiment: 3 }, MASSED = (type) => ['inf', 'eng', 'tank', 'rec'].includes(TYPES[type].cls) && type !== 'g_mg';
test('every battle has as many units of men and tanks as there really were, each with its experience and strength', () => {
  for (const id of BATTLES) for (const k of ['A', 'G']) {
    const sc = SCENARIOS[id], all = [...sc.units[k], ...(sc.waves || []).filter((w) => w.side === k).flatMap((w) => w.units)], [real, scale] = FORCES[id][k];
    assert.equal(all.filter(([t]) => MASSED(t)).length, Math.round(real / BN[scale]), `${id} ${k}`);
    for (const [, , , o] of all) assert.ok((o.str ?? 10) >= 1 && (o.str ?? 10) <= 10 && (o.exp || 0) <= 600, id);
  }
});
test('a battle saved on the old maps moves over to the new ones', () => {
  const s = E.newGame({ scn: 'stalingrad' }), u = s.units[0], [x, y] = [u.x, u.y]; delete s.moved; for (const q of s.units) { q.x -= 8; q.y -= 4; } s.owner = Object.fromEntries(Object.entries(s.owner).map(([k, v]) => { const [a, b] = E.unkey(k); return [E.key(a - 8, b - 4), v]; })); s.marks = [{ k: 'crater', x: 5, z: 5, r: 2 }];
  const was = E.newGame({ scn: 'stalingrad' }).owner, t = carry(JSON.parse(JSON.stringify(s))); assert.deepEqual([t.units[0].x, t.units[0].y], [x, y]); assert.deepEqual(t.owner, was); assert.equal(t.marks[0].x, 85); assert.equal(new Set(t.units.map((q) => `${q.x},${q.y},${E.isAir(q)}`)).size, t.units.length);
  for (const scn of ['longstop', 'kvam', 'lwow', 'berlin']) { const g = E.newGame({ scn }); delete g.moved; const h = carry(g), m = E.getMap(scn); for (const q of h.units) assert.ok(m.inside(q.x, q.y), scn); assert.equal(carry(h), h); }
});
test('every battle has its real forces and its place on the campaign map', () => {
  for (const id of BATTLES) for (const k of ['A', 'G']) { const [n, scale] = FORCES[id][k]; assert.ok(n > 0 && BN[scale], id); assert.equal(FORCES[id].A[1], FORCES[id].G[1], id); }
  const maps = Object.keys(THEATRES); // one map, or one for every few chapters
  for (const [id, { battles, chapters }] of Object.entries(CAMPAIGNS)) for (const b of battles) assert.equal(maps.filter((k) => (chapters ? k.replace(/-\d+$/, '') === id : k === id) && THEATRES[k].at[b]).length, 1, `${id} ${b}`);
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
  const s = E.newGame({ scn: 'omaha' }), foes = [], inf = s.units.find((u) => u.x === 26 && u.y === 10), dd = s.units.find((u) => u.type === 'u_dd');
  for (const k of E.reachable(s, inf, foes).keys()) if (E.getMap('omaha').t(...E.unkey(k)) === 's') assert.equal(E.dist(26, 10, ...E.unkey(k)), 1);
  for (const k of E.reachable(s, dd, foes).keys()) assert.ok('ws'.includes(E.getMap('omaha').t(...E.unkey(k))));
});

test('history sends its reinforcements and its weather', () => {
  const s = E.newGame({ scn: 'bastogne' }), n = s.units.length; assert.equal(s.sky, 'cloud'); let came = 0;
  while (s.turn < 14 || s.side !== 'A') for (const e of E.endTurn(s)) if (e.t === 'arrive') came += e.ids.length;
  assert.equal(came, SCENARIOS.bastogne.waves.reduce((a, w) => a + w.units.length, 0)); assert.ok(came > 9); assert.equal(s.units.length, n + came); assert.equal(s.sky, 'clear');
});

test('every battle has weather the rules know on every turn', () => {
  for (const [id, sc] of Object.entries(SCENARIOS)) for (let t = 1; t <= sc.turns; t++) assert.ok(SKY[sc.sky[t - 1]], `${id}, turn ${t}: ${sc.sky[t - 1]}`);
  for (const id of Object.keys(SCENARIOS)) assert.ok(['clear', 'cloud', 'rain'].includes(E.newGame({ scn: id }).sky), id);
  assert.deepEqual([skyAt('brest41', 1), skyAt('borodino', 5), skyAt('borodino', 1), skyAt('borodino', 2)], [{ sky: 'cloud', fog: true, snow: false }, { sky: 'rain', snow: true }, { sky: 'cloud', snow: false }, { sky: 'rain', snow: false }]);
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

test('whoever passes right beside an unseen enemy is ambushed, on both sides', () => {
  for (const type of ['r_t34', 'r_ba64']) { // recon too
    const s = field(4), u = E.makeUnit(s, type, 3, 6), d = E.makeUnit(s, 'g_pak', 8, 6); u.mp = 20; assert.ok(!E.seenEnemies(s, 'A').includes(d));
    const [to] = [...E.reachable(s, u)].find(([, r]) => { const near = r.path.map(([x, y]) => E.dist(x, y, 8, 6)); return near.includes(1) && !near.includes(0) && near.at(-1) > 1; }), ev = E.moveUnit(s, u, ...E.unkey(to));
    assert.equal(ev.find((e) => e.text === 'Ambush').by, d.id, type); assert.equal(ev.find((e) => e.t === 'fire').id, d.id); assert.ok(ev.revealed);
    assert.ok(s.units.includes(u)); assert.equal(E.dist(u.x, u.y, 8, 6), 1); assert.ok(u.attacked && !E.canMove(u) && !E.targets(s, u).length); assert.ok(E.canSee(s, 'A', d));
  }
  // beside it at the very end of the move counts as well; an enemy already in sight, one that has no ammunition and a leader who slips through do not
  const end = (foe, change = () => {}) => { const s = field(4), u = E.makeUnit(s, 'r_t34', 3, 6), d = E.makeUnit(s, foe, 8, 6); u.mp = 9; change(s, u, d); const ev = E.moveUnit(s, u, 7, 6); assert.ok(ev); return ev.some((e) => e.text === 'Ambush'); };
  assert.ok(end('g_pak')); assert.ok(!end('g_pak', (s) => E.makeUnit(s, 'r_rifle', 8, 8))); assert.ok(!end('g_pak', (s, u, d) => { d.ammo = 0; })); assert.ok(!end('g_pak', (s, u) => { u.leader = { skills: ['ghost'] }; }));
  // the enemy falls into the same trap
  const s = field(4), d = E.makeUnit(s, 'g_pz4', 3, 6); s.side = 'G'; d.mp = 9; const at = E.makeUnit(s, 'r_t34', 8, 6), ev = E.moveUnit(s, d, 7, 6); assert.equal(ev.find((e) => e.text === 'Ambush').by, at.id);
});
test('aircraft are ambushed in passing by fighters and anti-air guns only', () => {
  const past = (foe) => { const s = field(4), u = E.makeUnit(s, 'r_il2', 1, 6), d = E.makeUnit(s, foe, 9, 6); assert.ok(!E.seenEnemies(s, 'A').includes(d)); const ev = E.moveUnit(s, u, 10, 5) || E.moveUnit(s, u, 10, 6); assert.ok(ev, foe); return ev.some((e) => e.text === 'Ambush' && e.by === d.id); };
  assert.ok(past('g_88')); assert.ok(past('g_109')); assert.ok(!past('g_pz4'));
});

test('anti-tank guns cover neighbours against armour only', () => {
  const s = field(), d = E.makeUnit(s, 'g_gren', 5, 6), pak = E.makeUnit(s, 'g_pak', 6, 6);
  const t = E.makeUnit(s, 'r_t34', 4, 6), i = E.makeUnit(s, 'r_rifle', 4, 7);
  assert.deepEqual(E.supporters(s, t, d), [pak]); assert.deepEqual(E.supporters(s, i, d), []);
});

test('taking every objective wins, running out of time loses', () => {
  const s = E.newGame({ scn: 'prokhorovka' }); s.units = s.units.filter((u) => u.side === 'A' || u.type === 'g_222');
  s.owner['18,12'] = s.owner['11,10'] = s.owner['13,17'] = 'A';
  const r = E.makeUnit(s, 'r_rifle', 19, 10); E.moveUnit(s, r, 18, 10);
  assert.deepEqual(s.result, { winner: 'A', grade: 'Decisive' });
  const q = E.newGame({ scn: 'prokhorovka' }); for (let i = 0; i < 40 && !q.result; i++) E.endTurn(q);
  assert.equal(q.result.winner, 'G');
});

for (const scn of BATTLES) test(`computer against computer finishes legally and repeatably: ${scn}`, () => {
  const run = (seed) => {
    const s = E.newGame({ scn, seed, human: null });
    for (let i = 0; i < 80 && !s.result; i++) {
      for (const ev of aiTurn(s)) assert.ok(Array.isArray(ev));
      const spots = new Set();
      for (const u of s.units) {
        const k = E.key(u.x, u.y) + E.isAir(u); assert.ok(!spots.has(k), `stack ${k}`); spots.add(k);
        assert.ok(u.str > 0 && u.str <= 15 && u.ammo >= 0 && u.fuel >= 0 && E.points(u) === 0);
        if (!E.isAir(u)) assert.equal(E.getMap(scn).t(u.x, u.y) === 'w' && E.T(u).mc !== 'sea', false);
      }
      E.endTurn(s);
    }
    assert.ok(s.result); return s;
  };
  assert.deepEqual(run(7), run(7));
});

test('a river takes a whole turn to ford, and wheels need a bridge', () => {
  const s = E.newGame({ scn: 'kharkov' }); s.units = []; const m = E.getMap('kharkov'); let x, y;
  for (let b = 1; b < m.h - 1 && x == null; b++) for (let a = 1; a < m.w - 1; a++) if (m.t(a, b) === 'r' && !m.road.has(E.key(a, b)) && m.nb(a, b).some(([p, q]) => m.t(p, q) === '.')) { [x, y] = [a, b]; break; }
  const [a, b] = m.nb(x, y).find(([p, q]) => m.t(p, q) === '.'), foot = E.makeUnit(s, 'r_rifle', a, b); assert.equal(E.reachable(s, foot).get(E.key(x, y)).left, 0);
  const car = E.makeUnit(s, 'r_ba64', a, b); s.units = [car]; assert.ok(!E.reachable(s, car).has(E.key(x, y)));
});

test('a star teaches a skill, and every skill does what it says', () => {
  const s = field(), a = E.makeUnit(s, 'r_t34', 3, 7), d = E.makeUnit(s, 'g_gren', 4, 7), dmg = () => E.forecast(s, a, d).dmg, loss = () => E.forecast(s, a, d).loss; d.ent = 0;
  assert.equal(E.learn(a, 'aim'), false); a.exp = 400; assert.equal(E.points(a), 3); const was = [dmg(), loss(), E.moveMax(a), E.ammoMax(a)];
  assert.ok(E.learn(a, 'aim')); assert.ok(dmg() > was[0]); assert.ok(E.learn(a, 'grit')); assert.ok(loss() < was[1]); assert.ok(E.learn(a, 'stride')); assert.equal(E.moveMax(a), was[2] + 1); assert.equal(E.learn(a, 'aim'), false); assert.equal(E.learn(d, 'fire'), false);
  const v = E.makeUnit(s, 'r_m30', 10, 2, { exp: 240 }); assert.equal(E.points(v), 0); assert.equal(Object.values(v.skills).reduce((p, q) => p + q, 0), 2);
});

test('leaders bring three skills their troops can use, and those skills work', () => {
  let n = 0; const rnd = () => ((n = (n * 16807 + 11) % 2147483647) / 2147483647);
  for (const id in TYPES) for (let i = 0; i < 20; i++) { const l = newLeader(TYPES[id].nat, TYPES[id].cls, rnd); assert.ok(l.skills.length === 3 || TYPES[id].cls === 'nav', id); assert.equal(new Set(l.skills).size, l.skills.length); for (const k of l.skills) assert.ok(TRAITS[k] && fits(k, TYPES[id].cls), `${id} ${k}`); }
  const lead = (...skills) => ({ name: 'Test', rank: 'Major', arm: 'armor', skills });
  let s = field(), t = E.makeUnit(s, 'r_t34', 3, 7), d = E.makeUnit(s, 'g_gren', 5, 7); assert.equal(E.reachable(s, t).get('4,7').left, 0); t.leader = lead('ghost'); assert.ok(E.reachable(s, t).get('4,7').left > 0);
  t.leader = null; t.x = 4; const plain = E.forecast(s, t, d).dmg, mate = E.makeUnit(s, 'r_rifle', 3, 7); mate.leader = lead('inspire'); assert.ok(E.forecast(s, t, d).dmg > plain);
  s = field(); t = E.makeUnit(s, 'r_t34', 3, 7, { leader: lead('again') }); d = E.makeUnit(s, 'g_222', 4, 7); E.makeUnit(s, 'g_gren', 20, 2); d.str = 1; d.type = 'g_lefh'; s.sky = 'clear';
  for (let i = 0; i < 9 && s.units.includes(d); i++) { t.attacked = false; t.ammo = 8; E.attack(s, t, d); } assert.equal(s.units.includes(d), false); assert.equal(t.attacked, false);
  const sky = E.makeUnit(s, 'r_il2', 5, 6), foe = E.makeUnit(s, 'g_gren', 5, 5); s.sky = 'rain'; assert.equal(E.canAttack(s, sky, foe), false); sky.leader = lead('weather'); assert.ok(E.canAttack(s, sky, foe));
});

test('a campaign army keeps its units, experience, skills and leaders from battle to battle', () => {
  for (const id in CAMPAIGNS) for (const side of CAMPAIGNS[id].only ? [CAMPAIGNS[id].only] : ['A', 'G']) {
    let C = K.startCampaign(id, side, 3); assert.ok(C.core.length >= 9, id + side); const hero = C.core[0].cid;
    for (let n = 0; C.phase !== 'over'; n++) {
      assert.ok(n < 70); C = JSON.parse(JSON.stringify(C)); K.teachAll(C); assert.ok(C.core.every((u) => E.points(u) === 0)); const before = C.core.length, s = K.prepare(C), own = s.units.filter((u) => u.side === side);
      assert.equal(own.filter((u) => u.cid).length, before); assert.ok(own.length <= Math.max(E.UNIT_LIMIT, 150)); assert.equal(new Set(s.units.map((u) => E.key(u.x, u.y) + E.isAir(u))).size, s.units.length);
      for (const u of own) { const t = E.getMap(s.scn).t(u.x, u.y); assert.ok(E.isAir(u) || (E.T(u).mc === 'sea') === (t === 'w'), `${s.scn} ${u.type} in ${t}`); const c = C.core.find((q) => q.cid === u.cid); if (c) assert.deepEqual([u.type, u.exp, u.skills, u.leader], [c.type, c.exp, c.skills, c.leader]); }
      const star = own.find((u) => u.cid === hero) || own.find((u) => u.cid); star.kills += 2; star.dealt = 12; const exp = star.exp; s.result = { winner: side, grade: 'Clear' }; const r = K.conclude(C, s), now = C.core.find((u) => u.cid === star.cid);
      assert.ok(r.won && now.exp >= Math.min(899, exp + 45 + 24 + 24)); if (!n) assert.ok(C.core.some((u) => u.leader), 'the first battle finds a leader'); assert.ok(!C.core.some((u) => u.lent)); assert.equal(C.stage, n + 1);
    }
    assert.ok(C.log.length >= 3, id); assert.equal(K.ending(C), 0);
  }
});

const play = (C, winner) => { const s = K.prepare(C); s.result = { winner, grade: 'Clear' }; K.conclude(C, s); };
test('a win and a loss lead to different battles, and every battle of a campaign can be reached', () => {
  for (const [id, { battles, tree }] of Object.entries(CAMPAIGNS)) {
    const seen = new Set(), walk = (b) => { assert.ok(SCENARIOS[b] && battles.includes(b), `${id} ${b}`); if (seen.has(b)) return; seen.add(b); for (const w of ['A', 'G']) for (const q of K.leads(id, b, w)) { assert.ok(battles.indexOf(q) > battles.indexOf(b), `${id} goes back from ${b} to ${q}`); walk(q); } };
    walk(battles[0]); assert.equal(seen.size, battles.length, id); assert.ok(battles.some((b) => tree[b] && tree[b].A.join() !== tree[b].G.join()), id); assert.equal(K.ahead(id, battles.at(-1)), 0, id);
  }
  const C = K.startCampaign('stalingrad', 'A', 9), first = K.sceneOf(C); play(C, 'A'); const won = K.options(C); assert.deepEqual(won, CAMPAIGNS.stalingrad.tree[first].A); assert.equal(K.choose(C, first), false);
  for (const b of won) { assert.ok(K.choose(C, b)); assert.equal(K.sceneOf(C), b); } K.retry(C);
});
test('a campaign follows one real army in chapters, and can begin with any of them', () => {
  assert.ok(MENU.length >= 19); assert.ok(Object.keys(CAMPAIGNS).filter((k) => !MENU.includes(k)).every((k) => CAMPAIGNS[k].old));
  for (const id of MENU) {
    const { battles, chapters, side } = CAMPAIGNS[id]; assert.ok(battles.length >= 12, id); assert.equal(new Set(battles).size, battles.length, id);
    for (const [n, c] of chapters.entries()) {
      assert.match(c.season, /19\d\d/); assert.ok(c.goal && c.name && c.battles.length, id); const C = K.startCampaign(id, side, 5, n); assert.equal(K.sceneOf(C), c.battles[0]); assert.ok(C.core.length >= 2, `${id} ${n}`);
    }
  }
  assert.deepEqual(SEASON_LIST.flatMap((q) => q.battles).sort(), [...BATTLES].sort());
});
test('half of the battles of a chapter reach its objective, once, and bring supply', () => {
  const C = K.startCampaign('centre', 'G', 5, 3), n = CAMPAIGNS.centre.chapters[3].battles.length, need = Math.ceil(n / 2); let paid = 0;
  for (let i = 0; i < n; i++) { play(C, 'G'); if (C.report.goal === 3) { paid += 1; assert.equal(i, need - 1); assert.equal(C.bank, C.report.kept + C.report.supply + K.GOAL_SUPPLY); } K.choose(C, CAMPAIGNS.centre.chapters[3].battles[i + 1]); }
  assert.equal(paid, 1); assert.ok(K.goal(C, 3).reached); assert.equal(K.entered(C).length, 1);
  const D = K.startCampaign('centre', 'G', 5, 3); play(D, 'A'); assert.ok(K.options(D).includes(CAMPAIGNS.centre.chapters[4].battles[0])); assert.equal(K.goal(D, 3).reached, false);
});
test('a campaign begun as a row of battles goes on where it was, and then follows the paths', () => {
  const old = { poland: ['mokra', 'piotrkow', 'bzura', 'warsaw'], ardennes: ['saintvith', 'bastogne', 'celles', 'houffalize'], russia: ['dubno', 'smolensk', 'mtsensk', 'istra'] };
  for (const [id, list] of Object.entries(old)) for (const named of [true, false]) for (let stage = 0; stage < 4; stage++) {
    let C = K.startCampaign(id, 'G', 4); for (let i = 0; i < stage; i++) { C.battles = [...list]; play(C, 'G'); } C.battles = [...list]; C.stage = stage; C.phase = 'refit';
    if (!named) delete C.battles; C = K.mend(JSON.parse(JSON.stringify(C))); assert.equal(K.sceneOf(C), list[stage]); assert.deepEqual(C.log.map((q) => q.scn), list.slice(0, stage));
    let n = 0; while (C.phase !== 'over') { play(C, 'G'); assert.ok(n++ < 14); } assert.equal(new Set(C.log.map((q) => q.scn)).size, C.log.length);
  }
  assert.equal(K.mend(null), null); assert.equal(K.mend({ v: 1, id: 'nowhere' }), null);
});

test('between battles: replacements, new units, officers, defeat and another try', () => {
  const C = K.startCampaign('normandy', 'A', 5), u = C.core.find((q) => q.type === 'u_rifle'); C.bank = 1000; u.str = 5; u.exp = 200;
  assert.ok(K.fill(C, u, true)); assert.deepEqual([u.str, u.exp], [10, 200]); u.str = 5; assert.ok(K.fill(C, u)); assert.equal(u.exp, 100);
  const n = K.recruit(C, 'u_m4'); assert.ok(C.core.includes(n)); assert.equal(K.recruit(C, 'r_t34'), null);
  const o = { name: 'Tully', rank: 'Major', arm: 'foot', skills: ['ghost', 'march', 'eyes'] }; C.officers.push(o); assert.equal(K.assign(C, n, o), false); assert.ok(K.assign(C, u, o)); assert.equal(C.officers.length, 0); assert.ok(K.relieve(C, u)); assert.equal(C.officers.length, 1);
  const army = JSON.stringify(C.core), lose = () => play(C, 'G');
  const first = K.sceneOf(C); lose(); assert.equal(C.phase, 'refit'); assert.deepEqual(K.leads('normandy', first, 'G'), K.options(C)); assert.ok(K.retry(C)); assert.equal(C.stage, 0); assert.equal(K.sceneOf(C), first); assert.equal(JSON.stringify(C.core), army);
  for (let n = 0; C.phase !== 'over'; n++) { assert.ok(n < 14); lose(); } assert.equal(K.ending(C), 2);
  for (const k in SKILLS) assert.ok(SKILLS[k].for.length && SKILLS[k].max > 0);
});

test('a point on the ground finds the hex it lies in', async () => {
  const { center, hexAt, HEX, setBoard } = await import('../lib/three/land.js'); setBoard(36, 22);
  for (let y = 0; y < 22; y++) for (let x = 0; x < 36; x++) {
    const [a, b] = center(x, y);
    for (let i = 0; i < 12; i++) assert.deepEqual(hexAt(a + Math.cos(i / 6 * Math.PI) * HEX * 0.48, b + Math.sin(i / 6 * Math.PI) * HEX * 0.48), [x, y]);
  }
  assert.equal(hexAt(-20, 10), null);
});
test('every unit type has a model or is drawn as soldiers, and every battle has its map files', async () => {
  const { MODELS } = await import('../lib/three/models.js'), fs = await import('node:fs'), { TYPES: ALL, SCENARIOS: S } = await import('../lib/game/data.js'), { ARMS, armOf, signSvg } = await import('../lib/play/mapsigns.js');
  for (const id in ALL) assert.ok(MODELS[id] || ['inf', 'eng'].includes(ALL[id].cls), id);
  for (const id in ALL) { assert.ok(ARMS[armOf(id)], id); assert.match(signSvg(id), /^<svg.*<\/svg>$/); }
  for (const id in S) for (const f of ['.json', '-near.jpg', '-far.jpg']) assert.ok(fs.existsSync(new URL(`../public/terrain/${id}${f}`, import.meta.url)), id + f);
});
test('the front line keeps our side on its left and stays between the two', async () => {
  const { contour, front } = await import('../lib/play/staffmap.js');
  const f = new Float32Array(100).map((_, i) => i % 10), [l] = contour(f, 10, 10, 4.5); assert.equal(contour(f, 10, 10, 4.5).length, 1); assert.equal(l.length, 10); assert.ok(l.every(([x]) => Math.abs(x - 4.5) < 1e-6));
  const own = [[100, 100], [100, 200]], foe = [[200, 100], [200, 200]], [run] = front(own, foe, 5, 300, 300); assert.ok(run.every(([x]) => Math.abs(x - 150) < 6)); assert.deepEqual(front(own, [], 5, 300, 300), []);
});
test('where the attacker may leave some marked places, both orders give the right number', () => {
  const W = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
  for (const [id, sc] of Object.entries(SCENARIOS)) { const all = sc.objectives.length, need = E.goal(sc); if (need === all) continue; assert.ok(sc.brief.includes(`Hold ${W[need]} of the ${W[all]} marked places at once.`), id); assert.ok(sc.briefDef.includes(`at least ${W[all - need + 1]} marked places`), id); }
});

test('a vehicle that takes the place of another keeps its arm, has its own numbers and shape, and stands in the battles named for it', () => {
  for (const [id, [as, name]] of Object.entries(ALIKE)) { assert.deepEqual(TYPES[id], { ...TYPES[as], ...OWN[id], name }, id); assert.ok(OWN[id] && Object.entries(OWN[id]).every(([k, v]) => k in TYPES[as] && v !== TYPES[as][k]), `${id} differs from ${as} in what is named`); assert.equal(TYPES[id].cls, TYPES[as].cls); assert.notEqual(name, TYPES[as].name); assert.ok(BAKED.has(id), `${id} has a model`); }
  for (const [b, swaps] of Object.entries(REAL)) {
    const sc = SCENARIOS[b]; assert.ok(sc, b); const all = [...sc.units.A, ...sc.units.G, ...(sc.waves || []).flatMap((w) => w.units)], count = (t) => all.filter((u) => u[0] === t).length;
    for (const [from, to] of Object.entries(swaps)) for (const [type, n] of to) { assert.equal(ALIKE[type][0], from, `${b}: ${type}`); assert.ok(n ? count(type) >= n : count(type) > 0 && !count(from), `${b}: ${type}`); }
  }
});
