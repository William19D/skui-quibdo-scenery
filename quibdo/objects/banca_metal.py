"""Three-seat metal bench, against the terminal facade."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("banca_metal", PROTOTYPE + "banca_metal")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    pc.seats(f, 0, 0, 3, "metal_grey")
    m.done()
