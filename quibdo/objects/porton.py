"""3.2 m chain-link gate leaf with a tube frame; the post is at the origin and the leaf runs toward +y."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("porton", PROTOTYPE + "porton")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.tube((0, 0, -.6), (0, 0, 2.3), .055, "metal_grey", 8)
    m.tube((0, 3.2, -.6), (0, 3.2, 2.3), .055, "metal_grey", 8)
    for z in (.18, 1.15, 2.12):
        m.tube((0, .04, z), (0, 3.16, z), .022, "metal_grey", 6)
    for y in (.09, 1.6, 3.11):
        m.tube((0, y, .16), (0, y, 2.14), .022, "metal_grey", 6)
    m.double([(0, .09, .18), (0, 3.11, .18), (0, 3.11, 2.12), (0, .09, 2.12)], "chainlink")
    m.box(-.05, .05, 1.5, 1.72, .98, 1.12, "metal_dark")
    m.done()
