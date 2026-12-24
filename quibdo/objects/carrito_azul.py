"""Blue vending stall with a white roof, on the plaza sidewalk (photo P02, 2025-04): closed body below, posts and roof."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("carrito_azul", PROTOTYPE + "carrito_azul")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    for a in (-.38, .38):
        for b in (-.30, .30):
            m.tube((a, b, -.03), (a, b, .16), .05, "tyre", 8)
    f.box(-.48, .48, -.40, .40, .12, .98, "puesto_azul")
    f.box(-.53, .53, -.45, .45, .98, 1.02, "alero_blanco")
    for a in (-.44, .44):
        for b in (-.36, .36):
            f.box(a - .02, a + .02, b - .02, b + .02, 1.0, 1.96, "puesto_azul")
    f.box(-.44, .44, -.37, -.34, 1.02, 1.5, "puesto_azul")
    f.box(-.66, .66, -.58, .58, 1.94, 2.02, "alero_blanco")
    m.done()
