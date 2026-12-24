"""Small white generator on wheels (2026-06 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("planta_blanca", PROTOTYPE + "planta_blanca")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.62, .62, -1.05, 1.05, .34, .46, "metal_dark")
    f.box(-.60, .60, -1.0, 1.0, .44, 1.42, "white", "light_grey")
    for g in (f.at(0, 0, 0, 90), f.at(0, 0, 0, 270)):
        for k in range(6):
            g.box(-.75, -.15, .59, .612, .66 + .09 * k, .70 + .09 * k, "metal_dark")
        g.box(.10, .82, .59, .606, .60, 1.30, "light_grey")
    f.box(-.32, .32, .98, 1.02, .95, 1.28, "dark_grey")
    f.box(-.26, -.02, 1.0, 1.03, 1.02, 1.22, "glass_black")
    f.tube((.35, -.7, 1.38), (.35, -.7, 1.72), .035, "metal_dark", 8)
    for a in (-.56, .56):
        for b in (-.68, .68):
            f.tube((a - .07, b, .20), (a + .07, b, .20), .20, "tyre", 14)
            f.box(a - .04, a + .04, b - .04, b + .04, .18, .38, "metal_dark")
    m.pipe([(0, 1.0, .40), (0, 1.5, .30), (0, 1.95, .30)], .026, "yellow")
    m.done()
