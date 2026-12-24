"""Fire station: two floors of offices at the southeast and two open bays for the fire trucks.

Modeled whole, as it was before the earthquake of August 10, 2026 (that day's videos show fallen bricks). Details: 2024-12 and 2026-08 videos;
roof: 2024-09 take-off (arc along s, crown at z 8.3)."""
import random

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

S0, S1, SM = -578.6, -558.2, -565.0                       # northwest end, alley, wall between offices and bays
T0, TB, T1 = 145.0, 157.0, 164.6                          # front, back of the bays, back of the offices
CUB = c.curva([(556.7, 6.95), (567.9, 8.3), (579.0, 6.95)], 14)      # profile in b = -s


def alto(s):
    return c.alto(CUB, -s)


def build(ap, b):
    n = b["name"]
    muros, techo, dentro = Mesh("Bomberos_muros", n), Mesh("Bomberos_techo", n), Mesh("Bomberos_interior", n)
    g = c.norte(techo, 0)

    # ---- roof: blue sheet with a deep overhang and exposed gray trusses
    ofi = [p for p in c.tramo(CUB, CUB[0][0], -SM + 1.0)]
    pc.roof_sheet(g, T0 - 1.6, TB + .5, CUB, .10, "techo_azul", "sofito_gris", "junta_azul", ribs=False)
    pc.roof_ribs(g, T0 - 1.6, TB + .5, CUB, "junta_azul", .5, .05, .07)
    pc.roof_sheet(g, TB + .5, T1 + .5, ofi, .10, "techo_azul", "sofito_gris", "junta_azul", ribs=False)
    pc.roof_ribs(g, TB + .5, T1 + .5, ofi, "junta_azul", .5, .05, .07)
    for t in (T0 - 1.55, T0 - .1, 149.0, 153.0, TB - .1):                              # curved beams
        for (b0, z0), (b1, z1) in zip(CUB, CUB[1:]):
            g.tube((t, b0, z0 - .22), (t, b1, z1 - .22), .11, "gris_columna", 4)
    for t in (160.5, T1 + .4):
        for (b0, z0), (b1, z1) in zip(ofi, ofi[1:]):
            g.tube((t, b0, z0 - .22), (t, b1, z1 - .22), .11, "gris_columna", 4)
    for s in (-557.3, -561.5, -565.0, -568.3, -571.4, -574.9, -578.3):                 # purlins
        z = alto(s) - .16
        fin = T1 + .45 if s > SM - .8 else TB + .45
        g.box(T0 - 1.58, fin, -s - .05, -s + .05, z - .08, z + .07, "gris_columna")
    canal = c.ciudad(techo, 0)
    for b_, lado in ((556.7, 1), (579.0, -1)):
        x0, x1 = T0 - 1.6, (T1 + .5 if lado > 0 else TB + .5)
        g.box(x0, x1, min(b_, b_ - lado * .16), max(b_, b_ - lado * .16), 6.72, 6.90, "acero_claro")

    # ---- office front
    f = c.rampa(muros, T0)
    ab = (558.75, 562.3, .75, 2.5)                                                     # ground floor window wall
    alta = [(558.65, 560.0, 3.55, 5.35), (561.6, 562.75, 3.55, 5.35)]
    pta = (560.05, 561.55, 3.05, 5.35)
    pc.wall(f, -S1 + .3, 563.0, pc.FOUNDATION, 6.3, "crema", [ab, *alta, pta], inside="interior_crema")
    pc.window(f, ab, 4, (.66,), "vidrio_oscuro", "white")
    for o in alta:
        pc.window(f, o, 1, (.25,), "vidrio_oscuro", "white", sill=None)
    pc.door(f.at(0, 0, 3.05), pta[0], pta[1], 2.3, 2, "white", glass="vidrio_oscuro")
    f.box(-S1 + .3, 563.0, 0, .03, -.3, .55, "franja_parda")
    f.box(-S1 + .3, 563.0, 0, .04, 5.55, 5.85, "franja_parda")
    # balcony with railing and sign
    f.box(558.3, 563.4, -.02, 1.25, 2.72, 3.06, "crema", "gris_muro")
    f.box(558.3, 563.4, 1.22, 1.30, 2.72, 3.10, "gris_muro")
    pc.railing(f, [(558.4, .05), (558.4, 1.18), (563.3, 1.18), (563.3, .05)], 3.05, 1.0, "gris_columna", 1.25, (.25, .5, .75))
    f.box(560.6, 563.3, 1.29, 1.36, 2.62, 3.42, "azul_bomberos")
    f.box(560.6, 563.3, 1.355, 1.37, 2.62, 2.70, "azul_mostrador")
    f.text("Bomberos Aeronáuticos", .165, 562.32, 3.14, "ink_white", 1.372)
    f.text("Airport firefighters", .13, 562.32, 2.90, "ink_white", 1.372)
    f.tube((560.92, 1.355, 3.03), (560.92, 1.374, 3.03), .22, "ink_white", 18)
    f.tube((560.92, 1.37, 3.03), (560.92, 1.38, 3.03), .13, "azul_bomberos", 14)
    # breeze-block panel between offices and bays
    f.box(563.0, 565.0, -.16, 0, pc.FOUNDATION, 6.3, "gris_muro")
    for j in range(28):
        for i in range(9):
            a, z = 563.12 + .21 * i, .62 + .195 * j
            f.panel(a, a + .15, z, z + .055, .012, "void")
    for z in (3.02,):
        f.box(563.0, 565.0, -.02, .10, z, z + .18, "crema")
    f.box(563.55, 564.45, .0, .34, 1.45, 2.1, "light_grey")                            # air conditioning unit
    f.tube((563.92, .335, 1.78), (563.92, .352, 1.78), .24, "grille", 14)
    f.box(563.6, 563.7, 0, .36, 1.38, 1.46, "steel")
    f.box(564.3, 564.4, 0, .36, 1.38, 1.46, "steel")

    # ---- fire truck bays
    for a, r in ((565.1, .17), (571.4, .15), (578.45, .17)):
        f.box(a - r, a + r, -.34, .02, pc.FOUNDATION, alto(-a) - .15, "gris_columna")
    for i in range(6):                                                                 # yellow and black base
        f.box(571.4 - .16, 571.4 + .16, -.35, .03, .07 + .22 * i, .07 + .22 * (i + 1), "yellow" if i % 2 else "black")
    f.box(565.0, 578.5, -.24, -.04, 5.74, 6.04, "gris_columna")
    muros.box(T0 - .1, TB, S0 + .05, SM, pc.FOUNDATION, .07, "concrete", "concrete_light")
    muros.box(T0 - .1, T1 - .1, SM, S1 - .05, pc.FOUNDATION, .09, "concrete", "piso_beige")
    muros.box(T0 - 1.5, T0 - .08, S0 - .2, -563.2, -.35, .055, "concrete", "concrete_light")          # slab in front of the bays
    muros.box(T0 - 1.15, T0 - .02, -565.0, S1 + 1.1, -.35, .18, "concrete", "concrete_light")         # sidewalk
    w = c.rampa(dentro, TB)
    # back: wall that follows the curve and leaves a slit of light under the roof (2024-03 video, second 597)
    puerta = (576.9, 577.9, .07, 2.2)
    pc.wall(w, 565.0, -S0, pc.FOUNDATION, 5.4, "crema", [puerta], inside="crema")
    p_ = c.tramo(CUB, -SM, -S0)
    g.extrude([(p_[0][0], 5.38), (p_[-1][0], 5.38)] + [(y, max(5.6, z - .80)) for y, z in p_[::-1]], TB - .22, TB, "crema")
    pc.door(w.at(0, 0, .07), puerta[0], puerta[1], 2.13, 1, "metal_grey")
    for i in range(8):
        a = 565.3 + 1.86 * i
        g.box(TB - .16, TB - .06, a - .05, a + .05, max(5.6, alto(-a) - .82), alto(-a) - .06, "gris_columna")
    w.box(565.0, -S0, 0, .03, .0, 1.0, "franja_parda")
    w.box(565.0, -S0, 0, .03, 3.0, 3.3, "franja_parda")
    # room with a loft at the back of the southeast bay: light panel above, white door and window below
    fr = c.rampa(dentro, 152.0)
    pc.wall(fr, 565.05, 570.5, 2.95, 5.55, "crema", inside="interior_crema")
    fr.box(565.05, 570.5, -.02, .04, 2.80, 3.02, "gris_columna")
    dentro.box(152.0, TB - .2, -570.5, -565.05, 5.52, 5.62, "crema", "concrete_light")
    dentro.box(152.0, TB - .2, -570.5, -565.05, 2.86, 2.96, "concrete", "concrete")
    lado = c.norte(dentro, -570.5)
    pc.wall(lado, 152.0, TB - .2, .07, 5.55, "crema", inside="interior_crema")
    lado.box(152.0, TB - .2, -.02, .03, 2.86, 3.14, "franja_parda")
    fr = c.rampa(dentro, 153.3)
    o = [(565.5, 567.2, .07, 2.25), (568.9, 569.9, .07, 2.25)]
    pc.wall(fr, 565.05, 570.3, .06, 2.9, "crema", o, inside="interior_crema")
    pc.door(fr.at(0, 0, .07), o[0][0], o[0][1], 2.18, 2, "white", glass="vidrio_oscuro")
    pc.door(fr.at(0, 0, .07), o[1][0], o[1][1], 2.18, 1, "white", glass="vidrio_oscuro")
    # northwest side: wall with a beam at mid-height and a breeze-block band above (2025-09 video)
    w = c.norte(dentro, S0)
    pc.wall(w, T0 + .15, TB, pc.FOUNDATION, 4.72, "crema", inside="crema")
    pc.wall(w, T0 + .15, TB, 4.70, 5.92, "gris_muro", inside="gris_muro")
    pc.wall(w, T0 + .15, TB, 5.90, alto(S0) - .10, "crema", inside="crema")
    for j in range(6):
        for i in range(52):
            a, z = T0 + .34 + .225 * i, 4.80 + .19 * j
            if a < TB - .3 and not any(abs(a + .08 - t) < .2 for t in (145.6, 149.2, 153.0, 156.8)):
                w.panel(a, a + .15, z, z + .11, .012, "void")
                w.face([(a + .15, -.232, z), (a, -.232, z), (a, -.232, z + .11), (a + .15, -.232, z + .11)], "void")
    w.box(T0 + .15, TB, -.02, .05, 3.0, 3.3, "franja_parda")
    w.box(T0 + .15, TB, -.02, .03, -.3, .55, "franja_parda")
    z_ = alto(S0) - .15
    for t in (145.6, 149.2, 153.0, 156.8):
        w.box(t - .1, t + .1, -.24, .05, pc.FOUNDATION, z_, "gris_columna")
    q = c.sur(dentro, S0 + .22)
    q.box(-TB, -T0 - .15, -.02, .04, 3.0, 3.3, "gris_columna")
    for i in range(8):                                                                  # hanging suits and helmets
        a = -156.3 + .42 * i
        q.box(a - .16, a + .16, .02, .24, .95, 1.75, "yellow" if i % 3 else "orange")
        q.tube((a, .14, 1.86), (a, .14, 1.98), .14, "red" if i % 2 else "white", 10, .08)
    q.box(-156.6, -153.1, 0, .06, 1.72, 1.80, "steel")
    # office face toward the bays
    x = c.norte(dentro, SM - .02)
    v = (147.0, 149.4, 3.6, 4.9)
    pc.wall(x, T0, T1 - .2, pc.FOUNDATION, 6.6, "crema", [v], inside="interior_crema")
    pc.window(x, v, 2, (), "vidrio_oscuro", "white")
    x.box(T0, 151.98, 0, .03, .0, 1.0, "franja_parda")
    for a in (568.2, 574.8):
        for t in (148.5, 153.5):
            k = c.rampa(dentro, t)
            pc.strip_light(k, a, 0, alto(-a) - .62, 1.5)
            k.tube((a, 0, alto(-a) - .62), (a, 0, alto(-a) - .05), .015, "steel", 4)

    # ---- alley side
    q = c.sur(muros, S1)
    v = [(-148.9, -145.5, .75, 2.55), (-154.2, -152.4, 1.2, 2.55), (-159.6, -158.0, 1.6, 2.5),
         (-148.6, -145.6, 3.75, 5.45), (-154.0, -152.0, 3.9, 5.3), (-160.4, -158.4, 3.9, 5.3)]
    p = (-150.95, -149.85, .09, 2.55)
    pc.wall(q, -T1, -T0, pc.FOUNDATION, 6.62, "crema", v + [p], inside="interior_crema")
    for o, k, tr in zip(v, (4, 3, 2, 3, 2, 2), ((.66,), (), (), (), (), ())):
        pc.window(q, o, k, tr, "vidrio_oscuro", "white")
    pc.door(q.at(0, 0, .09), p[0], p[1], 2.05, 1, "white")
    pc.window(q, (p[0], p[1], 2.14, 2.55), 1, (), "vidrio_oscuro", "white", sill=None)
    q.box(-T1, p[0] - .06, 0, .03, -.3, .55, "franja_parda")
    q.box(p[1] + .06, -T0, 0, .03, -.3, .55, "franja_parda")
    q.box(-T1, -T0, 0, .035, 2.86, 3.2, "franja_parda")
    for a in (-T1 + .16, -156.6, -151.4, -T0 - .16):
        q.box(a - .15, a + .15, -.05, .10, pc.FOUNDATION, 6.62, "gris_columna")
    for a in (-156.25, -151.05):
        pc.downpipe(q, a, 6.7, "gris_columna", b=.07)
    q.box(p[0] - .2, p[1] + .2, .0, .9, -.35, .085, "concrete", "concrete_light")
    # town-side end with a metal staircase
    h = c.ciudad(muros, T1)
    v = [(-563.0, -561.2, 1.3, 2.4), (-563.4, -561.6, 3.9, 5.2)]
    p = (-560.4, -559.4, 3.2, 5.3)
    pc.wall(h, SM, S1, pc.FOUNDATION, 6.62, "crema", v + [p], inside="interior_crema")
    for o in v:
        pc.window(h, o, 2, (), "vidrio_oscuro", "white")
    pc.door(h.at(0, 0, 3.2), p[0], p[1], 2.1, 1, "metal_grey")
    h.box(SM, S1, 0, .03, -.3, .55, "franja_parda")
    h.box(SM, S1, 0, .035, 2.75, 3.05, "franja_parda")
    h.box(-560.8, -558.6, -.02, 1.2, 3.02, 3.17, "steel")
    for i in range(16):                                                                    # the last step is the ground
        h.box(-561.05 - .26 * i, -560.76 - .26 * i, .15, 1.15, 3.0 - .178 * (i + 1), 3.05 - .178 * (i + 1), "steel")
    for y in (.15, 1.15):
        h.tube((-560.8, y, 3.05), (-565.2, y, .03), .05, "gris_columna", 6)
        h.tube((-560.8, y, 4.05), (-565.2, y, 1.03), .025, "gris_columna", 6)
        h.tube((-558.65, y, 0), (-558.65, y, 4.1), .04, "gris_columna", 6)
        for i in range(5):
            h.tube((-560.8 - 1.1 * i, y, 3.05 - .755 * i), (-560.8 - 1.1 * i, y, 4.05 - .755 * i), .02, "gris_columna", 5)
    h.tube((-560.8, 1.15, 4.05), (-558.65, 1.15, 4.05), .025, "gris_columna", 6)
    # side walls closing the space under the curved roof
    for (x0, x1, t) in ((-S1, -SM, T0 - .02), (-S1, -SM, T1)):
        p_ = c.tramo(CUB, x0, x1)
        base = 6.28 if t < 146 else 6.44 if t < 158 else 6.6
        g.extrude([(p_[0][0], base), (p_[-1][0], base)] + [(y, z - .06) for y, z in p_[::-1]], t - (.2 if t > 146 else 0), t + (.2 if t < 146 else 0), "crema")
    # low annex with a white roof behind the bays
    k = pc.facades(muros, [(TB + .05, S0 + 1.2), (162.6, S0 + 1.2), (162.6, SM - .05), (TB + .05, SM - .05)])
    for e in k:
        if abs(e.origin[0] - (TB + .05)) < .01 and abs(e.u[0]) < .1:
            continue
        o = [(1.4, 2.4, .06, 2.1)] if e.length > 8 else []
        pc.wall(e, 0, e.length, pc.FOUNDATION, 2.9, "crema", o, inside="interior_crema")
        for y in o:
            pc.door(e.at(0, 0, .06), y[0], y[1], 2.04, 1, "metal_grey")
    pc.parapet_roof(muros, [(TB + .02, S0 + .9), (163.0, S0 + .9), (163.0, SM - .02), (TB + .02, SM - .02)], 2.88, 3.25, "alero_blanco", "panel_blanco", "sofito_gris", "alero_blanco", .15, .10)
    for m in (muros, techo, dentro):
        m.done(32)
