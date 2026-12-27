// Mouse, touch and keys over the map. One finger or the left button drags the ground; two fingers zoom and turn. The right button turns the view when dragged and
// opens the unit panel when clicked, and so does a finger that stays down.
export function attach(cv, play) {
  const st = play.stage, ptr = new Map(), off = []; let drag = false, two = null, turning = false, held = 0; const HOLD = 450; const letGo = () => { clearTimeout(held); held = 0; };
  const on = (t, e, f, o) => { t.addEventListener(e, f, o); off.push(() => t.removeEventListener(e, f, o)); }, pos = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  on(cv, 'pointerdown', (e) => { if (play.title) return; cv.setPointerCapture(e.pointerId); ptr.set(e.pointerId, pos(e)); if (ptr.size === 1) drag = false; turning = e.button === 2 || e.button === 1 || e.altKey || e.ctrlKey; two = null; letGo();
    if (ptr.size === 1 && e.pointerType !== 'mouse') { const p = pos(e); held = setTimeout(() => { if (!drag && ptr.size === 1) { drag = true; play.inspect(...p); } }, HOLD); } });
  on(cv, 'pointermove', (e) => {
    const p = pos(e), q = ptr.get(e.pointerId); if (!q) { if (e.pointerType === 'mouse') cv.style.cursor = play.point(...p); return; }
    if (ptr.size === 2) { letGo(); ptr.set(e.pointerId, p); const [a, b] = [...ptr.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), w = Math.atan2(b[1] - a[1], b[0] - a[0]), mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; if (two) { st.zoom(mx, my, two.d / d); let t = w - two.w; if (Math.abs(t) > 3) t = 0; st.turn(t / 0.006, (my - two.my) * 0.5); } two = { d, w, my }; drag = true; play.moved(); return; }
    if (drag || Math.hypot(p[0] - q[0], p[1] - q[1]) > 7) { letGo(); drag = true; if (turning) st.turn(p[0] - q[0], p[1] - q[1]); else st.pan(...q, ...p); ptr.set(e.pointerId, p); play.moved(); }
  });
  on(cv, 'pointerup', (e) => { const was = ptr.delete(e.pointerId); letGo(); if (was && !drag && !ptr.size) { if (!turning) play.click(...pos(e), e.pointerType !== 'mouse'); else if (e.button !== 1) play.inspect(...pos(e)); } two = null; });
  on(cv, 'pointercancel', (e) => { letGo(); ptr.delete(e.pointerId); two = null; }); on(cv, 'contextmenu', (e) => e.preventDefault());
  on(cv, 'wheel', (e) => { e.preventDefault(); if (play.title || !st.scene) return; st.zoom(...pos(e), Math.exp(Math.max(-60, Math.min(60, e.deltaY)) * 0.0022)); play.moved(); }, { passive: false });
  on(window, 'keydown', (e) => {
    if (play.title || !play.s || play.dialog || e.ctrlKey || e.metaKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return; const k = e.key.toLowerCase();
    const f = { arrowleft: () => st.nudge(-1, 0), arrowright: () => st.nudge(1, 0), arrowup: () => st.nudge(0, -1), arrowdown: () => st.nudge(0, 1), '+': () => st.zoom(st.w / 2, st.h / 2, 0.85), '=': () => st.zoom(st.w / 2, st.h / 2, 0.85), '-': () => st.zoom(st.w / 2, st.h / 2, 1.18), q: () => st.turn(-30, 0), w: () => st.turn(30, 0), n: () => play.next(), f: () => play.toggleGroup(), x: () => play.skipTurn(), s: () => play.resupply(), r: () => play.reinforce(), m: () => play.mount(), u: () => play.takeBack(), e: () => play.endTurn(), i: () => play.info && !play.busy && play.details(play.info), a: () => play.swapLayer(), o: () => play.showGoals(), v: () => play.show('map'), b: () => play.mine && play.show('reserves'), l: () => play.canLearn && play.show('skill'), g: () => play.toggle('grid'), k: () => play.show('keys'), '?': () => play.show('keys'),
      escape: () => { if (play.panel) play.details(null); else if (play.group) play.toggleGroup(); else if (play.deploying && play.sel) play.select(null); else if (play.sel && play.mine) play.select(null); else play.show('menu'); } }[k];
    if (f) { e.preventDefault(); f(); play.moved(); }
  });
  return () => off.forEach((f) => f());
}
