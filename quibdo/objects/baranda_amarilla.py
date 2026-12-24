"""2 m yellow tube railing at the plaza pedestrian crossings (2024-03 and 2025-12 videos)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("baranda_amarilla", PROTOTYPE + "baranda_amarilla")
    for y in (0, 1.0, 2.0):
        m.tube((0, y, -.4), (0, y, 1.0), .03, "yellow", 8)
    for z in (.5, .98):
        m.tube((0, 0, z), (0, 2.0, z), .026, "yellow", 8)
    m.done()
