# Hard Ground

An original turn-based hex wargame in 3D for the browser. It puts 288 battles of the Second World War on the real ground where they were fought, from Poland in 1939 to Berlin in 1945. 29 campaigns each follow one real army or army group on the way it went: Army Group North, Centre and South, the Western Front, the 62nd Army from Stalingrad to Berlin, the Eighth Army from Egypt to the Po, the US First Army, the Polish, French, Finnish, Greek and Italian armies, the Yugoslav Partisans and others. They have from 12 to 66 battles, in chapters by year and season, each with the objective the army was given, and can begin at any chapter. A win and a loss open different ways on. The units gain experience, skills and leaders as they go. Every battle can also be played on its own. The game belongs to the same genre as the classic "general" games of the 1990s, with its own name, maps, art, code and unit numbers.

Built with Next.js, React and Three.js.

## Run it

```
npm install
npm run dev        # http://localhost:3000
npm run build      # writes a static site to out/ that works from any folder or host
npm test           # rules tests, including computer against computer games
```

On Vercel, `vercel.json` runs plain `next build`: Vercel serves the scripts itself from `/_next/`, so `tools/relative.mjs`, which renames that folder for other hosts, would leave the page blank there.

Needs Node 20 or later. There is no server side: the whole game runs in the browser and saves there.

Visits are counted with Vercel Web Analytics (`app/layout.jsx`), one page view for each time the page is opened and no cookies. Only builds made on Vercel include it, so a local build or a copy on another host counts nothing.

## Where things are

