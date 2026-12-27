// A battle being played: the player's orders, playing back what the rules report, saving, and going from battle to battle in a campaign. The rules are in lib/game, the picture in
// lib/three/stage.js, the panels in components/Game.jsx, which redraws whenever this says that something changed.
import { SCENARIOS, nationOf } from '../game/data.js';
import { carry } from '../game/moved.js';
import * as E from '../game/engine.js';
import * as K from '../game/campaign.js';
import { aiTurn } from '../game/ai.js';
import { FITTINGS } from '../game/fittings.js';
import { levelOf } from '../game/levels.js';
import { assault, march, mates, outlook } from '../game/group.js';
import { News } from './news.js';
import { hand, pack, restore, store, unpack } from './saves.js';
import { center } from '../three/land.js';
import { press } from './preview.js';
import { play as sound, weather as ambience, setSound } from './sound.js';

export { store };
const jitter = (n) => (Math.random() - 0.5) * n, r1 = (n) => Math.round(n * 10) / 10;

export class Session {
  constructor(stage) {
    this.stage = stage; this.subs = new Set(); this.v = 0; this.s = null; this.game = 0; this.sel = null; this.info = null; this.reach = new Map(); this.tgts = []; this.hover = null; this.aim = null; this.undo = null; this.placing = null; this.busy = false; this.dialog = null; this.toastText = null; this.banner = null; this.loading = true; this.failed = null; this.title = true; this.pick = 'mokra'; this.camp = K.mend(store.get('campaign'));
    this.panel = false; this.over = this.glance = null; /* the aircraft right under the pointer; the unit whose details show while the pointer rests on it */ this.goals = false; this.layer = 'ground'; this.grid = !!store.get('grid'); // the unit panel, the objectives, which of two units in a hex a click takes, thin lines between the hexes
    this.sound = store.get('sound') !== false; setSound(this.sound); this.fast = !!store.get('fast'); this.quiet = !!store.get('quiet'); this.swipe = store.get('swipe') !== false; this.turned = false; /* two fingers on a touchpad turn the view, or zoom; the view is not as it starts */ this.pace();
    this.level = levelOf({ level: store.get('level') || 'normal' }); this.loads = 0; this.group = null; this.skip = false; this.news = null; this.spot = null; // the units that get an order together; whether the enemy's turn is being skipped, what happened in it; where the player last looked
  }
  subscribe = (f) => { this.subs.add(f); return () => this.subs.delete(f); };
  version = () => this.v;
  tell() { this.v++; for (const f of this.subs) f(); }
  get mine() { return !!this.s && this.s.side === this.s.human && !this.s.result && !this.busy && !this.s.deploy; }
  get turns() { return SCENARIOS[this.s.scn].turns; }
  get deploying() { return !!this.s?.deploy && !this.busy && !this.s.result; } // before the first turn: the player places the troops
  get waiting() { return !!this.s && this.s.side !== this.s.human && this.busy && !this.s.result && !this.skip; } // the enemy moves, and the player may skip it
  pace() { this.stage.rate = this.skip ? 80 : this.fast ? 2.5 : 1; }
  get roomy() { return this.stage.w > 620 && this.stage.h > 520; } // the unit panel stands in the middle of the window, otherwise at the bottom
  get clear() { return { top: 70, side: 70, bottom: this.panel && !this.roomy ? 250 : 60 }; } // pixels the panels cover
  toast(t) { this.toastText = t; this.tell(); clearTimeout(this.tt); this.tt = setTimeout(() => { this.toastText = null; this.tell(); }, 3000); }
  announce(side, title, text) { const id = (this.banner?.id || 0) + 1; this.banner = { id, title, text, own: side === this.s.human, nat: SCENARIOS[this.s.scn].nation[side] }; this.tell(); clearTimeout(this.bt); this.bt = setTimeout(() => { this.banner = null; this.tell(); }, 1900); }
  save() { store.set(this.s.campaign ? 'campsave' : 'save', this.s); }
  saved(k) { const s = store.get(k); return s?.v === 3 && !s.result ? carry(s) : null; }

