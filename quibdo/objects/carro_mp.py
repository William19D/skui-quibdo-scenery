"""White enclosed cargo cart with an MP sign, on wheels and with a drawbar (2026-05 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("carro_mp", PROTOTYPE + "carro_mp")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.85, .85, -1.5, 1.5, .50, .64, "metal_dark")
    f.box(-.82, .82, -1.46, 1.46, .62, 2.05, "white", "light_grey")
    for b in (-1.46, 1.46):
        for a in (-.82, .82):
            f.box(a - .03, a + .03, b - .03, b + .03, .60, 2.08, "metal_grey")
    for lado in (90, 270):
        g = f.at(0, 0, 0, lado)
        g.text("MP", .42, 0, 1.55, "logo_satena", .824)
        g.box(-1.40, -.02, .81, .832, .72, .76, "metal_grey")
        g.box(.02, 1.40, .81, .832, .72, .76, "metal_grey")
        g.box(-.012, .012, .81, .830, .66, 2.02, "metal_grey")
    for a in (-.72, .72):
        for b in (-1.05, 1.05):
            f.tube((a - .08, b, .24), (a + .08, b, .24), .24, "tyre", 14)
            f.tube((a - .085, b, .24), (a + .085, b, .24), .11, "light_grey", 10)
            f.box(a - .05, a + .05, b - .05, b + .05, .22, .52, "metal_dark")
    m.pipe([(0, 1.45, .56), (0, 1.9, .42), (0, 2.45, .42)], .03, "yellow")
    m.tube((0, 2.45, .42), (0, 2.56, .42), .055, "yellow", 10)
    m.done()
