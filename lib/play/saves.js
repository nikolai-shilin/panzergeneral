// What the browser keeps, and the save file that carries it to another browser. A file comes from outside, so everything in it that the
// game would look up or draw is checked before it takes the place of anything.
import { CAMPAIGNS, SCENARIOS, TYPES } from '../game/data.js';
import { FITTINGS } from '../game/fittings.js';
import { levelOf } from '../game/levels.js';
import { SKILLS, TRAITS, RANKS } from '../game/skills.js';
import * as K from '../game/campaign.js';
import * as E from '../game/engine.js';
import { carry } from '../game/moved.js';

export const store = { get(k) { try { return JSON.parse(localStorage.getItem('hardground.' + k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem('hardground.' + k, JSON.stringify(v)); return true; } catch { return false; /* private window, or full */ } } };
const SLOTS = ['campaign', 'campsave', 'save'];

export function pack(now = new Date()) {
  const file = { game: 'hard-ground', file: 1, saved: now.toISOString() }; for (const k of SLOTS) file[k] = store.get(k);
  return { name: `hard-ground-${now.toISOString().slice(0, 10)}.json`, text: JSON.stringify(file) };
}
export const anything = () => SLOTS.some((k) => store.get(k));

const known = (table, k) => typeof k === 'string' && Object.hasOwn(table, k), num = (n) => Number.isFinite(n), list = (l) => Array.isArray(l), text = (t) => t == null || typeof t === 'string', obj = (o) => !!o && typeof o === 'object' && !list(o);
const leader = (l) => l == null || (obj(l) && typeof l.name === 'string' && Object.values(RANKS).some((r) => r.includes(l.rank)) && list(l.skills) && l.skills.every((k) => known(TRAITS, k)));
const troop = (u) => obj(u) && known(TYPES, u.type) && num(u.str) && u.str > 0 && u.str <= 15 && num(u.exp) && num(u.kills) && text(u.name) && leader(u.leader) && obj(u.skills) && Object.entries(u.skills).every(([k, n]) => known(SKILLS, k) && num(n)) && (u.fit == null || (list(u.fit) && u.fit.every((f) => known(FITTINGS, f))));
const spot = (scn, k) => { const [x, y] = String(k).split(',').map(Number); return Number.isInteger(x) && Number.isInteger(y) && E.getMap(scn).inside(x, y); };
const MARKS = ['wreck', 'crater', 'track'];

export function battleOk(s) {
  if (!obj(s) || s.v !== 3 || !known(SCENARIOS, s.scn) || !['A', 'G'].includes(s.human) || !['A', 'G'].includes(s.side)) return false;
  if (![s.turn, s.seed, s.nextId, s.supply?.A, s.supply?.G, s.lost?.A, s.lost?.G, s.wet].every(num) || !(s.sky == null || ['clear', 'cloud', 'rain'].includes(s.sky))) return false;
  if (!list(s.units) || !s.units.every((u) => troop(u) && num(u.id) && [u.x, u.y].every(Number.isInteger) && [u.supp, u.ent, u.ammo, u.fuel, u.mp].every(num) && TYPES[u.type].side === u.side)) return false;
  if (s.moved && !s.units.every((u) => spot(s.scn, `${u.x},${u.y}`))) return false; // a battle from the old maps is moved to the new one when it is opened
  if (!obj(s.owner) || (s.moved && !Object.entries(s.owner).every(([k, v]) => spot(s.scn, k) && ['A', 'G'].includes(v)))) return false;
  if (s.deploy != null && !(list(s.deploy) && s.deploy.every((k) => spot(s.scn, k)))) return false;
  if (s.due != null && !(list(s.due) && s.due.every((q) => list(q) && known(TYPES, q[0]) && num(q[1]) && num(q[2]) && (q[3] == null || obj(q[3]))))) return false;
  if (s.marks != null && !(list(s.marks) && s.marks.every((m) => obj(m) && MARKS.includes(m.k) && num(m.x) && num(m.z) && (m.k !== 'wreck' || (known(TYPES, m.of) && typeof m.type === 'string'))))) return false;
  if (s.fallen != null && !(list(s.fallen) && s.fallen.every((u) => obj(u) && known(TYPES, u.type) && leader(u.leader)))) return false;
  return s.campaign == null || (known(CAMPAIGNS, s.campaign.id) && num(s.campaign.stage));
}
export function campaignOk(C) {
  if (!obj(C) || C.v !== 1 || !known(CAMPAIGNS, C.id) || !['A', 'G'].includes(C.side) || !['refit', 'battle', 'over'].includes(C.phase)) return false;
  if (![C.stage, C.bank, C.seed, C.nextCid].every(num) || !list(C.core) || !C.core.length || !C.core.every(troop) || !list(C.officers) || !C.officers.every((o) => o && leader(o))) return false;
  if (!list(C.log) || !C.log.every((q) => obj(q) && known(SCENARIOS, q.scn)) || (C.battles != null && !(list(C.battles) && C.battles.length && C.battles.every((b) => CAMPAIGNS[C.id].battles.includes(b))))) return false;
  if (C.again != null && !(obj(C.again) && list(C.again.core) && C.again.core.every(troop))) return false;
  const r = C.report; return r == null || (obj(r) && known(SCENARIOS, r.scn) && ['units', 'leaders', 'lost', 'back'].every((k) => list(r[k])) && [...r.lost, ...r.back].every((q) => obj(q) && known(TYPES, q.type)));
}
// Reads a save file. Gives what it holds, or says in words what is wrong with it.
export function unpack(raw) {
  let f; try { f = JSON.parse(raw); } catch { return { error: 'This is not a save file of Hard Ground.' }; }
  if (!obj(f) || f.game !== 'hard-ground') return { error: 'This is not a save file of Hard Ground.' };
  if (f.file !== 1) return { error: 'This file comes from a newer version of the game. Reload the page and try again.' };
  const broken = { error: 'The file is damaged, so nothing was changed.' }, got = {};
  try {
    if (f.campaign != null) { if (!campaignOk(f.campaign)) return broken; got.campaign = K.mend(f.campaign); if (!got.campaign) return broken; got.campaign.level = levelOf(got.campaign); }
    for (const k of ['campsave', 'save']) if (f[k] != null) { if (!battleOk(f[k])) return broken; got[k] = carry(f[k]); }
  } catch { return broken; }
  if (!got.campaign && !got.save) return { error: 'There is no campaign and no battle in this file.' };
  if (got.campsave && !got.campaign) delete got.campsave;
  return { got, saved: typeof f.saved === 'string' ? f.saved : null };
}
// The file takes the place of everything that is kept here.
export function restore(got) { const was = SLOTS.map((k) => store.get(k)); const ok = SLOTS.map((k) => store.set(k, got[k] ?? null)).every(Boolean); if (!ok) SLOTS.forEach((k, i) => store.set(k, was[i])); return ok; }

// Hands the file over: on a phone or tablet through the share sheet, elsewhere as a download.
export async function hand({ name, text: body }) {
  const file = typeof File === 'function' ? new File([body], name, { type: 'application/json' }) : null;
  if (file && matchMedia('(pointer: coarse)').matches && navigator.canShare?.({ files: [file] })) { try { await navigator.share({ files: [file], title: 'Hard Ground' }); return 'shared'; } catch (e) { if (e.name === 'AbortError') return null; } }
  const a = document.createElement('a'), url = URL.createObjectURL(new Blob([body], { type: 'application/json' })); a.href = url; a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(url), 30000); return 'downloaded';
}