  // ---- starting. The title shows the chosen battle as it stands on the first turn
  async open(scn) {
    this.loading = true; this.failed = null; this.tell();
    try { if (this.stage.scn !== scn || !this.stage.scene) { if (!(await this.stage.load(scn))) return false; } } catch (e) { console.error(e); this.failed = 'The map did not load. Check the connection and try again.'; this.loading = false; this.stage.scn = null; this.tell(); return false; }
    this.loading = false; return true;
  }
  // The menu shows maps, not the battlefield, so it waits for nothing. With `load` the battle is set up behind it: for the screen
  // between two battles of a campaign, which needs the pictures of the units, and for the tools that take pictures of the game.
  async showTitle(scn = this.pick, load = false) {
    const g = ++this.game; this.pick = scn; this.s = null; this.title = true; this.sel = this.info = this.placing = this.aim = null; this.busy = this.loading = false; this.dialog = this.failed = null; this.stage.rest = true; ambience(null); if (!load) { this.tell(); return; } if (!(await this.open(scn)) || g !== this.game) return;
    const s = E.newGame({ scn }), sky = SCENARIOS[scn].sky, t = SCENARIOS[scn].snow ? Math.max(1, sky.indexOf('c') + 1) : 1; this.stage.turnNo = 1; this.stage.weather(t, t === 1 ? s.sky : 'clear'); this.stage.remark([]); this.paint(s, null); this.stage.sync(s.units.map((u) => ({ u, done: false }))); this.stage.flags.set(s.owner); this.stage.orbit(scn); this.tell();
  }
  look(scn) { this.pick = scn; this.tell(); } // another battle chosen on the menu
  print(large, small) { return press(this.stage, large, small); } // for tools/art/sheets.mjs
  async start(scn, human) { store.set('starter', { scn, human }); this.keepSafe(); await this.begin(E.newGame({ scn, human, seed: (Math.random() * 2 ** 31) | 0, level: this.level, deploy: true })); if (this.s) { this.save(); this.dialog = 'briefing'; this.tell(); } }
  restart() { if (this.s?.campaign) this.march(); else { this.level = levelOf(this.s); this.start(this.s.scn, this.s.human); } }
  setLevel(k) { this.level = k; store.set('level', k); this.tell(); }
  keepSafe() { try { navigator.storage?.persist?.().catch(() => {}); } catch { /* the browser decides by itself what it keeps */ } }

  // ---- the save file
  async exportSave() { const how = await hand(pack()); if (how) this.toast(how === 'shared' ? 'The save file is on its way' : 'The save file is in your downloads'); }
  readSave(raw) { this.found = unpack(raw); this.tell(); }
  async useSave() { const f = this.found; this.found = null; if (!f?.got) return; if (!restore(f.got)) { this.found = { error: 'This browser did not let the game store the file. Nothing was changed.' }; this.tell(); return; } this.camp = K.mend(store.get('campaign')); this.loads++; this.tab = this.camp ? 'campaign' : 'single'; await this.showTitle(this.camp && this.camp.phase !== 'over' ? K.sceneOf(this.camp) : f.got.save?.scn || this.pick); this.toast('The save file is loaded'); }


  // ---- a campaign. The army is kept apart from the battle: it only changes between battles
  keepCamp() { store.set('campaign', this.camp); this.tell(); }
  async enlist(id, side, chapter = 0) { this.keepSafe(); this.camp = K.startCampaign(id, side, (Math.random() * 2 ** 31) | 0, chapter, this.level); store.set('campsave', null); this.keepCamp(); await this.muster(); }
  async resume() { // where the campaign was left
    const s = this.saved('campsave'), C = this.camp; if (C.phase === 'over') { this.show('epilogue'); return; }
    if (C.phase === 'battle') { if (s?.campaign?.id === C.id && s.campaign.stage === C.stage) await this.begin(s); else await this.march(); return; }
    await this.muster();
  }
  async muster() { const scn = K.sceneOf(this.camp); await this.showTitle(scn, true); if (this.title && this.pick === scn && !this.failed) this.show('army'); } // the army before its next battle
  async march() { const s = K.prepare(this.camp); this.keepCamp(); await this.begin(s); if (this.s) { this.save(); this.dialog = 'briefing'; this.tell(); } }
  army(f) { const r = f(K, this.camp); this.keepCamp(); return r; } // an order given between battles
  async choose(scn) { if (!K.choose(this.camp, scn)) return; this.keepCamp(); await this.muster(); } // where the army goes next
  again() { K.retry(this.camp); this.keepCamp(); this.show('army'); }
  leave() { this.camp = null; store.set('campaign', null); store.set('campsave', null); this.showTitle(this.pick); }

