"""Covered boarding walkway in front of the terminal: gray posts, flat roof with white slabs and green and blue perforated panels.

Bays measured in two frames of the 2024-09 take-off (s, +-0.4 m); northwest end and downpipe from the 2026-08 video."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

T0, T1, S0, S1 = 133.55, 137.35, -548.4, -467.3
TECHO = 3.42
VANOS = [(-469.5, S1, "verde"), (-473.1, -469.5, "v2"), (-475.2, -473.1, "puerta"), (-477.0, -475.2, "v1"), (-484.4, -477.0, "v4"), (-486.7, -484.4, "verde"),
         (-494.6, -486.7, "azul"), (-497.0, -494.6, "v1"), (-502.2, -497.0, "v3"), (-504.5, -502.2, "v1"), (-506.8, -504.5, "puerta"), (-508.7, -506.8, "v1"),
         (-511.0, -508.7, "verde"), (-518.7, -511.0, "azul"), (-521.5, -518.7, "v2"), (-523.6, -521.5, "puerta"), (-524.8, -523.6, "v1"), (-534.7, -524.8, "v5"),
         (-541.1, -534.7, "v3"), (S0, -541.1, "azul_fin")]
CUBIERTOS = ((-471.1, -467.5), (-487.7, -484.7), (-497.6, -494.6), (-511.5, -508.8))      # roofed passages to the lounge


def build(ap, b):
    n = b["name"]
    m, techo = Mesh("Corredor_paneles", n), Mesh("Corredor_techo", n)
    f = c.rampa(m, T0)
    m.box(T0 - .15, T1 + .15, S0 - .2, S1 + .2, pc.FOUNDATION, .07, "concrete", "concrete_light")

    # ---- front toward the apron
    for k, (s0, s1, tipo) in enumerate(VANOS):
        a0, a1 = -s1 + .07, -s0 - .07
        if tipo in ("verde", "azul", "azul_fin"):
            f.box(a0, a1, -.10, .02, .05, .26, "concrete_light")
            if tipo == "verde":
                c.perforado(f, a0, a1, .26, 2.98, 0, "panel_verde", "hoja_verde", 1.1, 9, 40 + k)
            else:
                g0 = a0 + (1.0 if tipo == "azul" else 1.25)
                g1 = a1 - (1.0 if tipo == "azul" else 1.2)
                c.perforado(f, a0, g0, .26, 2.98, 0, "panel_verde", "hoja_verde", 1.1, 9, 60 + k)
                c.perforado(f, g0, g1, .26, 2.98, 0, "panel_azul", "hoja_azul", 1.15, 9, 80 + k)
                if g1 < a1 - .5:
                    c.perforado(f, g1, a1, .26, 2.98, 0, "panel_verde", "hoja_verde", 1.1, 9, 100 + k)
            f.box(a0, a1, -.06, .03, 2.96, 3.04, "gris_columna")
        elif tipo == "puerta":
            pc.door(f.at(0, 0, .07), a0, a1, 2.35, 2, "gris_columna", glass="vidrio_oscuro", depth=.03)
            pc.curtain_wall(f, a0, a1, 2.42, 3.04, a1 - a0, glass="vidrio", frame="gris_columna", depth=.04)
        else:
            f.box(a0, a1, -.10, .02, .05, .32, "concrete_light")
            pc.curtain_wall(f, a0, a1, .32, 3.04, (a1 - a0) / int(tipo[1]), levels=(1.7,), glass="vidrio", frame="gris_columna", depth=.04)
    ejes = sorted({s for v in VANOS for s in v[:2]})
    for s in ejes:
        m.box(T0 - .07, T0 + .07, s - .07, s + .07, pc.FOUNDATION, TECHO + .02, "gris_columna")
        m.box(T1 - .07, T1 + .07, s - .07, s + .07, pc.FOUNDATION, TECHO + .02, "gris_columna")
        m.box(T0, T1, s - .05, s + .05, TECHO - .16, TECHO + .02, "gris_columna")
    for t in (T0, T1):
        m.box(t - .06, t + .06, S0, S1, TECHO - .18, TECHO + .02, "gris_columna")
    # garden side: open, with a low wall; blue panel at the northwest end
    j = c.ciudad(m, T1)
    huecos = [(a, e) for a, e in CUBIERTOS]
    cortes = [S0] + [x for a, e in sorted(huecos) for x in (a, e)] + [S1]
    for a, e in zip(cortes[::2], cortes[1::2]):
        if e - a > .3:
            j.box(a, e, -.12, .05, .05, .42, "concrete_light")
    c.perforado(j, S0 + .1, -547.1, .42, 2.98, .02, "panel_verde", "hoja_verde", 1.1, 9, 130)
    c.perforado(j, -547.1, -541.2, .42, 2.98, .02, "panel_azul", "hoja_azul", 1.15, 9, 131)
    # end cap of the northwest end and round downpipe
    m.tube((T1 + .05, S0 - .32, .05), (T1 + .05, S0 - .32, 3.1), .085, "gris_columna", 10)
    m.pipe([(T1 + .05, S0 - .32, 3.0), (T1 - .15, S0 - .32, 3.28), (T1 - 1.2, S0 - .32, 3.30), (T1 - 1.2, S0 - .1, 3.38)], .085, "gris_columna", 10)

    # ---- roof: thin slab, white plates at the southeast, dark stretch and white end cap
    techo.box(T0 - 1.05, T1 + .35, S0 - .45, S1 + .35, TECHO, TECHO + .20, "gris_columna", "placa_gris")
    techo.box(T0 - 1.0, T1 + .3, S0 - .4, S1 + .3, TECHO - .012, TECHO + .01, "sofito_gris")
    placas = [(-474.5, -467.2), (-480.3, -474.75), (-486.5, -480.55), (-494.5, -486.75), (-502.1, -494.75), (-508.8, -502.35), (-516.4, -509.05)]
    for a, e in placas:
        techo.box(T0 - .85, T0 + 2.1, a, e, TECHO + .18, TECHO + .33, "panel_blanco")
    for a, e in ((-541.2, -526.6), (-548.75, -541.4)):
        techo.box(T0 - .95, T1 + .25, a, e, TECHO + .18, TECHO + .32, "panel_blanco")
    for a, e in CUBIERTOS:
        techo.box(T1 - 1.6, 141.7, a, e, TECHO + .30, TECHO + .46, "panel_blanco")
        for s in (a + .15, e - .15):
            m.box(140.9, 141.02, s - .06, s + .06, pc.FOUNDATION, TECHO + .32, "gris_columna")
            m.box(T1 - 1.5, 141.0, s - .05, s + .05, TECHO + .12, TECHO + .31, "gris_columna")
        m.box(T1 - .02, 142.7, a + .1, e - .1, pc.FOUNDATION, .06, "concrete", "concrete_light")
    for s in range(-546, -468, 6):
        techo.box(135.1, 135.7, s - .6, s + .6, TECHO - .07, TECHO - .005, "lamp_vestibulo")
    m.done(32)
    techo.done(32)
