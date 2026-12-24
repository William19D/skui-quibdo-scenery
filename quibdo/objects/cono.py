"""0.75 m orange cone with a white band (2024 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("cono", PROTOTYPE + "cono")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    pc.cone(f, 0, 0)
    m.done()
