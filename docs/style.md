# The look

A table of hand-painted miniatures with an ink outline, and an interface made of the same stuff in gray steel. Vehicles stay true to the real ones in shape; the paint, the light and the land are simplified. The art is our own.

## Models and land

- **Light in steps.** `lib/three/paint.js` changes Three's own light so that every lit material goes from light to shade in flat steps. It works on any `MeshStandardMaterial`, so a new model needs nothing.
- **Ink lines.** `hull(geometry)` and `ink()` in the same file draw a dark shell behind a model. `pieces.js` adds it to units, `land.js` to houses and field works. Far from the camera the lines are left out.
- **Clean paint.** `COATS` in `models.js` holds the colours of each army and season. Camouflage has crisp edges; edges are lighter, corners darker, mud and snow are flat shapes.
- **Bigger where it counts.** Gun barrels and turrets are a little larger than life, and so are heads, hands and weapons (`enlarge()` in `soldiers.js`), so that a unit reads on a phone.
- **Land.** The satellite picture is laid on with a brush: bent, evened out and capped in brightness. The sea has flat depth bands, painted wavelets and hard-edged foam.

## Interface

- **Gray steel** for panels, buttons and the workshop screens; **gray paper** for orders and reports (`.sheet.paper`: briefing, result, help, credits).
- **Amber** is only for the main action, **red** only for an attack. Unit tags carry the colour of the army. Green, amber and red bars show condition.
- Everything has a 2 px ink border and light in two flat tones. Buttons have a lip and go down when pressed.
- Colours are the variables at the top of `app/globals.css`. Type: Saira Stencil for titles, Sofia Sans Extra Condensed for numbers and labels, Sofia Sans for text.
- Icons are solid shapes in `lib/play/symbols.js`, drawn by `components/Icon.jsx`: `SIGNS` for unit classes (32 by 20), `ICONS` (24 by 24), and `SKILL_ICON` for skills. An icon never stands without a word or a label for screen readers.

## Adding things

- **A battle** needs `public/art/<battle id>.jpg`. Build, then run `node tools/art/paint.mjs <battle id>` and look at the picture.
- **An army** needs a coat in `COATS`, a tag and banner colour in `globals.css` (`.tag.XX`, `.banner.XX`), a portrait background in `backdrop()` in `stage.js`, and a flag in `public/flags/`.
- **A skill** needs an entry in `SKILL_ICON`.
