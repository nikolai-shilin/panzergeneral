# Numbers of the vehicles that stand in for others

A battle is written down with a small set of types, and `lib/game/real.js` says where another vehicle was there in truth. Until December 2026 such a vehicle had the numbers of the type it replaces. Now it has its own (`OWN` in that file), from what the real one was. The scale is that of all types in `lib/game/data.js`, and the numbers are our own tuning:

- **Defence** follows the front armour and its slope: 13 to 15 mm is 6 or 7, 30 mm 8, 50 mm 10 to 11, a sloped 45 to 50 mm 13, 75 to 80 mm all round 16 to 18, 100 mm 19, 200 mm 22.
- **Hard attack** follows what the gun goes through at 500 m: machine guns 2, 2 cm 4 to 5, 37 to 45 mm 7 to 8, 2-pounder 10 to 11, 75 and 76 mm of 1941 10 to 11, long 75 and 85 mm 13 to 14, 17-pounder and 90 mm 17 to 18, long 8.8 cm 20, 12.8 cm 23.
- **Soft attack** follows the weight of the shell, **initiative** the reach of the gun and how well the crew sees, **move** the speed across country, **fuel** the range.
- **Cost** follows from the rest.

The types that already were in the game keep their numbers: checked against the same articles, their order is right.

| Vehicle | Armour, gun, speed, range of the real one | Cost | Move | Init. | Soft | Hard | Air | Def. | Fuel | Before, as | Article |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Panzer I (`g_pz1`) | 13 mm, two machine guns, 37 km/h, 200 km | **85** (125) | 6 | **5** (7) | 7 | **2** (5) | 1 | **6** (8) | 42 | Panzer II | [Panzer I](https://en.wikipedia.org/wiki/Panzer_I) |
| Panzer 35(t) (`g_35t`) | 25 mm, 3.7 cm, 34 km/h, 190 km | **165** (180) | **5** (6) | 8 | 7 | 8 | 0 | **8** (9) | **40** (44) | Panzer 38(t) | [Panzer 35(t)](https://en.wikipedia.org/wiki/Panzer_35(t)) |
| Panzer II Luchs (`g_luchs`) | 30 mm, 2 cm, 60 km/h, 290 km | **150** (120) | **7** (9) | 6 | 6 | **5** (3) | **1** (2) | **8** (6) | **42** (45) | Sd.Kfz. 222 | [Panzer II](https://en.wikipedia.org/wiki/Panzer_II) |
| Sd.Kfz. 231 (`g_231`) | 15 mm, 2 cm, 85 km/h, 300 km | **125** (115) | 9 | 6 | 6 | 3 | 2 | **7** (6) | **43** (45) | Sd.Kfz. 222 | [Schwerer Panzerspähwagen](https://en.wikipedia.org/wiki/Schwerer_Panzersp%C3%A4hwagen) |
| Sd.Kfz. 231 (`g_232`) | 15 mm, 2 cm, 85 km/h, 300 km | **130** (120) | 9 | 6 | 6 | 3 | 2 | **7** (6) | **43** (45) | Sd.Kfz. 222 | [Schwerer Panzerspähwagen](https://en.wikipedia.org/wiki/Schwerer_Panzersp%C3%A4hwagen) |
| Puma (`g_puma`) | 30 mm, 5 cm L/60, 90 km/h, 1,000 km | **195** (120) | 9 | **8** (6) | 6 | **11** (3) | **0** (2) | **8** (6) | **70** (45) | Sd.Kfz. 222 | [Sd.Kfz. 234](https://en.wikipedia.org/wiki/Sd.Kfz._234) |
| Jagdpanzer IV (`g_jp4`) | 80 mm sloped, 7.5 cm L/70, 35 km/h, 210 km | **285** (230) | 5 | **9** (8) | 8 | **16** (13) | 0 | **14** (12) | 42 | StuG III G | [Jagdpanzer IV](https://en.wikipedia.org/wiki/Jagdpanzer_IV) |
| Jagdpanther (`g_jpth`) | 80 mm sloped, 8.8 cm L/71, 46 km/h, 260 km | **460** (420) | 6 | 11 | **10** (9) | **20** (17) | 0 | 16 | 38 | Panther | [Jagdpanther](https://en.wikipedia.org/wiki/Jagdpanther) |
| Nashorn (`g_nas`) | 30 mm hull and 10 mm above, 8.8 cm L/71, 42 km/h, 260 km | **330** (230) | 5 | **10** (8) | **9** (8) | **20** (13) | 0 | **8** (12) | **46** (42) | StuG III G | [Nashorn](https://en.wikipedia.org/wiki/Nashorn) |
| Ferdinand (`g_ferd`) | 200 mm, 8.8 cm L/71, 30 km/h, 150 km | **530** (480) | **3** (4) | **11** (12) | **10** (11) | **20** (18) | 0 | **22** (19) | **28** (34) | Tiger I | [Elefant](https://en.wikipedia.org/wiki/Elefant) |
| Jagdtiger (`g_jtig`) | 250 mm, 12.8 cm L/55, 34 km/h, 120 km | **620** (420) | **3** (6) | **10** (11) | **13** (9) | **23** (17) | 0 | **23** (16) | **22** (38) | Panther | [Jagdtiger](https://en.wikipedia.org/wiki/Jagdtiger) |
| Brummbär (`g_brum`) | 100 mm, 15 cm howitzer, 40 km/h, 210 km | **290** (230) | 5 | **5** (8) | **15** (8) | **10** (13) | 0 | **14** (12) | 42 | StuG III G | [Sturmpanzer IV](https://en.wikipedia.org/wiki/Sturmpanzer_IV) |
| Turán (`h_tur`) | 50 mm, 40 mm, 47 km/h, 165 km | **200** (270) | **6** (5) | **7** (9) | 9 | **10** (13) | 0 | **10** (13) | **38** (42) | Panzer IV H | [Turán (tank)](https://en.wikipedia.org/wiki/Tur%C3%A1n_(tank)) |
| Bf 110 (`g_110`) | twin-engined heavy fighter, faster and better armed than the Ju 87, smaller bombs | **300** (270) | **13** (10) | **7** (4) | **9** (12) | **7** (11) | **7** (1) | 8 | **66** (56) | Ju 87 B | [Messerschmitt Bf 110](https://en.wikipedia.org/wiki/Messerschmitt_Bf_110) |
| T-60 (`r_t60`) | 20 mm, 20 mm gun, 44 km/h, 450 km | **95** (130) | 6 | 5 | **5** (6) | **4** (7) | 0 | **8** (9) | 46 | T-70 | [T-60 tank](https://en.wikipedia.org/wiki/T-60_tank) |
| BT-5 (`r_bt5`) | 13 mm, 45 mm, 72 km/h | **145** (155) | 8 | 6 | 7 | 8 | 0 | **6** (7) | **40** (46) | BT-7 | [BT tank](https://en.wikipedia.org/wiki/BT_tank) |
| T-28 (`r_t28`) | 30 mm, short 76 mm, 43 km/h, 220 km | **215** (130) | 5 | 5 | **11** (7) | 8 | 0 | **10** (7) | 40 | T-26 | [T-28 tank](https://en.wikipedia.org/wiki/T-28_tank) |
| T-35 (`r_t35`) | 30 mm, short 76 mm and two 45 mm, 30 km/h, 150 km | **230** (130) | **4** (5) | **4** (5) | **12** (7) | 8 | 0 | **10** (7) | **30** (40) | T-26 | [T-35](https://en.wikipedia.org/wiki/T-35) |
| T-34 (1941) (`r_t34a`) | 45 mm sloped, 76 mm L-11, 53 km/h, two men in the turret | **225** (230) | 6 | **6** (7) | 9 | **10** (11) | 0 | 13 | 48 | T-34/76 |  |
| KV-1S (`r_kv1s`) | 75 to 82 mm, 76 mm, 43 km/h | **325** (340) | **5** (4) | 7 | 10 | 11 | 0 | **16** (18) | **38** (34) | KV-1 |  |
| KV-2 (`r_kv2`) | 75 mm and a high turret, 152 mm howitzer, 28 km/h | **370** (340) | **3** (4) | **4** (7) | **15** (10) | **13** (11) | 0 | 18 | **30** (34) | KV-1 |  |
| SU-76 (`r_su76`) | 35 mm, open, 76 mm ZiS-3, 45 km/h, 250 km | **195** (250) | 5 | 4 | **10** (12) | **10** (8) | 0 | **8** (11) | 42 | SU-122 | [SU-76](https://en.wikipedia.org/wiki/SU-76) |
| SU-85 (`r_su85`) | 45 mm sloped, 85 mm, 55 km/h, 280 km | **265** (275) | 6 | 9 | **9** (10) | 14 | 0 | **13** (14) | 48 | T-34/85 | [SU-85](https://en.wikipedia.org/wiki/SU-85) |
| SU-100 (`r_su100`) | 75 mm sloped, 100 mm, 48 km/h, 250 km | **340** (275) | 6 | **10** (9) | **11** (10) | **19** (14) | 0 | **15** (14) | **44** (48) | T-34/85 | [SU-100](https://en.wikipedia.org/wiki/SU-100) |
| ISU-122 (`r_isu122`) | 90 mm, 122 mm gun, 37 km/h, 220 km | **400** (390) | 4 | **6** (4) | **13** (16) | **18** (14) | 0 | 16 | 34 | ISU-152 | [ISU-122](https://en.wikipedia.org/wiki/ISU-122) |
| Sherman M4A2 (76) (`r_m4w`) | 51 to 64 mm sloped, 76 mm, 48 km/h, 160 km | **280** (275) | 6 | **10** (9) | 10 | 14 | 0 | **13** (14) | **40** (48) | T-34/85 | [M4 Sherman](https://en.wikipedia.org/wiki/M4_Sherman) |
| Valentine (`r_val`) | 65 mm, 2- or 6-pounder, 24 km/h, 140 km | **235** (130) | **4** (6) | **6** (5) | 6 | **11** (7) | 0 | **16** (9) | **36** (46) | T-70 | [Valentine tank](https://en.wikipedia.org/wiki/Valentine_tank) |
| Stuart (`r_stu`) | 51 mm, 37 mm, 58 km/h, about 110 km | **155** (130) | **7** (6) | **7** (5) | **7** (6) | **8** (7) | **1** (0) | 9 | **38** (46) | T-70 | [M3 Stuart](https://en.wikipedia.org/wiki/M3_Stuart) |
| M3 Lee (`r_lee`) | 51 mm sloped, 75 mm in the hull and 37 mm, 42 km/h, 193 km | **235** (230) | **5** (6) | **6** (7) | **11** (9) | 11 | 0 | 13 | **44** (48) | T-34/76 | [M3 Lee](https://en.wikipedia.org/wiki/M3_Lee) |
| Lend-Lease Churchill (`r_chu`) | 102 mm, 6-pounder, 25 km/h, about 145 km | **320** (330) | 4 | 7 | **7** (10) | **12** (11) | 0 | 18 | 34 | Churchill | [Churchill tank](https://en.wikipedia.org/wiki/Churchill_tank) |
| Lend-Lease Churchill (`r_chup`) | 102 mm, 6-pounder, 25 km/h, about 145 km | **320** (230) | **4** (6) | 7 | **7** (9) | **12** (11) | 0 | **18** (13) | **34** (48) | T-34/76 | [Churchill tank](https://en.wikipedia.org/wiki/Churchill_tank) |
| Yak-9 (`r_yak9`) | lighter than the La-5FN, one 20 mm cannon, about 590 km/h | **295** (320) | **13** (14) | 9 | 4 | 3 | **12** (13) | 9 | 70 | La-5FN | [Yakovlev Yak-9](https://en.wikipedia.org/wiki/Yakovlev_Yak-9) |
| Pe-2 (`r_pe2`) | fast twin-engined bomber, 540 km/h, without the armour and cannon of the Il-2 | **335** (340) | **13** (11) | 5 | **12** (11) | **9** (13) | 4 | **9** (11) | **64** (60) | Il-2 | [Petlyakov Pe-2](https://en.wikipedia.org/wiki/Petlyakov_Pe-2) |
| M3 Lee (`u_lee`) | 51 mm sloped, 75 mm in the hull and 37 mm, 42 km/h, 193 km | **235** (240) | **5** (6) | **6** (7) | **11** (10) | 11 | 1 | 13 | **44** (46) | M4 Sherman | [M3 Lee](https://en.wikipedia.org/wiki/M3_Lee) |
| Sherman (76) (`u_m4w`) | 51 to 64 mm sloped, 76 mm, 48 km/h, 160 km | **270** (240) | 6 | **8** (7) | **9** (10) | **14** (11) | 1 | 13 | 46 | M4 Sherman | [M4 Sherman](https://en.wikipedia.org/wiki/M4_Sherman) |
| Sherman Jumbo (`u_m4j`) | 102 mm hull, 152 mm turret, 75 mm, 35 km/h, 160 km | **320** (240) | **5** (6) | 7 | 10 | 11 | 1 | **17** (13) | **42** (46) | M4 Sherman | [M4 Sherman variants](https://en.wikipedia.org/wiki/M4_Sherman_variants) |
| M26 Pershing (`u_m26`) | 102 mm sloped, 90 mm, 40 to 48 km/h, 160 km | **440** (240) | **5** (6) | **10** (7) | **11** (10) | **18** (11) | 1 | **17** (13) | **38** (46) | M4 Sherman | [M26 Pershing](https://en.wikipedia.org/wiki/M26_Pershing) |
| M10 (`u_m10`) | 57 mm at most, open turret, 3-inch, 40 to 48 km/h, 320 km | **235** (250) | **6** (8) | **9** (10) | **7** (6) | **14** (15) | 1 | **11** (9) | **52** (50) | M18 Hellcat | [M10 tank destroyer](https://en.wikipedia.org/wiki/M10_tank_destroyer) |
| M36 (`u_m36`) | 51 mm, open turret, 90 mm, 42 km/h, 240 km | **290** (250) | **6** (8) | 10 | **8** (6) | **17** (15) | 1 | **11** (9) | **48** (50) | M18 Hellcat | [M36 tank destroyer](https://en.wikipedia.org/wiki/M36_tank_destroyer) |
| Cruiser Mk II (`b_a10`) | 30 mm, 2-pounder, 26 km/h, 160 km | **150** (190) | **5** (7) | 7 | 6 | 10 | 0 | **8** (10) | **36** (42) | Crusader | [Cruiser Mk II](https://en.wikipedia.org/wiki/Cruiser_Mk_II) |
| Cruiser Mk II (`b_a10i`) | 30 mm, 2-pounder, 26 km/h, 160 km | **150** (310) | **5** (4) | 7 | 6 | **10** (11) | 0 | **8** (18) | **36** (32) | Matilda II | [Cruiser Mk II](https://en.wikipedia.org/wiki/Cruiser_Mk_II) |
| Cruiser Mk IV (`b_a13`) | 30 mm, 2-pounder, 48 km/h, 140 km | **165** (190) | 7 | 7 | 6 | 10 | 0 | **8** (10) | **36** (42) | Crusader | [Cruiser Mk IV](https://en.wikipedia.org/wiki/Cruiser_Mk_IV) |
| Stuart (`b_stu`) | 51 mm, 37 mm, 58 km/h, about 110 km | **170** (190) | **8** (7) | 7 | **7** (6) | **8** (10) | **1** (0) | 10 | **36** (42) | Crusader | [M3 Stuart](https://en.wikipedia.org/wiki/M3_Stuart) |
| Matilda I (`b_mat1`) | 60 mm, one machine gun, 13 km/h, 130 km | **160** (310) | **3** (4) | **4** (7) | **5** (6) | **2** (11) | 0 | **17** (18) | **30** (32) | Matilda II | [Matilda I (tank)](https://en.wikipedia.org/wiki/Matilda_I_(tank)) |
| Valentine (`b_val`) | 65 mm, 2-pounder, 24 km/h, 140 km | **265** (310) | 4 | 7 | 6 | 11 | 0 | **16** (18) | **36** (32) | Matilda II | [Valentine tank](https://en.wikipedia.org/wiki/Valentine_tank) |
| Cromwell (`b_crom`) | 76 mm, 75 mm, 64 km/h, 270 km | **250** (240) | **7** (6) | **8** (7) | 10 | 11 | 1 | 13 | **48** (46) | Sherman | [Cromwell tank](https://en.wikipedia.org/wiki/Cromwell_tank) |
| Churchill Crocodile (`b_croc`) | 152 mm, 75 mm and a flamethrower, 20 km/h, with a fuel trailer | **400** (330) | 4 | 7 | **16** (10) | 11 | 0 | **20** (18) | **30** (34) | Churchill | [Churchill Crocodile](https://en.wikipedia.org/wiki/Churchill_Crocodile) |
| Achilles (`b_ach`) | 57 mm at most, open turret, 17-pounder, 51 km/h, 300 km | **300** (330) | 6 | 10 | **7** (8) | 17 | 0 | **11** (13) | **50** (44) | Sherman Firefly | [17pdr SP Achilles](https://en.wikipedia.org/wiki/17pdr_SP_Achilles) |
| M22 Locust (`b_loc`) | 12.5 mm, 37 mm, 64 km/h, 217 km, on tracks | **130** (120) | **7** (9) | **7** (6) | 6 | **8** (4) | 1 | 7 | **40** (48) | Humber armoured car | [M22 Locust](https://en.wikipedia.org/wiki/M22_Locust) |
| Staghound (`b_stag`) | 44 mm at most, 37 mm, 89 km/h, 724 km | **165** (120) | 9 | **7** (6) | **7** (6) | **8** (4) | **2** (1) | **9** (7) | **62** (48) | Humber armoured car | [T17 Armored Car](https://en.wikipedia.org/wiki/T17_Armored_Car) |
| Daimler (`b_daim`) | 16 mm, 2-pounder, 80 km/h, 320 km | **145** (120) | 9 | **7** (6) | **5** (6) | **10** (4) | **0** (1) | 7 | 48 | Humber armoured car | [Daimler Armoured Car](https://en.wikipedia.org/wiki/Daimler_Armoured_Car) |
| Marmon-Herrington (`b_mh`) | 12 mm (20 mm on later ones), machine guns and an anti-tank rifle, 80 km/h, 320 km | **105** (120) | 9 | 6 | **5** (6) | **3** (4) | 1 | **6** (7) | 48 | Humber armoured car | [Marmon-Herrington Armoured Car](https://en.wikipedia.org/wiki/Marmon-Herrington_Armoured_Car) |
| Spitfire (`b_spit`) | Mk V to IX: faster and climbs better than the Hurricane, two cannon, shorter range | **330** (300) | **14** (13) | **10** (9) | 4 | 3 | **13** (12) | 9 | **60** (62) | Hurricane | [Supermarine Spitfire](https://en.wikipedia.org/wiki/Supermarine_Spitfire) |
| Renault R35 (`f_r35`) | 43 mm, short 37 mm, 20 km/h, 130 km | **170** (175) | **4** (5) | 5 | 6 | 6 | 0 | 12 | **34** (38) | Hotchkiss H39 | [Renault R35](https://en.wikipedia.org/wiki/Renault_R35) |
| FCM 36 (`f_fcm`) | 40 mm sloped, short 37 mm, 24 km/h, 225 km | 175 | **4** (5) | 5 | 6 | **5** (6) | 0 | 12 | **44** (38) | Hotchkiss H39 | [FCM 36](https://en.wikipedia.org/wiki/FCM_36) |
| Dewoitine D.520 (`f_d520`) | about 560 km/h with a 20 mm cannon, longer range than the M.S.406 | **295** (260) | **13** (12) | **9** (7) | 3 | 3 | **12** (10) | 8 | **66** (60) | MS.406 | [Dewoitine D.520](https://en.wikipedia.org/wiki/Dewoitine_D.520) |
| M11/39 (`i_m11`) | 30 mm, 37 mm in the hull, 32 km/h, 200 km | **135** (165) | 5 | **4** (6) | **7** (6) | **6** (8) | 0 | **8** (9) | 40 | M13/40 | [Fiat M11/39](https://en.wikipedia.org/wiki/Fiat_M11%2F39) |
| Vickers E (`p_vic`) | 13 mm, short 47 mm, 35 km/h, 160 km | **150** (175) | 5 | **6** (7) | **8** (6) | **7** (9) | 0 | 8 | **42** (40) | 7TP | [Vickers 6-Ton](https://en.wikipedia.org/wiki/Vickers_6-Ton) |

Bold numbers changed; the earlier ones stand in brackets. The battles these vehicles are in were played again by the computer against itself, and `lib/game/balance.js` was brought up to date where one side had become too strong.
