"""Southeast corner of the apron: pump house, water tanks and low wall (2024-09, 2026-05 and 2026-06 videos)."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c


def tanque(m, t, s, r, h, mat, z=.10, tapa=True):
    m.tube((t, s, -.8), (t, s, z), r + .15, "concrete_light", 20)
    m.tube((t, s, z - .02), (t, s, z + h), r, mat, 24, r * .97)
    for k in (.28, .55, .82):
        m.tube((t, s, z + h * k), (t, s, z + h * k + .06), r + .015, mat, 24)
    m.tube((t, s, z + h - .02), (t, s, z + h + .22), r * .97, mat, 24, r * .42)
    if tapa:
        m.tube((t, s, z + h + .20), (t, s, z + h + .34), r * .34, "dark_grey", 16)


def build(ap, b):
    m = Mesh("Sureste", b["name"])
    m.box(114.5, 144.5, -401.4, -388.0, -.9, .06, "concrete_old")
    for t, s, r, h, mat in ((117.3, -399.7, 1.25, 1.75, "tanque_azul"), (119.7, -395.4, 1.35, 1.95, "tanque_azul"), (119.6, -391.9, 1.35, 1.95, "tanque_azul"),
                            (118.7, -389.4, 1.05, 1.5, "tanque_gris"), (141.0, -395.3, 1.35, 1.9, "white")):
        tanque(m, t, s, r, h, mat)
    # pump house: cream walls, flat concrete roof with eave
    f = c.rampa(m, 123.0)
    v, p = (392.7, 394.3, 1.35, 2.15), (396.3, 397.5)
    pc.wall(f, 391.0, 398.4, -.9, 2.75, "crema", [v, (*p, .06, 2.2)], inside="concrete_old")
    pc.window(f, v, 2, (), "vidrio_oscuro", "metal_grey")
    pc.door(f.at(0, 0, .06), *p, 2.14, 1, "metal_grey")
    m.box(123.2, 127.8, -398.4, -398.18, -.9, 2.75, "crema")
    m.box(123.2, 127.8, -391.22, -391.0, -.9, 2.75, "crema")
    m.box(127.6, 127.8, -398.4, -391.0, -.9, 2.75, "crema")
    m.box(123.1, 127.7, -398.3, -391.1, .02, .10, "concrete_old")
    m.box(122.5, 128.3, -398.9, -390.5, 2.73, 2.95, "concrete_light", "concrete_old")
    # blue pipes and small ladders next to the low wall
    for i, s in enumerate((-399.6, -398.2)):
        m.pipe([(130.4 + i, s, -.2), (130.4 + i, s, 1.9), (133.0 + i, s, 1.9), (133.0 + i, s, -.2)], .07, "tanque_azul", 8)
    for t in (134.6, 137.4):
        for x in (0, .5):
            m.tube((t + x, -391.4, -.2), (t + x, -391.4, 2.6), .025, "yellow", 6)
        for k in range(8):
            m.tube((t, -391.4, .3 + .3 * k), (t + .5, -391.4, .3 + .3 * k), .016, "yellow", 5)
        tanque(m, t + .25, -393.0, .75, 2.1, "tanque_azul", tapa=False)
    m.box(128.6, 144.4, -390.6, -390.35, -.9, 2.1, "concreto_crudo", "concrete_old")
    m.box(114.6, 122.4, -388.3, -388.05, -.9, .55, "concreto_crudo", "concrete_old")
    m.done()
