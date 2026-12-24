"""Stop sign at the exit of the cargo parking lot; the back is gray (2025-12 video)."""
import math

from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("senal_pare", PROTOTYPE + "senal_pare")
    f = pc.Frame(m, (0, 0), (-1, 0))
    f.tube((0, 0, -.5), (0, 0, 2.55), .025, "metal_grey", 6)
    ocho = lambda r, b: [(r * math.cos(math.radians(22.5 + 45 * k)), b, 2.25 + r * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    f.face(ocho(.38, .036), "white")
    f.face(ocho(.345, .041), "rojo_senal")
    atras, frente = ocho(.38, -.030), ocho(.38, .036)
    f.face(atras[::-1], "metal_grey")
    for k in range(8):                                     # edge of the plate: without it the gap between the two faces is visible
        j = (k + 1) % 8
        f.face([frente[j], frente[k], atras[k], atras[j]], "metal_grey")
    f.text("PARE", .20, 0, 2.25, "ink_white", .046)
    m.done()
