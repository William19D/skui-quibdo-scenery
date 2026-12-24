"""8 m black plaza lamp post with an arm and a white luminaire (2024-03 photo)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("farola", PROTOTYPE + "farola")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.tube((0, 0, -.6), (0, 0, 7.6), .10, "poste_negro", 10, .07)
    m.tube((0, 0, -.5), (0, 0, .12), .22, "concrete", 12)
    m.pipe([(0, 0, 7.2), (0, .55, 7.75), (0, 1.5, 7.95)], .032, "light_grey", 8)
    m.box(-.13, .13, 1.35, 2.05, 7.90, 8.02, "light_grey")
    m.box(-.10, .10, 1.45, 1.98, 7.885, 7.905, "lamp_warm")
    m.done()
