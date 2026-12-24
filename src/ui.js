// Interface: input, animation, panels. Rules live in engine.js.
import { SIDES, TYPES, CLASSES, TRAITS, SCENARIOS, CAMPAIGN, other } from './data.js';
import * as E from './engine.js';
import { aiTurn } from './ai.js';
import { R, center, worldSize, hexAt, hexPath, paintMap } from './map.js';
import { drawPiece, icon } from './pieces.js';
import { drawFx, drawSmoke, drawMark } from './effects.js';

const $ = (id) => document.getElementById(id), cv = $('map'), ctx = cv.getContext('2d');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
let s = null, ground = null, sel = null, reach = new Map(), tgts = [], hover = null, aim = null, undo = null, busy = false, placing = null, sound = true, game = 0;
let cam = { x: 0, y: 0, z: 1 }, shown = new Map(), vis = new Set(), fx = [], dirty = true, scars = null, shake = 0, last = 0;
const store = { get(k) { try { return JSON.parse(localStorage.getItem('saltmarch.' + k)); } catch { return null; } }, set(k, v) { try { localStorage.setItem('saltmarch.' + k, JSON.stringify(v)); } catch { /* private mode */ } } };
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
const wait = (ms) => new Promise((r) => setTimeout(r, calm ? Math.min(ms, 60) : ms));
const mine = () => s.side === s.human && !s.result && !busy;

// ---- sound: short synthesised effects
let ac = null;
function noise(kind) {
  if (!sound) return;
  try {
    ac ||= new AudioContext(); const len = kind === 'boom' ? 0.5 : 0.16, buf = ac.createBuffer(1, ac.sampleRate * len, ac.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length) ** 3;
    const src = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); src.buffer = buf; f.type = 'lowpass'; f.frequency.value = kind === 'boom' ? 320 : 1100; g.gain.value = 0.28;
    src.connect(f).connect(g).connect(ac.destination); src.start();
  } catch { /* no audio */ }
}

// ---- camera
function size() { const d = Math.min(2, devicePixelRatio || 1); cv.width = cv.clientWidth * d; cv.height = cv.clientHeight * d; clamp(); dirty = true; }
const minZoom = () => { const [w, h] = worldSize(E.getMap(s.scn)); return Math.min(cv.clientWidth / w, (cv.clientHeight - 60) / h) * 0.96; };
function clamp() {
  if (!s) return; const [w, h] = worldSize(E.getMap(s.scn)); cam.z = Math.max(minZoom(), Math.min(2, cam.z));
  const vw = cv.clientWidth / cam.z, vh = cv.clientHeight / cam.z, top = 60 / cam.z;
  const under = !$('card').hidden && (cv.clientWidth < 900 || cv.clientHeight < 600) ? ($('card').offsetHeight + 16) / cam.z : 0; // room to pan clear of the card on phones
  cam.x = vw >= w ? (w - vw) / 2 : Math.max(-20, Math.min(w - vw + 20, cam.x));
  cam.y = vh - top - under >= h ? (h - vh - top + under) / 2 : Math.max(-top - 10, Math.min(h - vh + 20 + under, cam.y));
}
function zoomAt(px, py, k) { const z = cam.z, nz = Math.max(minZoom(), Math.min(2, z * k)); cam.x += px / z - px / nz; cam.y += py / z - py / nz; cam.z = nz; clamp(); hideOdds(); dirty = true; }
const clear = () => (cv.clientWidth < 900 || cv.clientHeight < 600 ? $('card').offsetHeight : 0);
function look(x, y, force) {
  const [a, b] = center(x, y), sx = (a - cam.x) * cam.z, sy = (b - cam.y) * cam.z;
  if (!force && sx > 80 && sy > 130 && sx < cv.clientWidth - 80 && sy < cv.clientHeight - 90 - ($('card').hidden ? 0 : clear())) return;
  cam.x = a - cv.clientWidth / 2 / cam.z; cam.y = b - (cv.clientHeight + 60 - ($('card').hidden ? 0 : clear())) / 2 / cam.z; clamp(); dirty = true;
}
const toHex = (px, py) => hexAt(E.getMap(s.scn), px / cam.z + cam.x, py / cam.z + cam.y);

// ---- lasting marks on the ground, saved with the battle
const DECAL = 1.4, snowy = () => s.scn === 'kurgans';
function rescar() {
  const [w, h] = worldSize(E.getMap(s.scn)); scars = document.createElement('canvas'); scars.width = w * DECAL; scars.height = h * DECAL;
  const c = scars.getContext('2d'); c.scale(DECAL, DECAL); for (const m of s.marks ||= []) drawMark(c, m, snowy()); dirty = true;
}
function mark(m) {
  s.marks.push(m);
  if (s.marks.length > 320) { const i = s.marks.findIndex((q) => q.k !== 'wreck'); s.marks.splice(Math.max(0, i), 40); rescar(); } else drawMark(scars.getContext('2d'), m, snowy());
  dirty = true;
}
const dry = (x, y) => !'ws'.includes(E.getMap(s.scn).t(x, y)), paved = (x, y) => E.getMap(s.scn).road.has(E.key(x, y));
const jitter = (n) => (Math.random() - 0.5) * n;
function crater([x, y], hex, r) { if (dry(...hex)) mark({ k: 'crater', x: Math.round(x + jitter(40)), y: Math.round(y + jitter(34)), r: r + Math.random() * 3 }); }

