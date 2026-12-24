"""Public library next to the shopping center: three cream volumes with green eaves; the middle one is taller and glazed (2017 and 2024-09 videos)."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PISO = -.05


def build(ap, b):
    n = b["name"]
    m = Mesh("Biblioteca", n)
    f = c.rampa(m, 248.0)
    c.cimiento(m, 252.02, 279.98, -535.38, -508.82, -2.0, -.02)                # underground, no texture
    c.cimiento(m, 248.02, 252.1, -535.38, -508.82, -2.0, -.02)
    m.box(252.0, 280.0, -535.4, -508.8, PISO, 8.4, "centro_crema", "placa_gris")
    for s0, s1, abajo in ((-518.2, -508.8, True), (-535.4, -526.2, False)):
        a0, a1 = -s1, -s0
        m.box(248.0, 252.1, s0, s0 + .4, PISO, 9.2, "centro_crema")
        m.box(248.0, 252.1, s1 - .4, s1, PISO, 9.2, "centro_crema")
        f.box(a0 + .3, a1 - .3, -4.1, .0, 3.9, 4.5, "centro_crema")
        f.box(a0 + .35, a1 - .35, -.62, -.5, 4.45, 7.0, "vidrio_oscuro")
        if abajo:
            pc.curtain_wall(f, a0 + .4, a1 - .4, .05, 3.95, 1.5, levels=(2.5,), glass="vidrio_oscuro", frame="acero_claro", depth=.06, plinth="centro_crema")
            f.box(a0 + .3, a1 - .3, -4.0, -.02, -.6, .06, "centro_crema")
        else:
            f.box(a0 + .3, a1 - .3, -.4, -.05, PISO, 4.0, "centro_crema")
        k = 6
        for i in range(1, k):
            a = a0 + (a1 - a0) * i / k
            f.box(a - .03, a + .03, -.55, -.45, 4.45, 7.0, "dark_grey")
        f.extrude([(.45, 6.5), (.45, 6.64), (-.40, 8.55), (-.62, 8.55), (-.62, 6.85), (.2, 6.5)], a0 + .1, a1 - .1, "banda_verde")
        m.box(247.7, 256.0, s0 - .15, s1 + .15, 8.45, 8.95, "centro_crema", "placa_gris")
    # central volume
    for s in (-526.2, -518.6):
        m.box(247.4, 262.0, s, s + .45, PISO, 11.9, "centro_crema")
    m.box(247.5, 262.0, -526.0, -518.4, 11.2, 11.75, "centro_crema", "placa_gris")
    m.box(248.6, 252.1, -525.9, -518.4, 3.9, 4.4, "centro_crema")
    m.box(248.6, 252.1, -525.9, -518.4, 7.6, 8.1, "centro_crema")
    m.box(258.0, 258.3, -525.9, -518.4, 8.3, 11.3, "centro_crema")
    g = c.rampa(m, 248.8)
    pc.curtain_wall(g, 518.7, 525.7, .05, 3.92, 1.4, levels=(2.4,), glass="vidrio_oscuro", frame="acero_claro", doors=((521.2, 523.2, 2.35),), depth=.06, plinth="centro_crema")
    for z0, z1 in ((4.35, 7.65), (8.05, 11.25)):
        g.box(518.6, 525.8, -.10, 0, z0, z1, "vidrio_oscuro")
        for i in range(1, 5):
            g.box(518.6 + 1.44 * i - .03, 518.6 + 1.44 * i + .03, -.03, .05, z0, z1, "acero_claro")
    m.box(248.4, 252.2, -525.9, -518.4, -.6, .06, "centro_crema")
    f = c.norte(m, -535.4)
    for i in range(5):
        f.box(256 + 4.6 * i, 258.4 + 4.6 * i, -.05, .03, 5.0, 6.6, "vidrio_oscuro")
        f.box(256 + 4.6 * i, 258.4 + 4.6 * i, -.05, .03, 1.2, 2.8, "vidrio_oscuro")
    m.done()
