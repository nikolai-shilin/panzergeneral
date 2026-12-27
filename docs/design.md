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
| Zones of control, hidden units | Ground moves stop beside an enemy. Moving into an unseen enemy, or into a hex beside one, is an ambush: the enemy fires first, by surprise, and the unit's move and attack are over for the turn. It is the same for both sides, for recon and for ships. Aircraft are only ambushed in passing by fighters and anti-air guns. Unseen means not seen when the order was given. A leader who "slips through" is not caught in passing. |
| Recon | Moves in several bounds and is slowed, not stopped, by enemies. |
| Supply | Ammunition and fuel, reduced for each enemy next door. |
| Supply points | Earned each turn, for captures and for destroyed units. Spent on units, replacements and new equipment. |
| Experience | Five stars. Each star brings one skill to choose from eleven, with up to three grades each. |
| Leaders | A new star may bring an officer with three superior skills, out of fourteen. The first always suits the officer's own arm. |
| Campaigns | 24 campaigns of 12 to 66 battles. Each follows one real army or army group, in chapters by year and season. One army of up to 36 units goes through it. See below. |
| Rivers | Slow to cross. A road crosses on a bridge. |
| Airfields | Aircraft refit within two hexes of their own map edge, where the airfields are drawn. They refill there at the start of a turn. |
| Reinforcements | Fresh units arrive on the turns that history sent them. |

## What is our own

- The setting: 258 real battles on real terrain, each with its own light, season and weather, turn by turn. See `battles.md`.
- The look: true to life in shape and paint, with a plain gray interface, described in [the look](style.md). A 3D landscape you can turn and zoom, with formations that thin out as a unit loses strength. All models were made for this game or come from the owner's sailing game.
- The interface, unit values, combat formula, skills, leaders, hex maps and writing.

## Campaigns

- The army keeps its strength, experience, skills and leaders from one battle to the next. Units marked as on loan belong to one battle only.
- Every unit gains experience for the result: 60, 45 or 30 for a decisive, clear or narrow victory, and 15, 10 or 5 for a defeat. It gains more for what it did: units destroyed, places taken and damage done.
- A victory brings more supply and a better chance of a new leader. The first battle always finds one.
- Between battles supply buys new units, better equipment and replacements. Recruits are cheap and thin out experience. Trained men cost double and do not.
- A destroyed unit may come back as a cadre at strength 3. Its leader may survive and take over another unit of the same arm.
- A defeat can be fought again, or accepted.
- The enemy does not grow with the stages. It meets the player as experienced and as strong as the real formations were.
- A campaign is the way of one real army, and it never leaves it for another. `lib/game/routes.js` has the chapters, each with a season, the name the army bore then, its objective and its battles in the order of time. The campaign can begin at any chapter, with the units that stood in that chapter's first battle.
- The next battle always follows. After a victory the player can also pass over it. After an accepted defeat the player can also give up the chapter and go on with the next one, where the army stood after falling back. Paths only lead forward in time.
- Win half of a chapter's battles, rounded up, and its objective is reached. That brings 250 supply, once. How the campaign closes goes by how many of the chapters it entered reached theirs.
- The names of the army groups changed. North became Centre after Poland and France, and A became South. The campaign keeps to the headquarters and gives the name of the time in the chapter.
- The twelve campaigns by theatre that were on the menu until December 2026 mixed different armies. They are gone from the menu, but who has one under way can finish it (`lib/game/before.js`).
- Between battles a unit can also be upgraded: new equipment of its own arm, or a skill for the stars it earned.
- Campaigns saved when battles came in a row still load: `mend()` in `campaign.js` leaves the player in the battle they are in, and from there they follow the paths.

## Levels

- The enemy always has its real count and plays the same way on every level. The player has the real count on Hard, a quarter more units on Normal and half as many again on Easy (`LEVELS` in `lib/game/levels.js`). Normal is the default.
- The extra units come evenly from the battle's own list, reinforcements included, and stand beside the ones they take after. Ships and machine gun nests are not doubled. Experience and strength stay as the record has them. Where a beach is full, the rest land when there is room (`due` in the state).
- The limit on units rises with the level, so that a bigger army can still buy.
- `newGame` without a level gives the real count. That is what a battle or campaign begun before there were levels goes on with.
- A campaign keeps its level (`C.level`) and it can be changed before each battle.

## Turns

- **Placing the troops.** Before the first turn (`deploy` in the state, the list of hexes) the player moves ground units about within two hexes of where they start, never within three of the enemy, or lets two change places. Troops in the surf change places only with each other. What the troops see does not change while they are being placed.
- **Groups** (`lib/game/group.js`). A group is the formation near the selected unit. `march` moves the nearest first and stops at contact, `assault` fires guns first and leaves out whoever would lose far more than it does. Both use only the orders a player could give one by one, by the same rules.
- **The enemy's turn** can be skipped at any time or always. The rest of it then happens without being shown (`pass` in `lib/play/session.js`), and a report built from the same events (`lib/play/news.js`) lists what the player's side knows.
- **The camera** comes back at the start of the player's turn to where the player last looked, or to the nearest own unit when none is there (`home`).

## The save file

- The browser keeps three things: the campaign, its battle and a single battle. The save file (`lib/play/saves.js`) is all three as JSON. Loading one replaces all three, after a question.
- A file comes from outside, so every name in it is checked against the game's own tables before anything is replaced. A new field in the state that the game looks up or draws needs its check in `battleOk` or `campaignOk`.

## Size and numbers

- The number of ground units in each battle, reinforcements included, is the real number of battalions divided by what one unit stands for: a company, half a battalion, a battalion, two battalions or a regiment, the same on both sides. `forces.md` compares them one by one. `tools/forces/check.py` and `table.mjs` check it.
- Each formation has its own experience (green to picked) and strength (as a share of its full numbers).
- The size of a map follows from the number of units, about eight hexes for each, from 24 by 16 hexes at Best to 48 by 32 at Stalingrad.

## Known limits

- No paratroop drops or bridge building.
- Inside a frame that forbids downloads, saving to a file does nothing. On the site itself it works.
- Balance has only been measured with the computer on both sides, twelve games for each battle. `tools/balance.mjs` looks for the correction in `lib/game/balance.js` with which the attacker wins between a third and two thirds of them, by supply, income, turns, digging in and the number of places needed, never by the troops. Twelve games are a small sample (`--check` measures again with other games). Before units were ambushed in passing, with the computer also on the player's side, in 113 of the battles from both sides, it won 51% of the games on Hard, 79% on Normal and 96% on Easy. It needs human play to tune.
- The frame rate has not been measured on a real phone or graphics card.
