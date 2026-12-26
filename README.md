# SKUI: El Caraño Airport

Scenery of the airport of Quibdó, Chocó (Colombia) for **X-Plane 12 and X-Plane 11**, at 1:1 scale, modelled in Blender from dated photos, videos and satellite images.

It has the colourful control tower with its beacon, the terminal with its interior, the footbridge that joins the terminal and the shopping centre, the fire station with its truck, the apron with the marks of the 2025 parking chart, and the houses nearby in their real places.

There are no static aircraft: the stands are free for yours.

## Screenshots

Taken in X-Plane.

![Terminal, tower and car park](screenshots/01_terminal_and_car_park.jpg)

| | |
|---|---|
| ![Entrance of the terminal](screenshots/02_terminal_entrance.jpg)<br>Entrance of the terminal | ![Terminal from the apron (the Cessna is not part of the scenery)](screenshots/03_terminal_from_the_apron.jpg)<br>Terminal from the apron (the Cessna is not part of the scenery) |
| ![Control tower and fire station](screenshots/04_tower_and_fire_station.jpg)<br>Control tower and fire station | ![Apron from above (the Cessna is not part of the scenery)](screenshots/05_apron_from_above.jpg)<br>Apron from above (the Cessna is not part of the scenery) |
| ![Fire station](screenshots/06_fire_station.jpg)<br>Fire station | ![Shopping centre and footbridge](screenshots/07_shopping_centre_and_footbridge.jpg)<br>Shopping centre and footbridge |
| ![Threshold 13](screenshots/08_threshold_13.jpg)<br>Threshold 13 | ![Displaced threshold 31](screenshots/09_threshold_31.jpg)<br>Displaced threshold 31 |

## Download

| Simulator | File |
|---|---|
| X-Plane 12 | [`SKUI_XP12_v1.0.0.zip`](https://github.com/William19D/skui-quibdo-scenery/releases/download/v1.0.0/SKUI_XP12_v1.0.0.zip) |
| X-Plane 11 (11.30 or later) | [`SKUI_XP11_v1.0.0.zip`](https://github.com/William19D/skui-quibdo-scenery/releases/download/v1.0.0/SKUI_XP11_v1.0.0.zip) |

Free to use, share and convert, never for sale: see [License](#license).

Each ZIP brings everything made for this scenery: buildings with their interiors, own ground and paint, fence, 3D grass, palms, houses, masts, signs and night lights, plus our own vehicles: fire truck 08 and the INVERSA tractors, carts, stairs and belt loader. Only the four free libraries listed below are separate: private cars, taxis, people, most trees, some generic service vehicles and the base texture of the pavement come from them.

## Install

1. Install these free libraries. They are not included, because their authors do not allow redistribution:
   - MisterX Library and Static Aircraft Extension (X-Plane.org forum, file 28167)
   - [OpenSceneryX](https://www.opensceneryx.com/)
   - [3D People Library](https://flyawaysimulation.com/downloads/files/24313/3d-people-library/)
   - [ALES Developer Library 1.1.3](https://forums.x-plane.org/files/file/53427-ales-developer-library/)
2. Remove or disable any other scenery of SKUI.
3. Unzip the file of your simulator and copy the folder it contains to `Custom Scenery`.
4. Start X-Plane once and close it. In `scenery_packs.ini` the scenery must be above Global Airports and above any orthophoto or mesh.

In X-Plane 11 the lamps light the ground at night only with HDR on. The `README.txt` inside each package lists what to see first and what is assumed.

## Status

V1 passes every automatic check of the project and was opened in X-Plane on 24 December 2026: the screenshots above are from that test. There is no confirmed test in X-Plane 12 yet. If something looks wrong, open an [issue](https://github.com/William19D/skui-quibdo-scenery/issues) with a screenshot and the file `Log.txt`.

## What is in this repository

| Folder or file | Contents |
|---|---|
| `SKUI_Quibdo.blend` | The whole airport in Blender 5.3 |
| `quibdo/airport.json` | Layout: runway, pavements, paint, objects and lights |
| `quibdo/buildings/`, `quibdo/objects/` | Code of each building and object |
| `quibdo/research/` | Where each measurement comes from, and what is assumed |
| `quibdo/install/` | Text of the `README.txt` of each package |
| `LICENSE.txt` | What you may do with all this, and what not |

The reference photos and satellite images are not here: they belong to their authors. The tool that builds and exports the scenery from these sources is not public.

## License

**Free, and it has to stay free:** [CC BY-NC-SA 4.0](LICENSE.txt), © 2026 William19D.

- **You may** use it, share it, change it, convert it to any other simulator, use its models and textures in other free projects, and use it for education.
- **You must** give credit to William19D and keep this same license in what you publish.
- **You may not** sell the scenery, its models, its textures or a conversion, or ask for money to download them. The author will take legal action against whoever does it.

[LICENSE.txt](LICENSE.txt) also says what is not covered, because it belongs to others: names and logos, map data and the free libraries.

## Credits

Contains data from [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL 1.0. Names and logos of airlines and companies belong to their owners; they appear because they are at the real airport. This is an unofficial project, not affiliated with the airport or the airlines. Not for real navigation.
