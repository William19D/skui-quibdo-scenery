"""1.5 m orange plastic barrier (2024-03 photo)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("barrier_naranja", PROTOTYPE + "barrier_naranja")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.hexa([(-.22, -.75, 0), (.22, -.75, 0), (.22, .75, 0), (-.22, .75, 0)], [(-.09, -.72, .85), (.09, -.72, .85), (.09, .72, .85), (-.09, .72, .85)], "naranja_separador", "naranja_separador")
    m.box(-.24, .24, -.5, -.2, 0, .10, "void")
    m.box(-.24, .24, .2, .5, 0, .10, "void")
    m.done()
