// Which unit a click means, and when the unit panel is open. The stage is a stand-in: only the session's own choices are tested.
import test from 'node:test';
import assert from 'node:assert/strict';
import { Session } from '../lib/play/session.js';
import { swipe, touchpad } from '../lib/play/input.js';
import * as E from '../lib/game/engine.js';

function setUp() {
  let at = [0, 0]; const nop = () => {}, stage = { w: 1280, h: 760, land: { uGrid: { value: 0 }, show: nop }, flags: { set: nop }, sync: nop, look: nop, pick: () => at, hexSpot: () => [0, 0] };
  const p = new Session(stage); p.title = false; p.s = E.newGame({ scn: 'prokhorovka', human: 'A' }); p.refresh(null);
  const s = p.s, own = s.units.filter((u) => u.side === 'A'), tank = own.find((u) => !E.isAir(u) && E.canMove(u)), plane = own.find((u) => E.isAir(u)) || Object.assign({}, tank, { id: 9999, type: 'r_yak' });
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

test('a touchpad is told apart from a mouse wheel', () => {
  const w = (deltaX, deltaY, wheelDeltaX, wheelDeltaY, deltaMode = 0) => ({ deltaX, deltaY, wheelDeltaX, wheelDeltaY, deltaMode });
  assert.ok(!touchpad(w(0, 100, 0, -120)), 'a notch on Windows'); assert.ok(!touchpad(w(0, 3, 0, -120, 1)), 'lines in Firefox'); assert.ok(!touchpad(w(0, 4.000244140625, 0, -12)), 'a slow wheel on a Mac');
  assert.ok(touchpad(w(0, 4, 0, -12))); assert.ok(touchpad(w(-7, 1, 21, -3)));
  assert.deepEqual(swipe(-10, 3).map((n) => n + 0), [10, 0]); assert.deepEqual(swipe(2, 9).map((n) => n + 0), [0, -9]); assert.deepEqual(swipe(6, 6), [-6, -6]);
});
