// The staff map of a battle for the menu, before anything is loaded: a printed sheet from public/sheets (tools/art/sheets.mjs) with the
// first situation drawn over it, as the chosen side would see it.
import { SCENARIOS } from '../game/data.js';
import { STRIPS } from '../game/strips.js';
import * as E from '../game/engine.js';
import { BOARD, GRID, extent, hexAt, setBoard } from '../three/land.js';
import { sheet, situation } from './staffmap.js';

export const sizeOf = (scn) => { const { map } = SCENARIOS[scn], [w, h] = extent(map[0].length, map.length); return h / w; }; // height by width
export function overlay(g, scn, human, W, H, big, strips = STRIPS[scn] || []) {
  const sc = SCENARIOS[scn], m = E.getMap(scn), was = [...GRID]; setBoard(sc.map[0].length, sc.map.length); // drawing reads the size of the battle on show, so that is put back at the end
  try {
    const wet = (x, z) => { const h = hexAt(x, z), t = h && m.t(...h); return t === 'w' || t === 's'; }, L = { sea: sc.sea, ground: (x, z) => (wet(x, z) ? -1 : 1) };
    situation(g, { stage: { land: { L, fields: strips.map(([x, z, side]) => ({ x, z, side })) }, w: 0, h: 0, hit: () => null }, s: E.newGame({ scn, human }), arrows: [], vis: null }, W, H, big);
  } finally { setBoard(...was); }
}
// for tools/art/sheets.mjs: the printed sheet of the battle on show, a small finished map for the lists, and where the airfields are
export function press(stage, large, small) {
  const { L } = stage.land, scn = L.scn, strips = stage.land.fields.filter((f) => f.side).map((f) => [Math.round(f.x * 10) / 10, Math.round(f.z * 10) / 10, f.side]), size = (w) => [w, Math.round(w * BOARD[1] / BOARD[0])];
  const plain = sheet(L, scn, ...size(large)).c, c = sheet(L, scn, ...size(small * 2)).c, out = document.createElement('canvas'); overlay(c.getContext('2d'), scn, SCENARIOS[scn].attacker, c.width, c.height, false, strips); [out.width, out.height] = size(small); const g = out.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(c, 0, 0, out.width, out.height);
  return { plain: plain.toDataURL('image/webp', 0.76), small: out.toDataURL('image/webp', 0.76), strips };
}
