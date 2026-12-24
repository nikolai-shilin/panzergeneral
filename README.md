# Saltmarch

An original turn-based hex wargame for the browser, set on the salt lagoons north of Crimea in 1943 and 1944. It belongs to the same genre as the classic "general" games of the 1990s, with its own name, battles, art, code and unit numbers.

## Play

```
npm start          # then open http://localhost:8080
npm run build      # or pack everything into dist/saltmarch.html and open that file
npm test           # rules tests, including computer against computer games
```

There is nothing to install. Running the tests and the build needs Node 20 or later, and `npm start` uses Python 3.

## Where things are

| File | What it holds |
| --- | --- |
| `src/data.js` | Terrain, units, leaders and battles. Start here to change balance or add a battle. |
| `src/engine.js` | Every rule. Plain JSON state, seeded random numbers, no browser code. |
| `src/ai.js` | The computer opponent. It sees only what its own units see. |
| `src/map.js`, `src/pieces.js` | The landscape and the unit miniatures, drawn in code. |
| `src/effects.js` | Flashes, explosions, smoke, wrecks, craters and tracks. |
| `src/ui.js` | Input, animation, panels and saved games. |
| `docs/design.md` | Genre research and the decisions made from it. |

## Adding a battle

Add an entry to `SCENARIOS` in `src/data.js`: 14 rows of 22 terrain letters, roads, towns, objectives and starting units. Add its id to `CAMPAIGN` to list it on the title screen. `npm test` checks that nothing overlaps or starts in the water.
