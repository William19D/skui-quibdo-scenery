"""Potable water cart 7239: white caged tank under a blue roof (2026-06 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("carro_agua", PROTOTYPE + "carro_agua")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.75, .75, -1.25, 1.25, .42, .72, "azul_inversa", "metal_dark")
    f.box(-.76, .76, -1.26, 1.26, .50, .56, "naranja_inversa")
    f.box(-.52, .52, -.55, .60, .70, 1.62, "white")
    for a in (-.54, 0, .54):
        for b in (-.57, .62):
            f.box(a - .015, a + .015, b - .015, b + .015, .70, 1.66, "metal_grey")
    for z in (.9, 1.15, 1.4, 1.65):
        for b in (-.57, .62):
            f.box(-.55, .55, b - .012, b + .012, z - .012, z + .012, "metal_grey")
        for a in (-.54, .54):
            f.box(a - .012, a + .012, -.57, .62, z - .012, z + .012, "metal_grey")
    for a in (-.70, .70):
        for b in (-1.18, 1.18):
            f.box(a - .025, a + .025, b - .025, b + .025, .70, 2.02, "azul_inversa")
    f.box(-.95, .95, -1.35, 1.35, 1.98, 2.06, "azul_inversa", "azul_inversa")
    for g in (f.at(0, 0, 0, 90), f.at(0, 0, 0, 270)):
        g.text("7239", .16, .75, .635, "ink_white", .754)
    for a in (-.66, .66):
        for b in (-.85, .85):
            f.tube((a - .08, b, .22), (a + .08, b, .22), .22, "tyre", 14)
            f.box(a - .05, a + .05, b - .05, b + .05, .20, .46, "metal_dark")
    m.pipe([(0, 1.2, .5), (0, 1.7, .34), (0, 2.2, .34)], .028, "yellow")
    m.done()
