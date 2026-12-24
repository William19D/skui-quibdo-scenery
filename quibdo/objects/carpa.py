"""White gable-roofed canopy tent, 3 x 4.4 m, over the ambulance (2025-12 video)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("carpa", PROTOTYPE + "carpa")
    x, y = 1.5, 2.2
    for a in (-x, x):
        for b in (-y, 0, y):
            m.tube((a, b, -.02), (a, b, 2.16), .025, "white", 6)
        for b0, b1 in ((-y, 0), (0, y)):
            m.tube((a, b0, 2.15), (a, b1, 2.15), .02, "white", 6)
    for b in (-y, y):                                                                  # gabled front and back
        m.tube((-x, b, 2.15), (0, b, 2.86), .02, "white", 6)
        m.tube((x, b, 2.15), (0, b, 2.86), .02, "white", 6)
        m.double([(-x - .05, b, 1.98), (0, b, 2.70), (0, b, 2.91), (-x - .05, b, 2.19)], "lona")
        m.double([(0, b, 2.70), (x + .05, b, 1.98), (x + .05, b, 2.19), (0, b, 2.91)], "lona")
    for s in (-1, 1):
        m.double([(s * (x + .05), -y - .03, 2.18), (s * (x + .05), y + .03, 2.18), (0, y + .03, 2.91), (0, -y - .03, 2.91)], "lona")
        m.double([(s * (x + .05), -y, 1.98), (s * (x + .05), y, 1.98), (s * (x + .05), y, 2.19), (s * (x + .05), -y, 2.19)], "lona")
    m.done()
