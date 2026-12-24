# Apron sheet - Aeropuerto El Caraño

Evidence ids are those of `evidence.md`; for videos, with the second.

## Videos and photos looked at
| Id | Link | Uploaded | Recorded (how known) | This airport? (two fixed features) | Useful seconds |
|----|------|----------|----------------------|------------------------------------|----------------|
| V06 | youtube AheBx38vu74 | 2024-03-20 | same month | tower with green and yellow panels, fire station with arched roof | 560-640 |
| V12 | youtube XRBlxH09g9g | 2025-12-20 | same month | tower mosaic, bridge, blue roofs | whole |
| V07 | youtube YjPi9RPpj_s | 2024-09-25 | same month | three blue roofs, tower | 730-766 |
| V09 | youtube uRYHTT5NauA | 2024-12-14 | drill of the airport | truck 08, blue and green perforated panels | 18-105 |
| V13 | youtube 3qNB5AaPzdk | 2026-05-22 | same month | cargo dock, blue roof | whole |
| V15 | youtube iW9PxiID77M | 2026-06-15 | same month | red and white mast, round column of the lounge | 4-62 |
| V16 | youtube Myz7WILcPmY | 2026-08-10 | day of the earthquake | fire station sign, tower base | 72-178 |

## General
| Item | What it is really like | Evidence | In airport.json |
|------|------------------------|----------|-----------------|
| Pavement type and joints | light concrete, square slabs, stained | S02, V15 | pavement "Plataforma", `slab` 5 x 5 |
| Slab size, patches, covered lines | about 5 m; drain with grating beside the apron line of the service road; pale ghosts of the paint of 2018 | S02, V13, V15 | paint "Canal ...", "Huella ..." (`patch`) |
| Service road | two white border lines, dashed axis, white arrows, dotted pedestrian band on the town side, crossings to every stand | A01, V13, V15 | paint "Via ...", "Peatonal ...", "Paso ...", "Flecha via ..." |
| Red zones | thick red border with a thin white edge, thin diagonal stripes | A01, V13 53 s | five `red_zone` |
| Stand borders | red with a white line beside it; equipment areas white, solid and dashed | A01, V13, V15 | paint "Borde ...", "Equipos ..." |
| Safety line | red between two white lines beside stand 1, white from s -438 on | A01, V13, V15 | paint "Restriccion", "Restriccion puesto 1" |
| Taxiway edge | double yellow edge lines on both taxiways and on the free edges of the apron; dashes beside the centreline before the holds | A01, V06 | taxi_lines, `edge_line`, paint "Refuerzo ...", "Borde plataforma ..." |
| Hold lines and red panels | pattern A on both taxiways, the one of A with a bend; red panel 13-31; yellow signs A and B towards the runway | A01, V06 580 s, V12, V15 46 s | `holds`, `xplane.signs` |
| Engine start points | white discs 1A, 1, 2, 3 and 4 on the lane, with arrows | A01 | paint "Encendido ...", "Sentido ..." |
| Grass beside the pavement | green, up to 30 cm | V15 | `xplane.grass` 3d |
| Masts | five, red and white, square platform with floodlights | V07, V11, P01 | `lights` torre1..torre5, objects/mastil.py |
| Colour of the light at night | white; the shaft of the tower stays dark | C07 | color 1, .95, .88; torre3 and torre4 aim away from the tower |
| Ground handling | Inversa (blue with orange), Moon Flight cart, Airplan (truck 08, yellow pickup) | V09, V13, V15 | raw_objects, library_objects |

## Per stand
Coordinates and widths of A01. All are nose-in, pushed back or turned with the engine start points of the lane.
| Stand | Place (t, s) | Largest span | Paint | Seen on a picture |
|-------|--------------|--------------|-------|-------------------|
| 1 | 121.5, -424.5 | 36 m | yellow box with black number on the line, black box with yellow number at the nose, stop bars | V13: borders and areas |
| 2 | 121.2, -460.8 | 36 m | same | V15: number, stop bars, borders, crossing |
| 3 | 120.6, -492.5 | 36 m | same | V15: border of the area 2-3 |
| 4A | 120.5, -523.9 | 28 m | same | - |
| 4B | 119.7, -555.3 | 28 m | same, box higher on the line | - |
| 4 | 120.8, -557.6, diagonal | 36 m | yellow and black dashed line; closes 4A and 4B | - |
| General aviation | 111.1, -599.1 | up to six aircraft of 20 m | lane with the box MAX SPAN 20 M; no stands painted | - |

## Still unknown
| Mark | What is missing | Which picture would solve it | Asked in |
|------|-----------------|------------------------------|-----------------------|
| Paint of stands 3 to 4B and of the general aviation area | wear and exact colours after 2025-08 | apron from a window seat, 2026 | the notes of the package |
| White corner mark at t 110.9, s -468.1 | what it is for; it is not on the chart | - | - |
