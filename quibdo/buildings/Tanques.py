"""Fuel tank yard next to the avenue: slab with a low wall and four white horizontal tanks (2017-2018 satellite,
2024-03 cockpit video, seconds 574 and 590). The lettering on the tank ends is not legible: its text is assumed."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

P, U = (105.3, -672.4), (.462, .887)                                       # corner on the avenue and direction of the long side
LARGO, FONDO, RADIO = 19.4, 8.2, 1.15


def build(ap, b):
    m = Mesh("Tanques", b["name"])
    f = pc.Frame(m, P, U, 0)                                                # a = lengthwise, b toward the avenue; the yard lies in negative b
    lado = 1 if f.p(0, -1)[0] < P[0] else -1
    y = lambda v: -v * lado
    caja = lambda a0, a1, v0, v1, z0, z1, *k: f.box(a0, a1, min(y(v0), y(v1)), max(y(v0), y(v1)), z0, z1, *k)
    caja(.02, LARGO - .02, .02, FONDO - .02, -1.6, -.03, "cimiento", "cimiento")
    caja(0, LARGO, 0, FONDO, -.05, .12, "concrete", "concrete_old")
    for a0, a1, v0, v1 in ((0, LARGO, 0, .18), (0, LARGO, FONDO - .18, FONDO), (0, .18, .16, FONDO - .16), (LARGO - .18, LARGO, .16, FONDO - .16)):
        caja(a0, a1, v0, v1, .10, .72, "concrete_light", "concrete_old")
    for i in range(4):
        a = 2.5 + 4.75 * i
        v0, v1, z = 1.15, 6.75, .12 + 1.05 + RADIO
        for v in (v0 + .9, v1 - .9):
            caja(a - .95, a + .95, v - .16, v + .16, .10, z - RADIO * .62, "concrete_light", "concrete_light")
        f.tube((a, y(v0), z), (a, y(v1), z), RADIO, "white", 24)
        for v, s in ((v0, -1), (v1, 1)):                                    # almost flat ends
            f.tube((a, y(v - .02 * s), z), (a, y(v + .10 * s), z), RADIO * .995, "white", 24, RADIO * .90)
        f.tube((a, y(3.95), z + RADIO - .10), (a, y(3.95), z + RADIO + .22), .32, "light_grey", 14)
        f.tube((a, y(5.4), z + RADIO - .06), (a, y(5.4), z + RADIO + 1.1), .035, "steel", 8)
        f.tube((a, y(1.55), .60), (a, y(1.55), z - RADIO + .06), .05, "light_grey", 8)
        for v, t in ((v0 + .55, -1), (v1 - .55, 1)):                       # concrete legs: the tank sits raised
            caja(a - .75, a + .75, v - .14, v + .14, .10, z - RADIO * .72, "concrete_light", "concrete_light")
        caja(a - .60, a + .60, v1 + .08, v1 + .115, z - .02, z + .30, "black", "black")
        caja(a - .60, a + .60, v1 + .08, v1 + .115, z - .42, z - .10, "tinta_gris", "tinta_gris")
        e = pc.Frame(m, f.p(a, y(v1 + .115))[:2], (-U[0], -U[1]), 0)
        e.text("JET A-1", .20, 0, z + .07, "ink_white", .006)
    f.tube((1.6, y(3.95), .12 + 1.05 + 2 * RADIO + .24), (LARGO - 1.6, y(3.95), .12 + 1.05 + 2 * RADIO + .24), .05, "light_grey", 8)       # pipe on top
    f.box(1.4, LARGO - 1.4, min(y(4.5), y(5.1)), max(y(4.5), y(5.1)), .12 + 1.05 + 2 * RADIO - .03, .12 + 1.05 + 2 * RADIO + .04, "metal_grey", "metal_grey")   # walkway
    f.tube((1.2, y(1.55), .62), (LARGO - 1.2, y(1.55), .62), .05, "light_grey", 8)
    for a in (1.6, 6.5, 11.4, 17.6):
        caja(a - .05, a + .05, 1.50, 1.60, .10, .60, "light_grey")
    m.done()
