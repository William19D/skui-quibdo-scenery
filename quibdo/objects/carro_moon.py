"""Baggage cart covered with blue canvas and a round Moon Flight sign (2026-06 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh
import math


def build(ap):
    m = Mesh("carro_moon", PROTOTYPE + "carro_moon")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    f.box(-.74, .74, -1.25, 1.25, .42, .54, "metal_dark")
    m.hexa([(-.80, -1.32, .50), (.80, -1.32, .50), (.80, 1.32, .50), (-.80, 1.32, .50)], [(-.76, -1.28, 1.86), (.76, -1.28, 1.86), (.76, 1.28, 1.86), (-.76, 1.28, 1.86)], "azul_lona", "azul_lona")
    for g in (f.at(0, 0, 0, 90), f.at(0, 0, 0, 270)):
        n = 28
        q = [(.40 * math.cos(2 * math.pi * k / n), 1.22 + .40 * math.sin(2 * math.pi * k / n)) for k in range(n)]
        m.face([g.p(a, .803, z) for a, z in q], "white")
        g.text("Moon", .19, 0, 1.24, "azul_inversa", .806)
        g.text("FLIGHT", .10, 0, 1.08, "azul_inversa", .806)
    for a in (-.64, .64):
        for b in (-.88, .88):
            f.tube((a - .08, b, .22), (a + .08, b, .22), .22, "tyre", 14)
            f.box(a - .05, a + .05, b - .05, b + .05, .20, .46, "metal_dark")
    m.pipe([(0, 1.2, .46), (0, 1.75, .30), (0, 2.3, .30)], .028, "yellow")
    m.done()
