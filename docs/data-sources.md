# Data sources and licences

The same credits are shown in the game under "Sources and credits".

| What | Source | Terms |
| --- | --- | --- |
| Heights | [Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/) (Mapzen, Tilezen Joerd) | [Attribution required](https://github.com/tilezen/joerd/blob/master/docs/attribution.md): SRTM and GMTED2010 (U.S. Geological Survey), ETOPO1 (NOAA), EU-DEM (produced using Copernicus data and information funded by the European Union) |
| Ground colour | Sentinel-2 L2A, scenes listed in `tools/terrain/areas.json` | Copernicus terms: "Contains modified Copernicus Sentinel data 2018 to 2020" |
| Land cover | [ESA WorldCover 2021 v200](https://worldcover2021.esa.int/download) | CC BY 4.0, "© ESA WorldCover project / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium" |
| Campaign maps | [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) coastlines, rivers and lakes | Public domain |
| Village positions and rivers | OpenStreetMap contributors, through Overture Maps | ODbL. Used to lay out the hex maps and to draw the rivers |
| Vehicles, guns, aircraft, ships | Modelled for this game, after photographs on Wikimedia Commons listed in [vehicle-photos.md](vehicle-photos.md) | The photographs were only looked at; none is in the game. The 22 vehicles, guns and aircraft in `lib/three/late.js` were shaped from published dimensions instead |
| Flags | [Soviet Union, 1936 to 1955](https://commons.wikimedia.org/wiki/File:Flag_of_the_Soviet_Union_(1936_–_1955).svg) (rotemliss); [United States, 48 stars, 1912 to 1959](https://commons.wikimedia.org/wiki/File:Flag_of_the_United_States_(1912-1959).svg) (jacobolus) | Public domain |
| Flags of Germany (1935 to 1945), Poland, Finland, France, Britain, Greece, Yugoslavia, the Yugoslav Partisans, Italy and Czechoslovakia | Drawn for this game from their published proportions and colours | Our own drawings |
| Map symbols | [FM 21-30, October 1943](https://collections.nlm.nih.gov/catalog/nlm:nlmuid-1308032R-bk), US War Department, scanned by the National Library of Medicine | Public domain. Redrawn for this game in `lib/play/mapsigns.js` |
| Human figure | MakeHuman body, by way of ryc-regatta's `crew.bin` | CC0 body; posed again here by `tools/figures/bake.mjs`, and dressed in Blender by `tools/blender/soldiers.py` (body from the npm package `ara3d-data`) |
| The run of the soldiers | [CMU Graphics Lab Motion Capture Database](http://mocap.cs.cmu.edu/) | Free for all uses. "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217." |
| Sky, sea, cloud, rain, trees, building method | ryc-regatta, the owner's own project | `atmosphere.js` is copied unchanged |
| Fonts | Sofia Sans, from Google Fonts | SIL Open Font License |

There are 288 areas, one for each battle. The satellite pictures are recent, so fields, woods and streets differ from the 1940s, and rivers follow their course today; on the Omaha bluffs most of today's trees are left out. In `areas.json`, `posts` are places that no map names, given by latitude and longitude, and `narrow` marks a river that a dam has widened since the war. At Bukryn the Kaniv reservoir could not be taken away altogether. The snow in the Ardennes is painted on from the land cover, because no cloudless snow picture of Bastogne was found. Heights are stretched so that the relief can be read.
