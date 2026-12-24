"""Facilities northwest of the fire station: white vertical tank with railing, elevated tank, gray module and smaller tanks
(2025-09 video from the avenue, 2024-03 cockpit video and 2024-09 take-off). Positions measured in frame 762 with the solved camera; error of half a meter."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c


def build(ap, b):
    m = Mesh("Oeste", b["name"])
    m.box(146.2, 160.8, -585.8, -579.3, -.9, .07, "concrete_old")
    # vertical fuel tank, white, with railing and ladder
    t, s, r = 139.0, -604.0, 2.35
    m.tube((t, s, -.9), (t, s, .25), r + .5, "concrete", 28)
    m.tube((t, s, .2), (t, s, 7.6), r, "white", 32)
    for z in (2.0, 3.9, 5.8):
        m.tube((t, s, z), (t, s, z + .05), r + .012, "light_grey", 32)
    m.tube((t, s, 7.55), (t, s, 7.95), r, "white", 32, r * .30)
    # straight walkway over the tank, with a dirty yellow railing, and vent (2025-09 video)
    m.box(t - .75, t + .75, s - 2.35, s + 2.75, 7.93, 8.0, "metal_dark", "metal_dark")
    for x in (-.7, .7):
        for y in (-2.0, 0, 2.0):
            m.box(t + x - .04, t + x + .04, s + y - .04, s + y + .04, 7.4, 7.95, "metal_dark")
    pc.railing(c.libre(m), [(s - 2.3, t - .72), (s + 2.7, t - .72), (s + 2.7, t + .72), (s - 2.3, t + .72)], 7.99, 1.05, "baranda_oliva", 1.25, (.3, .55, .8))
    m.tube((t + 1.2, s - 1.0, 7.5), (t + 1.2, s - 1.0, 8.75), .19, "metal_grey", 12)
    m.tube((t + 1.2, s - 1.0, 8.72), (t + 1.2, s - 1.0, 9.0), .34, "metal_grey", 12, .05)
    for x in (-.24, .24):
        m.tube((t + x, s - r - .22, .1), (t + x, s - r - .22, 8.7), .024, "metal_grey", 6)
    for k in range(26):
        m.tube((t - .24, s - r - .22, .4 + .3 * k), (t + .24, s - r - .22, .4 + .3 * k), .014, "metal_grey", 5)
    for z in (1.2, 4.2, 7.2):
        for x in (-.24, .24):
            m.box(t + x - .02, t + x + .02, s - r - .24, s - r + .1, z, z + .04, "metal_grey")
    m.pipe([(t + r - .1, s, 7.0), (t + r + .35, s, 7.0), (t + r + .35, s, .3), (t + r + 1.6, s, .3), (t + r + 1.6, s, -.3)], .06, "metal_grey", 8)
    m.box(t - 3.6, t + 4.6, s - 9.0, s - 8.8, -.9, .6, "concrete", "concrete_light")            # containment dike
    m.box(t - 3.6, t + 4.6, s + 3.2, s + 3.4, -.9, .6, "concrete", "concrete_light")
    m.box(t - 3.6, t - 3.4, s - 3.3, s + 3.3, -.9, .6, "concrete", "concrete_light")
    m.box(t + 4.4, t + 4.6, s - 3.3, s + 3.3, -.9, .6, "concrete", "concrete_light")
    # elevated tank: concrete box on a single pier, with pipe, ladder and railing (2024-03 and 2024-09 videos)
    p, q = 150.5, -587.7
    m.box(p - .85, p + .85, q - .62, q + .62, -1.6, 5.3, "concrete_old")
    m.box(p - 1.95, p + 1.95, q - 1.45, q + 1.45, 5.25, 7.45, "tanque_blanco_sucio", "concrete_old")
    m.box(p - 2.02, p + 2.02, q - 1.52, q + 1.52, 7.40, 7.52, "concrete", "concrete_old")
    m.pipe([(p - .6, q + 1.4, 5.7), (p - .6, q + 4.3, 5.7), (p - .6, q + 4.3, 0), (p - .6, q + 4.3, -.6)], .07, "metal_grey", 8)
    m.tube((p - .6, q + .5, 5.0), (p - .6, q + 2.6, 5.68), .04, "metal_grey", 6)
    f = c.rampa(m, p - 1.95)
    for a in (-q + .55, -q + .95):
        f.tube((a, .16, .2), (a, .16, 8.35), .024, "metal_grey", 6)
    for k in range(27):
        f.tube((-q + .55, .16, .5 + .29 * k), (-q + .95, .16, .5 + .29 * k), .014, "metal_grey", 5)
    for z in (5.6, 7.2):
        for a in (-q + .55, -q + .95):
            f.box(a - .02, a + .02, -.02, .17, z, z + .04, "metal_grey")
    pc.railing(c.libre(m), [(q - 1.4, p - 1.9), (q + .3, p - 1.9)], 7.5, .85, "metal_grey", .85, (.45,))
    c.palma_en(m, 154.6, -591.1, 21, 9.2, .27, 44, 5.5, 1.0, .25, falda=10)                        # oil palm: the crown hides the tank
    # gray module with a light roof and FOD box
    m.box(139.0, 144.6, -589.5, -586.4, -.8, 2.55, "tanque_gris", "roof_membrane")
    f = c.rampa(m, 139.0)
    for i in range(12):
        f.box(586.52 + .25 * i, 586.62 + .25 * i, -.01, .03, .05, 2.45, "tanque_gris")
    f.box(586.4, 589.5, -.02, .05, 2.42, 2.60, "gris_columna")
    f.box(587.2, 587.5, .02, .05, 1.5, 1.9, "white")
    f.box(588.3, 588.6, .02, .05, 1.5, 1.9, "white")
    f = c.norte(m, -589.5)                                                              # two windows with a sheet-metal awning toward the avenue
    for x in (140.1, 142.6):
        f.box(x, x + 1.25, -.02, .03, 1.05, 1.95, "vidrio_oscuro")
        f.box(x - .05, x + 1.3, -.01, .05, .98, 1.06, "gris_columna")
        f.sheet([(x - .15, .0, 2.25), (x + 1.4, .0, 2.25), (x + 1.4, .55, 2.02), (x - .15, .55, 2.02)], "roof_zinc")
    c.sur(m, -586.4).box(-142.6, -141.7, -.02, .03, .0, 2.1, "dark_grey")
    m.box(129.3, 130.7, -588.8, -587.4, -.3, 1.35, "yellow", "yellow")
    # yellow generator on a trailer, at the edge of the fire station ramp
    m.box(141.2, 142.7, -582.8, -580.2, .42, 1.42, "yellow", "yellow")
    m.box(141.3, 142.6, -582.7, -580.3, .30, .44, "dark_grey")
    for t, s_ in ((141.35, -581.5), (142.55, -581.5)):
        m.tube((t - .09, s_, .29), (t + .09, s_, .29), .29, "black", 14)
    m.tube((141.95, -580.2, .4), (141.95, -579.3, .12), .035, "dark_grey", 6)
    m.box(141.9, 142.0, -579.5, -579.4, -.3, .38, "dark_grey")
    c.rampa(m, 141.2).box(580.6, 581.5, -.01, .02, .6, 1.2, "grille")
    # curved sheet-metal shed, orange cabinet and smaller white tanks (frame 762 of the 2024-09 take-off)
    n = 10
    arco = [(137.5 - 2.0 * math.cos(math.pi * k / n), 1.35 + 1.25 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    g = c.libre(m)
    for (t0, z0), (t1, z1) in zip(arco, arco[1:]):
        g.sheet([(-602.0, t0, z0), (-596.4, t0, z0), (-596.4, t1, z1), (-602.0, t1, z1)], "roof_zinc")
    for s_ in (-601.9, -599.2, -596.5):
        for t0 in (135.55, 139.45):
            m.box(t0 - .05, t0 + .05, s_ - .05, s_ + .05, -1.2, 1.4, "metal_grey")
        for (t0, z0), (t1, z1) in zip(arco, arco[1:]):
            m.tube((t0, s_, z0 - .04), (t1, s_, z1 - .04), .035, "metal_grey", 5)
    m.box(134.3, 135.2, -596.0, -594.6, -.6, 1.65, "orange", "orange")
    for t0, s_, r_, h_ in ((136.3, -607.4, 1.4, 3.2), (135.3, -610.6, .9, 1.7), (138.1, -610.5, .75, 1.7)):
        m.tube((t0, s_, -1.2), (t0, s_, .12), r_ + .14, "concrete", 18)
        m.tube((t0, s_, .1), (t0, s_, h_), r_, "white", 22)
        m.tube((t0, s_, h_ - .02), (t0, s_, h_ + .16), r_, "white", 22, r_ * .3)
    m.pipe([(136.3, -606.1, .35), (136.3, -605.2, .35), (137.4, -604.9, .35)], .05, "metal_grey", 6)
    m.done()
