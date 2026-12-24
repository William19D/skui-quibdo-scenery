"""Apron light tower: 22 m tube with 3 m red and white bands, rectangular basket with floodlights on both sides and a lightning rod
(2024-03, 2024-09, 2025-09 and 2025-12 videos). Height measured with solved cameras: 21 to 24 m."""
import math

from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("mastil", PROTOTYPE + "mastil")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.box(-.55, .55, -.55, .55, -.8, .55, "concrete", "concrete_light")
    n, h = 7, 21.6
    for k in range(n):
        z0, z1 = .5 + (h - .5) * k / n, .5 + (h - .5) * (k + 1) / n
        r = lambda z: .20 - .09 * z / h
        m.tube((0, 0, z0 - .01), (0, 0, z1), r(z0), "rojo_torre" if k % 2 == 0 else "white", 14, r(z1), caps=False)
        m.tube((0, 0, z1 - .06), (0, 0, z1 + .06), r(z1) + .035, "metal_grey", 14)
    m.tube((0, 0, h), (0, 0, h + 2.6), .02, "metal_grey", 6, .008)
    for k in range(26):                                                                    # step rungs on both sides
        z, x = 3.2 + .66 * k, (-1) ** k
        m.tube((x * .10, 0, z), (x * .42, 0, z), .014, "metal_grey", 4)
    w, y0, z0, z1 = 1.45, .5, h - 1.95, h - .1
    for z in (z0, z1):                                                                     # tube basket
        for a, b in (((-w, -y0), (w, -y0)), ((-w, y0), (w, y0)), ((-w, -y0), (-w, y0)), ((w, -y0), (w, y0)), ((0, -y0), (0, y0))):
            m.tube((*a, z), (*b, z), .032, "metal_grey", 6)
    for x in (-w, 0, w):
        for y in (-y0, y0):
            m.tube((x, y, z0 - .03), (x, y, z1 + .03), .026, "metal_grey", 6)
    m.box(-w, w, -y0, y0, z0 - .02, z0 + .02, "grille")
    for y, lado in ((y0, 1), (-y0, -1)):                                                   # two large floodlights toward the apron and two toward the building
        m.tube((-w, y, z0 + .72), (w, y, z0 + .72), .026, "metal_grey", 6)
        for x in (-1.02, 1.02):
            z, cab = z0 + .72, 24
            c, k = math.cos(math.radians(cab)), math.sin(math.radians(cab))
            caja = [[(x + a * .33, y + lado * (.12 + d * .10 * c + b * .27 * k), z - d * .10 * k + b * .27 * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))] for d in (1, -1)]
            if lado < 0:
                caja = [q[::-1] for q in caja]
            m.face(caja[0], "lamp_flood")
            m.face(caja[1][::-1], "metal_dark")
            for j in range(4):
                q = (j + 1) % 4
                m.face([caja[0][q], caja[0][j], caja[1][j], caja[1][q]], "metal_dark")
    m.box(-.2, .2, .14, .30, 1.1, 1.75, "light_grey")
    m.done()
