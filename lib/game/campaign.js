// A campaign: a few battles in a row fought by one army. The army's own units (the core) carry their strength, experience, skills
// and leaders from one battle to the next; units a battle lends for the day go home after it. Plain JSON, no browser code.
import { CAMPAIGNS, SCENARIOS, TYPES, chapterOf } from './data.js';
import { fittable, suits } from './fittings.js';
import { TOP_EXP, armOf, learnable, newLeader } from './skills.js';
import { levelOf } from './levels.js';
import * as E from './engine.js';

export const CORE_LIMIT = 36;
const QUOTA = { inf: 8, eng: 2, tank: 5, at: 2, art: 4, aa: 1, rec: 1, ftr: 1, atk: 1 }; // the army a campaign begins with
const SPOILS = { true: { Decisive: { exp: 60, supply: 340, points: 3, leader: 1 }, Clear: { exp: 45, supply: 270, points: 2, leader: 0.7 }, Narrow: { exp: 30, supply: 210, points: 1, leader: 0.45 } },
  false: { Narrow: { exp: 15, supply: 190, points: 0, leader: 0.25 }, Clear: { exp: 10, supply: 170, points: 0, leader: 0.15 }, Decisive: { exp: 5, supply: 150, points: 0, leader: 0.1 } } };
const cls = (u) => TYPES[u.type].cls, roll = (C) => E.rand(C);

// Where a battle leads depends on who won it. A campaign's tree (data.js) names for each battle where the war goes when A wins and when G
// wins; where there is more than one, the player chooses. C.battles is the way so far, with the battle that comes next at the end.
export const sceneOf = (C) => C.battles[Math.min(C.stage, C.battles.length - 1)];
export const leads = (id, scn, winner) => CAMPAIGNS[id].tree[scn]?.[winner] || [];
export function options(C) { const q = C.log.at(-1); return C.phase === 'over' ? [] : C.stage && q ? [...new Set([...leads(C.id, q.scn, q.won ? C.side : foe(C.side)), sceneOf(C)])] : [sceneOf(C)]; }
export function choose(C, scn) { if (C.phase !== 'refit' || !options(C).includes(scn)) return false; C.battles[C.stage] = scn; return true; }
const foe = (side) => (side === 'A' ? 'G' : 'A');
// the longest way still ahead after a battle
const far = new Map();
export const ahead = (id, scn) => { const k = `${id} ${scn}`; if (!far.has(k)) { const l = [...leads(id, scn, 'A'), ...leads(id, scn, 'G')]; far.set(k, l.length ? 1 + Math.max(...l.map((b) => ahead(id, b))) : 0); } return far.get(k); };

// Chapters. The army has done what it was ordered to do once it has won half of a chapter's battles, and is supplied better for it.
export const GOAL_SUPPLY = 250;
export function goal(C, n) { const { battles } = CAMPAIGNS[C.id].chapters[n], fought = C.log.filter((q) => battles.includes(q.scn)), won = fought.filter((q) => q.won).length, need = Math.ceil(battles.length / 2); return { fought: fought.length, won, need, reached: won >= need }; }
export const entered = (C) => (CAMPAIGNS[C.id].chapters || []).map((c, n) => ({ ...c, n, ...goal(C, n) })).filter((c) => c.fought);

// Campaigns saved before 27 December 2026 were a row of battles. What is fought stays, the battle they stand before stays, and from there on
// the tree takes over. Campaigns saved before 26 December carry no list at all; they were begun with these.
const FIRST = { poland: 'mokra piotrkow bzura warsaw', europe: 'kvam hannut sedan arras vevi', russia: 'dubno smolensk mtsensk istra', kursk: 'cherkasskoye prokhorovka belgorod kharkov', normandy: 'omaha carentan saintlo mortain', ardennes: 'saintvith bastogne celles houffalize' };
export function mend(C) {
  if (C?.v !== 1 || !CAMPAIGNS[C.id]) return null; const list = C.battles || FIRST[C.id]?.split(' '); if (!list || !C.log) return null;
  C.battles = list.slice(0, C.phase === 'over' ? Math.max(1, C.log.length) : C.stage + 1); return C;
}
const keep = ({ cid, type, name, exp, skills, leader, kills, str, fit, wars }) => ({ cid, type, name, exp, skills, leader, kills, str, ...(fit?.length && { fit }), ...(wars && { wars }) });

