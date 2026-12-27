// Levels, placing the troops, orders for groups, the report on the enemy's turn and the save file.
import test from 'node:test';
import assert from 'node:assert/strict';
import { BATTLES, CAMPAIGNS, other } from '../lib/game/data.js';
import { LEVELS } from '../lib/game/levels.js';
import * as E from '../lib/game/engine.js';
import * as K from '../lib/game/campaign.js';
import { aiTurn } from '../lib/game/ai.js';
import { assault, march, mates, outlook } from '../lib/game/group.js';
import { News } from '../lib/play/news.js';

const kept = {}; globalThis.localStorage = { getItem: (k) => kept[k] ?? null, setItem: (k, v) => { kept[k] = v; } };
const S = await import('../lib/play/saves.js');
const field = (seed = 1) => { const s = E.newGame({ scn: 'prokhorovka', seed }); s.units = []; return s; };
const legal = (s) => { const spots = new Set(); for (const u of s.units) { const k = E.key(u.x, u.y) + E.isAir(u), t = E.getMap(s.scn).t(u.x, u.y); assert.ok(!spots.has(k), `${s.scn} stack at ${k}`); spots.add(k); if (!E.isAir(u)) assert.ok((E.T(u).mc === 'sea') === (t === 'w') || t === 's', `${s.scn} ${u.type} in ${t}`); } };

test('an easier level gives the player more units, the hardest the real count, and the enemy always has its own', () => {
  for (const scn of BATTLES) for (const human of ['A', 'G']) {
    const real = E.newGame({ scn, human, seed: 2 }), count = (s, k) => s.units.filter((u) => u.side === k).length, foe = other(human);
    assert.deepEqual(E.newGame({ scn, human, seed: 2, level: 'hard' }), real);
    let last = count(real, human);
    for (const level of ['normal', 'easy']) {
      const s = E.newGame({ scn, human, seed: 2, level }), n = count(s, human) + (s.due?.length || 0), can = real.units.filter((u) => u.side === human && E.T(u).mc !== 'sea' && u.type !== 'g_mg').length;
      assert.equal(n, count(real, human) + Math.round(can * LEVELS[level].more), `${scn} ${human} ${level}`); assert.ok(n > last, scn); last = n; assert.equal(count(s, foe), count(real, foe)); legal(s);
      const arms = (q) => new Set(q.units.filter((u) => u.side === human).map((u) => u.type)); assert.deepEqual(arms(s), arms(real));
    }
  }
});
test('reinforcements come in greater number on an easier level too, for the player alone', () => {
  const come = (level) => { const s = E.newGame({ scn: 'bastogne', human: 'A', level }), n = { A: 0, G: 0 }; while (!s.result) for (const e of E.endTurn(s)) if (e.t === 'arrive') n[e.side] += e.ids.length; return n; };
  const hard = come('hard'), easy = come('easy'); assert.ok(easy.A > hard.A); assert.equal(easy.G, hard.G);
});
test('a campaign carries its level into each battle, and one without a level goes on with the real count', () => {
  const n = (level) => { const C = K.startCampaign('poland', 'A', 3, 0, level); if (!level) delete C.level; const s = K.prepare(C); assert.ok(s.deploy.length); assert.equal(s.units.filter((u) => u.cid).length, C.core.length); return s.units.filter((u) => u.side === 'A').length; };
  assert.ok(n('easy') > n('normal') && n('normal') > n('hard')); assert.equal(n(undefined), n('hard'));
});

