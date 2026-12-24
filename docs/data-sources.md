# Data sources and licences

The same credits are shown in the game under "Sources and credits".

| What | Source | Terms |
| --- | --- | --- |
| Heights | [Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/) (Mapzen, Tilezen Joerd) | [Attribution required](https://github.com/tilezen/joerd/blob/master/docs/attribution.md): SRTM and GMTED2010 (U.S. Geological Survey), ETOPO1 (NOAA), EU-DEM (produced using Copernicus data and information funded by the European Union) |
| Ground colour | Sentinel-2 L2A, scenes listed in `tools/terrain/areas.json` | Copernicus terms: "Contains modified Copernicus Sentinel data 2018 to 2020" |
| Land cover | [ESA WorldCover 2021 v200](https://worldcover2021.esa.int/download) | CC BY 4.0, "© ESA WorldCover project / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium" |
| Village positions | OpenStreetMap contributors, through Overture Maps | ODbL. Used to lay out the hex maps |
| Vehicles, guns, aircraft, ships | Modelled for this game, after photographs on Wikimedia Commons listed in [vehicle-photos.md](vehicle-photos.md) | The photographs were only looked at; none is in the game |
| Human figure | MakeHuman body, by way of ryc-regatta's `crew.bin` | CC0 body; posed again here by `tools/figures/bake.mjs` |
| Sky, sea, cloud, rain, trees, building method | ryc-regatta, the owner's own project | `atmosphere.js` and `ocean.js` are copied unchanged |
| Fonts | Sofia Sans, from Google Fonts | SIL Open Font License |

Two honest limits. The satellite pictures are recent, so fields, woods and streets differ from the 1940s; on the Omaha bluffs most of today's trees are left out. No cloudless snow picture of Bastogne was found, so its snow is painted on from the land cover over a clear winter scene. Heights are stretched (4.4, 2.7 and 3.2 times) so that the relief can be read.
