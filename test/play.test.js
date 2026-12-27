// Which unit a click means, and when the unit panel is open. The stage is a stand-in: only the session's own choices are tested.
import test from 'node:test';
import assert from 'node:assert/strict';
import { Session } from '../lib/play/session.js';
import { swipe, touchpad } from '../lib/play/input.js';
import * as E from '../lib/game/engine.js';

function setUp() {
  let at = [0, 0]; const nop = () => {}, stage = { w: 1280, h: 760, land: { uGrid: { value: 0 }, show: nop }, flags: { set: nop }, sync: nop, look: nop, pick: () => at, hexSpot: () => [0, 0] };
  const p = new Session(stage); p.title = false; p.s = E.newGame({ scn: 'prokhorovka', human: 'A' }); p.refresh(null);
  p.unglance(); const s = p.s, own = s.units.filter((u) => u.side === 'A'), tank = own.find((u) => !E.isAir(u) && E.canMove(u)), plane = own.find((u) => E.isAir(u)) || Object.assign({}, tank, { id: 9999, type: 'r_yak' });
  if (!s.units.includes(plane)) s.units.push(plane); plane.x = tank.x; plane.y = tank.y; p.refresh(null);
  return { p, s, tank, plane, to: (x, y) => { at = [x, y]; } };
}

test('the air and ground button decides which of two units in a hex a click takes', () => {
  const { p, tank, plane, to } = setUp(); assert.ok(E.isAir(plane)); to(tank.x, tank.y);
  p.click(0, 0); assert.equal(p.sel, tank); p.click(0, 0); assert.equal(p.sel, tank);
  p.swapLayer(); p.click(0, 0); assert.equal(p.sel, plane); p.swapLayer(); p.click(0, 0); assert.equal(p.sel, tank);
  clearTimeout(p.tt);
});
test('a plain click only selects, a right click opens the panel, the next click closes it', () => {
  const { p, tank, to } = setUp(); to(tank.x, tank.y);
  p.click(0, 0); assert.ok(!p.panel); p.inspect(0, 0); assert.ok(p.panel); assert.equal(p.info, tank); p.click(0, 0); assert.ok(!p.panel); assert.equal(p.sel, tank);
});
test('the panel of an enemy keeps your own unit selected', () => {
  const { p, s, tank, to } = setUp(); to(tank.x, tank.y); p.click(0, 0);
  const foe = s.units.find((u) => u.side === 'G' && E.canSee(s, 'A', u, p.vis)); assert.ok(foe); to(foe.x, foe.y); p.inspect(0, 0);
  assert.equal(p.info, foe); assert.equal(p.sel, tank); assert.ok(p.panel); p.inspect(0, 0); assert.ok(!p.panel); assert.equal(p.info, tank);
});
test('on a touch screen a second tap opens the panel', () => {
  const { p, tank, to } = setUp(); to(tank.x, tank.y); p.click(0, 0, true); assert.ok(!p.panel); p.click(0, 0, true); assert.ok(p.panel);
});
test('objectives start hidden', () => { const { p } = setUp(); assert.equal(p.goals, false); p.showGoals(); assert.equal(p.goals, true); });
test('placing the troops: one click picks a unit up, the next puts it down, and nothing else can be ordered', () => {
  const { p, to } = setUp(), s = p.s = E.newGame({ scn: 'prokhorovka', human: 'A', deploy: true }); p.stage.pieces = { views: new Map() }; p.refresh(null); assert.ok(p.deploying && !p.mine);
  const [a, b] = s.units.filter((u) => u.side === 'A' && E.posts(s, u).length), was = [b.x, b.y]; to(a.x, a.y); p.click(0, 0); assert.equal(p.sel, a); assert.equal(p.tgts.length, 0); to(b.x, b.y); p.click(0, 0); assert.deepEqual([a.x, a.y], was); assert.equal(p.sel, null);
});
test('a click adds a unit to the group or leaves it out, and selecting ends the group', () => {
  const { p, s, tank, to } = setUp(), far = s.units.find((u) => u.side === 'A' && !E.isAir(u) && u.name !== tank.name); p.select(tank); p.toggleGroup(); assert.ok(p.group.includes(tank)); const n = p.group.length;
  to(far.x, far.y); p.click(0, 0); assert.equal(p.group.length, n + 1); p.click(0, 0); assert.equal(p.group.length, n); p.select(far); assert.equal(p.group, null); clearTimeout(p.tt);
});
test('the turn begins where the player last looked, or at the nearest own unit', () => {
  const { p, s } = setUp(), seen = []; p.stage.look = (...a) => seen.push(a); const u = s.units.find((q) => q.side === 'A' && !E.isAir(q)), x = u.x * 10, z = u.y * 8.66;
  p.spot = { x, z, d: 90 }; p.home(); assert.deepEqual(p.stage.to, { x, z, d: 90 }); assert.equal(seen.length, 0); p.spot = { x: -900, z: -900, d: 90 }; p.home(); assert.equal(seen.length, 1); assert.ok(s.units.some((q) => q.side === 'A' && q.x === seen[0][0] && q.y === seen[0][1]));
});
test('a touchpad is told apart from a mouse wheel', () => {
  const w = (deltaX, deltaY, wheelDeltaX, wheelDeltaY, deltaMode = 0) => ({ deltaX, deltaY, wheelDeltaX, wheelDeltaY, deltaMode });
  assert.ok(!touchpad(w(0, 100, 0, -120)), 'a notch on Windows'); assert.ok(!touchpad(w(0, 3, 0, -120, 1)), 'lines in Firefox'); assert.ok(!touchpad(w(0, 4.000244140625, 0, -12)), 'a slow wheel on a Mac');
  assert.ok(touchpad(w(0, 4, 0, -12))); assert.ok(touchpad(w(-7, 1, 21, -3)));
  assert.deepEqual(swipe(-10, 3).map((n) => n + 0), [10, 0]); assert.deepEqual(swipe(2, 9).map((n) => n + 0), [0, -9]); assert.deepEqual(swipe(6, 6), [-6, -6]);
});

