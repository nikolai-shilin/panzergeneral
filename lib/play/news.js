// What the enemy did in its turn, as far as the player's side can know it: gathered from the events while they happen, shown when the turn was skipped.
import { SCENARIOS, TYPES } from '../game/data.js';

export class News {
  constructor(s) { this.turn = s.turn; this.who = new Map(s.units.map((u) => [u.id, this.card(u)])); this.lost = []; this.beaten = []; this.places = []; this.others = []; this.hurt = new Map(); }
  card(u) { return { id: u.id, side: u.side, type: u.type, name: u.name, at: [u.x, u.y], str: u.str }; }
  add(s, events) {
    const own = (q) => q?.side === s.human;
    for (const u of s.units) if (!this.who.has(u.id)) this.who.set(u.id, this.card(u));
    for (const e of events) {
      const q = this.who.get(e.id);
      if (e.t === 'move' && q) q.at = e.path.at(-1);
      else if (e.t === 'hit' && own(q) && e.lost) this.hurt.set(q.id, (this.hurt.get(q.id) || 0) + e.lost);
      else if (e.t === 'gone' && q) { if (own(q)) { this.lost.push({ ...q, how: e.how }); this.hurt.delete(q.id); } else if (e.how !== 'out of fuel') this.beaten.push({ ...q, how: e.how }); }
      else if (e.t === 'capture' && e.side !== s.human) this.places.push({ k: e.k, goal: SCENARIOS[s.scn].objectives.includes(e.k), name: SCENARIOS[s.scn].names[e.k] || 'A position' });
      else if (e.t === 'leader' && own(q)) { const u = s.units.find((v) => v.id === e.id); if (u?.leader) this.others.push({ text: `${u.leader.rank} ${u.leader.name} takes command of the ${TYPES[u.type].name}`, at: q.at }); }
      else if (e.t === 'note' && e.by && own(this.who.get(e.by))) { const by = this.who.get(e.by); this.others.push({ text: `Your ${TYPES[by.type].name} ambushed an enemy unit: ${TYPES[q.type].name}`, at: by.at }); }
      else if (e.t === 'arrive' && e.side === s.human) { const u = s.units.find((v) => e.ids.includes(v.id)); this.others.push({ text: e.text, at: u && [u.x, u.y] }); }
    }
  }
  get damaged() { return [...this.hurt].map(([id, n]) => ({ ...this.who.get(id), n })).sort((a, b) => b.n - a.n); }
}