// ---- drawing
function sync() {
  shown = new Map(); vis = E.visibleHexes(s, s.human);
  for (const u of s.units) if (E.canSee(s, s.human, u, vis)) shown.set(u.id, { ...u, px: center(u.x, u.y) });
  dirty = true;
}
function frame() {
  requestAnimationFrame(frame);
  const fires = s && !calm ? (s.marks || []).filter((m) => m.k === 'wreck' && s.turn - m.turn < 2) : [];
  if (fires.length && performance.now() - last > 60) dirty = true;
  if (!s || $('game').hidden || (!dirty && !fx.length)) return;
  dirty = false; const now = last = performance.now(), d = cv.width / cv.clientWidth, m = E.getMap(s.scn), sc = SCENARIOS[s.scn], c = ctx;
  c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = '#468a9a'; c.fillRect(0, 0, cv.width, cv.height);
  const jolt = calm ? 0 : Math.max(0, shake - now) / 45, jx = Math.sin(now / 17) * jolt, jy = Math.cos(now / 13) * jolt;
  c.setTransform(d * cam.z, 0, 0, d * cam.z, (jx - cam.x * cam.z) * d, (jy - cam.y * cam.z) * d);
  const [w, h] = worldSize(m); c.drawImage(ground, 0, 0, w, h); if (scars) c.drawImage(scars, 0, 0, w, h);
  c.strokeStyle = '#12343b'; c.lineWidth = 3; c.strokeRect(1, 1, w - 2, h - 2);
  c.beginPath(); for (let y = 0; y < m.h; y++) for (let x = 0; x < m.w; x++) if (!vis.has(E.key(x, y))) hexPath(c, x, y, R + 0.4); c.fillStyle = 'rgba(12,24,32,.36)'; c.fill();
  if (reach.size) { c.beginPath(); for (const k of reach.keys()) hexPath(c, ...E.unkey(k), R - 2); c.fillStyle = 'rgba(255,250,214,.27)'; c.fill(); c.strokeStyle = 'rgba(255,250,214,.9)'; c.lineWidth = 1.5; c.stroke(); }
  if (placing) { c.beginPath(); for (const [x, y] of placing.spots) hexPath(c, x, y, R - 3); c.fillStyle = 'rgba(255,200,61,.55)'; c.fill(); }
  for (const k in s.owner) { // ownership pennants
    const [x, y] = E.unkey(k), [a, b] = center(x, y), obj = sc.objectives.includes(k);
    if (obj) { c.beginPath(); hexPath(c, x, y, R - 3); c.strokeStyle = '#fff'; c.lineWidth = 6; c.stroke(); c.strokeStyle = SIDES[s.owner[k]].color; c.lineWidth = 3; c.setLineDash([9, 5]); c.stroke(); c.setLineDash([]); }
    c.strokeStyle = '#12343b'; c.lineWidth = 2; c.beginPath(); c.moveTo(a - 25, b - 6); c.lineTo(a - 25, b - 31); c.stroke();
    c.fillStyle = SIDES[s.owner[k]].color; c.beginPath(); c.moveTo(a - 25, b - 31); c.lineTo(a - 6, b - 26); c.lineTo(a - 25, b - 20); c.fill();
  }
  if (sel && hover && reach.has(hover) && !busy) { const p = reach.get(hover).path; c.beginPath(); p.forEach(([x, y]) => c.lineTo(...center(x, y))); c.strokeStyle = '#fff'; c.lineWidth = 5; c.setLineDash([3, 9]); c.lineCap = 'round'; c.stroke(); c.setLineDash([]); }
  for (const t of tgts) { c.beginPath(); hexPath(c, t.x, t.y, R - 1); c.fillStyle = 'rgba(226,98,14,.38)'; c.fill(); c.strokeStyle = '#e2620e'; c.lineWidth = 4; c.stroke(); }
  for (const m of fires) if (vis.has(m.hex)) drawSmoke(c, m.x, m.y, now, m.x, s.turn === m.turn ? 1 : 0.55); // under the units, so their numbers stay readable
  const list = [...shown.values()].sort((a, b) => E.isAir(a) - E.isAir(b) || a.px[1] - b.px[1]);
  for (const u of list) {
    const air = E.isAir(u), shared = list.some((q) => q.id !== u.id && q.x === u.x && q.y === u.y), own = u.side === s.human && mine();
    const can = own && !u.serviced && ((E.canMove(u) && !u.moved) || (!u.attacked && u.ammo > 0 && !u.mounted && !(E.T(u).fixed && u.moved)));
    drawPiece(c, u, u.px[0] + (air && shared ? 9 : 0), u.px[1] + (air ? (shared ? -17 : -5) : (shared ? 7 : 0)), { selected: sel?.id === u.id, scale: air && shared ? 0.8 : 1, done: own && !can, ready: own && !u.moved && !u.attacked && !u.serviced,
      low: u.side === s.human && (u.ammo <= 1 || (E.T(u).fuel && u.fuel < E.T(u).move * 1.5)) });
  }
  fx = fx.filter((f) => now - f.t < f.ms);
  for (const f of fx) {
    const q = (now - f.t) / f.ms; if (q < 0) continue;
    if (f.kind !== 'text') drawFx(c, f, q);
    if (f.kind === 'text') { c.globalAlpha = Math.min(1, 2 - q * 2); c.font = '800 19px "Alegreya Sans","Trebuchet MS",sans-serif'; c.textAlign = 'center'; c.textBaseline = 'alphabetic'; c.lineWidth = 5; c.strokeStyle = '#fff'; c.strokeText(f.text, f.a[0], f.a[1] - 26 - q * 24); c.fillStyle = f.color || '#a3240f'; c.fillText(f.text, f.a[0], f.a[1] - 26 - q * 24); c.globalAlpha = 1; }
  }
  if (fx.length) dirty = true;
}
const add = (f) => { fx.push({ t: performance.now(), ms: 500, seed: Math.random() * 99, ...f }); dirty = true; };
const say = (a, text, color) => add({ kind: 'text', a: [...a], text, color, ms: 1300 });

