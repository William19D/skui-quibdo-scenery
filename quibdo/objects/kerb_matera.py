"""Planter of colored wood with a small palm, at the edge of the avenue (2025-09 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("kerb_matera", PROTOTYPE + "kerb_matera")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.60, .60, -.35, .35, -.05, .50, "wood", "hoja_oscura")
    for a, mat in ((-.45, "red"), (-.15, "yellow"), (.15, "tanque_azul"), (.45, "panel_verde")):
        for g in (f, f.at(0, 0, 0, 180)):
            g.box(a - .13, a + .13, .33, .362, .05, .42, mat)
    m.done()
