"""Cream flat-slab hut between the apron and the fuel yard (2024-03 cockpit video, second 590)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("caseta", PROTOTYPE + "caseta")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-2.1, 2.1, -1.4, 1.4, -.8, 2.55, "crema", "concrete_old")
    f.box(-2.14, 2.14, -1.44, 1.44, -.5, .16, "concrete", "concrete")
    f.box(-2.5, 2.5, -1.8, 1.9, 2.50, 2.66, "concrete_light", "concrete_old")
    f.box(-.95, -.05, 1.36, 1.44, .10, 2.15, "dark_grey")
    f.box(-.89, -.11, 1.37, 1.455, .13, 2.09, "metal_dark")
    f.box(.45, 1.75, 1.36, 1.44, .95, 2.10, "dark_grey")
    f.box(.51, 1.69, 1.37, 1.455, 1.01, 2.04, "glass_black")
    f.box(1.08, 1.12, 1.38, 1.47, 1.00, 2.05, "dark_grey")
    for s in (0, 180):                                     # side windows
        g = pc.Frame(m, (0, 0), (0, -1) if s else (0, 1))
        g.box(-.6, .6, 2.06, 2.14, 1.05, 2.05, "dark_grey")
        g.box(-.54, .54, 2.07, 2.155, 1.11, 1.99, "glass_black")
    m.done()
