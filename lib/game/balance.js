// Evens out the battles, found by letting the computer play both sides (docs/design.md, "Balance"). The orders of battle in battles/ stay as
// the record has them. The first number helps the attacker when above 0 and the defender when below: supply, income and experience.
// The second number adds or takes away turns. A battle that is not named here needs no help.
export const BALANCE = {
  alamein: [0.4, 0], alamhalfa: [0.75, 0], aprilia: [-0.625, 0], arras: [0.88, 0], balaton: [-1, 0], bastogne: [-0.562, 0],
  belgorod: [-0.375, 0], berlin: [-0.75, 0], bobruisk: [-0.75, 0], brusilov: [-0.875, 0], budapest: [0.5, 0], carentan: [0.75, 0],
  cassino: [-0.5, 0], celles: [-0.25, 0], chambois: [0.5, 0], cherbourg: [-0.4, 0], cherkasskoye: [0.5, 0], clervaux: [-0.8, -2],
  coriano: [0.25, 0], dubno: [-0.188, 0], goch: [1, 4], hamminkeln: [-1, -2], hannut: [-0.5, 0], houffalize: [-1, -4],
  istra: [-0.375, 0], kalach: [-0.25, 0], kharkov: [0.5, 0], knightsbridge: [-0.875, 0], kock: [-0.438, 0], krinkelt: [0.25, 0],
  kyiv: [0.688, 0], lafiere: [-0.125, 0], mlawa: [-1, -4], mokra: [-1, 0], mortain: [0.375, 0], mtsensk: [0.38, 0],
  nijmegen: [-0.25, 0], oosterbeek: [-0.25, 0], ortona: [-0.25, 0], piotrkow: [-0.299, 0], ponyri: [-0.625, 0], poznan: [-1, 0],
  prokhorovka: [0.75, 0], raseiniai: [0.25, 0], saintlo: [-1, -4], saintvith: [-0.25, 0], salerno: [0.65, 2], stalingrad: [1, 0],
  stonne: [0.875, 3], studzianki: [0.5, 0], tatsinskaya: [-1, -3], tebaga: [-0.5, 0], thala: [1, 0], thermopylae: [0.25, 0],
  tomaszow: [0.375, 0], vienna: [-1, -3], voronezh: [0.75, 0], warsaw: [0.5, 0], yelnya: [-0.5, 0], bzura: [0.08, 0],
  kharkov43: [-0.08, 0], primosole: [-0.1, 0], sedan: [-0.2, 0], smolensk: [-0.1, 0], verkhnekumsky: [0.15, 0], vevi: [-0.15, 0],
  jordanow: [-1, -2], lwow: [-0.405, 0], abbeville: [-0.75, 0], rostov: [0.25, 0], borodino: [0.3, 0], longstop: [-0.75, 0],
  abganerovo: [0.281, 0], kotluban: [-0.688, 0], bukrin: [0.12, 0], termoli: [-0.6, 0], argenta: [-1, -1], roncey: [-1, -3],
  brest: [-0.32, 0], woensdrecht: [0.25, 0], hochwald: [0.875, 0], lagleize: [-0.75, 0], hron: [-0.62, 0], narvik: [0.6, 3],
  birhakeim: [-1, -5], konigsberg: [-1, -4],
};

const shift = (exp, q) => Math.max(0, Math.round((exp + q * 50) / 10) * 10);
export function balance(id, b) {
  const [p, more] = BALANCE[id] || [0, 0]; if (!p && !more) return b;
  const q = { [b.attacker]: p, [b.attacker === 'A' ? 'G' : 'A']: -p }, by = (v, side, step) => Math.round(v * (1 + (q[side] > 0 ? 1.6 : 0.6) * q[side]) / step) * step;
  const both = (f) => ({ A: f('A'), G: f('G') }), list = (l, side) => l.map(([at, types, name, exp = 0]) => [at, types, name, shift(exp, q[side])]);
  const turns = b.turns + more, sky = more > 0 ? b.sky + b.sky.slice(-more) : b.sky.slice(0, turns);
  return { ...b, turns, sky, supply: both((s) => by(b.supply[s], s, 10)), income: both((s) => by(b.income[s], s, 2)), units: both((s) => list(b.units[s], s)), waves: (b.waves || []).map((w) => ({ ...w, units: list(w.units, w.side) })) };
}
