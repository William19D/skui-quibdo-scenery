"""Low towable stairs for ATR and Twin Otter, blue with an orange band (2026-06 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("escalera_baja", PROTOTYPE + "escalera_baja")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    n, alto, largo = 7, 1.55, 1.9
    for a in (-.55, .55):
        f.box(a - .04, a + .04, -1.6, 1.35, .30, .40, "azul_inversa")
    for b in (-1.55, -.15, 1.30):
        f.box(-.58, .58, b - .04, b + .04, .30, .40, "azul_inversa")
    for k in range(n):
        z, b = .38 + (alto - .38) * (k + 1) / n, 1.30 - largo * k / n
        f.box(-.56, .56, b - .30, b, z - .04, z, "light_grey")
    f.box(-.52, .52, -1.6, 1.30 - largo + .05, alto - .06, alto, "light_grey")
    for a in (-.55, .55):
        g = [f.p(a, 1.38, .34), f.p(a, 1.38, 1.0), f.p(a, -.55, alto + .95), f.p(a, -1.6, alto + .95), f.p(a, -1.6, alto - .10), f.p(a, -.62, alto - .10)]
        m.double(g, "azul_inversa")
        h = [f.p(a * 1.02, 1.36, .62), f.p(a * 1.02, 1.36, .80), f.p(a * 1.02, -.60, alto + .62), f.p(a * 1.02, -.60, alto + .44)]
        m.double(h, "naranja_inversa")
        f.tube((a, 1.38, 1.0), (a, -.55, alto + .95), .025, "azul_inversa", 6)
        f.tube((a, -.55, alto + .95), (a, -1.6, alto + .95), .025, "azul_inversa", 6)
        for b in (-1.55, -.6):
            f.tube((a, b, .3), (a, b, alto), .03, "metal_dark", 6)
        for b in (-1.0, 1.0):
            s = 1 if a > 0 else -1
            f.tube((a + s * .02, b, .2), (a + s * .16, b, .2), .2, "tyre", 14)
            f.box(a - .03, a + .03, b - .03, b + .03, .18, .34, "metal_dark")
    m.pipe([(0, 1.33, .35), (0, 2.1, .28), (0, 2.5, .28)], .028, "yellow")
    m.done()
