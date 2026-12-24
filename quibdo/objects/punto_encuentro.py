"""Green meeting point cube on a post, next to the fire station (2026-08 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("punto_encuentro", PROTOTYPE + "punto_encuentro")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.tube((0, 0, -.5), (0, 0, 2.2), .05, "metal_grey", 8)
    f.box(-.45, .45, -.45, .45, 2.1, 3.0, "panel_verde")
    for k in range(4):
        g = f.at(0, 0, 0, 90 * k)
        g.text("Punto de", .115, 0, 2.36, "ink_white", .454)
        g.text("encuentro", .115, 0, 2.20, "ink_white", .454)
        for a, b_ in ((-.16, .06), (.16, .06), (0, .09)):
            g.box(a - .045, a + .045, .445, .455, 2.52, 2.72 + b_, "ink_white")
            g.box(a - .035, a + .035, .445, .456, 2.75 + b_, 2.82 + b_, "ink_white")
    m.done()