// ---- playback of engine events
async function play(ev, id = game) {
  const after = E.visibleHexes(s, s.human);
  for (const e of ev) {
    if (id !== game) return;
    const real = s.units.find((u) => u.id === e.id); let u = shown.get(e.id);
    if (e.t === 'move') {
      if (!u && real && E.canSee(s, s.human, real, after)) { u = { ...real, x: e.path[0][0], y: e.path[0][1], px: center(...e.path[0]) }; shown.set(u.id, u); }
      if (!u) continue;
      if (u.side !== s.human) look(...e.path[0]);
      if (real) u.mounted = real.mounted;
      const ms = calm ? 1 : e.path.length > 7 ? 55 : 85;
      for (let i = 1; i < e.path.length; i++) {
        const a = center(...e.path[i - 1]), b = center(...e.path[i]), t0 = performance.now();
        for (;;) { const q = Math.min(1, (performance.now() - t0) / ms); u.px = [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q]; dirty = true; if (q >= 1) break; await new Promise(requestAnimationFrame); }
        const rolls = !E.isAir(u) && (u.mounted || E.T(u).mc !== 'leg'), [p, q] = [e.path[i - 1], e.path[i]];
        if (rolls && dry(...p) && dry(...q) && !(paved(...p) && paved(...q))) { const o = jitter(8); mark({ k: 'track', x: Math.round(a[0] + o), y: Math.round(a[1] + o), x2: Math.round(b[0] + o), y2: Math.round(b[1] + o), w: E.T(u).mc === 'track' ? 11 : 6 }); }
        [u.x, u.y] = e.path[i];
      }
      if (e.retreat) say(u.px, 'Falls back', '#12343b');
      if (real && u.side !== s.human && !E.canSee(s, s.human, real, after)) shown.delete(u.id);
    } else if (e.t === 'fire') {
      const b = shown.get(e.to); if (!b && !u) continue;
      const cls = u && E.T(u).cls, light = ['inf', 'eng', 'rec', 'ftr', 'aa'].includes(cls), heavy = cls === 'art' || cls === 'atk', ms = light ? 420 : heavy ? 400 : 260;
      if (u && b) { add({ kind: light ? 'burstfire' : 'shot', a: [...u.px], b: [...b.px], ms, arc: cls === 'art' }); if (e.support) say(u.px, 'Support fire', '#12343b'); }
      noise('shot'); await wait(ms * 0.9);
      if (b) {
        const n = heavy ? 4 : light ? 1 : 2, low = !E.isAir(b);
        for (let i = 0; i < n; i++) { const p = [b.px[0] + jitter(heavy ? 44 : 20), b.px[1] + jitter(heavy ? 36 : 18)]; add({ kind: 'burst', a: p, r: heavy ? 21 : light ? 10 : 17, ms: heavy ? 900 : 560, snow: snowy() }); if (low && !light) crater(p, [b.x, b.y], heavy ? 6 : 3.5); if (heavy) { noise('boom'); await wait(90); } }
        if (heavy) shake = performance.now() + 170;
      }
    } else if (e.t === 'hit' && u) { u.str = e.str; u.supp = e.supp; if (e.lost) say(u.px, '−' + e.lost); dirty = true; await wait(260); }
    else if (e.t === 'gone' && u) {
      shown.delete(e.id); if (e.how !== 'overrun') say(u.px, e.how[0].toUpperCase() + e.how.slice(1)); dirty = true;
      if (e.how !== 'surrendered') {
        for (const [dx, dy, r] of [[0, 0, 40], [-13, 8, 24], [15, -7, 26]]) add({ kind: 'burst', a: [u.px[0] + dx, u.px[1] + dy], r, ms: 1150, snow: snowy() });
        shake = performance.now() + 260; noise('boom');
        if (dry(u.x, u.y)) { crater(u.px, [u.x, u.y], 7); if (!E.isAir(u) && !['inf', 'eng'].includes(E.T(u).cls)) mark({ k: 'wreck', type: u.type, x: Math.round(u.px[0] + jitter(14)), y: Math.round(u.px[1] + jitter(12)), a: jitter(1.6), turn: s.turn, hex: E.key(u.x, u.y) }); }
      }
      await wait(500);
    }
    else if (e.t === 'note' && u) { say(u.px, e.text, '#12343b'); await wait(350); }
    else if (e.t === 'star' && u && u.side === s.human) say(u.px, 'Experience up', '#1f7a48');
    else if (e.t === 'leader' && real && real.side === s.human) { toast(`${real.leader.name} takes command: ${TRAITS[real.leader.trait].text}`); await wait(700); }
    else if (e.t === 'capture') { toast(`${SCENARIOS[s.scn].names[e.k] || 'Airstrip'} is in ${SIDES[e.side].short} hands`); drawTop(); }
  }
}