test('before the first turn troops move about or change places, but only on their own ground', () => {
  for (const scn of BATTLES) for (const human of ['A', 'G']) {
    const s = E.newGame({ scn, human, deploy: true, level: 'normal' }), foes = s.units.filter((u) => u.side !== human && !E.isAir(u)), start = new Set(s.units.map((u) => E.key(u.x, u.y)));
    for (const k of s.deploy) { const [x, y] = E.unkey(k); assert.ok(start.has(k) || foes.every((e) => E.dist(e.x, e.y, x, y) > 3), scn); assert.notEqual(s.owner[k], start.has(k) ? null : other(human)); }
    let moved = 0; for (const u of s.units.filter((q) => q.side === human)) { const l = E.posts(s, u); if (!l.length) continue; assert.ok(E.post(s, u, ...E.unkey(l[(moved * 7) % l.length]))); moved++; } assert.ok(moved > 3, scn); legal(s);
    assert.ok(s.units.filter((u) => u.side !== human).every((u) => !E.posts(s, u).length)); assert.ok(!E.post(s, s.units.find((u) => u.side === human), -1, 0));
  }
  const s = E.newGame({ scn: 'mokra', human: 'A', deploy: true }), [a, b] = s.units.filter((u) => u.side === 'A' && E.posts(s, u).length), was = [a.x, a.y, b.x, b.y];
  assert.ok(E.post(s, a, b.x, b.y)); assert.deepEqual([b.x, b.y, a.x, a.y], was); delete s.deploy; assert.equal(E.post(s, a, b.x, b.y), false);
});

test('a group is the formation near a unit, or its neighbours', () => {
  const s = field(), a = E.makeUnit(s, 'r_rifle', 3, 6, { name: 'X' }), b = E.makeUnit(s, 'r_rifle', 5, 6, { name: 'X' }), c = E.makeUnit(s, 'r_t34', 4, 6, { name: 'Y' }), d = E.makeUnit(s, 'r_rifle', 20, 6, { name: 'X' });
  assert.deepEqual(mates(s, a), [a, b]); assert.ok(!mates(s, a).includes(d)); assert.deepEqual(new Set(mates(s, c)), new Set([a, b, c]));
});
test('a group marches together, nobody ends on the same hex, and contact stops the rest', () => {
  const s = field(), l = [3, 4, 5, 6].map((y) => E.makeUnit(s, y === 4 ? 'r_t34' : 'r_rifle', 3, y)), foe = E.makeUnit(s, 'g_gren', 30, 20), far = () => l.map((u) => E.dist(u.x, u.y, 12, 5)); const was = far(), ev = [...march(s, l, 12, 5)];
  assert.equal(ev.length, 4); assert.ok(s.units.includes(foe)); far().forEach((n, i) => assert.ok(n < was[i])); legal(s); assert.equal([...march(s, l, 12, 5)].length, 0);
  const q = field(4), m = [5, 6, 7].map((y) => E.makeUnit(q, 'r_t34', 3, y)); E.makeUnit(q, 'g_pak', 9, 6); const out = [...march(q, m, 9, 6)]; assert.ok(out.at(-1).revealed); assert.ok(out.length <= 3 && out.slice(0, -1).every((e) => !e.revealed));
});
test('a group attacks guns first and spares those who would only lose', () => {
  const s = field(), d = E.makeUnit(s, 'g_gren', 5, 6); d.ent = 0; const inf = E.makeUnit(s, 'r_rifle', 4, 6), gun = E.makeUnit(s, 'r_m30', 3, 6), idle = E.makeUnit(s, 'r_rifle', 1, 1), before = JSON.stringify(d), f = outlook(s, [inf, gun, idle], d);
  assert.equal(JSON.stringify(d), before); assert.equal(f.n, 2); assert.ok(f.dmg > 0); const fire = [...assault(s, [inf, gun, idle], d)].flat().filter((e) => e.t === 'fire' && e.to === d.id); assert.equal(fire[0].id, gun.id); assert.equal(idle.attacked, false);
  const t = field(), rock = E.makeUnit(t, 'g_tiger', 5, 6), weak = E.makeUnit(t, 'r_ba64', 4, 6); assert.equal(outlook(t, [weak], rock).n, 0); assert.equal([...assault(t, [weak], rock)].length, 0);
});

