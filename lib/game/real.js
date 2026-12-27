// Which vehicle really was there. The battles are written down with the types that were first in the game; here stands where some or all of
// them were another type in truth: battle: { type: [another, how many] }, without a number all of them. The other type has the numbers of
// the one it replaces (ALIKE), so nothing changes in how a battle goes. docs/battles.md gives the reasons.
export const ALIKE = {
  g_pz1: ['g_pz2', 'Panzer I'], g_35t: ['g_38t', 'Panzer 35(t)'], g_jp4: ['g_stug', 'Jagdpanzer IV'], g_jpth: ['g_pz5', 'Jagdpanther'], g_110: ['g_87b', 'Bf 110'],
  r_t60: ['r_t70', 'T-60'], r_kv2: ['r_kv1', 'KV-2'], r_su76: ['r_su122', 'SU-76'], r_su85: ['r_t3485', 'SU-85'], r_su100: ['r_t3485', 'SU-100'], r_yak9: ['r_la5', 'Yak-9'], r_pe2: ['r_il2', 'Pe-2'],
  u_m10: ['u_m18', 'M10'], b_ach: ['b_ff', 'Achilles'], b_stu: ['b_cru', 'Stuart'], b_a13: ['b_cru', 'Cruiser Mk IV'], b_crom: ['b_she', 'Cromwell'], b_val: ['b_mat', 'Valentine'], b_spit: ['b_hur', 'Spitfire'],
  f_r35: ['f_h39', 'Renault R35'], f_d520: ['f_ms', 'Dewoitine D.520'],
};
const only = (from, to, battles, n) => battles.split(' ').map((b) => [b.split(':')[0], from, to, +b.split(':')[1] || n]);
const LIST = [
  // Poland, Norway and France: half of the light tanks were the Panzer I; the 1st and 6th Panzer Divisions and the light divisions had the 35(t)
  only('g_pz2', 'g_pz1', 'mokra:4 jordanow:5 piotrkow:2 brzesc:2 tomaszow:2 tuchola:2 kvam:2 sedan:2 dinant:1 gembloux:1 calais:1 hannut:1 rethel:1 amiens:1 tobruk41:1'), only('g_38t', 'g_35t', 'montherme raseiniai luga'),
  only('g_87b', 'g_110', 'warsaw:1 mlawa:1 modlin:1 narvik kvam dinant'),
  only('f_h39', 'f_r35', 'gembloux:1 abbeville:3 amiens:1 rethel:1'), only('f_ms', 'f_d520', 'sedan stonne'),
  only('b_cru', 'b_a13', 'abbeville:2 halfaya:2'), only('r_kv1', 'r_kv2', 'luga:1'),
  // the desert: Stuarts of the 4th Armoured Brigade, Valentines of the army tank brigades, Spitfires from 1942
  only('b_cru', 'b_stu', 'sidirezegh:4 knightsbridge:2 ruweisat:1 alamhalfa:2 alamein:1'), only('b_mat', 'b_val', 'sidirezegh:2 knightsbridge:2 ruweisat alamhalfa thala'), only('b_hur', 'b_spit', 'alamein tebaga longstop primosole salerno termoli sangro garigliano cassino coriano'),
  // Russia 1942 and 1943: the T-60 was still half of the light tanks
  only('r_t70', 'r_t60', 'sukhinichi demyansk barvinkove voronezh:1 kalach:4 abganerovo vertyachy:1 kotluban:4 rzhev pogoreloye:1 sinyavino tractor bely:2 velikiyeluki:1 kletskaya:4 verkhnekumsky:1 tatsinskaya:4 iskra pavlograd:2 krasnybor ostrogozhsk:2'),
  only('r_la5', 'r_yak9', 'ponyri kharkov kyiv brusilov korsun bobruisk studzianki debrecen iasi budapest vienna poznan halbe'), only('r_il2', 'r_pe2', 'kotluban:1 ring:1 bukrin:1 kyiv:1 bobruisk:1 vitebsk:1 brody:1 taliihantala:1 debrecen:1 budapest:1 vienna:1 konigsberg:1 seelow:1 halbe:1 balaton:1 szekesfehervar:1'),
  // from 1944 the SU-76 went with the infantry, SU-85 and at last SU-100 with the tanks
  only('r_su122', 'r_su76', 'korsun:1 debrecen:1 bicske szekesfehervar:1 budapest hron balaton:1 vienna bobruisk:1 radzymin studzianki:1 poznan:1 konigsberg seelow:1 halbe:2'), only('r_t3485', 'r_su85', 'torda:1 debrecen:1 nyiregyhaza:2 kamianets:2 borisov:2 vilnius:1 brody:2 sandomierz:2 iasi:1 radzymin:2 siauliai:1 memel:2'), only('r_t3485', 'r_su100', 'balaton:2 vienna:2 orechov:1 seelow:1'),
  // the west and the last year in the east
  only('g_stug', 'g_jp4', 'lafiere:1 roncey:1 mortain:1 chambois:1 cassino:1 clervaux krinkelt:1 bastogne:1 celles:1 houffalize debrecen:1 szekesfehervar:1 balaton:1 hron:1 seelow'), only('g_pz5', 'g_jpth', 'bluecoat:1 krinkelt:1 goch hochwald:1 balaton:1 remagen:1'),
  only('u_m18', 'u_m10', 'aprilia cherbourg saintlo roncey chambois brest krinkelt:3 echternach lagleize celles houffalize:2'), only('b_she', 'b_crom', 'villersbocage:2 goodwood:3 bluecoat:3 totalize:3 chambois:3 denbosch:2'), only('b_ff', 'b_ach', 'caen epsom:1 goodwood:1 bluecoat:1 woensdrecht:1 denbosch:1 hochwald:1 hamminkeln:1'),
  // the Balkans, Crete and the Arctic: the Bf 110 of Zerstörergeschwader 26 and at Kirkenes; Libya before the first Crusaders came
  only('g_87b', 'g_110', 'skopje:1 heraklion:1 pirgos:1 litsa:1'), only('b_cru', 'b_a13', 'sidibarrani bedafomm'),
  // the Crimea and the Caucasus: no T-70 at Kerch yet, both side by side in autumn
  only('r_t70', 'r_t60', 'kerch malgobek:1 vladikavkaz:1'), only('r_la5', 'r_yak9', 'perekop44 sevastopol44 petsamo mlawa45 danzig'), only('r_il2', 'r_pe2', 'krymskaya:1 sevastopol44:1 petsamo:1 mlawa45:1 danzig:1'),
  only('r_t3485', 'r_su85', 'dukla:1 mlawa45:1'), only('g_stug', 'g_jp4', 'mlawa45:1'),
  // southern France and Alsace: the 636th and 601st Tank Destroyer Battalions, Panzerjäger-Abteilung 654 (the 704th at Arracourt and the 827th at Hatten did have the M18)
  only('u_m18', 'u_m10', 'montelimar colmar'), only('g_pz5', 'g_jpth', 'colmar'),
].flat();
export const REAL = {};
for (const [b, from, to, n] of LIST) ((REAL[b] ||= {})[from] ||= []).push([to, n]);
// The units of a battle, [type, ...] each, with the true types in the place of the written ones: spread evenly, so that every group keeps some
export function truth(id, lists) {
  for (const [from, to] of Object.entries(REAL[id] || {})) for (const [type, n] of to) {
    const all = lists.flat().filter((u) => u[0] === from), k = n || all.length; if (!all.length || k > all.length) throw new Error(`${id}: ${k} ${type} for ${all.length} ${from}`);
    for (let i = 0; i < k; i++) all[Math.floor(((i + 0.5) * all.length) / k)][0] = type;
  }
}
// where the attacker could already call up what came in the last winter
export const LATE_POOL = { houffalize: 'US45', remagen: 'US45' };
