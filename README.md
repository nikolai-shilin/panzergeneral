# Hard Ground

An original turn-based hex wargame in 3D for the browser. It puts 178 battles of the Second World War on the real ground where they were fought, in twelve campaigns: Poland (1939), Norway to Greece and Crete (1940 and 1941), Russia (1941), North Africa (1941 to 1943), Stalingrad (1942 and 1943), Kursk to Korsun (1943 and 1944), Sicily and Italy (1943 to 1945), Normandy and Brest (1944), Holland to the Rhine (1944 and 1945), the Ardennes (1944 and 1945), Hungary and Vienna (1944 and 1945) and the road to Berlin (1944 and 1945). Another 21 shorter campaigns, listed by year, follow a single army from battle to battle: among them the Winter War, ten Soviet armies and fronts and the Polish army in the east. A win and a loss lead to different next battles on the campaign map. One army goes through a campaign, and its units gain experience, skills and leaders on the way. Every battle can also be played on its own. It belongs to the same genre as the classic "general" games of the 1990s, with its own name, maps, art, code and unit numbers.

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

## Where things are

| Path | What it holds |
| --- | --- |
| `lib/game/data.js` | Terrain, unit types and the twelve campaigns with their paths. Start here to change balance. |
| `lib/game/armies.js` | The shorter campaigns that follow one army, battle by battle. |
| `lib/game/battles/` | The battles, one file for each campaign. |
| `lib/game/balance.js` | A small correction for each battle, so that both sides can win it, found by `tools/balance.mjs`. |
| `lib/game/forces.js` | How many battalions were there and what one unit stands for, written by `tools/forces/table.mjs`. |
| `lib/game/theatres.js` | The campaign maps, written by `tools/theatre/build.py`. |
| `lib/game/maps.js` | The hex maps and rivers, written by `tools/terrain/hexmap.py`. |
| `lib/game/skills.js` | Experience, unit skills, leaders and their superior skills. |
| `lib/game/campaign.js` | The army between battles: what a result earns, losses, recruits, leaders. |
| `lib/game/engine.js`, `ai.js` | Every rule, and the computer opponent. Plain JSON state, no browser code. |
| `lib/game/levels.js`, `group.js`, `ways.js` | Difficulty, orders for several units at once, and the shortest way over the real ground. |
| `lib/three/ground.js` | Repaints the satellite picture as calm, bright fields when a battle loads. |
| `lib/three/land.js`, `scenery.js` | The ground, woods, hedges, villages, roads and field works; the trees, houses and churches themselves. |
| `lib/three/sky.js`, `sea.js` | Sun, clouds, rain, snow and the sea. `atmosphere.js` and `ocean.js` are ryc-regatta's files, unchanged. |
| `lib/three/tanks.js`, `cars.js`, `guns.js`, `planes.js`, `ships.js` | The vehicles, guns, aircraft and ships, shaped from dimensions and photographs (`docs/vehicle-photos.md`). |
| `lib/three/build.js`, `parts.js`, `finish.js`, `models.js` | Modelling helpers, shared fittings, edges and baked shading, and the paint: wear, welds, panel joints, reflections, mud and snow. |
| `lib/three/viewer.js`, `stand.js` | "Look closer": one model on its own, to turn and zoom, and the field or sea it stands in. |
| `lib/three/soldiers.js`, `pieces.js` | Soldiers and vehicle crews, and how a unit stands on the map at each strength. |
| `lib/three/effects.js`, `stage.js` | Smoke, fire and tracers; the camera, picking, labels and played moves. |
| `lib/play/` | A battle being played: orders, saving and the save file, the report on the enemy's turn, input, sound. |
| `components/`, `app/` | The panels and the page. |
| `public/art/` | A picture of each battle, taken from the game by `tools/art/paint.mjs`. |
| `public/terrain/`, `public/models/` | Built by `tools/terrain/build.py` and `tools/figures/bake.mjs`. |
| `docs/` | [Design](docs/design.md), [the look](docs/style.md), [the battles](docs/battles.md), [data sources and licences](docs/data-sources.md). |

## Adding a battle

1. Add an area to `tools/terrain/areas.json` and run `hexmap.py`, then `build.py`, in `tools/terrain`. The first draws the hex map from land cover, heights and rivers; the second makes the 3D ground. Corrections by hand go in `handmade.json`.
2. Write the battle in one of the files in `lib/game/battles/`. [The battles](docs/battles.md) explains the format. The order in the file is the order in time; add the battle to the campaign's `tree` in `data.js` so that a path leads to it and on from it.
3. Give its real forces in `tools/forces/forces.txt` and run `node tools/forces/table.mjs`. Run `tools/theatre/build.py` to put it on the campaign map, and `tools/art/paint.mjs` for its picture.
4. Run `node tools/balance.mjs <battle>`. It lets the computer play the battle against itself and writes the correction to `balance.js`.
5. Run `npm test`. It checks that places exist, nothing overlaps or starts in the water, and that the computer can play the battle from both sides.
