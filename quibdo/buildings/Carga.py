"""Cargo terminal: two floors with a gallery toward the plaza and a dock with columns toward the apron.

Measurements: 2024 photo of the plaza (solved camera: gallery axes) and satellite. Shops and signs, from northwest to southeast, from the 2025-12 video:
Moon Flight, Clic, white panels with a cabinet, SATENA, roller shutter, MP and air cargo companies. Apron side: 2026-08 video."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PERFIL = c.curva([(140.6, 6.45), (146.5, 7.38), (154.0, 7.80), (158.9, 7.50)], 14)
S0, S1, T0, TW, TG = -441.8, -402.6, 145.4, 155.7, 158.1      # ends, apron wall, town-side wall, gallery front
EJES = (-441.6, -436.6, -432.8, -428.4, -424.3, -420.0, -416.1, -412.3, -408.5, -402.85)
PLAT, LOSA = .92, 3.72


def build(ap, b):
    n = b["name"]
    muros, techo, frente = Mesh("Carga_muros", n), Mesh("Carga_techo", n), Mesh("Carga_galeria", n)

    # ---- roof
    c.cubierta(techo, PERFIL, S0 - .1, S1 + .35)
    c.testero(techo, PERFIL, S1 + .02, S1 + .62, .62)
    g = c.libre(techo)
    # air conditioning units next to the end wall of the new terminal (2024-09 and 2025-12 videos)
    g.box(S0 - .1, S0 + 1.25, 151.9, 152.85, 8.25, 8.95, "tuberia")
    techo.pipe(c.codos([(152.4, S0 + 1.1, 8.60), (152.4, S0 + 1.75, 8.60), (152.4, S0 + 1.75, 7.70)], .35), .33, "tuberia", 12)
    for s in (S0 + .15, S0 + 1.05):
        g.box(s - .04, s + .04, 151.95, 152.80, 7.70, 8.28, "steel")
    for s, t, w, d, h in ((-441.3, 153.3, 1.0, .8, 1.15), (-439.5, 151.7, 1.2, 1.0, 1.7), (-438.1, 149.9, 1.0, 1.0, 2.1)):
        pc.ac_unit(g, s, t, c.alto(PERFIL, t + d / 2) - .03, w, d, h, 1, "light_grey")
    te, z = PERFIL[0]                                                                  # apron eave: light edge and sloped gray soffit
    g.extrude([(te - .04, z - .02), (te - .04, z - .46), (te + .5, z - .50), (te + .5, z - .10), (te + .05, z - .13)], S0 - .10, S1 + .62, "alero_blanco")
    g.extrude([(te + .45, z - .47), (T0 + .05, 5.72), (T0 + .05, z + .55), (te + 1.2, z + .12), (te + .45, z - .12)], S0 - .08, S1 + .60, "alero_gris")
    te, z = PERFIL[-1]
    g.extrude([(te + .04, z - .02), (te + .04, z - .30), (TG + .12, z - .96), (TW + .02, z - .96), (TW + .02, z + .08), (te - .1, z - .13)], S0 - .08, S1 + .60, "alero_gris")

    # ---- platform and docks
    muros.box(142.4, TW, S0, S1 + .3, pc.FOUNDATION, PLAT, "concrete", "concrete_light")
    muros.box(TW - .02, 163.4, -437.6, S1 + .3, pc.FOUNDATION, PLAT, "concrete", "concrete_light")
    f = c.rampa(muros, 142.4)
    f.box(-S1 - .3, -S0, -.12, .015, PLAT - .16, PLAT + .012, "yellow")
    f = c.ciudad(muros, 163.4)
    f.box(-437.6, S1 + .3, -.14, .015, PLAT - .05, PLAT + .012, "concrete_dark")
    # ramp with railing at the northwest end
    muros.hexa([(TW, -441.6, -.5), (169.8, -441.6, -.5), (169.8, -437.7, -.5), (TW, -437.7, -.5)],
               [(TW, -441.6, PLAT), (169.8, -441.6, .035), (169.8, -437.7, .035), (TW, -437.7, PLAT)], "concrete", "concrete_light")
    alto = lambda t: PLAT + (.035 - PLAT) * (t - TW) / (169.8 - TW)
    r = c.libre(muros)
    for s in (-437.75, -441.5):
        for h in (.45, .75, 1.05):
            r.tube((s, 157.6, alto(157.6) + h), (s, 169.7, alto(169.7) + h), .024, "acero_claro", 6)
        for i in range(9):
            t = 157.6 + 12.1 * i / 8
            r.tube((s, t, alto(t) - .04), (s, t, alto(t) + 1.05), .024, "acero_claro", 6)

    # ---- apron facade: columns, roller shutters and hanging lamps
    f = c.rampa(muros, T0, PLAT)
    vanos = list(zip(EJES, EJES[1:]))
    top = 5.72 - PLAT
    for i, (s0, s1) in enumerate(vanos):
        a0, a1 = -s1 + .22, -s0 - .22
        ancho = min(3.2, a1 - a0 - .5)
        m0 = (a0 + a1) / 2 - ancho / 2
        if i % 3 != 1:
            pc.wall(f, a0 - .03, a1 + .03, -.02, top + .1, "crema", [(m0, m0 + ancho, 0, 3.3)], inside="interior_crema")
            pc.shutter_door(f, m0, m0 + ancho, 3.3, "cortina_gris")
        else:
            v = (a0 + .4, a0 + 1.8, 1.0, 2.3)
            d = (a1 - 1.35, a1 - .35)
            pc.wall(f, a0 - .03, a1 + .03, -.02, top + .1, "crema", [v, (*d, 0, 2.15)], inside="interior_crema")
            pc.window(f, v, 2, (), "vidrio_oscuro", "acero_claro")
            pc.door(f, *d, 2.15, 1, "metal_grey")
        f.box(a0, a1, 0, .03, 4.0, 4.35, "franja_parda")
    for s in EJES:
        f.box(-s - .2, -s + .2, -.2, .32, -.02, top + .15, "gris_columna")
    for s0, s1 in vanos:
        a = -(s0 + s1) / 2
        f.tube((a, 1.6, 4.55), (a, 1.6, 5.6), .015, "dark_grey", 4)
        f.tube((a, 1.6, 4.40), (a, 1.6, 4.58), .22, "light_grey", 14, .07)
        f.tube((a, 1.6, 4.38), (a, 1.6, 4.405), .18, "lamp_white", 12)
    for i, s in enumerate((-438.5, -425.0, -411.0)):                                   # dock trash cans and fire extinguishers
        pc.bin_(f, -s, .55, "black" if i % 2 else "green")
        e = min(EJES[1:-1], key=lambda x: abs(x - s))                                  # fire extinguisher hung on the side of the column
        f.box(-e + .18, -e + .36, .08, .26, .9, 1.45, "red")

    # ---- front toward the plaza: ground floor
    f = c.ciudad(frente, TW, PLAT)
    h1 = LOSA - PLAT
    locales = ["abierto", "Moon Flight", "clic", "puerta", "gabinete", "SATENA", "cortina", "MP", "carga"]
    for (s0, s1), tipo in zip(vanos, locales):
        a0, a1 = s0 + .22, s1 - .22
        if tipo == "abierto":
            p = (a0 + 1.2, a0 + 2.2)
            pc.wall(f, a0 - .1, a1 + .03, -.02, h1, "crema", [(*p, 0, 2.15)], inside="interior_crema")
            pc.door(f, *p, 2.15, 1, "metal_grey")
        elif tipo in ("Moon Flight", "clic", "SATENA", "MP", "carga"):
            pc.wall(f, a0 - .03, a1 + .03, 2.28, h1, "gris_muro")
            pc.curtain_wall(f, a0, a0 + 1.25, .02, 2.28, 1.25, levels=(1.0,), glass="vidrio", frame="acero_claro", depth=.05, plinth="gris_muro")
            f.box(a0 + 1.25, a0 + 1.37, -.18, .02, 0, 2.3, "gris_muro")
            frente.box(TW - 3.2, TW - 3.08, a0, a1, PLAT, LOSA - .1, "interior_crema")    # back of the shop, counter and light
            for s in (a0 - .1, a1):
                frente.box(TW - 3.2, TW - .1, s, s + .1, PLAT, LOSA - .1, "interior_crema")
            frente.box(TW - 3.2, TW - .15, a0, a1, LOSA - .12, LOSA - .06, "cielo")
            pc.counter(f.at(0, -1.3), a0 + 1.5, 0, 1.7, False, "white", "azul_mostrador")
            pc.strip_light(f, (a0 + a1) / 2, -1.7, 2.70, 1.4)
            f.box(a0 + .25, a1 - .15, 0, .10, 2.32, 2.75, "white")
            m0 = (a0 + a1 + .1) / 2
            if tipo == "Moon Flight":                                                  # blue-gray band on the left
                f.box(a0 + .25, a0 + 1.05, .09, .105, 2.32, 2.75, "azul_tablero")
                m0 += .4
            if tipo in ("MP", "carga"):                                                # no official brand file: name only
                f.text(*{"MP": ("MP Cargo", .28), "carga": ("Aerocarga", .26)}[tipo], m0, 2.53, "tinta_gris", .108)
            else:
                marca, ancho = {"Moon Flight": ("moon", 1.08), "clic": ("clic", .56), "SATENA": ("satena", 1.85)}[tipo]
                f.art(c.logo(marca), ancho, m0 - (.25 if tipo == "clic" else 0), 2.535, .108)
            if tipo == "clic":
                f.text("Cargo", .20, m0 + .40, 2.50, "tinta_gris", .108)
        elif tipo == "cortina":
            pc.wall(f, a0 - .03, a1 + .03, -.02, h1, "gris_muro", [(a0 + .15, a1 - .15, 0, 2.5)], inside="interior_crema")
            pc.shutter_door(f, a0 + .15, a1 - .15, 2.5, "cortina_gris")
        else:
            p = (a0 + .15, a0 + 1.05)
            o = [(*p, 0, 2.1)] if tipo == "puerta" else []
            pc.wall(f, a0 - .03, a1 + .03, -.02, h1, "gris_muro", o, inside="interior_crema")
            if o:
                pc.door(f, *p, 2.1, 1, "panel_gris", glass="vidrio_oscuro")
            f.box(a0 + (1.25 if o else .1), a1 - .1, 0, .04, .25, 2.05, "white")
            if tipo == "gabinete":
                f.box(a0 + .5, a0 + 1.2, .02, .24, .75, 1.6, "rojo_senal")
                f.box(a0 + .56, a0 + 1.14, .23, .25, .81, 1.54, "vidrio_oscuro")
            else:
                f.box(a0 + 2.0, a0 + 3.0, .03, .05, 1.35, 1.85, "azul_tablero")
    # ---- gallery slab and parapet with the sign
    frente.box(TW - .2, TG + .05, S0, S1, LOSA - .02, LOSA + .16, "gris_muro", "concrete_light")
    x = c.ciudad(frente, TG)
    x.box(S0, S1, -.18, .12, 2.62, LOSA + .20, "crema_gris", "gris_muro")
    x.text("Terminal de Carga", .46, -426.2, 3.12, "tinta_gris", .122, depth=.05)
    for s in EJES:
        frente.box(TG - .34, TG + .02, s - .17, s + .17, PLAT - .1, 6.58, "gris_columna")
    bar = c.libre(frente)
    for s0, s1 in vanos:
        for z in (.35, .62, .95):
            bar.tube((s0 + .1, TG - .02, LOSA + .18 + z), (s1 - .1, TG - .02, LOSA + .18 + z), .02, "acero_claro", 5)
        for j in range(1, 3):
            s = s0 + (s1 - s0) * j / 3
            bar.tube((s, TG - .02, LOSA + .12), (s, TG - .02, LOSA + 1.13), .02, "acero_claro", 5)
    # ---- upper floor
    f = c.ciudad(frente, TW, LOSA + .16)
    alto2 = 6.58 - LOSA - .16
    arriba = ["v", "v", "p", "pv", "vp", "v", "vp", "vv", "vv"]
    for (s0, s1), t in zip(vanos, arriba):
        a0, a1 = s0 + .22, s1 - .22
        o, clase = [], []
        L = a1 - a0
        if t == "v":
            o, clase = [(a0 + .35, a1 - .35, .75, 2.05)], ["v"]
        elif t == "p":
            o, clase = [(a0 + .4, a0 + 1.35, 0, 2.05), (a0 + 1.9, a0 + 2.85, 0, 2.05)], ["p", "p"]
        elif t == "pv":
            o, clase = [(a0 + .15, a0 + 1.05, 0, 2.05), (a0 + 1.35, a1 - .1, .75, 2.05)], ["p", "v"]
        elif t == "vp":
            o, clase = [(a0 + .1, a1 - 1.35, .75, 2.05), (a1 - 1.05, a1 - .15, 0, 2.05)], ["v", "p"]
        else:
            o, clase = [(a0 + .1, a0 + L / 2 - .12, .75, 2.05), (a0 + L / 2 + .12, a1 - .1, .75, 2.05)], ["v", "v"]
        pc.wall(f, a0 - .03, a1 + .03, -.05, alto2, "crema", o, inside="interior_crema")
        for q_, k in zip(o, clase):
            if k == "v":
                pc.window(f, q_, max(2, round((q_[1] - q_[0]) / .85)), (.35,), "vidrio_oscuro", "white", sill=None)
            else:
                pc.door(f, q_[0], q_[1], 2.05, 1, "gris_muro")
    for s in EJES:
        f.box(s - .24, s + .24, -.2, .08, -.02 - LOSA - .16 + PLAT, alto2, "gris_columna")

    # ---- ends
    for s, marco in ((S1, c.sur(muros, S1)), (S0, c.norte(muros, S0))):
        a = (-TW, -T0) if s == S1 else (T0, TW)
        o = [(-151.6, -149.6, 1.9, 3.0), (-151.6, -149.6, 4.7, 5.8)] if s == S1 else []
        pc.wall(marco, a[0], a[1], pc.FOUNDATION, 6.0, "crema", o, inside="interior_crema")
        for q_ in o:
            pc.window(marco, q_, 3, (), "vidrio_oscuro", "acero_claro")
        marco.box(a[0], a[1], 0, .03, 3.45, 3.8, "franja_parda")
        c.hastial(muros, PERFIL, s - .22 if s == S1 else s, s if s == S1 else s + .22, 6.0, "crema", t0=T0, t1=TW)
    for m in (muros, techo, frente):
        m.done(32)