// ---- panels
let toastT; function toast(t) { $('toast').textContent = t; $('toast').classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => $('toast').classList.remove('on'), 2300); }
function drawTop() {
  const sc = SCENARIOS[s.scn], sky = { clear: 'Clear', cloud: 'Overcast', rain: 'Rain' }[s.sky] + (s.mud ? ', mud' : '');
  $('status').replaceChildren(el('b', { textContent: `Turn ${s.turn} of ${sc.turns}` }), el('span', { textContent: sky }), el('span', { textContent: `Prestige ${s.prestige[s.human]}` }));
  $('endBtn').disabled = $('reserveBtn').disabled = !mine(); $('endBtn').textContent = s.side === s.human || s.result ? 'End turn' : 'Enemy turn';
  $('goals').replaceChildren(el('p', { textContent: s.human === sc.attacker ? 'Take all of these' : 'Hold at least one' }), ...sc.objectives.map((k) => {
    const b = el('button', { onclick: () => look(...E.unkey(k), true) }, el('span', { className: 'flag ' + s.owner[k] }), sc.names[k]); b.setAttribute('aria-label', `${sc.names[k]}, held by ${SIDES[s.owner[k]].name}`); return b;
  }));
}
function card(u) {
  $('card').hidden = !u; $('game').classList.toggle('sel', !!u); if (!u) return;
  const t = E.T(u), own = u.side === s.human, ter = E.terrainAt(s, u.x, u.y), st = E.stars(u);
  const num = (a, b) => el('div', {}, el('b', { textContent: b }), a);
  const head = el('div', { className: 'head' }, icon(u.type, 58), el('div', {}, el('h2', { textContent: t.name }),
    el('p', { textContent: `${CLASSES[t.cls].name}${st ? `, ${st}-star veterans` : ''}${E.isAir(u) ? '' : `, ${ter.name.toLowerCase()}`}` })));
  const nums = el('div', { className: 'nums' }, num('strength', u.str + (u.supp ? ` (${u.supp} pinned)` : '')), num('dug in', E.isAir(u) ? '–' : u.ent), num('ammo', own ? `${u.ammo}/${t.ammo}` : '?'), num('fuel', !t.fuel ? '–' : own ? `${u.fuel}/${t.fuel}` : '?'),
    num('vs soft', t.soft || '–'), num('vs armour', t.hard || '–'), num('vs air', t.air || '–'), num('defence', `${t.def}/${t.close}`));
  const kids = [head]; if (u.leader) kids.push(el('p', { textContent: `Leader ${u.leader.name}. ${TRAITS[u.leader.trait].name}: ${TRAITS[u.leader.trait].text}.` }));
  kids.push(nums);
  if (own && mine()) {
    const p = E.reinforcePlan(s, u), row = el('div', { className: 'orders' });
    const b = (txt, on, fn, key) => row.append(el('button', { textContent: txt, disabled: !on, onclick: fn, title: key }));
    b('Resupply', E.canSupply(s, u), () => doSupply(), 'S'); b(p ? `${p.elite ? 'Overstrength' : 'Replacements'} +${p.n} (${p.cost})` : 'Replacements', !!p, () => doReinforce(), 'R');
    if (t.truck) b(u.mounted ? 'Dismount' : 'Mount trucks', E.canMount(u), () => doMount(), 'M');
    if (E.upgrades(s, u).length) b('Re-equip', true, () => upgradeDialog(u), '');
    if (undo) b('Undo move', true, () => doUndo(), 'U');
    b('Next unit', true, () => next(), 'N'); kids.push(row);
  } else kids.push(el('p', { textContent: CLASSES[t.cls].note }));
  $('card').replaceChildren(...kids);
}
function hideOdds() { $('odds').hidden = true; aim = null; }
function showOdds(d, confirm) {
  const f = E.forecast(s, sel, d), o = $('odds'); aim = d.id;
  const bar = (u, lost, pin) => el('div', { className: 'bar' }, el('i', { style: `width:${Math.max(0, u.str - lost - pin) * 6.6}%;background:${SIDES[u.side].color}` }), el('i', { style: `width:${pin * 6.6}%;background:#f0a34a` }), el('i', { style: `width:${lost * 6.6}%;background:#1a1a1a` }));
  const r = (n) => (n < 0.5 ? 'under 1' : 'about ' + Math.round(n));
  const kids = f.overrun && !f.support.length ? [el('b', { textContent: `Overrun ${E.T(d).name}` }), el('div', { textContent: 'The unit is broken. Your tanks roll through and can attack again.' })]
    : [el('b', { textContent: E.T(d).name }), el('div', { textContent: `loses ${r(f.dmg)}, ${Math.round(f.pin)} pinned` }), bar(d, f.dmg, Math.min(f.pin, d.str - f.dmg)), el('b', { textContent: `Your ${E.T(sel).name}` }), el('div', { textContent: f.loss < 0.05 ? 'no return fire' : `loses ${r(f.loss)}` }), bar(sel, f.loss, 0)];
  if (f.support.length) kids.push(el('div', { textContent: `Covered by ${f.support.map((u) => E.T(u).name).join(', ')}` }));
  if (f.rugged >= 0.05) kids.push(el('div', { textContent: `${Math.round(f.rugged * 100)}% risk of a rugged defence` }));
  if (confirm) kids.push(el('button', { className: 'go', textContent: 'Attack', onclick: () => strike(d) }));
  o.replaceChildren(...kids); o.hidden = false;
  const [a, b] = center(d.x, d.y), x = (a - cam.x) * cam.z, y = (b - cam.y) * cam.z, w = 230, h = o.offsetHeight;
  o.style.left = Math.max(8, Math.min(cv.clientWidth - w - 8, x + 44 * cam.z + w < cv.clientWidth ? x + 44 * cam.z : x - 44 * cam.z - w)) + 'px'; o.style.top = Math.max(66, Math.min(cv.clientHeight - h - 8, y - h / 2)) + 'px';
}

