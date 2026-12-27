// Evens out the battles, found by letting the computer play both sides (docs/design.md, "Balance"). The orders of battle in battles/ stay as
// the record has them: how many units there are, how seasoned and how strong they are is never touched here. The first number helps the attacker
// when above 0 and the defender when below: supply and income. The second adds or takes away turns, the third says how much deeper the
// defender is dug in, the fourth how many of the marked places the attacker may leave, where the real attack was hopeless. A battle that is not named here needs no help.
// The numbers are found by tools/balance.mjs: run it again after a change to the computer, to the rules or to an order of battle.
export const BALANCE = {
  abbeville: [0.08, 0], abganerovo: [0.5, 0, -1], akhtyrka: [0.81, 3, -1], alamein: [0.65, 1, -1], alamhalfa: [0.81, 2, -1],
  aprilia: [0.65, 1, -1], argenta: [-1, -4, 5], arnswalde: [0.83, 2, -1], arras: [1, 6, -2, 2], balaton: [-0.11, 0, 1],
  barrikady: [-1, -6, 6], bautzen: [1, 7, -2, 1], belgorod: [-1, -6, 6], bely: [0.83, 2, -1], berlin: [-1, -9, 6], best: [-0.81, -1, 4],
  birhakeim: [-1, -4, 5], bobruisk: [-1, -1, 5], borisov: [0.67, 1, -1], borodino: [0.65, 2, -1], bratislava: [-0.81, -1, 4],
  breskens: [-1, -1, 5], breslau: [-1, -12, 8], brest: [-0.65, 0, 3], brody: [-0.83, 0, 4], brusilov: [-0.5, 0, 3], brzesc: [-1, -7, 6],
  budapest: [-1, -2, 5], bukrin: [-0.65, 0, 3], calais: [-1, -5, 6], carentan: [0.17, 0], cassino: [-0.5, 0, 3], celles: [-1, -10, 6],
  chambois: [-1, -10, 8], cherbourg: [-1, -9, 6], cherkasskoye: [-0.67, 0, 3], clervaux: [-0.73, -1, 3], coriano: [-0.65, 0, 3],
  debrecen: [-0.83, 0, 4], denbosch: [-1, -5, 6], dubno: [-0.17, 0, 1, 3], echternach: [1, 6, -2], garigliano: [-1, -3, 5],
  goch: [-0.5, 0, 3], groningen: [-1, -7, 6], gumbinnen: [0.67, 1, -1], halbe: [-1, -6, 7], halfaya: [0.67, 1, -1],
  hamminkeln: [-1, -9, 6], hannut: [-1, -8, 6], hochwald: [-1, -4, 6], hotton: [1, 4, -2], houffalize: [-1, -9, 6], hron: [-1, -1, 5],
  iasi: [-1, -4, 5], iskra: [-1, -11, 6], istra: [0.83, 2, -1], jordanow: [-1, -5, 6], kalach: [-0.65, 0, 3], kamianets: [1, 8, -2, 1],
  kecskemet: [-0.81, -1, 4], kharkov: [-0.65, 0, 3], kharkov43: [-0.33, 0, 2], kirovohrad: [0.67, 1, -1], kletskaya: [-1, -7, 8],
  klin: [-0.5, 0, 3], knightsbridge: [1, 4, -2], kock: [-0.57, 0, 3], kolberg: [-1, -4, 5], konigsberg: [-1, -9, 6],
  korsun: [1, 8, -2, 1], kotluban: [-0.33, 0, 2], krinkelt: [0.33, 0, -1], kustrin: [-1, -13, 6], kvam: [-0.33, 0, 2], kyiv: [-1, -4, 5],
  lafiere: [-0.5, 0, 3], lagleize: [-1, -7, 6], lahaye: [-1, -1, 5], lenino: [-0.33, 0, 2], longstop: [-0.85, -2, 4],
  losheim: [1, 2, -2], lwow: [-0.65, 0, 3], magnuszew: [-0.81, -1, 4], maleme: [-0.67, 0, 3], manhay: [1, 4, -2],
  medenine: [0.83, 2, -1], mlawa: [-1, -1, 5], modlin: [-1, -1, 5], mogilev: [-1, -6, 6], mokra: [-0.65, 0, 3], montebourg: [-1, -6, 6],
  mortain: [1, 5, -2], mtsensk: [0.65, 1, -1], narvik: [1, 7, -2], nijmegen: [-0.83, 0, 4], nyiregyhaza: [0.67, 1, -1],
  oksywie: [-0.16, 0, 1], omaha: [-1, -8, 6], oosterbeek: [0.33, 0, -1], orechov: [-1, -1, 5], orel: [-0.5, 0, 3], ortona: [-0.67, 0, 3],
  overloon: [-0.83, 0, 4], pavlograd: [-0.98, -3, 5], pogoreloye: [1, 6, -2, 1], ponyri: [0.65, 1, -1], poznan: [-0.5, 0, 3],
  primosole: [0.67, 1, -1], prokhorovka: [0.5, 0, -1], pyatykhatky: [-1, -13, 6], radzymin: [1, 3, -2], raseiniai: [-0.5, 0, 3],
  ring: [-1, -4, 5], roncey: [-1, -8, 8], ropsha: [-1, -8, 8], rostov: [0.78, 2, -1], ruweisat: [-0.81, -2, 4], rzhev: [-0.33, 0, 2],
  saintlo: [-1, -3, 5], saintmalo: [-1, -1, 5], saintvith: [-0.81, -1, 4], sandomierz: [1, 6, -2, 2], sangro: [-1, -5, 6],
  saumur: [-0.5, 0, 3], schmidt: [-0.83, 0, 4], sedan: [-1, -4, 5], seelow: [-0.98, -3, 5], sidirezegh: [-0.67, 0, 3],
  sinyavino: [1, 9, -2, 1], soltsy: [1, 6, -2], stonne: [1, 5, -2, 1], studzianki: [1, 3, -2], sukhinichi: [0.17, 0],
  summa: [0.5, 0, -1], suomussalmi: [-0.81, -2, 4], szekesfehervar: [0.98, 4, -2], taipale: [0.83, 2, -1], tannenberg: [0.83, 2, -1],
  tatsinskaya: [1, 3, -2], tebaga: [-0.5, 0, 3], termoli: [-0.67, 0, 3], thala: [1, 6, -2, 1], tikhvin: [1, 7, -2],
  tobruk: [-0.45, 0, 2], tolvajarvi: [-0.33, 0, 2], tomaszow: [1, 5, -2, 1], torda: [-0.65, 0, 3], tractor: [-0.03, 0],
  troina: [0.17, 0], tula: [0.17, 0], velikiyeluki: [-1, -17, 6], verkhnekumsky: [0.83, 2, -1], vertyachy: [0.67, 1, -1],
  vevi: [-0.33, 0, 2], vienna: [-1, -9, 8], viipuri: [-1, -6, 5], vilnius: [-1, -6, 6], vitebsk: [-1, -9, 6], volokolamsk: [-0.17, 0, 1],
  volturno: [-1, -4, 5], voronezh: [0.5, 0, -1], walcheren: [-0.67, 0, 3], warsaw: [-0.17, 0, 1], woensdrecht: [0.33, 0, -1],
  yartsevo: [1, 4, -2], yelnya: [0.92, 3, -1], zhitomir: [-0.65, 0, 3],
};

export function balance(id, b, entry = BALANCE[id] || [0, 0]) {
  const [p, more, dig = 0, spare = 0] = entry; if (!p && !more && !dig && !spare) return b;
  const def = b.attacker === 'A' ? 'G' : 'A', q = { [b.attacker]: p, [def]: -p }, by = (v, side, step) => Math.round(v * (1 + (q[side] > 0 ? 1.6 : 0.6) * q[side]) / step) * step;
  const both = (f) => ({ A: f('A'), G: f('G') });
  const turns = b.turns + more, sky = more > 0 ? b.sky + b.sky.slice(-more) : b.sky.slice(0, turns);
  return { ...b, turns, sky, need: b.objectives.length - spare, supply: both((s) => by(b.supply[s], s, 10)), income: both((s) => by(b.income[s], s, 2)), dug: { ...b.dug, [def]: Math.max(0, (b.dug?.[def] || 0) + dig) } };
}
