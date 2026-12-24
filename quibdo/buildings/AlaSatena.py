"""SATENA baggage wing and warehouse, northwest of the old terminal.

In 2015 it ended at s -546; today it reaches s -551 (2024-09 take-off). Apron facade from the 2026-08 video: cream wall with a window,
fire cabinet, metal gate and two open docks with a ramp. Town side: 2017 photo."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PERFIL = c.curva([(152.2, 6.95), (157.0, 7.3), (162.0, 7.05), (166.5, 6.3), (170.1, 5.35)], 12)
S0, S1, T0, T1 = -551.3, -535.52, 152.9, 169.2


def build(ap, b):
    n = b["name"]
    muros, techo = Mesh("Satena_muros", n), Mesh("Satena_techo", n)
    g = c.libre(techo)
    c.cubierta(techo, PERFIL, S0 - .55, S1 - .02)
    c.testero(techo, PERFIL, S0 - .75, S0 - .12, .85)
    te, z = PERFIL[0]
    g.extrude([(te + .02, z - .13), (te + .02, z - .40), (T0 + .1, 5.36), (T0 + .1, z - .16)], S0 - .73, S1 - .02, "gris_oscuro")
    te, z = PERFIL[-1]
    g.extrude([(te - .1, z - .12), (te + .28, z - .20), (te + .36, z - .42), (te + .2, z - .62), (T1 - .05, z - .62), (T1 - .05, z - .10)], S0 - .73, S1 - .02, "alero_blanco")

    # ---- apron facade
    f = c.rampa(muros, T0)
    v = (537.3, 539.7, 1.35, 3.2)
    puerta = (541.1, 543.2)
    pc.wall(f, 535.4, 543.35, pc.FOUNDATION, 5.42, "crema", [v, (*puerta, 0, 3.55)], inside="interior_crema")
    pc.window(f, v, 3, (.5,), "vidrio_oscuro", "acero_claro")
    f.box(puerta[0] + .02, puerta[1] - .02, -.14, -.07, .02, 3.54, "gris_oscuro")
    f.box(puerta[0] + .45, puerta[0] + 1.4, -.08, -.04, .05, 2.15, "metal_dark")
    f.box(puerta[0] + .55, puerta[0] + 1.3, -.05, -.03, 1.15, 1.95, "vidrio_oscuro")
    f.box(puerta[0] - .06, puerta[1] + .06, -.03, .04, 3.5, 3.62, "gris_columna")
    f.box(540.15, 540.8, -.02, .20, 1.05, 2.0, "rojo_senal")                            # fire hose cabinet
    f.box(540.22, 540.73, .19, .21, 1.12, 1.93, "vidrio_oscuro")
    pc.downpipe(f, 539.95, 5.5, "gris_columna")
    f.box(535.4, 543.35, 0, .03, -.3, .35, "franja_parda")
    pc.wall(f, 543.35, 551.1, 3.45, 5.42, "crema", inside="interior_crema")             # lintel over the docks
    for a in (543.55, 546.0, 551.12):
        f.box(a - .18, a + .18, -.30, .14, pc.FOUNDATION, 5.42, "gris_columna")
    pc.flood_light(f, 545.7, 4.95, reach=.16)
    f.box(536.3, 536.6, 0, .08, 4.3, 4.7, "light_grey")
    # concrete ramp up to the docks
    a0, a1 = 543.45, 551.3
    k = c.libre(muros)
    k.extrude([(148.4, -.4), (148.4, .035), (T0 - .05, .52), (T0 - .05, -.4)], -a1, -a0, "concrete", "concrete_light")
    muros.box(T0 - .06, T1 - .2, S0 + .1, -543.4, pc.FOUNDATION, .52, "concrete", "concrete_light")
    muros.box(T0 + .1, T1 - .2, -543.4, S1 - .1, pc.FOUNDATION, .07, "concrete", "piso_beige")
    for a in (546.9, 548.5, 550.3):                                                     # rubber bumpers
        f.box(a - .12, a + .12, -.02, .10, .20, .50, "rubber")

    # ---- dock interior: back wall, partition and blue SATENA container
    w = c.rampa(muros, 160.4)
    w.box(543.5, 551.0, -.15, 0, .4, 6.6, "interior_crema")
    muros.box(T0 + .15, 160.3, -543.55, -543.35, .4, 5.3, "interior_crema")
    for a in (545.0, 548.6):
        pc.strip_light(w, a, 4.0, 5.2, 1.6)
        w.tube((a, 4.0, 5.2), (a, 4.0, c.alto(PERFIL, 156.4) - .05), .015, "steel", 4)
    q = c.rampa(muros, 154.0, .52)
    q.box(543.9, 546.8, -1.7, 0, .22, 1.95, "satena_azul")
    q.extrude([(-1.75, 1.94), (.05, 1.94), (-.25, 2.18), (-1.45, 2.18)], 543.85, 546.85, "azul_mostrador")
    q.art(c.logo("satena", {"logo_satena_blue": "ink_white"}), 1.75, 545.35, 1.08, .012)
    for a in (544.4, 546.5):
        for y in (-.25, -1.45):
            q.tube((a, y - .06, .16), (a, y + .06, .16), .16, "tyre", 10)
            q.box(a - .05, a + .05, y - .05, y + .05, .14, .26, "steel")
    for a, y, m_, h_ in ((548.2, -3.6, "wood", .9), (549.6, -3.9, "metal_grey", 1.25), (548.9, -2.2, "wood", .55)):
        q.box(a - .55, a + .55, y - .5, y + .5, -.01, h_, m_)

    # ---- northwest side: cream with pilasters and downpipes
    g = c.norte(muros, S0)
    pc.wall(g, T0 - .1, T1, pc.FOUNDATION, 4.9, "crema", inside="interior_crema")
    c.hastial(muros, PERFIL, S0, S0 + .22, 4.9, "crema", t0=T0 - .1, t1=T1)
    for t in (158.3, 163.7, T1 - .15):
        g.box(t - .16, t + .16, -.05, .10, pc.FOUNDATION, c.alto(PERFIL, t) - .35, "gris_columna")
    g.box(T0, T1, 0, .03, -.3, .55, "franja_parda")
    pc.downpipe(g, 155.6, 6.6, "crema_gris")
    pc.wall_light(g, 161.0, 3.6)

    # ---- town side
    h = c.ciudad(muros, T1)
    v = [(-549.8 + 2.5 * i, -548.0 + 2.5 * i, 3.55, 4.35) for i in range(3)] + [(-541.4, -539.9, 3.55, 4.35)]
    p = (-541.6, -540.2, 0, 2.3)
    pc.wall(h, S0, S1, pc.FOUNDATION, 4.85, "crema", v + [p], inside="interior_crema")
    for o in v:
        pc.window(h, o, 3, (), "vidrio_oscuro", "metal_dark", sill=None)
    pc.door(h, p[0], p[1], 2.3, 2, "metal_grey")
    h.box(S0, p[0] - .1, 0, .03, -.3, .55, "franja_parda")
    h.box(S0, S1, 0, .04, 3.2, 3.45, "gris_muro")
    for a in (S0 + .16, -543.6):
        h.box(a - .16, a + .16, -.05, .10, pc.FOUNDATION, 4.85, "gris_columna")
    # solid gray gate that closes the alley next to the fire station
    r = c.rampa(muros, 166.0)
    r.box(551.35, 558.1, -.06, 0, .10, 2.6, "gris_muro")
    for a in (551.45, 554.7, 554.85, 558.0):
        r.box(a - .05, a + .05, -.10, .05, pc.FOUNDATION, 2.75, "gris_columna")
    for z in (.2, 1.35, 2.5):
        r.box(551.4, 558.05, -.02, .05, z - .04, z + .04, "gris_columna")
    c.palma_en(muros, 151.35, -545.0, 5, 11.6, .19, 30, 3.4, .72, .45, falda=6)                   # two palms next to the light tower (2024-03 and 2024-09 videos)
    c.palma_en(muros, 151.1, -542.3, 9, 7.2, .15, 24, 2.6, .62, .2, falda=4)
    c.palma_en(muros, 171.6, -538.2, 6, 9.4, .17, 28, 3.2, .68, .4, falda=4)
    for m in (muros, techo):
        m.done(32)
