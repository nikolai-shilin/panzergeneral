import { useEffect, useRef, useState } from 'react';
import { SCENARIOS } from '../lib/game/data';
import { BOARD } from '../lib/three/land';
import { sheet, situation } from '../lib/play/staffmap';
import { ICONS } from '../lib/play/symbols';

// The staff map of the whole battlefield, small in the corner or large in its own window. Tap it to go there.
export default function Minimap({ play, onGo }) {
  const cv = useRef(null), { s } = play, scn = s.scn, big = !!onGo, [km, setKm] = useState(0);
  useEffect(() => {
    const c = cv.current, g = c.getContext('2d'); let last = '', stop = false;
    const draw = () => {
      const st = play.stage, b = play.s, L = st.land?.L; if (stop || !b || !st.scene || L?.scn !== b.scn) return; const v = st.view, sig = [v.x, v.z, v.d, v.yaw, v.tilt, play.v].map((n) => n.toFixed(1)).join(); if (sig === last) return; last = sig;
      const W = c.width, H = c.height, s = ((L.sheets ||= {})[W] ||= sheet(L, b.scn, W, H)); g.drawImage(s.c, 0, 0); situation(g, play, W, H, big); if (big) setKm(s.every);
    };
    draw(); const t = setInterval(draw, 200); return () => { stop = true; clearInterval(t); };
  }, [play, scn, big]);
  const go = (e) => { const r = cv.current.getBoundingClientRect(), v = play.stage.view; play.stage.to = null; v.x = (e.clientX - r.left) / r.width * BOARD[0]; v.z = (e.clientY - r.top) / r.height * BOARD[1]; play.moved(); onGo?.(); };
  const w = big ? 1600 : 760, sc = SCENARIOS[scn], h = Math.round(w * ((sc.map.length - 1) * 0.866 + 1.1547) / (sc.map[0].length + 0.5));
  // open the large map on what the camera looks at
  useEffect(() => { const p = cv.current.parentElement; if (big) requestAnimationFrame(() => { const v = play.stage.view; p.scrollLeft = v.x / BOARD[0] * p.scrollWidth - p.clientWidth / 2; p.scrollTop = v.z / BOARD[1] * p.scrollHeight - p.clientHeight / 2; }); }, [play, big]);
  const map = <canvas ref={cv} className="minimap" width={w} height={h} role="img" aria-label="Map of the whole battlefield. Tap to go to a place." onPointerDown={(e) => { if (!onGo) go(e); }} onPointerMove={(e) => { if (!onGo && e.buttons) go(e); }} onClick={(e) => { if (onGo) go(e); }} />;
  return big ? <><div className="mapscroll">{map}</div><MapKey km={km} /></> : map;
}
const MapKey = ({ km }) => <ul className="mapkey"><li><i className="own" />Your side</li><li><i className="foe" />Enemy, as far as known</li><li><svg viewBox="0 0 30 12"><path d="M1 3h28M5 3 3 10M11 3 9 10M17 3l-2 7M23 3l-2 7M29 3l-2 7" /></svg>Front line</li><li><svg viewBox="0 0 30 12"><path d="M1 8 20 7V11L29 6 20 1V5L1 4z" /></svg>Attack, this turn or last</li><li><svg viewBox="0 0 30 12"><ellipse cx="15" cy="6" rx="9" ry="5" /></svg>Objective</li><li><svg viewBox="0 0 30 24"><circle cx="15" cy="12" r="11" style={{ fill: '#f3efe2', stroke: '#1f4e8c', strokeWidth: 2 }} /><g transform="translate(6.5 3.5) scale(.7)" dangerouslySetInnerHTML={{ __html: ICONS.plane.replace(/<path /, '<path style="fill:#1f4e8c;stroke:none" ') }} /></svg>Airfield</li><li><svg viewBox="0 0 30 12"><path d="M1 1h28M8 0v12M22 0v12" /></svg>Grid, {km} km</li></ul>;