// ---- orders
function select(u) { sel = u && u.side === s.human ? u : null; undo = null; placing = null; refresh(u); }
function refresh(info = sel) {
  hideOdds(); if (sel && !s.units.includes(sel)) { sel = null; info = null; }
  const go = sel && mine(); reach = go ? E.reachable(s, sel) : new Map(); tgts = go ? E.targets(s, sel) : [];
  sync(); card(info); drawTop();
}
async function run(ev) {
  const id = game; busy = true; reach = new Map(); tgts = []; hideOdds(); drawTop(); await play(ev, id);
  if (id !== game) return false; busy = false; sync(); store.set('save', s); if (s.result) { refresh(null); finale(); return false; } return true;
}
async function go(x, y) {
  const snap = JSON.stringify(s), u = sel, ev = E.moveUnit(s, u, x, y); if (!ev) return;
  if (!(await run(ev))) return; undo = ev.revealed || ev.some((e) => e.t === 'capture') ? null : snap; refresh();
}
async function strike(d) { const ev = E.attack(s, sel, d); if (!ev) return; undo = null; if (await run(ev)) refresh(); }
function doUndo() { if (!undo || !mine()) return; const id = sel?.id; s = JSON.parse(undo); undo = null; rescar(); sel = s.units.find((u) => u.id === id); store.set('save', s); refresh(); }
function after(ok) { if (ok) { undo = null; store.set('save', s); refresh(); } }
const doSupply = () => sel && mine() && after(E.supply(s, sel)), doReinforce = () => sel && mine() && after(E.reinforce(s, sel)), doMount = () => sel && mine() && after(E.toggleMount(sel));
function next() {
  const l = s.units.filter((u) => u.side === s.human && !u.moved && !u.attacked && !u.serviced); if (!l.length) { toast('Every unit has its orders'); return; }
  const u = l.find((q) => q.id > (sel?.id || 0)) || l[0]; select(u); look(u.x, u.y);
}
async function endTurn() {
  if (!mine()) return; const id = game; sel = null; undo = null; placing = null; const ev = E.endTurn(s); refresh(null);
  if (await run(ev)) await enemy(id);
}
async function enemy(id = game) {
  busy = true; drawTop(); toast(`${SIDES[s.side].name} turn`); await wait(500);
  for (const ev of aiTurn(s)) { if (id !== game) return; await play(ev, id); if (id !== game) return; sync(); drawTop(); if (s.result) break; }
  if (!s.result) await play(E.endTurn(s), id);
  if (id !== game) return; busy = false; store.set('save', s); refresh(null);
  if (s.result) finale(); else toast(`Turn ${s.turn}. Your orders?`);
}

