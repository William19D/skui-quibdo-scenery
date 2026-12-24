"""Yellow box for apron debris with the FOD sign (2026-05 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("caja_fod", PROTOTYPE + "caja_fod")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.75, .75, -.55, .55, .04, 1.15, "yellow", "yellow")
    f.box(-.80, .80, -.60, .60, 1.12, 1.20, "yellow", "yellow")
    for a in (-.6, .6):
        for b in (-.4, .4):
            f.box(a - .06, a + .06, b - .06, b + .06, 0, .06, "black")
    for g in (f, f.at(0, 0, 0, 180)):
        g.text("FOD", .42, 0, .68, "ink_black", .553)
    m.done()
