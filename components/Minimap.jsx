import { useEffect, useRef } from 'react';
import { SCENARIOS, nationOf } from '../lib/game/data';
import * as E from '../lib/game/engine';
import { center, BOARD } from '../lib/three/land';

const MARGIN = 30; // world units of land round the board in the picture (tools/terrain/build.py)
// The whole battlefield from above. Tap it to go there.
export default function Minimap({ play, onGo }) {
  const cv = useRef(null), pic = useRef(null), { s } = play, scn = s.scn;
  useEffect(() => {
    const c = cv.current, g = c.getContext('2d'), k = c.width / BOARD[0]; let last = '', stop = false;
    if (pic.current?.scn !== scn) { const im = new Image(); im.scn = scn; im.onload = () => { last = ''; }; im.src = `./terrain/${scn}-near.jpg`; pic.current = im; }
    const draw = () => {
      const st = play.stage, b = play.s; if (stop || !b || !st.scene) return; const v = st.view, sig = [v.x, v.z, v.d, v.yaw, v.tilt, play.v, pic.current.complete].map((n) => (typeof n === 'number' ? n.toFixed(1) : n)).join(); if (sig === last) return; last = sig;
      const W = c.width, H = c.height, im = pic.current, sc = SCENARIOS[scn]; g.fillStyle = '#3f4347'; g.fillRect(0, 0, W, H);
      if (im.complete && im.naturalWidth) { const q = im.naturalWidth / (BOARD[0] + 2 * MARGIN); g.drawImage(im, MARGIN * q, MARGIN * q, BOARD[0] * q, BOARD[1] * q, 0, 0, W, H); g.fillStyle = sc.snow ? '#2030401a' : '#10180f55'; g.fillRect(0, 0, W, H); }
      const at = (x, y) => center(x, y).map((n) => n * k), ink = { A: nationOf(scn, 'A').color, G: '#9fb4c8' };
      for (const o of sc.objectives) { const [x, y] = at(...E.unkey(o)); g.fillStyle = ink[b.owner[o]]; g.strokeStyle = '#fff6d8'; g.lineWidth = W / 130; g.beginPath(); g.moveTo(x, y - W / 32); g.lineTo(x + W / 32, y); g.lineTo(x, y + W / 32); g.lineTo(x - W / 32, y); g.closePath(); g.fill(); g.stroke(); }
      const vis = play.vis || E.visibleHexes(b, b.human); for (const u of b.units) { if (!E.canSee(b, b.human, u, vis)) continue; const [x, y] = at(u.x, u.y), r = W / 78; g.fillStyle = ink[u.side]; g.strokeStyle = '#0c0f0d'; g.lineWidth = W / 300; g.beginPath(); if (E.isAir(u)) g.arc(x, y, r, 0, 7); else g.rect(x - r, y - r * 0.8, r * 2, r * 1.6); g.fill(); g.stroke(); }
      const P = [[0, 0], [st.w, 0], [st.w, st.h], [0, st.h]].map(([a, d]) => st.hit(a, d)); if (P.every(Boolean)) { g.strokeStyle = '#ffd58f'; g.lineWidth = W / 180; g.beginPath(); P.forEach(([x, z], i) => g[i ? 'lineTo' : 'moveTo'](x * k, z * k)); g.closePath(); g.stroke(); }
    };
    draw(); const t = setInterval(draw, 200); return () => { stop = true; clearInterval(t); };
  }, [play, scn]);
  const go = (e) => { const r = cv.current.getBoundingClientRect(), v = play.stage.view; play.stage.to = null; v.x = (e.clientX - r.left) / r.width * BOARD[0]; v.z = (e.clientY - r.top) / r.height * BOARD[1]; play.moved(); onGo?.(); };
  const w = 640, sc = SCENARIOS[scn], h = Math.round(w * ((sc.map.length - 1) * 0.866 + 1.1547) / (sc.map[0].length + 0.5));
  return <canvas ref={cv} className="minimap" width={w} height={h} role="img" aria-label="Map of the whole battlefield. Tap to go to a place." onPointerDown={(e) => { if (!onGo) go(e); }} onPointerMove={(e) => { if (!onGo && e.buttons) go(e); }} onClick={(e) => { if (onGo) go(e); }} />;
}
