"""Concrete utility pole of the avenue power line, with crossarm and insulators (2024 and 2025 photos)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("poste_luz", PROTOTYPE + "poste_luz")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.tube((0, 0, -.9), (0, 0, 10.2), .16, "concrete_light", 10, .10)
    m.box(-1.0, 1.0, -.05, .05, 9.45, 9.57, "metal_grey")
    for x in (-.9, -.3, .3, .9):
        m.tube((x, 0, 9.55), (x, 0, 9.75), .045, "wood", 8)
    m.pipe([(0, 0, 8.0), (0, .8, 8.45), (0, 1.9, 8.55)], .028, "metal_grey", 8)
    m.box(-.13, .13, 1.7, 2.4, 8.50, 8.62, "light_grey")
    m.box(-.10, .10, 1.78, 2.33, 8.485, 8.505, "lamp_warm")
    m.done()
