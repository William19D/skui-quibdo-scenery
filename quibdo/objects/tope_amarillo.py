"""1.7 m yellow parking stop against the cargo dock (2025-12 video)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("tope_amarillo", PROTOTYPE + "tope_amarillo")
    m.hexa([(-.85, -.12, -.05), (.85, -.12, -.05), (.85, .12, -.05), (-.85, .12, -.05)], [(-.80, -.07, .14), (.80, -.07, .14), (.80, .07, .14), (-.80, .07, .14)], "yellow", "yellow")
    m.done()