// ---- dialogs
const dlg = $('dlg');
function open(...kids) { dlg.replaceChildren(...kids); if (!dlg.open) dlg.showModal(); dlg.scrollTop = 0; }
const row = (...b) => el('div', { className: 'row' }, ...b.map(([t, f, go]) => el('button', { textContent: t, className: go ? 'go' : '', onclick: () => { dlg.close(); f?.(); } })));
function briefing() { const sc = SCENARIOS[s.scn]; open(el('h2', { textContent: sc.title }), el('p', { textContent: sc.date }), el('p', { textContent: s.human === sc.attacker ? sc.brief : sc.briefDef }), row(['Take command', null, true], ['How to play', help])); }
function help() {
  const S = [['Orders', 'Select a unit. White hexes are where it can go and orange ones are what it can attack. Each unit moves once and attacks once, in either order. Towed guns do one or the other. Recon can move in several bounds.'],
    ['Before you attack', 'Hover over a target, or tap it, to see the expected losses. Artillery first, then infantry or sappers, is the usual way into a town. Pinned strength does not shoot back.'],
    ['Digging in', 'Units that stay put dig in deeper each turn, and every attack on them wears it down. Attacking a dug-in unit risks a rugged defence. Sappers ignore most of it.'],
    ['Cover', 'Artillery next to an attacked unit fires on the attacker first. Anti-tank guns do this against armour, anti-air guns and fighters against aircraft.'],
    ['Zones of control', 'Moving next to an enemy ends a ground move. Unseen enemies can ambush you, so scout first.'],
    ['Supply', 'Units that have not moved or attacked can resupply or take replacements. Enemies next door cut the amount. Aircraft must be beside an airstrip.'],
    ['Water and weather', 'Wading the shallows takes a whole turn and leaves a unit very exposed. Clouds halve air attacks, rain grounds aircraft and brings mud.'],
    ['Keys', 'N next unit, S resupply, R replacements, M trucks, U undo, E end turn, arrows to pan, plus and minus to zoom.']];
  open(el('h2', { textContent: 'How to play' }), ...S.flatMap(([a, b]) => [el('h3', { textContent: a }), el('p', { textContent: b })]), row(['Close', null, true]));
}
function menu() { open(el('h2', { textContent: SCENARIOS[s.scn].title }), row(['Resume', null, true], ['Briefing', briefing], ['How to play', help], [sound ? 'Sound off' : 'Sound on', () => { sound = !sound; }], ['Restart battle', () => start(s.scn, s.human, s.campaign)], ['Leave to title', titleScreen])); }
const shopBtn = (id, cost, fn) => { const t = TYPES[id]; return el('button', { disabled: cost > s.prestige[s.human], onclick: () => { dlg.close(); fn(); } }, icon(id, 46), el('span', {}, t.name, el('small', { textContent: `${CLASSES[t.cls].name}, ${cost} prestige` }))); };
function reserves() {
  if (!mine()) return;
  const full = s.units.filter((u) => u.side === s.human).length >= E.UNIT_LIMIT, g = el('div', { className: 'shop' });
  for (const id in TYPES) if (TYPES[id].side === s.human) { const b = shopBtn(id, TYPES[id].cost, () => { sel = null; placing = { id, spots: E.placesFor(s, s.human, id) }; refresh(null); placing.spots[0] ? (look(...placing.spots[0]), toast('Choose a yellow hex')) : (placing = null, toast('No safe town or airstrip to arrive at')); }); if (full) b.disabled = true; g.append(b); }
  open(el('h2', { textContent: 'Reserves' }), el('p', { textContent: `${s.prestige[s.human]} prestige to spend. New units arrive in or beside your towns, aircraft at airstrips, and can act next turn.${full ? ' You are at the unit limit.' : ''}` }), g, row(['Close']));
}
function upgradeDialog(u) { open(el('h2', { textContent: `Re-equip ${E.T(u).name}` }), el('p', { textContent: 'The crew keeps its experience. This uses the unit’s turn.' }), el('div', { className: 'shop' }, ...E.upgrades(s, u).map((o) => shopBtn(o.id, o.cost, () => after(E.upgrade(s, u, o.id))))), row(['Close'])); }
function finale() {
  const won = s.result.winner === s.human, i = CAMPAIGN.indexOf(s.scn), more = s.campaign && won && i < CAMPAIGN.length - 1; store.set('save', null);
  const best = s.units.filter((u) => u.side === s.human).sort((a, b) => b.kills - a.kills)[0], bonus = E.GRADE_BONUS[s.result.grade];
  open(el('h2', { textContent: `${s.result.grade} ${won ? 'victory' : 'defeat'}` }), el('p', { textContent: `It ended on turn ${s.turn}. You lost ${s.lost[s.human]} units and destroyed ${s.lost[other(s.human)]}.${best?.kills ? ` Your best unit was ${E.T(best).name}, with ${best.kills} destroyed.` : ''}` }),
    ...(more ? [el('p', { textContent: `Your surviving units march on with their experience, and you gain ${bonus} prestige.` })] : s.campaign && won ? [el('p', { textContent: 'The lagoons are crossed and the harbour is taken. The campaign is over.' })] : []),
    row(more ? ['Next battle', () => start(CAMPAIGN[i + 1], s.human, true, E.coreOf(s), bonus), true] : ['Fight it again', () => start(s.scn, s.human, s.campaign), true], ['Leave to title', titleScreen], ['Look at the map', null]));
}

