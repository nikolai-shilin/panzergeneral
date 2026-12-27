// Evens out the battles, found by letting the computer play both sides (docs/design.md, "Balance"). The orders of battle in battles/ stay as
// the record has them: how many units there are, how seasoned and how strong they are is never touched here. The first number helps the attacker
// when above 0 and the defender when below: supply and income. The second adds or takes away turns, the third says how much deeper the
// defender is dug in, the fourth how many of the marked places the attacker may leave, where the real attack was hopeless. A battle that is not named here needs no help.
export const BALANCE = {
  aachen: [-1, -4, 5], abbeville: [0.16, 0], abganerovo: [0.65, 2, -1], akhtyrka: [0.81, 3, -1], alamein: [0.65, 1, -1],
  alamhalfa: [0.81, 2, -1], amiens: [-0.24, 0, 1], aprilia: [0.65, 1, -1], argenta: [-1, -6, 6], arnswalde: [0.33, 0, -1],
  arras: [1, 6, -2, 1], balaton: [-0.11, 0, 1], barrikady: [-1, -5, 6], barvinkove: [-0.33, 0, 2], bautzen: [1, 6, -2],
  belgorod: [-1, -7, 6], belgrade: [-0.81, -2, 4], bely: [0.5, 1, -1], berlin: [-1, -9, 6], best: [-0.81, -1, 4], bicske: [-0.16, 0, 1],
  birhakeim: [-1, -7, 6], bluecoat: [-1, -3, 5], bobruisk: [-1, -5, 5], borodino: [0.65, 2, -1], bratislava: [-0.81, -1, 4],
  breskens: [-0.98, -3, 5], breslau: [-1, -13, 6], brest: [-0.65, 0, 3], brest41: [-0.78, -1, 4], brody: [-0.81, -2, 4],
  brusilov: [-0.94, -2, 4], brzesc: [-1, -7, 6], budapest: [-0.98, -4, 5], bukrin: [-0.65, 0, 3], bzura: [-0.13, 0, 1],
  caen: [0.73, 2, -1], calais: [-1, -4, 5], carentan: [0.33, 0, -1], cassino: [-0.7, -1, 3], celles: [-1, -10, 6], chambois: [-1, -11, 6],
  cherbourg: [-1, -9, 6], cherkasskoye: [-0.33, 0, 2], clervaux: [-0.73, -1, 3], coriano: [-0.65, 0, 3], debrecen: [-0.65, 0, 3],
  demyansk: [0.33, 0, -1], denbosch: [-1, -8, 6], dubno: [0, 0, 0, 3], echternach: [1, 6, -2], epsom: [-0.6, 0, 3],
  garigliano: [-1, -3, 5], gembloux: [0.62, 1, -1], goch: [-0.6, 0, 3], goodwood: [-0.94, -2, 4], groningen: [-1, -7, 6],
  gumbinnen: [0.33, 0, -1], halbe: [-1, -7, 6], halfaya: [0.49, 0, -1], hamminkeln: [-1, -9, 6], hannut: [-1, -8, 6],
  hochwald: [-1, -4, 6], hotton: [0.65, 1, -1], houffalize: [-1, -9, 6], hron: [-0.98, -3, 5], iasi: [-1, -7, 6],
  ilomantsi: [-0.81, -2, 4], iskra: [-1, -11, 6], istra: [0.33, 0, -1], jordanow: [-1, -5, 6], kalach: [-0.65, 0, 3],
  kamianets: [1, 7, -2], kecskemet: [-0.81, -1, 4], kharkov: [-0.65, 0, 3], kharkov43: [-0.78, -1, 4], kholm: [-0.98, -3, 5],
  kletskaya: [-1, -8, 6], klin: [-0.65, 0, 3], knightsbridge: [1, 6, -2], kock: [-0.57, 0, 3], kolberg: [-1, -6, 6],
  kollaa: [0.94, 4, -1], konigsberg: [-1, -9, 6], korsun: [1, 8, -2], kotluban: [-0.81, -2, 4], krasnybor: [0.21, 0],
  krinkelt: [0.81, 3, -1], kryukovo: [-0.29, 0, 1], kuhmo: [-1, -4, 6], kustrin: [-1, -13, 6], kvam: [-0.73, -1, 3], kyiv: [-1, -6, 6],
  lafiere: [-0.65, 0, 3], lagleize: [-1, -10, 6], lahaye: [-0.98, -3, 5], lenino: [-0.15, 0, 1], lille: [-1, -4, 6],
  lokhvytsia: [-1, -10, 6], longstop: [-0.85, -2, 4], losheim: [0.49, 0, -1], loyev: [-0.7, 0, 3], lwow: [-0.65, 0, 3],
  magnuszew: [-0.81, -1, 4], maleme: [-0.81, -1, 4], manhay: [0.65, 1, -1], medenine: [0.98, 3, -2], memel: [-0.33, 0, 2],
  mlawa: [-0.98, -3, 5], modlin: [-0.98, -3, 5], mogilev: [-1, -7, 6], mokra: [-0.65, 0, 3], montebourg: [-1, -6, 6],
  montherme: [0.24, 0], mortain: [0.98, 4, -2], mtsensk: [0.65, 1, -1], narva: [1, 5, -2], narvik: [1, 7, -2], nevsky: [0.49, 0, -1],
  nijmegen: [-0.98, -3, 5], nikopol: [-0.81, -2, 4], nyiregyhaza: [0.49, 0, -1], odesa: [-0.65, 0, 3], oksywie: [-0.16, 0, 1],
  omaha: [-1, -6, 6], oosterbeek: [0.33, 0, -1], orechov: [-0.98, -3, 5], orel: [-0.73, -1, 3], orsha: [1, 5, -2], ortona: [-0.49, 0, 2],
  ostrogozhsk: [-1, -4, 6], overloon: [-0.94, -3, 4], pavlograd: [-0.98, -3, 5], perekop: [1, 7, -2], pogoreloye: [1, 7, -2],
  ponyri: [0.65, 1, -1], poznan: [-0.81, -2, 4], priekule: [0.65, 1, -1], primosole: [0.33, 0, -1], pyatykhatky: [-1, -13, 6],
  raate: [-1, -6, 6], radzymin: [0.33, 0, -1], raseiniai: [-0.81, -2, 4], remagen: [-0.6, 0, 3], rethel: [-0.22, 0, 1], ring: [-1, -8, 6],
  rogachev: [-0.13, 0, 1], roncey: [-1, -9, 6], ropsha: [-1, -8, 8], rostov: [0.78, 2, -1], ruweisat: [-0.81, -2, 4],
  rzhev: [-0.33, 0, 2], saintlo: [-1, -6, 6], saintmalo: [-0.98, -3, 5], saintvith: [-0.81, -1, 4], salerno: [-0.65, 0, 3],
  sandomierz: [1, 6, -2, 2], sangro: [-1, -6, 6], saumur: [-0.65, 0, 3], schmidt: [-0.7, -1, 3], sedan: [-1, -4, 5],
  seelow: [-0.98, -3, 5], sevastopol: [-0.03, 0], siauliai: [0.33, 0, -1], sidirezegh: [-1, -4, 5], sinyavino: [1, 9, -2, 1],
  soltsy: [1, 6, -2], stonne: [1, 6, -2, 1], studzianki: [0.98, 4, -2], sukhinichi: [-0.08, 0], summa: [0.25, 0, -1],
  suomussalmi: [-0.81, -2, 4], szekesfehervar: [0.98, 4, -2], taipale: [0.81, 3, -1], taliihantala: [0.81, 3, -1],
  tannenberg: [0.65, 2, -1], tatsinskaya: [0.98, 4, -2], tebaga: [-0.81, -1, 4], tehumardi: [0.6, 2, -1, 1], termoli: [-0.81, -2, 4],
  thala: [0.98, 3, -2], tikhvin: [1, 7, -2], tobruk: [-0.45, 0, 2], tobruk41: [-0.7, 0, 3], tolvajarvi: [-0.33, 0, 2],
  tomaszow: [1, 6, -2, 1], torda: [-0.65, 0, 3], totalize: [-0.98, -3, 5], tractor: [-0.03, 0], troina: [-0.41, 0, 2],
  tuchola: [-0.59, 0, 3], uman: [-1, -6, 6], velikiyeluki: [-1, -17, 6], verkhnekumsky: [0.65, 1, -1], vertyachy: [0.24, 0],
  vevi: [-0.65, 0, 3], vienna: [-1, -9, 6], viipuri: [-1, -6, 5], villersbocage: [-0.81, -1, 4], vilnius: [-1, -6, 6],
  vitebsk: [-1, -9, 6], volturno: [-1, -5, 6], voronezh: [0.33, 0, -1], vuosalmi: [-0.16, 0, 1], vyazma: [-1, -7, 6],
  walcheren: [-0.8, -2, 4], warsaw: [-0.08, 0], wizna: [-1, -4, 6], woensdrecht: [0.33, 0, -1], yartsevo: [0.65, 1, -1],
  yelnya: [0.98, 4, -2], zaporizhzhia: [-0.33, 0, 2], zhitomir: [-0.65, 0, 3],
};

export function balance(id, b) {
  const [p, more, dig = 0, spare = 0] = BALANCE[id] || [0, 0]; if (!p && !more && !dig && !spare) return b;
  const def = b.attacker === 'A' ? 'G' : 'A', q = { [b.attacker]: p, [def]: -p }, by = (v, side, step) => Math.round(v * (1 + (q[side] > 0 ? 1.6 : 0.6) * q[side]) / step) * step;
  const both = (f) => ({ A: f('A'), G: f('G') });
  const turns = b.turns + more, sky = more > 0 ? b.sky + b.sky.slice(-more) : b.sky.slice(0, turns);
  return { ...b, turns, sky, need: b.objectives.length - spare, supply: both((s) => by(b.supply[s], s, 10)), income: both((s) => by(b.income[s], s, 2)), dug: { ...b.dug, [def]: Math.max(0, (b.dug?.[def] || 0) + dig) } };
}