  async begin(state) {
    const g = ++this.game; this.title = this.stage.rest = false; this.dialog = null; if (!(await this.open(state.scn)) || g !== this.game) return; const s = this.s = state; s.marks ||= []; this.arrows = []; this.from = new Map(); this.busy = this.skip = this.turned = false; this.pace(); this.sel = this.info = this.undo = this.placing = this.aim = this.group = this.news = this.outset = null; const st = this.stage;
    st.stopOrbit(); st.pieces.views.clear(); st.remark(s.marks); st.weather(s.turn, s.sky); ambience(s.scn, s.turn, s.sky); this.refresh(null);
    const own = s.units.filter((u) => u.side === s.human && !E.isAir(u)), mx = own.reduce((a, u) => a + u.x, 0) / (own.length || 1), my = own.reduce((a, u) => a + u.y, 0) / (own.length || 1), first = [...own].sort((a, b) => E.dist(a.x, a.y, Math.round(mx), Math.round(my)) - E.dist(b.x, b.y, Math.round(mx), Math.round(my)))[0];
    st.look(first?.x ?? 16, first?.y ?? 10, { force: true, d: st.w < 700 ? 74 : 92, clear: this.clear }); Object.assign(st.view, st.to || {}); this.spot = { ...st.view };
    if (s.deploy) return; if (s.side !== s.human && !s.result) this.enemy(); else if (s.result) { this.dialog = 'finale'; this.tell(); }
  }
  // ---- showing the state
  paint(s = this.s, vis = this.vis) {
    const sc = SCENARIOS[s.scn], T = new Set(this.tgts.map((t) => E.key(t.x, t.y))), P = new Set((this.placing?.spots || []).map((p) => p.join())), path = new Set(this.sel && this.hover && !this.over && !this.busy ? (this.reach.get(this.hover)?.path || []).map((p) => p.join()) : []), sel = this.sel && E.key(this.sel.x, this.sel.y), air = this.reach.size && E.isAir(this.sel) && !this.busy;
    const zone = this.deploying && !this.sel ? new Set(s.deploy) : null;
    this.stage.land.uGrid.value = this.grid ? 1 : 0; this.stage.goals = this.goals;
    this.stage.land.show((x, y) => { const k = E.key(x, y); return [T.has(k) ? 2 : P.has(k) ? 3 : k === sel ? 4 : path.has(k) ? 5 : air && E.refits(s, s.human, x, y) ? (this.reach.has(k) ? 6 : 7) : this.reach.has(k) || zone?.has(k) ? 1 : 0, vis && !vis.has(k), this.goals && sc.objectives.includes(k) ? (s.owner[k] === s.human ? 3 : 1) : 0]; });
  }
  sync() {
    this.stage.me = this.s?.human;
    const s = this.s; this.vis = s.deploy ? (this.outset ||= E.visibleHexes(s, s.human)) : E.visibleHexes(s, s.human); /* placing troops is no way to scout */ const my = this.mine;
    this.stage.turnNo = s.turn; this.stage.sync(s.units.filter((u) => E.canSee(s, s.human, u, this.vis)).map((u) => {
      const own = u.side === s.human, can = !u.serviced && ((E.canMove(u) && !u.moved) || (!u.attacked && u.ammo > 0 && !u.mounted && !(E.T(u).fixed && u.moved)));
      return { u, done: own && my && !can, ready: own && my && !u.moved && !u.attacked && !u.serviced, low: own && (u.ammo <= 1 || (E.T(u).fuel > 0 && u.fuel < E.T(u).move * 1.5)), selected: this.sel?.id === u.id || !!this.group?.includes(u) };
    })); this.stage.flags.set(s.owner); this.paint();
  }
  select(u) { this.panel = false; this.group = null; this.sel = u && u.side === this.s.human ? u : null; this.undo = null; this.placing = null; this.refresh(u); }
  refresh(info = this.sel) {
    this.aim = null; this.unglance(); if (this.sel && !this.s.units.includes(this.sel)) { this.sel = null; info = null; } this.info = info || null; if (!info) this.panel = false;
    if (this.group) { this.group = this.mine ? this.group.filter((u) => this.s.units.includes(u)) : null; if (!this.group?.length) this.group = null; }
    const go = this.sel && this.mine; this.reach = this.sel && this.deploying ? new Map(E.posts(this.s, this.sel).map((k) => [k, { path: [] }])) : go && !this.group ? E.reachable(this.s, this.sel) : new Map(); this.tgts = this.group ? [...new Set(this.group.flatMap((u) => E.targets(this.s, u)))] : go ? E.targets(this.s, this.sel) : []; this.sync(); this.tell();
  }