// ---- starting
function begin(state) {
  game++; s = state; busy = false; sel = null; undo = null; placing = null; fx = []; $('title').hidden = true; $('game').hidden = false; ground = paintMap(s.scn); rescar();
  cam.z = Math.max(0.85, Math.min(1.1, cv.clientWidth / 1250)); size(); const f = s.units.find((u) => u.side === s.human); if (f) look(...E.unkey(SCENARIOS[s.scn].objectives[0]), true); refresh(null); if (f && cam.z > minZoom()) look(f.x, f.y);
  if (s.side !== s.human && !s.result) enemy();
}
let starter = null;
function start(scn, human, campaign = false, core = null, prestige = 0) {
  // The campaign army at the start of a battle is kept so that a restart is fair.
  if (core) starter = { scn, core, prestige }; else if (campaign && (starter ||= store.get('starter'))?.scn === scn) ({ core, prestige } = starter); else starter = null;
  store.set('starter', starter);
  begin(E.newGame({ scn, human, campaign, core, prestige, seed: (Math.random() * 2 ** 31) | 0 })); store.set('save', s); briefing();
}
function titleScreen() {
  game++; s = null; $('game').hidden = true; $('title').hidden = false; const save = store.get('save');
  $('startBtns').replaceChildren(...(save?.v === 1 ? [el('button', { className: 'go', textContent: `Continue, turn ${save.turn}`, onclick: () => begin(save) })] : []), el('button', { className: save ? '' : 'go', textContent: 'Start the campaign', onclick: () => start(CAMPAIGN[0], 'R', true) }), el('button', { textContent: 'How to play', onclick: help }));
}
$('battles').append(...CAMPAIGN.map((id) => el('button', { onclick: () => start(id, document.querySelector('[name=side]:checked').value) }, SCENARIOS[id].title, el('span', { textContent: SCENARIOS[id].date }))));

