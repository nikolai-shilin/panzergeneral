# The twelve battles

What follows the record, and what was bent to make a game of it.

| Battle | Date | Turn | One hex | Attacker |
| --- | --- | --- | --- | --- |
| **Kursk to Kharkov** | | | | |
| Cherkasskoye | 5 July 1943 | an hour | 600 m | German forces |
| Prokhorovka | 12 July 1943 | an hour | 700 m | Red Army |
| Belgorod | 3 to 5 August 1943 | part of a day | 900 m | Red Army |
| Kharkov | 18 to 23 August 1943 | part of a day | 900 m | Red Army |
| **Normandy** | | | | |
| Omaha Beach | 6 June 1944 | an hour | 400 m | US Army |
| Carentan | 10 to 13 June 1944 | part of a day | 400 m | US Army |
| Saint-Lô | 11 to 18 July 1944 | part of a day | 500 m | US Army |
| Mortain | 7 to 12 August 1944 | part of a day | 600 m | German forces |
| **The Ardennes** | | | | |
| Saint-Vith | 17 to 23 December 1944 | part of a day | 900 m | German forces |
| Bastogne | 19 to 26 December 1944 | part of a day | 900 m | German forces |
| Celles | 24 to 27 December 1944 | part of a day | 700 m | US Army |
| Houffalize | 9 to 16 January 1945 | part of a day | 800 m | US Army |

What happened on the day is told in the game after each battle, in the `after` line of its entry.

## Kursk to Kharkov

**Cherkasskoye.** The XLVIII Panzer Corps attacks the first Soviet belt after a night of storms. Großdeutschland has its new Panthers. The 1st Tank Army arrives in the afternoon.

**Prokhorovka.** The Germans took Hill 252.2 the day before and held Oktyabrsky and Komsomolets that morning. The Soviet attack began at about 08:30. A ditch at the foot of the hill broke up part of the tank attack, so it is on the map. Estimates of Soviet tank losses that day run from about 300 to over 400, against 60 to 80 German tanks damaged or destroyed.

**Belgorod.** The Soviet offensive of 3 August breaks through west of the city and frees it on the 5th.

**Kharkov.** The fight for the last railway and road west of the city, around Korotich and Lyubotin.

## Normandy

**Omaha Beach.** The strongpoints (WN 61 to WN 72) stand where they were. The bombers overshot, 27 of the 741st Tank Battalion's 29 swimming tanks were lost, and destroyers came within about 900 m of the shore. The map now reaches Pointe du Hoc. The villages did not all fall on the day, so taking them all is harder than what was achieved.

**Carentan.** The 101st Airborne crosses the causeway over flooded meadows. The 17th SS Division strikes back on the 13th, and the 2nd Armored Division arrives to stop it.

**Saint-Lô.** Hill 192, Hill 122 and the Martinville ridge come before the town.

**Mortain.** The German attack towards Avranches. The morning fog hinders aircraft at first. The battalion on Hill 314 is there.

## The Ardennes

**Saint-Vith.** The 7th Armored Division makes a horseshoe round the town. The 106th Division's two lost regiments are off the map to the east.

**Bastogne.** The ring of villages is held by the 101st Airborne with a few tanks, tank destroyers and guns. The sky clears on the turns for 23 December, when supplies were dropped. The Christmas attack comes from the north-west and the 4th Armored Division from the Assenois road, as they did.

**Celles.** The 2nd Armored Division closes the pocket round the point of the German advance, a few kilometres short of the Meuse.

**Houffalize.** The advance north from Bastogne through Foy and Noville to meet the First Army.

## Bent for play

- A unit stands for a battalion or a battery, give or take. There are far fewer than were there.
- Some places moved by up to a hex so that roads and villages fall in hex centres.
- One army fights all four battles of a campaign. In truth different divisions fought them.
- In a campaign the next battle comes even if history would have gone another way after your result.
- Unit values are our own tuning, not measurements.
- Officers' names are invented. The game shows no party symbols.

## How a battle is written down

Battles are in `lib/game/battles/`. `compose()` in `lib/game/data.js` turns an entry into what the rules use.

| Field | Meaning |
| --- | --- |
| `title`, `date`, `lead`, `brief`, `briefDef`, `after` | Texts: the title screen, the orders for each side, and what really happened. |
| `turns`; `hours` or `days` | How many turns, and what the clock says. `hours: ['05:00', 60]` is a start and minutes in a turn. |
| `attacker`, `start` | Who must take every objective, and who moves first. `A` is the Allied side, `G` the German side. |
| `edge` | The map edge each side comes from: `n`, `e`, `s` or `w`. |
| `sky`, `wet`, `snow`, `sun` | One letter of weather for each turn (`c` clear, `o` overcast, `r` rain or snow), mud, and the date and latitude for the light. |
| `names`, `roads`, `rails` | Extra places by hex, and lines through places. A place is a name from the map or a hex such as `'14,19'`. |
| `objectives`, `owned`, `rest` | The marked places, who holds what, and who holds everything else. |
| `dug`, `supply`, `income`, `pool` | Extra digging in, supply points at the start and each turn, and which equipment can be bought. |
| `units` | Groups: place, unit types, formation, experience. A group spreads over the free hexes round its place. |
| `waves` | Reinforcements by turn, with the message that announces them. |

## Read for this

Wikipedia: [Battle of Kursk](https://en.wikipedia.org/wiki/Battle_of_Kursk), [Prokhorovka](https://en.wikipedia.org/wiki/Battle_of_Prokhorovka), [Belgorod–Kharkov offensive](https://en.wikipedia.org/wiki/Belgorod%E2%80%93Kharkov_offensive_operation), [Omaha Beach](https://en.wikipedia.org/wiki/Omaha_Beach), [Carentan](https://en.wikipedia.org/wiki/Battle_of_Carentan), [Bloody Gulch](https://en.wikipedia.org/wiki/Battle_of_Bloody_Gulch), [Saint-Lô](https://en.wikipedia.org/wiki/Battle_of_Saint-L%C3%B4), [Operation Lüttich](https://en.wikipedia.org/wiki/Operation_L%C3%BCttich), [St. Vith](https://en.wikipedia.org/wiki/Battle_of_St._Vith), [Battle of the Bulge](https://en.wikipedia.org/wiki/Battle_of_the_Bulge), [Siege of Bastogne](https://en.wikipedia.org/wiki/Siege_of_Bastogne)
