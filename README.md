# SKUI: El Caraño Airport

Scenery of the airport of Quibdó, Chocó (Colombia) for **X-Plane 12 and X-Plane 11**, at 1:1 scale, modelled in Blender from dated photos, videos and satellite images.

It has the colourful control tower with its beacon, the terminal with its interior, the footbridge that joins the terminal and the shopping centre, the fire station with its truck, the apron with the marks of the 2025 parking chart, and the houses nearby in their real places.

There are no static aircraft: the stands are free for yours.

## Download

| Simulator | File |
|---|---|
| X-Plane 12 | [`SKUI_XP12_v1.0.0.zip`](https://github.com/William19D/skui-quibdo-scenery/releases/download/v1.0.0/SKUI_XP12_v1.0.0.zip) |
| X-Plane 11 (11.30 or later) | [`SKUI_XP11_v1.0.0.zip`](https://github.com/William19D/skui-quibdo-scenery/releases/download/v1.0.0/SKUI_XP11_v1.0.0.zip) |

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

V1 passes every automatic check of the project, but it has not been tested inside X-Plane 11 or X-Plane 12 yet. If something looks wrong, open an [issue](https://github.com/William19D/skui-quibdo-scenery/issues) with a screenshot and the file `Log.txt`.

## What is in this repository

| Folder or file | Contents |
|---|---|
| `SKUI_Quibdo.blend` | The whole airport in Blender 5.3 |
| `quibdo/airport.json` | Layout: runway, pavements, paint, objects and lights |
| `quibdo/buildings/`, `quibdo/objects/` | Code of each building and object |
| `quibdo/research/` | Where each measurement comes from, and what is assumed |
| `quibdo/install/` | Text of the `README.txt` of each package |

The reference photos and satellite images are not here: they belong to their authors. The tool that builds and exports the scenery from these sources is not public.

## Credits

Contains data from [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors, ODbL 1.0. Names and logos of airlines and companies belong to their owners; they appear because they are at the real airport. This is an unofficial project, not affiliated with the airport or the airlines. Not for real navigation.