// ---- input
function click(px, py, touch) {
  if (busy || !s) return; const h = toHex(px, py); if (!h) return; const [x, y] = h, k = E.key(x, y);
  if (placing) { const p = placing; placing = null; if (p.spots.some((q) => q[0] === x && q[1] === y)) { const u = E.buy(s, s.human, p.id, x, y); if (u) { toast(`${E.T(u).name} has arrived`); store.set('save', s); } } refresh(null); return; }
  const here = tgts.filter((t) => t.x === x && t.y === y);
  if (sel && here.length) { const d = here.sort((a, b) => E.forecast(s, sel, b).dmg - E.forecast(s, sel, a).dmg)[0]; if (touch && aim !== d.id) showOdds(d, true); else strike(d); return; }
  if (sel && reach.has(k)) {
    const mate = s.units.find((u) => u.x === x && u.y === y && u.side === s.human); // a friend of the other kind may share the hex
    if (!mate) { go(x, y); return; }
  }
  const all = [...shown.values()].filter((u) => u.x === x && u.y === y).map((u) => s.units.find((q) => q.id === u.id)).filter(Boolean);
  if (!all.length) { select(null); return; }
  const i = all.findIndex((u) => u.id === sel?.id); select(all[(i + 1) % all.length]); clamp(); if (touch) look(x, y);
}
const ptr = new Map(); let drag = false, pinch = 0;
const pos = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); ptr.set(e.pointerId, pos(e)); if (ptr.size === 1) drag = false; pinch = 0; });
cv.addEventListener('pointermove', (e) => {
  const p = pos(e), q = ptr.get(e.pointerId);
  if (!q) { if (s && !busy && e.pointerType === 'mouse') { const h = toHex(...p), k = h && E.key(...h); if (k !== hover) { hover = k; dirty = true; const d = h && sel && tgts.filter((t) => t.x === h[0] && t.y === h[1]).sort((a, b) => E.forecast(s, sel, b).dmg - E.forecast(s, sel, a).dmg)[0]; if (d) showOdds(d); else hideOdds(); cv.style.cursor = d ? 'crosshair' : reach.has(k) ? 'pointer' : 'default'; } } return; }
  if (ptr.size === 2) { ptr.set(e.pointerId, p); const [a, b] = [...ptr.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pinch) zoomAt((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, d / pinch); pinch = d; drag = true; return; }
  if (drag || Math.hypot(p[0] - q[0], p[1] - q[1]) > 7) { drag = true; cam.x -= (p[0] - q[0]) / cam.z; cam.y -= (p[1] - q[1]) / cam.z; clamp(); hideOdds(); dirty = true; ptr.set(e.pointerId, p); }
});
cv.addEventListener('pointerup', (e) => { const was = ptr.delete(e.pointerId); if (was && !drag && !ptr.size) click(...pos(e), e.pointerType !== 'mouse'); });
cv.addEventListener('pointercancel', (e) => ptr.delete(e.pointerId));
cv.addEventListener('wheel', (e) => { e.preventDefault(); if (s) zoomAt(...pos(e), Math.exp(-e.deltaY * 0.0014)); }, { passive: false });
addEventListener('keydown', (e) => {
  if (!s || dlg.open || e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(), pan = { arrowleft: [-70, 0], arrowright: [70, 0], arrowup: [0, -70], arrowdown: [0, 70] }[k];
  if (pan) { cam.x += pan[0]; cam.y += pan[1]; clamp(); hideOdds(); dirty = true; e.preventDefault(); } else if (k === '+' || k === '=') zoomAt(cv.clientWidth / 2, cv.clientHeight / 2, 1.2); else if (k === '-') zoomAt(cv.clientWidth / 2, cv.clientHeight / 2, 1 / 1.2);
  else if (mine()) { ({ n: next, s: doSupply, r: doReinforce, m: doMount, u: doUndo, e: endTurn, escape: () => select(null) })[k]?.(); }
});
addEventListener('resize', () => { if (s) { size(); hideOdds(); } });
$('endBtn').onclick = endTurn; $('menuBtn').onclick = menu; $('reserveBtn').onclick = reserves;

// ---- title picture: a column on the causeway at dawn
{
  const post = Array.from({ length: 22 }, (_, i) => `<path d="M${i * 58} ${497 - i * 2.2}v-52" stroke="#0c2c35" stroke-width="4"/>`).join('');
  const truck = (x, y, k) => `<g transform="translate(${x} ${y}) scale(${k})" fill="#0c2c35"><path d="M0 0V-34Q32-46 64-34V-8H70V-28H88L98-14V0Z"/><circle cx="18" cy="2" r="9"/><circle cx="48" cy="2" r="9"/><circle cx="84" cy="2" r="9"/></g>`;
  const tank = (x, y, k) => `<g transform="translate(${x} ${y}) scale(${k})" fill="#0c2c35"><path d="M0-6 12-24H104L122-10 108 8H14Z"/><path d="M34-24 44-44H78L88-24Z"/><path d="M80-39h62v6H82z"/><path d="M14-6h94" stroke="#2f7d8a" stroke-width="3"/></g>`;
  $('scene').innerHTML = `<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0cd"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3b978"/><stop offset=".3" stop-color="#4d98a0"/><stop offset="1" stop-color="#17404b"/></linearGradient></defs>
  <path fill="url(#sky)" d="M0 0h1200v400H0z"/><circle cx="880" cy="352" r="74" fill="#fff0c4"/><path d="M0 380Q180 340 380 368T760 356 1200 372V420H0Z" fill="#7fae9f"/><path d="M0 396Q300 372 620 392T1200 386V430H0Z" fill="#3f7d7c"/><path d="M0 408h1200v292H0z" fill="url(#sea)"/>
  <g fill="#fff0c4" opacity=".75"><path d="M790 424h180v5H790zM820 440h130v5H820zM770 458h190v5H770zM846 476h80v5h-80z"/></g>${post}<path d="M0 500 1200 448V478L0 548Z" fill="#c9b27c"/><path d="M0 516 1200 460V482L0 562Z" fill="#7a6a47"/>
  ${tank(960, 456, 0.9)}${truck(800, 466, 0.85)}${truck(668, 472, 0.9)}${tank(500, 480, 1)}
  <g stroke="#0c2c35" stroke-width="5" stroke-linecap="round" fill="none">${Array.from({ length: 34 }, (_, i) => `<path d="M${700 + i * 16} 720Q${702 + i * 16} ${640 - (i * 37 % 60)} ${712 + i * 16 + (i % 3) * 6} ${600 - (i * 53 % 80)}"/>`).join('')}</g>`;
}
titleScreen(); requestAnimationFrame(frame);
document.fonts?.ready.then(() => { if (s) { ground = paintMap(s.scn); dirty = true; } });
