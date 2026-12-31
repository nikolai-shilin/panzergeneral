// Which vehicle really was there. The battles are written down with the types that were first in the game; here stands where some or all of
// them were another type in truth: battle: { type: [another, how many] }, without a number all of them. The other type stands for
// the one it replaces (ALIKE) and differs from it where the real one was better or worse (OWN). docs/battles.md gives the reasons.
export const ALIKE = {
  g_pz1: ['g_pz2', 'Panzer I'], g_35t: ['g_38t', 'Panzer 35(t)'], g_jp4: ['g_stug', 'Jagdpanzer IV'], g_jpth: ['g_pz5', 'Jagdpanther'], g_110: ['g_87b', 'Bf 110'],
  r_t60: ['r_t70', 'T-60'], r_kv2: ['r_kv1', 'KV-2'], r_su76: ['r_su122', 'SU-76'], r_su85: ['r_t3485', 'SU-85'], r_su100: ['r_t3485', 'SU-100'], r_yak9: ['r_la5', 'Yak-9'], r_pe2: ['r_il2', 'Pe-2'],
  u_m10: ['u_m18', 'M10'], b_ach: ['b_ff', 'Achilles'], b_stu: ['b_cru', 'Stuart'], b_a13: ['b_cru', 'Cruiser Mk IV'], b_crom: ['b_she', 'Cromwell'], b_val: ['b_mat', 'Valentine'], b_spit: ['b_hur', 'Spitfire'],
  g_231: ['g_222e', 'Sd.Kfz. 231'], g_232: ['g_222', 'Sd.Kfz. 231'], g_puma: ['g_222', 'Puma'], g_ferd: ['g_tiger', 'Ferdinand'], g_brum: ['g_stug', 'Brummbär'], h_tur: ['g_pz4', 'Turán'],
  r_t34a: ['r_t34', 'T-34 (1941)'], r_t28: ['r_t26', 'T-28'], r_m4w: ['r_t3485', 'Sherman M4A2 (76)'], r_val: ['r_t70', 'Valentine'], r_stu: ['r_t70', 'Stuart'],
  u_m4w: ['u_m4', 'Sherman (76)'], u_m36: ['u_m18', 'M36'], b_daim: ['b_hum', 'Daimler'], b_mh: ['b_hum', 'Marmon-Herrington'], b_a10: ['b_cru', 'Cruiser Mk II'], b_a10i: ['b_mat', 'Cruiser Mk II'], b_mat1: ['b_mat', 'Matilda I'], i_m11: ['i_m13', 'M11/39'], f_fcm: ['f_h39', 'FCM 36'],
  u_m26: ['u_m4', 'M26 Pershing'], u_m4j: ['u_m4', 'Sherman Jumbo'], u_lee: ['u_m4', 'M3 Lee'], r_lee: ['r_t34', 'M3 Lee'], r_chu: ['b_chu', 'Lend-Lease Churchill'], r_chup: ['r_t34', 'Lend-Lease Churchill'],
  b_croc: ['b_chu', 'Churchill Crocodile'], b_stag: ['b_hum', 'Staghound'], b_loc: ['b_hum', 'M22 Locust'], r_isu122: ['r_isu', 'ISU-122'], r_kv1s: ['r_kv1', 'KV-1S'], r_t35: ['r_t26', 'T-35'], r_bt5: ['r_bt7', 'BT-5'], p_vic: ['p_7tp', 'Vickers E'],
  g_nas: ['g_stug', 'Nashorn'], g_jtig: ['g_pz5', 'Jagdtiger'], g_luchs: ['g_222', 'Panzer II Luchs'],
  r_kv85: ['r_t34', 'KV-85'], r_t38: ['r_ba10', 'T-38'], p_ft: ['p_tks', 'Renault FT'], b_arc: ['b_17', 'Archer'], b_bis: ['b_25pdr', 'Bishop'], u_m8h: ['u_m7', 'M8 Scott'], u_gmc: ['u_57', 'M3 gun half-track'],
  h_tol: ['g_222', 'Toldi IIA'], h_zri: ['g_hetz', 'Zrínyi II'], g_pj1: ['g_37', 'Panzerjäger I'], g_pj1d: ['g_50', 'Panzerjäger I'], g_stig: ['g_werfer', 'Sturmtiger'],
  f_r35: ['f_h39', 'Renault R35'], f_d520: ['f_ms', 'Dewoitine D.520'],
};
// How each of them differs from the type it replaces, from its real armour, gun, speed and range (docs/vehicle-numbers.md has those). Same scale as
// TYPES in data.js: def follows the front armour and its slope, hard the shot through armour at 500 m, soft the weight of the shell, init how far
// the gun reaches and how well the crew sees, move the speed across country, fuel the range. What is not named here is as in the other type.
export const OWN = {
  // German
  g_pz1: { cost: 85, init: 5, hard: 2, def: 6 }, g_35t: { cost: 165, move: 5, def: 8, fuel: 40 }, g_luchs: { cost: 150, mc: 'track', move: 7, hard: 5, air: 1, def: 8, fuel: 42 },
  g_231: { cost: 125, def: 7, fuel: 43 }, g_232: { cost: 130, def: 7, fuel: 43 }, g_puma: { cost: 195, init: 8, hard: 11, air: 0, def: 8, fuel: 70 },
  g_jp4: { cost: 285, init: 9, hard: 16, def: 14 }, g_jpth: { cost: 460, soft: 10, hard: 20, close: 3 }, g_nas: { cost: 330, init: 10, soft: 9, hard: 20, def: 8, close: 2, airdef: 5, ammo: 6, fuel: 46 },
  g_ferd: { cost: 530, move: 3, init: 11, soft: 10, hard: 20, def: 22, close: 2, fuel: 28 }, g_jtig: { cost: 620, move: 3, init: 10, soft: 13, hard: 23, def: 23, close: 3, ammo: 5, fuel: 22 },
  g_brum: { cost: 290, init: 5, soft: 15, hard: 10, def: 14, ammo: 5 }, h_tur: { cost: 200, move: 6, init: 7, hard: 10, def: 10, fuel: 38 },
  h_tol: { cost: 160, mc: 'track', move: 7, spot: 3, init: 7, soft: 7, hard: 9, air: 0, def: 8, fuel: 40 }, h_zri: { cost: 265, init: 6, soft: 13, hard: 10, def: 12, ammo: 6, fuel: 44 },
  g_pj1: { cost: 165, move: 5, mc: 'track', init: 8, hard: 10, def: 6, close: 2, airdef: 5, ammo: 7, fuel: 34, truck: false, fixed: false, body: 'hard' }, g_pj1d: { cost: 165, move: 5, mc: 'track', init: 8, soft: 3, hard: 10, close: 2, airdef: 5, ammo: 7, fuel: 34, truck: false, fixed: false, body: 'hard' },
  g_stig: { cost: 520, move: 4, mc: 'track', range: 2, soft: 20, hard: 18, def: 22, close: 3, airdef: 9, ammo: 2, fuel: 24, truck: false, fixed: false, body: 'hard' },
  g_110: { cost: 300, move: 13, init: 7, soft: 9, hard: 7, air: 7, airdef: 8, ammo: 6, fuel: 66 },
  // Soviet, with what came by lend-lease
  r_t60: { cost: 95, soft: 5, hard: 4, def: 8 }, r_bt5: { cost: 145, def: 6, fuel: 40 }, r_t28: { cost: 215, soft: 11, def: 10, close: 4 }, r_t35: { cost: 230, move: 4, init: 4, soft: 12, def: 10, airdef: 8, fuel: 30 },
  r_t34a: { cost: 225, init: 6, hard: 10 }, r_kv1s: { cost: 325, move: 5, def: 16, fuel: 38 }, r_kv2: { cost: 370, move: 3, init: 4, soft: 15, hard: 13, ammo: 4, fuel: 30 },
  r_su76: { cost: 195, soft: 10, hard: 10, def: 8, airdef: 5, ammo: 7 }, r_su85: { cost: 265, soft: 9, def: 13, close: 2 }, r_su100: { cost: 340, init: 10, soft: 11, hard: 19, def: 15, close: 2, ammo: 6, fuel: 44 }, r_isu122: { cost: 400, init: 6, soft: 13, hard: 18, ammo: 5 },
  r_m4w: { cost: 280, init: 10, def: 13, airdef: 10, fuel: 40 }, r_val: { cost: 235, move: 4, init: 6, hard: 11, def: 16, fuel: 36 }, r_stu: { cost: 155, move: 7, init: 7, soft: 7, hard: 8, air: 1, fuel: 38 },
  r_lee: { cost: 235, move: 5, init: 6, soft: 11, airdef: 8, fuel: 44 }, r_chu: { cost: 320, soft: 7, hard: 12 }, r_chup: { cost: 320, move: 4, soft: 7, hard: 12, def: 18, close: 5, fuel: 34 },
  r_kv85: { cost: 350, move: 5, init: 8, soft: 10, hard: 14, def: 16, airdef: 10, ammo: 7, fuel: 38 }, r_t38: { cost: 70, move: 5, mc: 'track', spot: 3, init: 4, soft: 5, hard: 2, def: 5, close: 2, airdef: 6, fuel: 36 },
  r_yak9: { cost: 295, move: 13, air: 12 }, r_pe2: { cost: 335, move: 13, soft: 12, hard: 9, def: 9, close: 9, airdef: 9, fuel: 64 },
  // American
  u_lee: { cost: 235, move: 5, init: 6, soft: 11, airdef: 8, fuel: 44 }, u_m4w: { cost: 270, init: 8, soft: 9, hard: 14 }, u_m4j: { cost: 320, move: 5, def: 17, fuel: 42 }, u_m26: { cost: 440, move: 5, init: 10, soft: 11, hard: 18, def: 17, close: 5, ammo: 7, fuel: 38 },
  u_m10: { cost: 235, move: 6, init: 9, soft: 7, hard: 14, def: 11, fuel: 52 }, u_m36: { cost: 290, move: 6, soft: 8, hard: 17, def: 11, fuel: 48 },
  u_m8h: { cost: 200, move: 7, spot: 2, range: 2, init: 5, soft: 10, hard: 7, close: 3, fixed: false }, u_gmc: { cost: 170, move: 7, mc: 'wheel', init: 7, soft: 8, hard: 10, def: 7, close: 2, airdef: 5, fuel: 48, truck: false, fixed: false, body: 'hard' },
  // British
  b_a10: { cost: 150, move: 5, def: 8, fuel: 36 }, b_a10i: { cost: 150, move: 5, hard: 10, def: 8, close: 3, airdef: 8, fuel: 36 }, b_a13: { cost: 165, def: 8, fuel: 36 }, b_stu: { cost: 170, move: 8, soft: 7, hard: 8, air: 1, fuel: 36 },
  b_mat1: { cost: 160, move: 3, init: 4, soft: 5, hard: 2, def: 17, fuel: 30 }, b_val: { cost: 265, def: 16, fuel: 36 }, b_crom: { cost: 250, move: 7, init: 8, fuel: 48 }, b_croc: { cost: 400, soft: 16, def: 20, ammo: 5, fuel: 30 },
  b_ach: { cost: 300, soft: 7, def: 11, close: 2, airdef: 7, fuel: 50 }, b_loc: { cost: 130, mc: 'track', move: 7, init: 7, hard: 8, fuel: 40 }, b_stag: { cost: 165, init: 7, soft: 7, hard: 8, air: 2, def: 9, fuel: 62 }, b_daim: { cost: 145, init: 7, soft: 5, hard: 10, air: 0 }, b_mh: { cost: 105, soft: 5, hard: 3, def: 6 },
  b_arc: { cost: 265, move: 4, mc: 'track', def: 9, close: 2, airdef: 5, fuel: 38, truck: false, fixed: false, body: 'hard' }, b_bis: { cost: 230, move: 3, mc: 'track', range: 2, init: 2, def: 10, airdef: 7, ammo: 5, fuel: 32, truck: false, body: 'hard' },
  b_spit: { cost: 330, move: 14, init: 10, air: 13, airdef: 11, fuel: 60 },
  // French, Italian and Polish
  f_r35: { cost: 170, move: 4, fuel: 34 }, f_fcm: { move: 4, hard: 5, fuel: 44 }, f_d520: { cost: 295, move: 13, init: 9, air: 12, fuel: 66 }, i_m11: { cost: 135, init: 4, soft: 7, hard: 6, def: 8 }, p_vic: { cost: 150, init: 6, soft: 8, hard: 7, fuel: 42 },
  p_ft: { cost: 80, move: 2, spot: 2, init: 3, soft: 6, def: 7, fuel: 20 },
};
// 'battle:how many@whose', the last where only the units of one formation had it
const only = (from, to, battles, n) => battles.split(' ').map((b) => { const [a, who] = b.split('@'), [id, k] = a.split(':'); return [id, from, to, +k || n, who]; });
const LIST = [
  // Poland, Norway and France: half of the light tanks were the Panzer I; the 1st and 6th Panzer Divisions and the light divisions had the 35(t)
  only('g_pz2', 'g_pz1', 'mokra:4 jordanow:5 piotrkow:2 brzesc:2 tomaszow:2 tuchola:2 kvam:2 sedan:2 dinant:1 gembloux:1 calais:1 hannut:1 rethel:1 amiens:1 tobruk41:1'), only('g_38t', 'g_35t', 'montherme raseiniai luga'),
  only('g_87b', 'g_110', 'warsaw:1 mlawa:1 modlin:1 narvik kvam dinant'),
  only('f_h39', 'f_r35', 'gembloux:1 abbeville:3 amiens:1 rethel:1'), only('f_ms', 'f_d520', 'sedan stonne'),
  only('b_cru', 'b_a10', 'bedafomm:1 abbeville:1'), only('b_cru', 'b_a13', 'abbeville:1 halfaya:2'), only('r_kv1', 'r_kv2', 'luga:1'),
  // the desert: Stuarts of the 4th Armoured Brigade, Valentines of the army tank brigades, Spitfires from 1942
  only('b_cru', 'b_stu', 'sidirezegh:4 knightsbridge:2 ruweisat:1 alamhalfa:2 alamein:1'), only('b_mat', 'b_val', 'sidirezegh:2 knightsbridge:2 ruweisat alamhalfa thala'), only('b_hur', 'b_spit', 'alamein tebaga longstop primosole salerno termoli sangro garigliano cassino coriano'),
  // Russia 1942 and 1943: the T-60 was still half of the light tanks
  only('r_t70', 'r_t60', 'sukhinichi demyansk barvinkove voronezh:1 kalach:4 abganerovo vertyachy:1 kotluban:4 rzhev pogoreloye:1 sinyavino tractor bely:2 velikiyeluki:1 kletskaya:4 verkhnekumsky:1 tatsinskaya:4 iskra pavlograd:2 krasnybor ostrogozhsk:2'),
  only('r_la5', 'r_yak9', 'ponyri kharkov kyiv brusilov korsun bobruisk studzianki debrecen iasi budapest vienna poznan halbe'), only('r_il2', 'r_pe2', 'kotluban:1 ring:1 bukrin:1 kyiv:1 bobruisk:1 vitebsk:1 brody:1 taliihantala:1 debrecen:1 budapest:1 vienna:1 konigsberg:1 seelow:1 halbe:1 balaton:1 szekesfehervar:1'),
  // from 1944 the SU-76 went with the infantry, SU-85 and at last SU-100 with the tanks
  only('r_su122', 'r_su76', 'korsun:1 debrecen:1 bicske szekesfehervar:1 budapest hron balaton:1 vienna bobruisk:1 radzymin studzianki:1 poznan:1 konigsberg seelow:1 halbe:2'), only('r_t3485', 'r_su85', 'torda:1 debrecen:1 nyiregyhaza:2 kamianets:2 borisov:2 vilnius:1 brody:2 sandomierz:2 iasi:1 radzymin:2 siauliai:1 memel:2'), only('r_t3485', 'r_su100', 'balaton:2 vienna:2 orechov:1 seelow:1'),
  // the west and the last year in the east
  only('g_stug', 'g_jp4', 'lafiere:1 roncey:1 mortain:1 chambois:1 cassino:1 clervaux krinkelt:1 bastogne:1 celles:1 houffalize debrecen:1 szekesfehervar:1 balaton:1 hron:1 seelow'), only('g_pz5', 'g_jpth', 'bluecoat:1 krinkelt:1 goch hochwald:1 balaton:1 remagen:1'),
  only('u_m18', 'u_m10', 'aprilia cherbourg saintlo roncey chambois brest krinkelt:3 echternach lagleize houffalize:2'), only('b_she', 'b_crom', 'villersbocage:2 goodwood:3 bluecoat:3 totalize:3 chambois:3 denbosch:2'), only('b_ff', 'b_ach', 'caen epsom:1 goodwood:1 bluecoat:1 woensdrecht:1 denbosch:1 hochwald:1 hamminkeln:1'),
  // the Balkans, Crete and the Arctic: the Bf 110 of Zerstörergeschwader 26 and at Kirkenes; Libya before the first Crusaders came
  only('g_87b', 'g_110', 'skopje:1 heraklion:1 pirgos:1 litsa:1'), only('b_cru', 'b_a13', 'sidibarrani bedafomm'),
  // the Crimea and the Caucasus: no T-70 at Kerch yet, both side by side in autumn
  only('r_t70', 'r_t60', 'kerch malgobek:1 vladikavkaz:1'), only('r_la5', 'r_yak9', 'perekop44 sevastopol44 petsamo mlawa45 danzig'), only('r_il2', 'r_pe2', 'krymskaya:1 sevastopol44:1 petsamo:1 mlawa45:1 danzig:1'),
  only('r_t3485', 'r_su85', 'dukla:1 mlawa45:1'), only('g_stug', 'g_jp4', 'mlawa45:1'),
  // southern France and Alsace: the 636th and 601st Tank Destroyer Battalions, Panzerjäger-Abteilung 654 (the 704th at Arracourt and the 827th at Hatten did have the M18)
  only('u_m18', 'u_m10', 'montelimar colmar'), only('g_pz5', 'g_jpth', 'colmar'),
  // Poland to the winter of 1943: the heavy eight-wheelers of the reconnaissance battalions beside the light cars; from 1944 the Puma, which only a few divisions had
  only('g_222e', 'g_231', 'mokra:1 jordanow:1 brzesc:1 tuchola:1 calais:1 dinant:1 amiens:1 saumur:1 skopje:1 nis:2 uman:2 lokhvytsia:3 vyazma:2 klin:2 tula:2 volokolamsk:1 luga:2 barvinkove:2 voronezh:2 kalach:2 halfaya:2 birhakeim:1 knightsbridge:1 tobruk:1 alamhalfa:1 pogoreloye:1'),
  only('g_222', 'g_232', 'pavlograd:2 kharkov43:1 cherkasskoye:2 prokhorovka:1 akhtyrka:1 salerno:1 zhitomir:1 brusilov:1 kirovohrad:2 kamianets:2'), only('g_222', 'g_luchs', 'celles:1@9th siauliai:1@4th'), only('g_222', 'g_puma', 'kamianets:1 villersbocage:1 roncey:1 mortain:2 siauliai:2 memel:1 clervaux:1 celles:1 bastogne:1'),
  // the T-34 as it was made before the summer of 1942, the T-28 of the heavy tank brigades and of the 10th Tank Division
  only('r_t34', 'r_t34a', 'raseiniai dubno smolensk mogilev yartsevo yelnya mtsensk borodino volokolamsk perekop vyazma tula rostov tikhvin istra klin kryukovo sukhinichi demyansk kholm barvinkove kerch voronezh:4 kalach:5 abganerovo:3 vertyachy:2 rzhev:1 pogoreloye:3'), only('r_t26', 'r_t28', 'summa:2 viipuri:1 dubno:1'),
  // tanks from Britain and America: Valentines and Stuarts in the Caucasus and the Crimea, Shermans with the long gun in the guards mechanised corps
  only('r_t70', 'r_val', 'malgobek:1 krymskaya:1'), only('r_t70', 'r_stu', 'vladikavkaz:1'), only('r_t3485', 'r_m4w', 'iasi:2 debrecen:1 szekesfehervar:2 balaton:1 vienna:3 memel:2'),
  // the American army: the 76 mm gun came with Cobra, the M36 in the autumn
  only('u_m4', 'u_m4w', 'roncey:2 mortain:2 arracourt:1 aachen:1 clervaux:1 saintvith:3 lagleize:2 hotton:1 bastogne:3 manhay:2 celles:3 houffalize:5 hatten:2 nuremberg:1'), only('u_m18', 'u_m36', 'saintvith manhay celles'),
  // the armoured car regiments: Marmon-Herringtons from South Africa in the desert, Daimlers from the winter of 1942
  only('b_hum', 'b_mh', 'halfaya:1 sidirezegh:1 birhakeim:1 knightsbridge:1'), only('b_hum', 'b_daim', 'alamein:1 tebaga:1 primosole:1 salerno:1 termoli:1 villersbocage:1 coriano:1 nijmegen:1 oosterbeek:1 overloon:1 goch:1'),
  // the first months of the war: the A10 of the 1st and 2nd Armoured Divisions, the Matilda I of the 4th Royal Tank Regiment, the FCM 36 of the 7th tank battalion, the M11/39 in Egypt and Eritrea
  only('b_mat', 'b_a10i', 'calais:1'), only('b_mat', 'b_mat1', 'arras:2'), only('f_h39', 'f_fcm', 'sedan:3'), only('i_m13', 'i_m11', 'sidibarrani:1 bardia:1'),
  // Panzerjäger-Regiment 656 at Ponyri and Zaporizhzhia, Sturmpanzer-Abteilung 216 there and at Anzio; the Hungarian 2nd Armoured Division
  only('g_tiger', 'g_ferd', 'ponyri:1 zaporizhzhia:1'), only('g_stug', 'g_brum', 'ponyri:1 aprilia:1'), only('g_pz4', 'h_tur', 'torda:1@Hungarian'),
  // the American army: the first Pershings at the Ludendorff bridge, the heavy Shermans that led the 4th Armored Division to Bastogne, the last Lees in Tunisia
  only('u_m4', 'u_m26', 'remagen:1'), only('u_m4', 'u_m4j', 'bastogne:1@4th'), only('u_m4', 'u_lee', 'thala:2'),
  // sent to the Soviet Union: Lees with the 6th Guards Army, Churchills of the 18th Tank Corps and in the Kuban
  only('r_t34', 'r_lee', 'cherkasskoye:1@245th'), only('r_t34', 'r_chup', 'prokhorovka:1@18th'), only('b_chu', 'r_chu', 'krymskaya'),
  // the Red Army: the last T-35 of the 34th Tank Division, the BT-5 beside the BT-7, the KV-1S from the winter of Stalingrad, the ISU-122 beside the ISU-152
  only('r_t26', 'r_t35', 'dubno:1@34th'), only('r_bt7', 'r_bt5', 'summa:1 raseiniai:1 dubno:3 smolensk:2 uman:1 yelnya:1 luga:1'), only('r_kv1', 'r_kv1s', 'ring:2'), only('r_isu', 'r_isu122', 'budapest:1 poznan:1 konigsberg:1 berlin:1 elbing:1 ostrava:1'),
  // the British and Canadian armies: flame-throwers of the 141st Regiment and the Fife and Forfar Yeomanry, Staghounds of the armoured car regiments, the light tanks that landed by glider
  only('b_chu', 'b_croc', 'brest denbosch goch:2 groningen'), only('b_hum', 'b_stag', 'cassino:1@Canadian argenta woensdrecht:1@4th'), only('b_hum', 'b_loc', 'hamminkeln'),
  // Poland's British tanks; the heavy tank destroyer battalions: 655 at Orsha, 525 in Italy, 512 at Remagen
  only('p_7tp', 'p_vic', 'jordanow:1@121st tomaszow'), only('g_stug', 'g_nas', 'orsha:1 cassino:1'), only('g_pz5', 'g_jtig', 'remagen:1@11th'),
  // the 112th and 113th Light Tank Companies held Brześć with tanks of 1918; amphibious scouts of the Red Army; KV-85 regiments in the south
  only('p_tks', 'p_ft', 'brzesc'), only('r_ba10', 'r_t38', 'suomussalmi:1 dubno:1@19th raseiniai:1@12th'), only('r_t34', 'r_kv85', 'melitopol:1@19th perekop44:1'),
  // self-propelled guns: Bishops with the 23rd Armoured Brigade and in Sicily, Archers from the winter of 1944, howitzers of the cavalry squadrons, the 601st and 805th Tank Destroyer Battalions
  only('b_25pdr', 'b_bis', 'alamein:1@9th primosole:1@69th'), only('b_17', 'b_arc', 'goch:1'), only('u_m7', 'u_m8h', 'celles:1 clervaux manhay'), only('u_57', 'u_gmc', 'thala:1@1st thala:1@19th'),
  // Panzerjäger-Abteilungen 616, 670 and 521 in Russia, one more on the Somme, 605 in Africa; Sturmmörser-Kompanie 1002 behind the Reichswald
  only('g_37', 'g_pj1', 'amiens:1@10th raseiniai:1@6th uman:1@16th lokhvytsia:1@3rd'), only('g_50', 'g_pj1d', 'tobruk41:1@5th halfaya:1@5th'), only('g_werfer', 'g_stig', 'hochwald:1'),
  // the Hungarian 2nd Armoured Division, and the assault gun battalions in Budapest
  only('g_222', 'h_tol', 'torda:1@Hungarian'), only('g_hetz', 'h_zri', 'budapest:1@Hungarian'),
].flat();
export const REAL = {};
for (const [b, from, to, n, who] of LIST) ((REAL[b] ||= {})[from] ||= []).push(who ? [to, n, who] : [to, n]);
// The units of a battle, [type, ...] each, with the true types in the place of the written ones: spread evenly, so that every group keeps some
export function truth(id, lists) {
  for (const [from, to] of Object.entries(REAL[id] || {})) for (const [type, n, who] of to) {
    const all = lists.flat().filter((u) => u[0] === from && (!who || u[3].name?.includes(who))), k = n || all.length; if (!all.length || k > all.length) throw new Error(`${id}: ${k} ${type} for ${all.length} ${from}`);
    for (let i = 0; i < k; i++) all[Math.floor(((i + 0.5) * all.length) / k)][0] = type;
  }
}
// where the attacker could already call up what came in the last winter
export const LATE_POOL = { houffalize: 'US45', remagen: 'US45' };
