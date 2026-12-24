"""Power plant northwest of the fuel yard: white five-bay volume with dark columns, gray band at the top and low blue roof,
with a one-story annex (2024-03 cockpit video, seconds 572 to 575; 2017 satellite). Sides the video does not show: same as the ones it does."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh
import common as c

C, U, V = (82.6, -684.8), (.365, .931), (.931, -.365)                       # center, long axis and direction toward the avenue
L, W = 10.7, 4.8                                                          # half length and half width of the walls


def p(a, b):
    return C[0] + U[0] * a + V[0] * b, C[1] + U[1] * a + V[1] * b


def build(ap, b):
    m = Mesh("Planta", b["name"])
    f = pc.Frame(m, C, U, 0)                                               # a toward the southeast, b toward the avenue
    c.cimiento(f, -L + .02, L - .02, -W + .02, W - .02, -1.8, -.03)
    f.box(-L, L, -W, W, -.05, 4.65, "casa_blanca", "concrete_old")
    f.box(-L - .06, L + .06, -W - .06, W + .06, -.05, .35, "concrete", "concrete")
    lados = ((pc.Frame(m, p(L, -W), (-U[0], -U[1]), 0), 2 * L, 5, None), (pc.Frame(m, p(-L, W), U, 0), 2 * L, 5, 2),
             (pc.Frame(m, p(L, W), (-V[0], -V[1]), 0), 2 * W, 2, None), (pc.Frame(m, p(-L, -W), V, 0), 2 * W, 2, None))
    for g, largo, n, porton in lados:
        for i in range(n + 1):
            a = largo * i / n
            g.box(max(0, a - .16) - (.10 if i == 0 else 0), min(largo, a + .16) + (.10 if i == n else 0), -.05, .10, -.05, 4.65, "dark_grey")
        for i in range(n):
            a0, a1 = largo * i / n + .5, largo * (i + 1) / n - .5
            if i == porton:
                g.box(a0, a1, -.05, .05, .02, 3.3, "metal_grey")
                for k in range(1, 9):
                    g.box(a0 + .03, a1 - .03, .03, .065, .02 + .364 * k, .05 + .364 * k, "dark_grey")
            q = (a1 - a0) / 3
            for k in range(3):                                            # small high windows
                g.box(a0 + q * k + .10, a0 + q * (k + 1) - .10, -.05, .03, 3.75, 4.32, "dark_grey")
                g.box(a0 + q * k + .15, a0 + q * (k + 1) - .15, -.04, .045, 3.80, 4.27, "glass_black")
    # gray perimeter band and low-pitched blue roof
    for a0, a1, b0, b1 in ((-L - .5, L + .5, -W - .5, -W - .32), (-L - .5, L + .5, W + .32, W + .5), (-L - .5, -L - .32, -W - .34, W + .34), (L + .32, L + .5, -W - .34, W + .34)):
        f.box(a0, a1, b0, b1, 4.45, 5.75, "light_grey", "light_grey")
    f.box(-L - .4, L + .4, -W - .4, W + .4, 4.50, 4.64, "light_grey", "light_grey")
    e = pc.Frame(m, C, U, 0)
    e.extrude([(-W - .36, 4.60), (W + .36, 4.60), (W + .36, 5.30), (0, 5.62), (-W - .36, 5.30)], -L - .36, L + .36, "techo_azul")
    # one-story annex
    c.cimiento(f, L - 5.2, L - .4, W - .02, W + 8.6, -1.8, -.03)
    f.box(L - 5.2, L - .4, W - .04, W + 8.6, -.05, 2.75, "casa_blanca", "concrete_old")
    f.box(L - 5.6, L, W + .11, W + 9.0, 2.68, 2.86, "dark_grey", "roof_membrane")
    k = pc.Frame(m, p(L - .4, W + 8.6), (-V[0], -V[1]), 0)                  # southeast front of the annex
    for a in (1.3, 6.2):
        k.box(a - .55, a + .55, -.05, .04, .95, 2.15, "dark_grey")
        k.box(a - .49, a + .49, -.04, .055, 1.01, 2.09, "glass_black")
    k.box(3.3, 4.3, -.05, .04, .02, 2.12, "dark_grey")
    k.box(3.36, 4.24, -.04, .055, .05, 2.06, "metal_grey")
    # white cubicle on the runway side
    f.box(-L + .9, -L + 4.2, -W - 6.4, -W + .02, -1.6, 2.5, "casa_blanca", "concrete_old")
    f.box(-L + .7, -L + 4.4, -W - 6.6, -W - .12, 2.44, 2.60, "concrete_light", "concrete_old")
    m.done()