test('the report on the enemy turn counts what was lost', () => {
  const s = E.newGame({ scn: 'bastogne', human: 'A', seed: 5 }); let own = 0, foe = 0;
  for (let i = 0; i < 8 && !s.result; i++) { if (s.side === 'A') { E.endTurn(s); continue; } const n = new News(s), lost = { ...s.lost }; for (const ev of aiTurn(s)) n.add(s, ev); assert.equal(n.lost.length, s.lost.A - lost.A); assert.equal(n.beaten.length, s.lost.G - lost.G); for (const q of n.damaged) assert.ok(q.side === 'A' && q.n > 0 && s.units.some((u) => u.id === q.id)); own += n.lost.length + n.damaged.length; foe += n.beaten.length; E.endTurn(s); }
  assert.ok(own + foe > 0);
});

const wipe = () => { for (const k of Object.keys(kept)) delete kept[k]; };
test('a save file brings a campaign and a battle to another browser', () => {
  for (const id of Object.keys(CAMPAIGNS)) for (const side of CAMPAIGNS[id].only ? [CAMPAIGNS[id].only] : ['A', 'G']) {
    wipe(); const C = K.startCampaign(id, side, 5, 0, 'normal'); let s = K.prepare(C); s.result = { winner: side, grade: 'Clear' }; K.conclude(C, s); if (C.phase !== 'over') { s = K.prepare(C); s.marks = [{ k: 'wreck', type: 'g_pz4', of: 'g_pz4', x: 1, z: 1, a: 0, r: 0.1, turn: 1 }, { k: 'crater', x: 2, z: 2, r: 1 }]; S.store.set('campsave', s); }
    S.store.set('campaign', C); S.store.set('save', E.newGame({ scn: 'kvam', level: 'easy', deploy: true })); const was = JSON.stringify(kept), file = S.pack(new Date('2026-12-27T05:00:00Z')); assert.equal(file.name, 'hard-ground-2026-12-27.json');
    wipe(); assert.equal(S.anything(), false); const r = S.unpack(file.text); assert.ok(r.got, `${id} ${r.error}`); assert.ok(S.restore(r.got)); assert.deepEqual(Object.fromEntries(Object.entries(kept).map(([k, v]) => [k, JSON.parse(v)])), Object.fromEntries(Object.entries(JSON.parse(was)).map(([k, v]) => [k, JSON.parse(v)])));
  }
});
test('a battle saved while its weather was unknown gets it back', () => {
  wipe(); const s = E.newGame({ scn: 'brest41' }); delete s.sky; S.store.set('save', s);
  const r = S.unpack(S.pack().text); assert.ok(r.got, r.error); assert.equal(r.got.save.sky, 'cloud');
});
test('a file that is not right changes nothing', () => {
  wipe(); S.store.set('campaign', K.startCampaign('poland', 'A', 5)); const good = JSON.parse(S.pack().text), bad = (f) => { const q = structuredClone(good); f(q); return S.unpack(JSON.stringify(q)); };
  assert.ok(bad(() => {}).got); for (const raw of ['', 'hello', '[]', '{"game":"chess"}', 'null']) assert.ok(S.unpack(raw).error);
  for (const f of [(q) => { q.file = 2; }, (q) => { q.campaign.id = 'constructor'; }, (q) => { q.campaign.core[0].type = '<img src=x>'; }, (q) => { q.campaign.core[0].str = 'x'; }, (q) => { q.campaign.core[0].skills = { nope: 1 }; }, (q) => { q.campaign.log = [{ scn: 'nowhere' }]; }, (q) => { q.campaign.battles = ['kvam']; }, (q) => { q.campaign = null; }, (q) => { q.save = { v: 3, scn: 'mokra' }; }]) assert.ok(bad(f).error);
  const s = E.newGame({ scn: 'mokra' }); s.units[0].x = 999; assert.ok(bad((q) => { q.save = s; }).error);
});