  // ---- playing back what happened
  // an attack on foot or on tracks, for the arrows on the staff map: from where the unit began its turn to what it struck
  advance(a, d) { const s = this.s, o = this.from.get(a.id); if (E.isAir(a) || E.dist(a.x, a.y, d.x, d.y) > 1) return; this.arrows = this.arrows.filter((q) => q.turn >= s.turn - 1); this.arrows.push({ from: o?.when === s.turn + s.side ? o.at : [a.x, a.y], to: [d.x, d.y], side: a.side, turn: s.turn }); }
  mark(m) { const s = this.s; s.marks.push(m); if (s.marks.length > 300) { const i = s.marks.findIndex((q) => q.k !== 'wreck'); s.marks.splice(Math.max(0, i), 40); this.stage.remark(s.marks); } else { this.stage.marks = s.marks; this.stage.addMark(m); } }
  wrecks(list, v) { for (const q of list) this.mark({ k: 'wreck', type: q.what, of: v.u.type, x: r1(q.x), z: r1(q.z), a: r1(q.a + jitter(0.7)), r: r1(jitter(0.24)) || 0.1, turn: this.s.turn }); }
  dry(x, y) { return !'ws'.includes(E.getMap(this.s.scn).t(x, y)); }
  crater(x, z, hex, r) { if (this.dry(...hex)) this.mark({ k: 'crater', x: r1(x + jitter(4)), z: r1(z + jitter(4)), r: r1(r * (0.8 + Math.random() * 0.5)) }); }
  async play(ev, g = this.game) {
    const s = this.s, st = this.stage, seen = E.visibleHexes(s, s.human), sees = (u) => E.canSee(s, s.human, u, seen);
    for (const [i, e] of ev.entries()) {
      if (g !== this.game) return; if (this.skip) { this.pass(ev.slice(i)); return; } const real = s.units.find((u) => u.id === e.id); let v = st.get(e.id);
      if (e.t === 'move') {
        if (!e.retreat) this.from.set(e.id, { at: e.path[0], when: s.turn + s.side });
        if (!v && real && sees(real)) { const [x, z] = center(...e.path[0]); st.pieces.views.set(e.id, { u: { ...real, x: e.path[0][0], y: e.path[0][1] }, x, z, a: 0 }); v = st.get(e.id); } if (!v) continue;
        if (v.u.side !== s.human) st.look(...e.path[0], { clear: this.clear }); if (real) v.u.mounted = real.mounted; if (E.isAir(v.u) || v.u.mounted || E.T(v.u).mc !== 'leg') sound('engine');
        const rolls = !E.isAir(v.u) && E.T(v.u).mc !== 'sea' && (v.u.mounted || E.T(v.u).mc !== 'leg'), road = E.getMap(s.scn).road;
        if (e.retreat) st.fx?.smoke({ x: v.x, y: st.land.L.ground(v.x, v.z) + 0.3, z: v.z }, st.snow);
        await st.move(e.id, e.path, { onStep: (i) => { const p = e.path[i - 1], q = e.path[i]; if (!rolls || !this.dry(...p) || !this.dry(...q) || (road.has(p.join()) && road.has(q.join()))) return; const a = center(...p), b = center(...q), o = jitter(2.4); this.mark({ k: 'track', x: r1(a[0] + o), z: r1(a[1] + o), x2: r1(b[0] + o), z2: r1(b[1] + o) }); } });
        if (e.retreat) st.say(v.x, v.z, 'Falls back', 'dark'); if (real && v.u.side !== s.human && !sees(real)) st.drop(e.id);
      } else if (e.t === 'fire') {
        const b = st.get(e.to); if (!b && !v) continue; const t = b || v; if (!e.support && v && b && v.u.side === s.side) this.advance(v.u, b.u); if ((v || b).u.side !== s.human || s.side !== s.human) st.look(t.u.x, t.u.y, { clear: this.clear }); if (e.support && v) st.say(v.x, v.z, 'Covering fire', 'dark');
        const cost = ev.slice(i).find((q) => q.t === 'hit' && q.id === e.to || q.t === 'gone' && q.id === e.to), close = v && b && !E.isAir(v.u) && !E.isAir(b.u) && E.dist(v.u.x, v.u.y, b.u.x, b.u.y) === 1 && v.u.side === s.side;
        await st.fire(e.id, e.to, { lost: cost ? cost.lost ?? 9 : 0, close, answer: ev.slice(i).some((q) => q.t === 'fire' && q.id === e.to && q.to === e.id), onShot: sound, onHit: (p, light, heavy, wet, air) => { if (!light) sound(wet ? 'splash' : 'boom'); if (!light && !air && b) this.crater(p.x, p.z, [b.u.x, b.u.y], heavy ? 1.25 : 0.7); } }); await st.wait(160);
      } else if (e.t === 'hit' && v) { if (e.lost) this.wrecks(st.fall(v, Math.max(1, e.str)), v); v.u.str = Math.max(1, e.str); v.u.supp = e.supp; this.tell(); if (e.lost) st.say(v.x, v.z, '−' + e.lost); await st.wait(e.lost ? 380 : 120); }
      else if (e.t === 'gone' && v) {
        if (e.how !== 'overrun') st.say(v.x, v.z, e.how[0].toUpperCase() + e.how.slice(1)); if (e.how !== 'surrendered') sound('boom'); const d = await st.destroy(e.id, e.how);
        if (d && e.how !== 'surrendered' && this.dry(v.u.x, v.u.y) && !E.isAir(v.u)) { this.crater(v.x, v.z, [v.u.x, v.u.y], 1.6); this.wrecks(d.wrecks, v); } await st.wait(500);
      } else if (e.t === 'note' && v) {
        const by = e.by && s.units.find((u) => u.id === e.by); // an ambush: the one who fires comes into sight first
        if (by) { if (!st.get(by.id)) { const [x, z] = center(by.x, by.y), a = Math.atan2(-(v.z - z), v.x - x); st.pieces.views.set(by.id, { u: { ...by }, x, z, a }); } if (v.u.side === s.human) this.toast(`Ambushed by ${E.T(by).name}`); }
        st.say(v.x, v.z, e.text, 'dark'); await st.wait(380); }
      else if (e.t === 'exp' && v && v.u.side === s.human) st.say(v.x, v.z, `+${e.n} experience`, 'good');
      else if (e.t === 'shaken') { let any = false; for (const [id, supp] of e.units) { const q = st.get(id); if (!q) continue; q.u.supp = supp; st.say(q.x, q.z, 'Shaken', 'dark'); any = true; } if (any) { this.tell(); await st.wait(260); } }
      else if (e.t === 'star' && v && v.u.side === s.human) st.say(v.x, v.z, 'Experience up', 'good');
      else if (e.t === 'leader' && real && real.side === s.human) { st.look(real.x, real.y, { clear: this.clear }); await this.introduce(real); }
      else if (e.t === 'capture') { st.flags.set(s.owner); this.toast(`${SCENARIOS[s.scn].names[e.k] || 'The position'} is in ${nationOf(s.scn, e.side).short} hands`); }
      else if (e.t === 'turn') { st.weather(s.turn, s.sky); ambience(s.scn, s.turn, s.sky); }
      else if (e.t === 'arrive') { this.sync(); this.toast(e.text); const u = s.units.find((q) => e.ids.includes(q.id)); if (u && (u.side === s.human || sees(u))) { st.look(u.x, u.y, { clear: this.clear }); await st.wait(1300); } }
    }
  }
  // the same without showing it: what is left on the ground, whose flag flies, the weather
  pass(ev) {
    const s = this.s, st = this.stage;
    for (const e of ev) {
      const v = st.get(e.id);
      if (e.t === 'move') { if (!e.retreat) this.from.set(e.id, { at: e.path[0], when: s.turn + s.side }); if (v) { const at = e.path.at(-1); [v.x, v.z] = center(...at); [v.u.x, v.u.y] = at; v.moving = false; } }
      else if (e.t === 'fire') { const b = st.get(e.to); if (!e.support && v && b && v.u.side === s.side) this.advance(v.u, b.u); }
      else if (e.t === 'hit' && v) { if (e.lost) this.wrecks(st.fall(v, Math.max(1, e.str), false), v); v.u.str = Math.max(1, e.str); v.u.supp = e.supp; }
      else if (e.t === 'gone' && v) { if (e.how !== 'surrendered' && this.dry(v.u.x, v.u.y) && !E.isAir(v.u)) { this.crater(v.x, v.z, [v.u.x, v.u.y], 1.6); this.wrecks(st.fall(v, 0, false), v); } st.drop(e.id); }
      else if (e.t === 'capture') st.flags.set(s.owner);
      else if (e.t === 'turn') { st.weather(s.turn, s.sky); ambience(s.scn, s.turn, s.sky); }
    }
  }
  // plays what an order did, or several at the same time (a group on the march), and then hands the game back to the player
  async run(...all) {
    const g = this.game; this.busy = true; this.unglance(); this.over = null; this.reach = new Map(); this.tgts = []; this.aim = null; this.paint(); this.tell();
    await Promise.all(all.map(async (ev, i) => { if (i) await this.stage.wait(i * 140); await this.play(ev, g); })); this.stage.regroup(); if (g !== this.game) return false;
    for (const v of this.stage.pieces.views.values()) if (E.T(v.u).mc !== 'air') v.aim ??= null; this.busy = false; this.sync(); this.save(); if (this.s.result) { this.refresh(null); this.finale(); return false; } return true;
  }