const rest = () => new Promise((ok) => setTimeout(ok, 400));
test('a click on an aircraft takes it, whatever hex is behind it and whatever the air and ground button says', () => {
  const { p, tank, plane, to } = setUp(); let on = null; p.stage.planeAt = () => on; p.select(tank); const [far] = [...p.reach.keys()].map(E.unkey); to(...far);
  on = plane.id; assert.equal(p.point(0, 0), 'pointer'); assert.equal(p.over, plane); p.click(0, 0); assert.equal(p.sel, plane); on = null; to(tank.x, tank.y); p.click(0, 0); assert.equal(p.sel, tank); p.unglance();
});
test('an enemy aircraft that cannot be attacked does not stand in the way of a move', () => {
  const { p, s, tank, to } = setUp(), foe = s.units.find((u) => u.side === 'G' && E.isAir(u)); assert.ok(foe); p.stage.planeAt = () => foe.id; p.select(tank); p.tgts = []; const far = [...p.reach.keys()].map(E.unkey).find(([x, y]) => !p.at(x, y)); to(...far);
  let went = null; p.go = (...h) => { went = h; }; p.click(0, 0); assert.deepEqual(went, far); to(0, 0); p.reach = new Map(); p.inspect(0, 0); assert.equal(p.info, foe); assert.ok(p.panel);
});
test('the details of a unit show while the mouse rests on it, and go with a click, a move of the view or another hex', async () => {
  const { p, s, tank, plane, to } = setUp(); s.units.splice(s.units.indexOf(plane), 1); p.refresh(null); const none = [...Array(20).keys()].map((x) => [x, 0]).find(([x, y]) => !p.at(x, y));
  to(tank.x, tank.y); p.point(0, 0); assert.equal(p.glance, null); await rest(); assert.equal(p.glance, tank); assert.ok(!p.panel); assert.equal(p.sel, null);
  to(...none); p.point(0, 0); assert.equal(p.glance, null); to(tank.x, tank.y); p.point(0, 0); await rest(); p.click(0, 0); assert.equal(p.glance, null); assert.equal(p.sel, tank);
  p.leave(); p.point(0, 0); await rest(); assert.equal(p.glance, tank); p.moved(); assert.equal(p.glance, null); p.leave(); p.point(0, 0); p.leave(); await rest(); assert.equal(p.glance, null);
});
test('a target shows the forecast and not its details', async () => {
  const { p, s, to } = setUp(), a = s.units.find((u) => u.side === 'A' && E.targets(s, u).some((d) => !E.isAir(d))); assert.ok(a); p.select(a); const d = p.tgts.find((q) => !E.isAir(q)); to(d.x, d.y); assert.equal(p.point(0, 0), 'crosshair'); assert.ok(p.aim); await rest(); assert.equal(p.glance, null);
});
