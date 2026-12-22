# 3D CAP Areas v0.7.0

Draws capture-area outlines in the World of Warships 3D battle view, for easier
spectating and commentary. No large labels or filled areas are added.

## Colours

- Neutral: white.
- Allied owner, according to the standard HUD: green.
- Enemy owner, according to the standard HUD: red.
- Both teams inside: yellow, overriding the ownership colour.

A single team entering an opponent-owned CAP does not trigger yellow.
Colours follow the game's relation component; fixed absolute Alpha/Bravo mapping
independent of observer perspective is not guaranteed.
Ships and islands occlude the outline. Shell/tracer compositing is not fully resolved.

## Installation

Exit the game completely. Copy the included res_mods folder into the build folder
used by your client/replay, merging with an existing res_mods folder.
Do not replace the entire existing folder. Keep an existing PnFModsLoader.py.
Example for the tested build:

    World of Warships/bin/13357625/res_mods/PnFModsLoader.py
    World of Warships/bin/13357625/res_mods/PnFMods/ThreeDCapAreas/Main.py

No TTaro mods or Aslain installation is required. Uses the game's ModsAPI and
SpatialUI. A clean installation with all other mods removed has not been tested.
Visually tested on several replays in WoWS 15.9.0, build 13357625; not exhaustively
tested on every map/mode or future release. The 3D CAP Areas submission was approved by Wargaming.

## Configuration

Edit the top of Main.py, then fully restart the game:

    LINE_WIDTH = 3
    OPACITY = 0.3
    SEA_HEIGHT = 0

Opacity ranges from 0.0 to 1.0. Default rendering pass: LDR; sea height: 0.
The contested colour is #FFCC33, matching TTaro Minimap.
No settings panel or hotkeys are provided.

## Removal and troubleshooting

Exit the game and remove only PnFMods/ThreeDCapAreas. Leave the shared
PnFModsLoader.py in place if other mods may use it.
Check the active build folder and [ThreeDCapAreas] entries in profile/python.log.
Include the game version, map/mode, circumstances and relevant log lines in reports.

## Acknowledgements

Thanks to TTaro for their work on 3D Radar, 3D Hydro, and Minimap, which served
as valuable references during the development of this mod.

- 3D Radar: https://github.com/AndrewTaro/ThreeDimentionalRadar
- 3D Hydro: https://github.com/AndrewTaro/ThreeDimentionalHydro
- Minimap: https://github.com/AndrewTaro/TTaroMinimap

Official mod policy: https://www.wargaming.net/support/en/products/wows/article/10720/