export function startCampaign(id, side, seed = 1, chapter = 0, level = 'hard') {
  const C = { v: 1, id, side, level, battles: [CAMPAIGNS[id].chapters?.[chapter].battles[0] || CAMPAIGNS[id].battles[0]], seed: seed | 0, stage: 0, phase: 'refit', bank: 200, core: [], officers: [], log: [], nextCid: 1, report: null }, left = { ...QUOTA };
  const s = E.newGame({ scn: sceneOf(C), human: side, seed });
  for (const u of s.units) if (u.side === side && u.type !== 'g_mg' && left[cls(u)]-- > 0) C.core.push(keep({ ...u, cid: C.nextCid++ }));
  return C;
}
// The next battle, ready to play. The other side is as seasoned as it really was by then.
export function prepare(C) {
  const names = [...C.core.map((u) => u.leader?.name), ...C.officers.map((o) => o.name)].filter(Boolean);
  const s = E.newGame({ scn: sceneOf(C), human: C.side, seed: Math.floor(roll(C) * 2 ** 31), core: C.core.map(keep), officers: names, level: levelOf(C), deploy: true });
  s.supply[C.side] += C.bank; s.campaign = { id: C.id, stage: C.stage }; C.phase = 'battle'; return s;
}
// What a finished battle means for the army: experience by result and by what each unit did, new leaders, losses, supply.
export function conclude(C, s) {
  const won = s.result.winner === C.side, spoils = SPOILS[won][s.result.grade], before = new Map(C.core.map((u) => [u.cid, u])), units = [], leaders = [], saved = [];
  const again = { core: C.core, officers: C.officers, bank: C.bank, nextCid: C.nextCid, battles: C.battles };
  const own = s.units.filter((u) => u.side === C.side && T(u).cls !== 'nav'), army = [];
  for (const u of own) {
    if (!u.cid && !u.bought) continue; const was = before.get(u.cid), fresh = !was, k = u.kills - (was?.kills || 0);
    const bonus = Math.round(spoils.exp + k * 12 + (u.caps || 0) * 15 + Math.min(40, u.dealt * 2)), exp = Math.min(TOP_EXP, u.exp + bonus), n = keep({ ...u, cid: u.cid || C.nextCid++, exp, str: Math.min(u.str, 10 + E.stars({ exp })), wars: (u.wars || 0) + 1 });
    army.push(n); units.push({ cid: n.cid, from: was ? E.stars(was) : 0, to: E.stars(n), gain: exp - (was?.exp || 0), kills: k, caps: u.caps || 0, dealt: u.dealt, fresh });
    if (n.leader && !was?.leader) leaders.push(n.cid);
  }
  // Units that fought beside the army for this battle stay with it, the best first, as long as there is room and they wear the same uniform.
  const nation = CAMPAIGNS[C.id].nation[C.side], joined = own.filter((u) => u.lent && u.type !== 'g_mg' && T(u).nat === nation).sort((a, b) => worth(b) - worth(a)).slice(0, Math.max(0, CORE_LIMIT - army.length));
  for (const u of joined) { const exp = Math.min(TOP_EXP, u.exp + spoils.exp + u.kills * 12), n = keep({ ...u, cid: C.nextCid++, exp, wars: 1 }); army.push(n); units.push({ cid: n.cid, from: 0, to: E.stars(n), gain: exp - u.exp, kills: u.kills, caps: u.caps || 0, dealt: u.dealt, fresh: true, joined: true }); }
  // A destroyed unit is often not the end of it: a cadre finds its way back, with some of what it knew. Few get out when overrun.
  C.officers = [...C.officers]; const lost = [], back = [];
  for (const u of (s.fallen || []).filter((q) => q.side === C.side && q.cid)) {
    const home = roll(C) < (u.how === 'destroyed' ? 0.65 : 0.3), alive = !!u.leader && roll(C) < (home ? 0.75 : 0.5), line = { type: u.type, name: u.name, how: u.how, leader: u.leader?.name || null, alive };
    if (home) { army.push(keep({ ...u, exp: Math.round(u.exp * 0.7), str: 3, leader: alive ? u.leader : null })); back.push({ ...line, cid: u.cid }); } else { lost.push(line); if (alive) { C.officers.push(u.leader); saved.push(u.leader.name); } }
  }
  // An officer makes a name in the unit that did most. The first battle always finds one.
  const deeds = (q) => q.kills * 12 + q.caps * 15 + q.dealt * 2, best = units.filter((q) => !army.find((u) => u.cid === q.cid).leader).sort((a, b) => deeds(b) - deeds(a)), anyone = army.some((u) => u.leader);
  for (const [i, chance] of [[0, anyone ? spoils.leader : 1], [1, won ? spoils.leader * 0.3 : 0]]) if (best[i] && deeds(best[i]) > 0 && roll(C) < chance) {
    const u = army.find((q) => q.cid === best[i].cid); u.leader = newLeader(TYPES[u.type].nat, cls(u), () => roll(C), [...army.map((q) => q.leader?.name), ...C.officers.map((o) => o.name), ...(s.officers || [])]); leaders.push(u.cid);
  }
  if (army.length > CORE_LIMIT + 4) { army.sort((a, b) => worth(b) - worth(a)); army.length = CORE_LIMIT + 4; }
  army.sort((a, b) => ORDER.indexOf(cls(a)) - ORDER.indexOf(cls(b)) || b.exp - a.exp);
  C.core = army; const kept = Math.round(s.supply[C.side] * 0.4); C.bank = kept + spoils.supply;
  C.log.push({ scn: s.scn, won, grade: s.result.grade, points: spoils.points, turn: s.turn, lost: lost.length, destroyed: s.lost[C.side === 'A' ? 'G' : 'A'] });
  const n = chapterOf(C.id, s.scn), g = n >= 0 && goal(C, n), reached = g && won && g.won === g.need; if (reached) C.bank += GOAL_SUPPLY;
  C.report = { ...(reached && { goal: n }), scn: s.scn, won, grade: s.result.grade, units, leaders, lost, back, saved, bonus: spoils.exp, supply: spoils.supply, kept }; C.again = won ? null : { ...again, seed: C.seed };
  const next = leads(C.id, s.scn, s.result.winner); C.stage++; C.battles = [...C.battles.slice(0, C.stage), ...next.slice(0, 1)]; C.phase = next.length ? 'refit' : 'over';
  return C.report;
}
const T = (u) => TYPES[u.type], worth = (u) => (u.leader ? 200 : 0) + u.kills * 40 + (u.dealt || 0) * 6 + u.exp + u.str * 8 + T(u).cost / 5;
export const ORDER = ['tank', 'inf', 'eng', 'rec', 'at', 'art', 'aa', 'ftr', 'atk', 'nav'];
// After a defeat: back to the morning of that battle, with the army as it was.
export function retry(C) { if (!C.again) return false; Object.assign(C, C.again, { again: null, report: null, phase: 'refit' }); C.stage--; C.log.pop(); return true; }
// 0 a triumph, 1 what was asked, 2 a failure. It goes by the chapters whose objective was reached. Win the last battle and it is no failure.
export function ending(C) { const ch = entered(C); if (ch.length) { const share = ch.filter((q) => q.reached).length / ch.length, last = C.log.at(-1).won; return share >= 0.8 && last ? 0 : share >= 0.5 || last ? 1 : 2; }
  const mean = C.log.reduce((a, q) => a + q.points, 0) / Math.max(1, C.log.length); return C.log.at(-1)?.won ? (mean >= 1.7 ? 0 : 1) : mean >= 1.4 ? 1 : 2; }

