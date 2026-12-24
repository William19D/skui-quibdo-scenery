"""2 m section of the white slatted fence of the motorcycle parking (2024-03 photo)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("fence_blanca", PROTOTYPE + "fence_blanca")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.box(-.04, .04, -.04, .04, -.4, 1.55, "white")
    for z in (.25, 1.25):
        m.box(-.02, .02, 0, 2.05, z, z + .06, "white")
    for k in range(13):
        y = .10 + .15 * k
        m.box(-.035, .035, y, y + .07, .08, 1.45, "white")
    m.done()
