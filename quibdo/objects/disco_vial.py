"""Disc on a post next to the green board. The videos only show its gray back: the face is left blank."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("disco_vial", PROTOTYPE + "disco_vial")
    m.tube((0, 0, -.5), (0, 0, 2.6), .025, "metal_grey", 6)
    m.tube((0, .026, 2.3), (0, .042, 2.3), .31, "light_grey", 20)
    m.done()