  // ---- before the first turn
  putAt(x, y) { const ok = this.deploying && this.sel && E.post(this.s, this.sel, x, y); if (ok) { this.stage.pieces.views.clear(); this.save(); this.select(null); } return ok; }
  async commence() { // the troops are where the player wants them: the battle begins
    if (!this.deploying) return; const g = this.game, s = this.s; delete s.deploy; this.outset = null; this.save(); this.select(null); this.spot = { ...this.stage.view }; if (s.side !== s.human) await this.enemy(g); else this.announce(s.human, 'Your turn', `Turn ${s.turn} of ${SCENARIOS[s.scn].turns}`);
  }

  // ---- orders
  async go(x, y) { const snap = JSON.stringify(this.s), ev = E.moveUnit(this.s, this.sel, x, y); if (!ev) return; if (!(await this.run(ev))) return; this.undo = ev.revealed || ev.some((e) => e.t === 'capture') ? null : snap; this.refresh(); }
  // ---- orders for a group. C takes the formation of the selected unit; a click then adds or removes a unit, sends all of them somewhere or lets them attack
  toggleGroup() {
    if (!this.mine) return; if (this.group) { this.group = null; this.refresh(); return; } if (!this.sel) { this.toast('Select a unit first, then its group'); return; }
    this.group = mates(this.s, this.sel); this.panel = false; this.undo = null; this.refresh(null); this.toast(this.group.length > 1 ? `${this.group.length} units take orders together` : 'Click other units to add them');
  }
  regard(u) { const l = this.group; this.group = l.includes(u) ? l.filter((q) => q !== u) : [...l, u]; if (!this.group.length) this.select(null); else { if (!this.group.includes(this.sel)) this.sel = this.group[0]; this.refresh(null); } }
  async marchGroup(x, y) {
    const list = this.group, snap = JSON.stringify(this.s), all = [...march(this.s, list, x, y)]; if (!all.length) { this.toast('Nobody in the group can get closer this turn'); return; }
    this.undo = null; if (!(await this.run(...all))) return; const met = all.some((ev) => ev.revealed); this.undo = met || all.some((ev) => ev.some((e) => e.t === 'capture')) ? null : snap; this.refresh(null); if (met) this.toast('Contact with the enemy. The rest of the group waits');
  }
  async strikeGroup(d) {
    const g = this.game; let n = 0; this.undo = null; this.aim = null; for (const ev of assault(this.s, this.group, d)) { n++; if (!(await this.run(ev)) || g !== this.game) return; } this.refresh(null); if (!n) this.toast('The group would lose far more than it gains');
  }
  async strike(d) { if (this.group) { if (this.mine) await this.strikeGroup(d); return; } if (!this.mine || !this.sel) return; const ev = E.attack(this.s, this.sel, d); if (!ev) return; this.undo = null; if (await this.run(ev)) this.refresh(); }
  takeBack() { if (!this.undo || !this.mine) return; const id = this.sel?.id, ids = this.group?.map((u) => u.id); this.s = JSON.parse(this.undo); this.undo = null; this.stage.remark(this.s.marks); this.sel = this.s.units.find((u) => u.id === id); if (ids) this.group = this.s.units.filter((u) => ids.includes(u.id)); this.save(); this.refresh(); }
  get canLearn() { return this.mine && !!this.sel && E.points(this.sel) > 0; }
  after(ok) { if (ok) { this.undo = null; this.save(); this.refresh(); } }
  get canSupply() { return this.mine && (this.group || [this.sel]).some((u) => u && E.canSupply(this.s, u)); }
  resupply() { if (this.group) { if (!this.mine) return; const n = this.group.filter((u) => E.supply(this.s, u)).length; if (n) { this.undo = null; this.save(); this.refresh(null); this.toast(`${n} ${n === 1 ? 'unit' : 'units'} resupplied`); } return; } if (!this.sel || !this.mine) return; const ok = E.supply(this.s, this.sel); this.after(ok); if (ok) this.toast('Resupplied'); }
  reinforce() { if (!this.sel || !this.mine || this.group) return; const p = E.reinforcePlan(this.s, this.sel), ok = E.reinforce(this.s, this.sel); this.after(ok); if (ok) this.toast(`${p.n} replacements for ${p.cost} supply`); }
  mount() { if (this.sel && this.mine && !this.group) this.after(E.toggleMount(this.sel)); }
  next() { if (!this.mine) return; const l = this.s.units.filter((u) => u.side === this.s.human && !u.moved && !u.attacked && !u.serviced); if (!l.length) { this.toast('Every unit has its orders'); return; } const u = l.find((q) => q.id > (this.sel?.id || 0)) || l[0]; this.select(u); this.stage.look(u.x, u.y, { clear: this.clear }); }
  async endTurn() { if (this.deploying) { await this.commence(); return; } if (!this.mine) return; const g = this.game; this.spot = { ...this.stage.view }; this.sel = this.undo = this.placing = this.group = null; const ev = E.endTurn(this.s); this.refresh(null); if (await this.run(ev)) await this.enemy(g); }
  async enemy(g = this.game) {
    const s = this.s, news = this.news = new News(s); this.skip = this.quiet; this.pace(); this.busy = true; this.sync(); this.announce(s.side, 'Enemy turn', nationOf(s.scn, s.side).name); if (!this.skip) await this.stage.wait(500); let n = 0;
    const show = async (ev) => { news.add(s, ev); if (this.skip) { this.pass(ev); if (++n % 12 === 0) await new Promise((ok) => setTimeout(ok)); } else { await this.play(ev, g); if (g !== this.game) return false; this.stage.regroup(); this.sync(); this.tell(); } return g === this.game; };
    for (const ev of aiTurn(s)) { if (g !== this.game || !(await show(ev))) return; if (s.result) break; }
    if (!s.result && !(await show(E.endTurn(s)))) return; if (g !== this.game) return; const skipped = this.skip; this.skip = false; this.pace(); this.busy = false; this.save(); this.refresh(null);
    if (s.result) { this.finale(); return; } this.home(); if (skipped) this.show('news'); else this.announce(s.human, 'Your turn', `Turn ${s.turn} of ${SCENARIOS[s.scn].turns}`);
  }
  // the rest of the enemy's turn happens at once, and a report says what it did
  skipTurn() { if (!this.waiting) return; this.skip = true; clearTimeout(this.bt); this.banner = null; this.pace(); this.tell(); }
  // The player's turn begins where the player last looked, if there are own units there, and otherwise at the own unit nearest to it.
  home() {
    const s = this.s, st = this.stage, at = this.spot || st.view, own = s.units.filter((u) => u.side === s.human && !E.isAir(u)); if (!own.length) return;
    const away = (u) => { const [x, z] = center(u.x, u.y); return Math.hypot(x - at.x, z - at.z); }, near = own.reduce((a, u) => (away(u) < away(a) ? u : a));
    if (away(near) < at.d * Math.min(0.28, 0.28 * st.w / st.h)) st.to = { x: at.x, z: at.z, d: at.d }; else st.look(near.x, near.y, { force: true, d: at.d, clear: this.clear });
  }
  // a new leader steps forward: the battle waits until the player has met them
  introduce(u) { this.met = { type: u.type, name: u.name, leader: u.leader, side: u.side }; return new Promise((ok) => { this.onMet = ok; this.show('leader'); }); }
  finale() {
    if (this.s.campaign && this.camp?.phase === 'battle') { K.conclude(this.camp, this.s); store.set('campsave', null); this.keepCamp(); this.show('debrief'); return; }
    store.set('save', null); this.show('finale');
  }
  teach(k) { if (this.sel && E.learn(this.sel, k)) { this.undo = null; this.save(); if (!E.points(this.sel)) this.dialog = null; this.refresh(); } }
  order(id) { // a unit from the reserves: choose where it arrives
    const spots = E.placesFor(this.s, this.s.human, id); this.dialog = null; this.sel = null; this.placing = spots.length ? { id, spots } : null; this.refresh(null); if (spots.length) { this.stage.look(...spots[0], { clear: this.clear }); this.toast('Choose one of the orange hexes'); } else this.toast('There is no safe place for it to arrive');
  }
  reequip(id) { const ok = E.upgrade(this.s, this.sel, id); this.dialog = null; this.after(ok); if (ok) this.toast(`Now with the ${E.T(this.sel).name}`); }
  fitOut(id) { const ok = E.fitOut(this.s, this.sel, id); this.dialog = null; this.after(ok); if (ok) this.toast(`${FITTINGS[id].name} fitted`); }
  show(d) { this.unglance(); const was = this.dialog; this.dialog = d; if (was === 'leader' && d !== 'leader' && this.onMet) { const f = this.onMet; this.onMet = null; f(); } this.tell(); }
  toggle(k) { this[k] = !this[k]; store.set(k, this[k]); if (k === 'sound') { setSound(this.sound); ambience(this.s?.scn, this.s?.turn, this.s?.sky); } else if (k === 'grid') this.paint(); else this.pace(); this.tell(); }
  showGoals() { this.goals = !this.goals; this.paint(); this.tell(); }
  swapLayer() { this.layer = this.layer === 'air' ? 'ground' : 'air'; this.aim = null; this.hover = null; this.toast(this.layer === 'air' ? 'A click now takes aircraft first' : 'A click now takes ground units first'); }

