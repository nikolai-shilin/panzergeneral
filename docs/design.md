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
| Experience and leaders | Five stars. A new star may bring a leader with one of six traits. |
| Reinforcements | Fresh units arrive on the turns that history sent them. |

## What is our own

- The setting: three real battles on real terrain, each with its own light, season and weather, turn by turn. See `battles.md`.
- The look: a 3D landscape you can turn and zoom, with formations that thin out as a unit loses strength. All models were made for this game or come from the owner's sailing game.
- The interface, unit values, combat formula, leader traits, hex maps and writing.

## Known limits

- Single battles, no campaign linking them.
- No paratroop drops, bridging or deployment phase.
- In computer against computer games of twelve seeds each, the attacker wins a little under half at Prokhorovka, two thirds at Omaha and a quarter at Bastogne. It needs human play to tune.
