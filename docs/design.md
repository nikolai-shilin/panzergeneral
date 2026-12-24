# Design notes

## What we looked at

Panzer General II (SSI, 1997) and the open community documentation around it, to understand what makes the genre work. Rules were summarised, not copied. No files, text, artwork, maps or unit statistics from it are used here.

- [Panzer General II on Wikipedia](https://en.wikipedia.org/wiki/Panzer_General_II)
- [OpenPanzer manual](https://nicupavel.github.io/openpanzer-manual)
- [A player strategy guide](https://www.peachmountain.com/5star/PG2_StrategyGuide.asp)

## Genre rules and how Saltmarch handles them

| Idea | In Saltmarch |
| --- | --- |
| Ten-strength units, one shot per point | Same scale. Each shot can destroy a point, pin it or miss. Pinned points do not shoot until the turn ends. |
| Initiative | The faster side fires first and faces fewer return shots. Armour loses its reach in towns and woods. |
| Entrenchment | Terrain gives a base and waiting adds up to 4. Attacks wear it down. Sappers ignore most of it. |
| Rugged defence | A chance shown before the attack, rising with entrenchment and the defender's experience. |
| Support fire | Artillery, anti-tank, anti-air and fighters cover units next to them. |
| Overrun | Tanks destroy broken units in open ground and keep their attack. |
| Zones of control, hidden units | Ground moves stop beside an enemy. Moving into an unseen unit is an ambush. |
| Recon | Moves in several bounds and is slowed, not stopped, by enemies. |
| Supply | Ammunition and fuel, reduced for each enemy next door. |
| Prestige | Earned each turn, for captures and for destroyed units. Spent on units, replacements and new equipment. |
| Experience and leaders | Five stars. A new star may bring a leader with one of six traits. |
| Campaign | Survivors carry over. Faster wins earn more prestige. |

## What is our own

- The setting: three invented battles on tidal lagoons, where wading is slow and dangerous and one causeway carries the road.
- The look: a sunlit landscape seen straight down from the air, with autumn, winter and spring palettes, and painted miniatures in plan view. Everything is drawn in code.
- The interface, unit values, combat formula, leader traits, maps and writing.

## Known limits

- The campaign is a straight line of three battles, played from the Soviet side.
- There are no paratroops, bridging units, ships or deployment phase.
- Balance has been checked with computer against computer games, where the defender usually wins. It needs human play to tune.
