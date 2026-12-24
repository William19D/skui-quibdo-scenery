"""Taxi island in the plaza: palm, benches, low seats, meeting point board and recycling unit.

They share a single mesh because the palm crown passes over the benches. Positions: 2024-03 photo with solved camera; appearance: 2025-12 video."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c


def mueble(m, t, s, dt, ds):
    """Frame for a piece of furniture placed at (t, s) and facing (dt, ds)."""
    return pc.Frame(m, (t, s), (-ds, dt))


def aviso_verde(f):
    """Green meeting point board on a black four-legged frame, with a blue recycling unit beside it (2025-12 video)."""
    for a in (-.55, .55):
        for b in (-.22, .22):
            f.tube((a, b, -.5), (a, b, 1.75), .028, "black", 6)
    for z in (.28, 1.70):
        for b in (-.22, .22):
            f.box(-.55, .55, b - .02, b + .02, z - .02, z + .02, "black")
    f.box(-.60, .60, -.28, .28, 1.72, 2.86, "panel_verde")
    for g in (f, f.at(0, 0, 0, 180)):
        for x in (-.17, 0, .17):                                                       # three people
            y = 2.18 + (.05 if x == 0 else 0)
            g.box(x - .06, x + .06, .275, .292, y, y + .20, "ink_white")
            g.box(x - .04, x + .04, .275, .293, y + .22, y + .30, "ink_white")
        for sx in (-1, 1):                                                             # four arrows toward the center
            for sz in (-1, 1):
                e, h = (sx * .43, 2.33 + sz * .37), (sx * .27, 2.33 + sz * .21)
                for d in ((.10, 0), (0, .10)):
                    g.box(min(h[0], h[0] + sx * d[0]) - .012, max(h[0], h[0] + sx * d[0]) + .012, .275, .291,
                          min(h[1], h[1] + sz * d[1]) - .012, max(h[1], h[1] + sz * d[1]) + .012, "ink_white")
                g.tube((e[0], .283, e[1]), (h[0], .283, h[1]), .018, "ink_white", 4)
        g.text("PUNTO DE ENCUENTRO", .075, 0, 1.86, "ink_white", .29)
        g.text("Meeting point", .05, 0, 1.78, "ink_white", .29)
    f.box(-1.45, -.62, -.62, -.12, .06, 1.28, "azul_mueble")                          # blue recycling unit with a sheet-metal roof
    f.box(-1.52, -.55, -.70, -.04, 1.52, 1.56, "white")
    for a in (-1.46, -.61):
        for b in (-.64, -.10):
            f.tube((a, b, -.3), (a, b, 1.53), .018, "metal_grey", 5)


def banca_concreto(f):
    """Plaza bench: two curved concrete sides and black slats (2025-12 video)."""
    perfil = [(.36, -.05), (.36, .34), (-.06, .40), (-.24, .86), (-.33, .84), (-.30, .30), (-.36, -.05)]
    for a in (-.62, .50):
        f.extrude(perfil, a, a + .12, "concrete_light")
    for b in (.28, .16, .04, -.08):
        f.box(-.52, .52, b - .045, b + .045, .33 + (.28 - b) * .13, .425 + (.28 - b) * .1, "metal_dark")
    for k in range(4):
        b, z = -.13 - .032 * k, .50 + .095 * k
        f.box(-.52, .52, b - .02, b + .02, z, z + .075, "metal_dark")


def banca_larga(f):
    """Long plaza bench: two concrete supports and a plank with a tube backrest (2025-12 video)."""
    for a in (-1.5, 1.22):
        f.box(a, a + .28, -.26, .26, -.05, .52, "concrete_light")
    f.box(-1.3, 1.3, -.22, .22, .40, .46, "light_grey")
    f.tube((-1.36, -.22, .80), (1.36, -.22, .80), .022, "metal_grey", 6)
    for a in (-1.34, 0, 1.34):
        f.tube((a, -.22, .42), (a, -.22, .81), .02, "metal_grey", 6)


def dado_concreto(f):
    """Low dark concrete seat in the plaza (2025-12 video)."""
    f.box(-.42, .42, -.24, .24, .30, .42, "concrete_old", "concrete_old")
    f.box(-.20, .20, -.16, .16, -.05, .31, "concrete_old")


def build(ap, b):
    m = Mesh("Plazoleta_muebles", b["name"])
    aviso_verde(mueble(m, 182.3, -427.3, 1, 0))
    banca_larga(mueble(m, 179.6, -432.4, 1, 0))
    for t, s in ((184.0, -428.0), (186.9, -427.9)):
        banca_concreto(mueble(m, t, s, 0, -1))
    for t, s in ((182.6, -430.9), (184.2, -430.4), (186.9, -430.3)):
        dado_concreto(mueble(m, t, s, 1, 0))
    m.done()
