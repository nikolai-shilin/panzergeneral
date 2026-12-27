import { useEffect, useRef } from 'react';
import { SCENARIOS } from '../lib/game/data';
import { overlay, sizeOf } from '../lib/play/preview';

// The staff map of a battle that is not loaded yet, as the chosen side sees it on the first turn
export function Preview({ scn, side }) {
  const cv = useRef(null), w = 900, h = Math.round(w * sizeOf(scn));
  useEffect(() => { let gone = false; const i = new Image(), g = cv.current.getContext('2d'); g.fillStyle = '#e7e1cd'; g.fillRect(0, 0, w, h); i.onload = () => { if (gone) return; g.drawImage(i, 0, 0, w, h); overlay(g, scn, side, w, h, true); }; i.src = `./sheets/${scn}.webp`; return () => { gone = true; }; }, [scn, side, h]);
  return <canvas ref={cv} width={w} height={h} role="img" aria-label={`Map of the battle: ${SCENARIOS[scn].title}`} />;
}