// ---- between battles
// Recruits are cheap and thin out experience. Trained men cost double and do not.
export function fillPlan(C, u, trained = false) { const need = 10 - u.str, per = Math.max(1, Math.ceil(T(u).cost / 14)) * (trained ? 2 : 1), n = Math.min(need, Math.floor(C.bank / per)); return n > 0 ? { n, cost: n * per, exp: trained ? u.exp : Math.round(u.exp * u.str / (u.str + n)) } : null; }
export function fill(C, u, trained) { const p = fillPlan(C, u, trained); if (!p) return false; C.bank -= p.cost; u.exp = p.exp; u.str += p.n; return true; }
export const poolOf = (C) => SCENARIOS[sceneOf(C)].pool[C.side].filter((t) => t !== 'g_mg');
export function recruit(C, type) { if (C.core.length >= CORE_LIMIT || C.bank < TYPES[type].cost || !poolOf(C).includes(type)) return null; C.bank -= TYPES[type].cost; const u = keep({ cid: C.nextCid++, type, name: null, exp: 0, skills: {}, leader: null, kills: 0, str: 10 }); C.core.push(u); return u; }
export const swaps = (C, u) => poolOf(C).filter((t) => TYPES[t].cls === cls(u) && t !== u.type).map((id) => ({ id, cost: Math.max(20, TYPES[id].cost - Math.round(T(u).cost / 2)) }));
export function swap(C, u, id) { const o = swaps(C, u).find((q) => q.id === id); if (!o || o.cost > C.bank) return false; C.bank -= o.cost; u.type = id; if (u.fit) u.fit = u.fit.filter((f) => suits(f, id)); return true; }
export const fits = (u) => fittable(u, E.stars(u));
export function fitOut(C, u, id) { const o = fits(u).find((q) => q.id === id); if (!o || o.cost > C.bank) return false; C.bank -= o.cost; u.fit = [...(u.fit || []), id]; return true; }
export const lessons = (u) => (E.points(u) ? learnable(u, cls(u)) : []);
export function teach(C, u, k) { if (!lessons(u).includes(k)) return false; u.skills = { ...u.skills, [k]: (u.skills[k] || 0) + 1 }; return true; }
export function teachAll(C) { for (const u of C.core) while (lessons(u).length) teach(C, u, E.taste(C, u)); }
export const candidates = (C, u) => C.officers.filter((o) => o.arm === armOf(cls(u)));
export function assign(C, u, o) { if (!candidates(C, u).includes(o)) return false; C.officers = C.officers.filter((q) => q !== o); if (u.leader) C.officers.push(u.leader); u.leader = o; return true; }
export function relieve(C, u) { if (!u.leader) return false; C.officers = [...C.officers, u.leader]; u.leader = null; return true; }
export function dismiss(C, u) { if (C.core.length <= 1) return false; relieve(C, u); C.bank += Math.round(T(u).cost / 4 * u.str / 10); C.core = C.core.filter((q) => q !== u); return true; }
