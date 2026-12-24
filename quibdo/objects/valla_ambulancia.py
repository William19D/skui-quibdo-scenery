"""Two-part movable barrier separating the ambulance area from the cargo parking lot (2025-12 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("valla_ambulancia", PROTOTYPE + "valla_ambulancia")
    f = pc.Frame(m, (0, 0), (-1, 0))
    for a in (-1.25, .10):
        f.box(a, a + 1.15, -.02, .02, .45, 1.25, "light_grey")
        for z in (.40, 1.28):
            f.tube((a, 0, z), (a + 1.15, 0, z), .022, "metal_dark", 6)
        for x in (a, a + 1.15):
            f.tube((x, 0, .05), (x, 0, 1.30), .022, "metal_dark", 6)
            f.box(x - .06, x + .06, -.32, .32, 0, .09, "black")
    m.done()