  // ---- pointing
  // the unit a click on this hex means: of an aircraft and a unit below it, the one the air and ground button asks for
  at(x, y) { const all = this.s.units.filter((u) => u.x === x && u.y === y && E.canSee(this.s, this.s.human, u, this.vis)); return all.find((u) => E.isAir(u) === (this.layer === 'air')) || all[0] || null; }
  best(x, y) { const u = this.at(x, y), here = this.tgts.filter((t) => t.x === x && t.y === y); return here.find((t) => t === u) || (u === this.sel ? here[0] : null) || null; }
  // What is under the pointer: the hex, and the aircraft if the pointer is on one. An enemy aircraft
  // that cannot be attacked does not stand in the way of a move.
  under(px, py, touch, look) {
    const id = this.stage.planeAt?.(px, py, touch ? 13 : 5), u = id != null && this.s.units.find((q) => q.id === id), way = u && !look && u.side !== this.s.human && !this.tgts.includes(u) && this.reach.has(String(this.stage.pick(px, py)));
    return u && !way ? { h: [u.x, u.y], u } : { h: this.stage.pick(px, py), u: null };
  }
  // the details of a unit, for as long as the mouse rests on it
  unglance() { clearTimeout(this.gt); if (!this.glance) return false; this.glance = null; return true; }
  leave() { this.hover = this.over = null; this.unglance(); if (this.title || !this.s || this.busy) return; this.aim = null; this.paint(); this.tell(); }
  // right click, long press or I: the panel of the unit there. One of yours is also selected, for an enemy your own stays selected
  inspect(px, py) { if (this.busy || this.title || !this.s) return; const { h, u } = this.under(px, py, false, true); this.details(u || (h && this.at(...h)), h); }
  details(u, h) {
    if (!u || (this.panel && this.info === u)) { this.panel = false; this.info = this.sel; this.tell(); return; }
    if (u.side === this.s.human && u !== this.sel) this.select(u); this.placing = null; this.info = u; this.panel = true; this.aim = null; this.unglance(); this.sync(); if (!h || !this.roomy) this.stage.look(u.x, u.y, { clear: this.clear }); this.tell();
  }
  odds(d, confirm) { this.aim = { d, f: this.group ? outlook(this.s, this.group, d) : E.forecast(this.s, this.sel, d), confirm, at: this.stage.hexSpot(d.x, d.y) }; this.tell(); }
  point(px, py) {
    if (this.title || !this.s || this.busy) return 'default'; const { h, u: plane } = this.under(px, py), k = h && E.key(...h);
    if (k !== this.hover || plane !== this.over) {
      this.hover = k; this.over = plane; this.unglance(); const d = h && this.sel && (plane ? this.tgts.includes(plane) && plane : this.best(...h)), u = plane || (h && this.at(...h)); if (d) this.odds(d); else { this.aim = null; this.tell(); } this.paint();
      if (u && !d) this.gt = setTimeout(() => { if (this.busy || this.panel || this.dialog || this.aim || !this.s?.units.includes(u)) return; this.glance = u; this.tell(); }, 350);
    }
    return this.aim ? 'crosshair' : plane?.side === this.s.human || this.reach.has(k) || this.placing || this.group ? 'pointer' : 'default';
  }
  click(px, py, touch) {
    if (this.busy || this.title || !this.s) return; const s = this.s, { h, u: plane } = this.under(px, py, touch); if (!h) return; const [x, y] = h, k = E.key(x, y); this.unglance();
    if (this.s.deploy) { const u = plane || this.at(x, y); if (!plane && this.sel && this.reach.has(k)) this.putAt(x, y); else this.select(u && u !== this.sel && u.side === s.human && E.posts(s, u).length ? u : null); return; }
    if (this.group) {
      const d = plane ? this.tgts.includes(plane) && plane : this.best(x, y), u = plane || this.at(x, y); if (d) { if (touch && this.aim?.d !== d) this.odds(d, true); else this.strikeGroup(d); return; }
      if (u?.side === s.human) this.regard(u); else this.marchGroup(x, y); return;
    }
    if (this.placing) { const p = this.placing; this.placing = null; if (p.spots.some((q) => q[0] === x && q[1] === y)) { const u = E.buy(s, s.human, p.id, x, y); if (u) { this.toast(s.campaign ? `${E.T(u).name} has arrived and joins your army` : `${E.T(u).name} has arrived`); this.save(); } } this.refresh(null); return; }
    const d = this.sel && (plane ? this.tgts.includes(plane) && plane : this.best(x, y)); if (d) { if (touch && this.aim?.d !== d) this.odds(d, true); else this.strike(d); return; }
    const u = plane || this.at(x, y), air = this.sel && E.isAir(this.sel), free = u && air === (this.layer === 'air') && E.isAir(u) !== air; // the other layer is empty here: fly over it, or drive under it
    if (!plane && this.sel && this.reach.has(k) && (!u || u.side !== s.human || free)) { this.panel = false; this.go(x, y); return; }
    if (!u) { this.select(null); return; } if (touch && u === this.info) { this.details(u, h); return; } // a second tap opens the panel, as a long press does
    if (u !== this.sel) this.select(u); else { this.panel = false; this.info = u; this.tell(); } if (touch) this.stage.look(x, y, { clear: this.clear });
  }
  moved() { const t = this.stage.turned; if (this.unglance() || this.aim || t !== this.turned) { this.aim = null; this.turned = t; this.tell(); } } // the camera moved
  north() { this.stage.north(); this.turned = false; this.aim = null; this.tell(); }
}
