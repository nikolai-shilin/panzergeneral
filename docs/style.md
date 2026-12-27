# The look

Sober and close to life: true shapes and proportions, worn field paint, natural light, bright summer fields, pale desert or cold winter light, and a plain gray interface. On 25 December 2026 the game had a painted miniature style with ink outlines for a few hours; it was dropped because it looked like a cartoon. The art is our own.

## Models and land

- **Proportions are real.** No enlarged heads, turrets, guns or hands, and no outlines.
- **Paint** is `COATS` in `models.js`: muted service colours for each army and season. The shader fades and streaks them, wears the edges to primer and steel, and adds dust, mud and snow. `DESERT_` coats and the desert dress in `soldiers.js` are for battles in the desert and those marked `hot`.
- **Land.** Bright, natural and calm: big clean fields, tidy woods, pale roads, blue-green water. `ground.js` repaints the satellite picture when a battle loads: it smooths away small clutter, keeps the field edges, and gives each field a colour from a short list (`FIELDS`, `OTHER`) by how green or bare it is. Near and far land use the same lists, so a new map needs no work. Keep lone trees and scattered houses few. Tree kinds and colours are in `GROWS` in `trees.js`, house colours in `LOOKS` in `scenery.js`. Since 26 December 2026; it replaced the muted land of the day before.
- **Bridges** (`bridges.js`) stand wherever a road or a railway crosses a river, as long as the river is wide, with ramps down to both banks. Timber on piles in the east, stone arches in the west and south (brick for the British battles in the north-west), a steel truss in eastern towns, a steel arch where a place is named a bridge, an open truss with sleepers for railways. Units drive over them.
- **Trees** (`trees.js`) are real kinds: oak, birch, poplar, spruce, pine, and in the south olive, cypress and umbrella pine, with palms in the desert. Which grow where goes by season, look and latitude. Trees of a kind stand together. Each kind is built twice, `near` and `far`; what you mostly see is `far`, so judge a change there first.
- **Water** (`water.js`) is one calm surface for rivers, lakes, floods and the sea: a few soft ripples, the sky in it, lighter at the bank, no wave detail. Rivers and lakes are painted on the ground from a map of the distance to the bank, so they join without seams; `joinRivers()` leads loose ends on to the next water. Reeds and bushes stand along rivers. In winter there is ice along the banks, or all over where a battle has `ice`.
- **Movement** has weight. Every vehicle and man moves by himself (`motion.js`): tanks turn on their tracks, lorries steer, bodies rock when they start and stop, wheels, tracks and propellers turn by the distance covered. A posture only changes through the postures next to it (`PAIRS`), so nobody jumps. The moving parts are marked with `mark()` in `build.js` and moved in the shader.
- **Fire and smoke** (`effects.js`): a flash lasts a tenth of a second, fire under a second, then dark smoke that drifts with the wind. Shells and bombs throw up mostly earth; only burning vehicles make big flames. Smoke is lit by the sun and nearly colourless. Look at it from close by too: bright round discs look like a cartoon.
- **Air.** The haze in `sky.js` starts closer when the camera is low, which gives depth.
- **Hex marks** are a fine line and a faint wash, so that the ground stays in sight.

## Interface

- Flat **dark gray** panels (`--steel` #1f2224) and controls with a 1 px dark edge and small corners; mid gray paper for orders and reports (`.sheet.paper`: briefing, result, help, credits). No bevels, tilts, stamps or stencil letters.
- **Amber** only for the main action, **red** only for an attack. On maps and unit tags our own side is **blue** and the enemy **red**, whichever army you lead.
- **The map comes first.** In a battle there are no bars and no frame: one line of text at the top, and a column of small icon buttons at the right edge (`buttons()` in `components/Hud.jsx`, which the Controls screen also lists). The unit panel is small and opens only by a right click, a long press, a second tap or the I key. Objectives, the staff map and the hex grid are off until asked for.
- **Hex borders** are drawn only around the selected unit (pale) and what it can attack (red). Where it can go is lighter ground without edges. The shader is at the end of `ground()` in `lib/three/land.js`.
- **Unit tags** are small and half see-through: sign, strength, a thin strength line, stars above. **Flags** are plates that float over the edge of the town's hex nearest the viewer, with the name of the place under them (`Flags` in `lib/three/pieces.js`). They always face the viewer, and a unit's tag moves up to make room.
- Colours are the variables at the top of `app/globals.css`. Type: Sofia Sans Extra Condensed for titles, numbers and labels, Sofia Sans for text.
- Icons are solid shapes in `lib/play/symbols.js`, drawn by `components/Icon.jsx`: `ICONS` (24 by 24), and `SKILL_ICON` for skills. An icon never stands without a word or a label for screen readers; the buttons at the right edge show their name and key when pointed at.

## Adding things

- **A battle** needs `public/art/<battle id>.jpg`. Build, then run `node tools/art/paint.mjs <battle id>` and look at the picture. `<battle id>:3.6:1` tries another angle and another group of armour.
- **An army** needs a coat in `COATS`, a portrait background in `backdrop()` in `stage.js`, and a flag in `public/flags/`.
- **A unit type** gets its map symbol from its class; an exception goes in `ONE` in `lib/play/mapsigns.js`.
- **A skill** needs an entry in `SKILL_ICON`.

## Map markings

- Units carry the symbols of [FM 21-30](https://collections.nlm.nih.gov/catalog/nlm:nlmuid-1308032R-bk), *Conventional Signs, Military Symbols, and Abbreviations*, US War Department, October 1943 (public domain): chart 13 for the arm, chart 14 for the size, charts 26 to 40 for how they combine, chart 17 for the front line, paragraph 24 for blue and red. One set for every army, though each had its own.
- Size: a battalion (II) by default, a company or battery (I) for guns and Tigers, a section (two dots) for a machine-gun nest.
- Ours, not the manual's: the warship, the attack arrows and the rings round objectives. "TD" was for tank destroyers; we use it for every anti-tank unit.
- The staff map (`lib/play/staffmap.js`) draws a sheet from the real heights, land cover, rivers and roads, with a kilometre grid. The grid numbers are ours. The front line runs midway between the nearest units, and only counts enemies you can see. Arrows show attacks of this turn and the last, for this sitting only: they are not saved.
