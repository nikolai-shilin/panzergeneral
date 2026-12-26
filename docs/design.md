# Design notes

## What we looked at

Panzer General II (SSI, 1997) and the open community documentation around it, to understand what makes the genre work. Rules were summarised, not copied. No files, text, artwork, maps or unit statistics from it are used here.

- [Panzer General II on Wikipedia](https://en.wikipedia.org/wiki/Panzer_General_II)
- [OpenPanzer manual](https://nicupavel.github.io/openpanzer-manual)
- [A player strategy guide](https://www.peachmountain.com/5star/PG2_StrategyGuide.asp)

## Genre rules and how Hard Ground handles them

| Idea | In Hard Ground |
| --- | --- |
| Ten-strength units, one shot per point | Same scale. Each shot can destroy a point, pin it or miss. Pinned points do not shoot until the turn ends. |
| Initiative | The faster side fires first and faces fewer return shots. Armour loses its reach in towns and woods. |
| Entrenchment | Terrain gives a base and waiting adds up to 4. Attacks wear it down. Engineers ignore most of it. |
| Rugged defence | A chance shown before the attack, rising with entrenchment and the defender's experience. |
| Support fire | Artillery, anti-tank, anti-air and fighters cover units next to them. |
| Overrun | Tanks destroy broken units in open ground and keep their attack. |
| Zones of control, hidden units | Ground moves stop beside an enemy. Moving into an unseen unit is an ambush. |
| Recon | Moves in several bounds and is slowed, not stopped, by enemies. |
| Supply | Ammunition and fuel, reduced for each enemy next door. |
| Supply points | Earned each turn, for captures and for destroyed units. Spent on units, replacements and new equipment. |
| Experience | Five stars. Each star brings one skill to choose from eleven, with up to three grades each. |
| Leaders | A new star may bring an officer with three superior skills, out of fourteen. The first always suits the officer's own arm. |
| Campaigns | Four to six battles in a row with one army of up to 24 units. See below. |
| Rivers | Slow to cross. A road crosses on a bridge. |
| Reinforcements | Fresh units arrive on the turns that history sent them. |

## What is our own

- The setting: 47 real battles on real terrain, each with its own light, season and weather, turn by turn. See `battles.md`.
- The look: true to life in shape and paint, with a plain gray interface, described in [the look](style.md). A 3D landscape you can turn and zoom, with formations that thin out as a unit loses strength. All models were made for this game or come from the owner's sailing game.
- The interface, unit values, combat formula, skills, leaders, hex maps and writing.

## Campaigns

- The army keeps its strength, experience, skills and leaders from one battle to the next. Units marked as on loan belong to one battle only.
- Every unit gains experience for the result: 60, 45 or 30 for a decisive, clear or narrow victory, and 15, 10 or 5 for a defeat. It gains more for what it did: units destroyed, places taken and damage done.
- A victory brings more supply and a better chance of a new leader. The first battle always finds one.
- Between battles supply buys new units, better equipment and replacements. Recruits are cheap and thin out experience. Trained men cost double and do not.
- A destroyed unit may come back as a cadre at strength 3. Its leader may survive and take over another unit of the same arm.
- A defeat can be fought again, or accepted. Two accepted defeats end the campaign.
- The enemy gains experience with every stage too.
- A campaign keeps the list of its battles from the day it begins (`battles` in its saved state). `mend()` in `campaign.js` gives a list to campaigns saved before there was one. Battles added to the game later never move the battle a player is in.

## Known limits

- No paratroop drops, bridge building or deployment phase.
- The campaigns run in a straight line. A result changes the army and the ending, not which battle comes next.
- Balance has only been measured with the computer on both sides, ten games for each battle. The attacker won 1 of 10 at Cherkasskoye, 3 at Prokhorovka, 2 at Belgorod, 2 at Kharkov, 8 at Omaha, 2 at Carentan, 6 at Saint-Lô, 5 at Mortain, 3 at Saint-Vith, 2 at Bastogne, 8 at Celles and 9 at Houffalize. Of the battles added on 26 December 2026: 6 at Kock, 7 at Maleme, 3 at Yelnya, 5 at Sidi Rezegh, 3 at Knightsbridge, 2 at El Alamein, 6 at Tebaga Gap, 2 at Kalach, 4 at Stalingrad, 5 at Verkhne-Kumsky, 5 at Tatsinskaya, 3 at Kyiv, 8 at Primosole Bridge, 3 at Salerno, 6 at Ortona, 6 at Monte Cassino, 6 at Chambois, 5 at Krinkelt, 7 at Bobruisk, 3 at Studzianki, 8 at the Seelow Heights and 5 in Berlin. The computer defends better than it attacks. It needs human play to tune.
- The frame rate has not been measured on a real phone or graphics card.
