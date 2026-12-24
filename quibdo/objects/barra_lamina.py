"""Concrete stop with yellow and black stripes at the foot of the station and the light towers (2026-08 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("barra_lamina", PROTOTYPE + "barra_lamina")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.box(-.09, .09, -.9, .9, -.1, .14, "yellow", "yellow")
    for k in range(6):
        y = -.8 + .3 * k
        m.box(-.093, .093, y, y + .13, -.1, .143, "black")
    m.done()
