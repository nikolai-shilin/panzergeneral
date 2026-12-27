// On 27 December 2026 most maps got a new size. A battle saved before that is carried over: everything on the old map moves by so many
// columns and rows (tools/terrain/areas.json holds the new frame), and what lies beyond the new edge comes to the nearest free hex.
import { SCENARIOS, TYPES, skyAt } from './data.js';

const MOVED = {
  birhakeim: [0, -2], alamhalfa: [1, 0], alamein: [4, 2], thala: [0, 0], tebaga: [-4, 0], longstop: [-1, -2], clervaux: [1, 0], echternach: [-4, 0],
  lagleize: [0, 0], celles: [0, 0], houffalize: [2, 0], poznan: [2, 2], konigsberg: [3, 2], seelow: [3, 2], halbe: [2, 2], berlin: [6, 4],
  kvam: [-3, 0], narvik: [0, 0], hannut: [-2, 0], stonne: [-4, -4], arras: [0, 0], abbeville: [-2, 0], vevi: [-2, 0], maleme: [-1, 0],
  nijmegen: [-2, 0], oosterbeek: [-6, 0], overloon: [-2, 0], goch: [2, 2], hochwald: [2, 0], hamminkeln: [2, 0], debrecen: [4, 2], szekesfehervar: [1, 0],
  budapest: [1, 2], hron: [3, 2], balaton: [2, 0], vienna: [1, 2], primosole: [-2, 0], salerno: [2, 0], termoli: [-2, 0], ortona: [0, 0],
  aprilia: [3, 2], coriano: [5, 2], argenta: [0, 0], cherkasskoye: [2, 2], ponyri: [4, 2], prokhorovka: [3, 2], belgorod: [1, 0], kharkov: [2, 2],
  kyiv: [2, 0], brusilov: [3, 2], korsun: [4, 4], lafiere: [-1, -2], carentan: [-6, -4], roncey: [-2, 0], chambois: [1, 0], mokra: [-1, 0],
  jordanow: [-1, 0], piotrkow: [0, 0], bzura: [1, 0], lwow: [-8, -4], tomaszow: [-1, -2], warsaw: [2, 2], kock: [0, -2], dubno: [5, 2],
  yelnya: [5, 2], mtsensk: [-6, 0], voronezh: [4, 2], kalach: [4, 2], stalingrad: [8, 4], tatsinskaya: [-5, 0], kharkov43: [3, 2],
};
const HEX = 10, ROW = HEX * Math.sqrt(3) / 2;
export function carry(s) {
  if (s && !s.sky) s.sky = skyAt(s.scn, s.turn).sky; // until 27 December 2026 the rules did not know snow and fog, and a battle saved on such a turn has no weather
  const by = MOVED[s?.scn]; if (!by || s.moved) return s; const [dx, dy] = by, map = SCENARIOS[s.scn].map, H = map.length, W = map[0].length, taken = new Set();
  for (const u of s.units) {
    const x0 = u.x + dx, y0 = u.y + dy, mc = TYPES[u.type].mc; let best = null;
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
      const t = map[y][x], d = Math.abs(x - x0) + Math.abs(y - y0); if ((best && d >= best.d) || taken.has(`${x},${y},${mc === 'air'}`)) continue;
      if (mc !== 'air' && (mc === 'sea' ? !'ws'.includes(t) : t === 'w' || (d && 'smr'.includes(t)))) continue; best = { x, y, d };
    }
    if (best) { u.x = best.x; u.y = best.y; } taken.add(`${u.x},${u.y},${mc === 'air'}`);
  }
  const { owned } = SCENARIOS[s.scn], owner = {}; for (const side of ['A', 'G']) for (const k of owned[side]) owner[k] = side;
  for (const [k, side] of Object.entries(s.owner)) { const [x, y] = k.split(',').map(Number), to = `${x + dx},${y + dy}`; if (map[y + dy]?.[x + dx]) owner[to] = side; }
  s.owner = owner; for (const m of s.marks || []) { m.x += dx * HEX; m.z += dy * ROW; if (m.x2 != null) { m.x2 += dx * HEX; m.z2 += dy * ROW; } }
  s.moved = true; return s;
}