| Path | What it holds |
| --- | --- |
| `lib/game/data.js` | Terrain, unit types and nations, and the campaigns put together from `routes.js`. Start here to change balance. |
| `lib/game/routes.js` | The campaigns: one real army each, with its chapters, objectives and battles. |
| `lib/game/before.js` | The campaigns by theatre from before December 2026. They are not on the menu; they are kept so that players can finish them. |
| `lib/game/battles/` | The battles, in one file for each theatre. `armies.js`, `routes.js`, `balkans.js`, `crete.js`, `crimea.js` and `fronts.js` hold those that were added for the campaigns of single armies. |
| `lib/game/balance.js` | A small correction for each battle, so that both sides can win it, found by `tools/balance.mjs`. |
| `lib/game/forces.js` | How many battalions were there and what one unit stands for, written by `tools/forces/table.mjs`. |
| `lib/game/theatres.js` | The campaign maps, a sheet for every few chapters, written by `tools/theatre/build.py`. The menu shows a chapter on them too. |
| `lib/game/maps.js` | The hex maps and rivers, written by `tools/terrain/hexmap.py`. |
| `lib/game/skills.js` | Experience, unit skills, leaders and their superior skills. |
| `lib/game/campaign.js` | The army between battles: what a result earns, losses, recruits, leaders. |
| `lib/game/engine.js`, `ai.js` | Every rule, and the computer opponent. Plain JSON state, no browser code. |
| `lib/game/levels.js`, `group.js`, `ways.js` | Difficulty, orders for several units at once, and the shortest way over the real ground. |
| `lib/three/ground.js` | Repaints the satellite picture as calm, bright fields when a battle loads. |
| `lib/three/land.js`, `scenery.js` | The ground and everything stood on it; the wall, roof and stone materials. |
| `lib/three/buildings.js`, `country.js`, `villages.js` | Houses, churches, town blocks, ruins and landmarks; which country builds how; where they stand. |
| `lib/three/details.js`, `ways.js`, `airfields.js` | Fences, yards, field works and harbours; roads and railways; airfields and their signs. |
| `lib/three/bridges.js` | Where roads and railways cross rivers, and the bridge that stands there. |
| `lib/three/trees.js`, `water.js` | Trees, bushes and reeds by country and season; the water of rivers, lakes, floods and the sea. |
| `lib/three/fields.js` | The farmland: which field grows what, by country and month. |
| `lib/three/meadow.js` | The fine grain of the ground, and the grass and grain that stand near the camera. |
| `public/scenery/leaves.webp` | Leaves, bark, boughs, reeds and grass for all plants, drawn by `tools/art/leaves.py` (Python with Pillow and NumPy). |
| `lib/three/edge.js` | Where the map ends: the cut along the outermost hexes. |
| `lib/three/sky.js`, `sea.js` | Sun, clouds, rain, snow and the sea. `atmosphere.js` is ryc-regatta's file, unchanged. |
| `lib/three/tanks.js`, `cars.js`, `lorries.js`, `guns.js`, `airframe.js`, `planes.js`, `ships.js` | The vehicles, guns, aircraft and ships, shaped from dimensions and photographs (`docs/vehicle-photos.md`). |
| `lib/three/build.js`, `parts.js`, `finish.js`, `models.js` | Modelling helpers, shared fittings, edges and baked shading, and the paint: wear, welds, panel joints, reflections, mud and snow. |
| `lib/three/viewer.js`, `stand.js` | "Look closer": one model on its own, to turn and zoom, and the field or sea it stands in. |
| `lib/three/soldiers.js`, `poses.js`, `arms.js` | Soldiers and vehicle crews: uniforms and kit, the postures and the run, and each army's own weapons. |
| `lib/three/pieces.js`, `motion.js` | How a unit stands on the map at each strength; how each vehicle and man drives, runs, turns, takes cover and falls. |
| `lib/three/effects.js`, `stage.js` | Smoke, fire and tracers; the camera, picking, labels and played moves. |
| `lib/play/` | A battle being played: orders, saving and the save file, the report on the enemy's turn, input, sound. |
| `components/`, `app/` | The panels and the page. |
| `lib/game/atlas.js`, `public/atlas/` | The maps of the main menu: one of Europe, and a small one of each campaign for the list, written by `tools/theatre/atlas.py`. |
| `lib/game/strips.js`, `public/sheets/` | The staff map of each battle for the main menu, large and small, taken from the game by `tools/art/sheets.mjs`. |
| `lib/play/atlas.js`, `components/Atlas.jsx` | What is drawn on the maps of the menu and where, for a window of any size. |
| `app/menu.css` | The steel look: the main menu, every window, and the notices, the attack forecast and the unit panel in a battle. |
| `public/art/` | A picture of each battle, taken from the game by `tools/art/paint.mjs`. The game itself no longer shows them. |
| `lib/three/baked.js`, `seats.js` | Loads the models made in Blender, and where the men in open vehicles sit. |
| `tools/blender/` | The Blender workshop, see [Models from Blender](#models-from-blender). |
| `public/terrain/`, `public/models/` | Built by `tools/terrain/build.py`, `tools/blender/bake.py` and, for the stand-in figures, `tools/figures/bake.mjs`. |
| `docs/` | [Design](docs/design.md), [the look](docs/style.md), [the battles](docs/battles.md), [data sources and licences](docs/data-sources.md). |

## Models from Blender

Blender runs without a window, as a Python module: Python 3.13 and `pip install bpy==5.3.1 pillow`.

1. Every vehicle, gun, aircraft and ship is a function in one of the files in `tools/blender` (`panzers.py`, `soviets2.py`, `guns.py`, `planes3.py`, `ships.py` and so on). `models.py` says which id is made by which function. They share the tools in `kit.py`, `tracks.py`, `air.py` and `guns.py`. The frame is metres: x forward, y up, z to the right. The older shapes in `lib/three` stay for the short time before a file has loaded, and say where turrets turn and crews stand (`more.js` for the newest types); `node tools/blender/export.mjs /tmp/js` writes `lib/three/seats.js` from them.
2. Soldiers are in `soldiers.py`; aircraft take their pilots from the same body (`cockpit.py`). Both need the body and the cloth first: `python tools/blender/figure.py` says how. The cavalry horse is in `horse.py`: joined volumes made one skin, then modelled.
3. `python tools/blender/bake.py <id> --quick` rounds the edges, works out shade, wear and dirt, and writes `<id>.bin`, `<id>.webp` and a second picture to `public/models/`. A vehicle takes about four minutes on one core. Without `--quick` it is smoother and much slower. The files hold points in steps of 1/4000 m, which reaches 8 m each way. A larger aircraft says `grain=3600`; the destroyer is handed over at a tenth of its size (`tenth`).
4. `shapes.py` stretches the hull and turret of a type onto its drawing by pairs (from, to) in metres, after the function has built it. See [Style](docs/style.md) for how to measure. The published sizes of the real ones stand in `sizes.py` and in [Sizes](docs/vehicle-sizes.md): `python tools/blender/sizes.py` lists every baked model that is off by more than 2%. A vehicle of which there are only photographs taken at an angle is measured with `bundle.py`, which finds the cameras of several of them at once; its head says how.
5. Add the id to `BAKED` in `lib/three/baked.js`. Until a file has loaded, or if it is missing, the game draws the older shape from `lib/three`.

## Adding a battle

1. Add an area to `tools/terrain/areas.json` and run `hexmap.py`, then `build.py`, in `tools/terrain`. The first draws the hex map from land cover, heights and rivers; the second makes the 3D ground. Corrections by hand go in `handmade.json`.
2. Write the battle in one of the files in `lib/game/battles/`. [The battles](docs/battles.md) explains the format. The order in the file is the order in time; add the battle to a chapter in `routes.js` to put it in a campaign.
3. Give its real forces in `tools/forces/forces.txt` and run `node tools/forces/table.mjs`. Run `tools/theatre/build.py` to put it on the campaign map, then `tools/theatre/atlas.py` for the maps of the menu. Build, then run `node tools/art/sheets.mjs <battle id>` for its staff map in the menu.
4. Run `node tools/balance.mjs <battle>`. It lets the computer play the battle against itself and writes the correction to `balance.js`.
5. Run `npm test`. It checks that places exist, nothing overlaps or starts in the water, and that the computer can play the battle from both sides.
