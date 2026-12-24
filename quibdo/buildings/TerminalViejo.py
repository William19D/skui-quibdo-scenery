"""Original terminal: blue standing-seam vault with cream fascias at the gable ends.

Measurements: 2017 photo from the shopping center (solved camera: facade axes at s -526.3, -516.9, -508.0, -499.1; eave z 4.95 at t 180.6),
2015-12 photo from the apron (two floors on the northwest side, high wall with windows) and 2024 videos (lobby)."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PERFIL = c.curva([(152.4, 9.3), (157, 9.12), (162, 8.62), (168, 7.72), (173, 6.62), (177, 5.75), (180.6, 4.95)], 18)
S0, S1, T0, T1 = -535.5, -498.4, 154.0, 178.7
EJES = (-526.3, -516.9, -508.0, -499.1)
PISO = .06


def build(ap, b):
    n = b["name"]
    muros, techo, dentro, muebles = Mesh("Viejo_muros", n), Mesh("Viejo_techo", n), Mesh("Viejo_interior", n), Mesh("Viejo_muebles", n)
    g = c.libre(techo)

    # ---- roof: continuous blue sheet, without the double seams shown in the old satellite image (2025-12 video)
    c.cubierta(techo, PERFIL, S0 - 1.0, S1 + 1.0)
    for s in (-526.0, -503.3):
        c.cono_cubierta(techo, PERFIL, 158.6, s)
    c.testero(techo, PERFIL, S1 + .15, S1 + 1.35, 1.0)
    c.testero(techo, PERFIL, S0 - 1.35, S0 - .15, 1.0)
    # rounded gutter on the town-side eave and sloped skirt on the apron side
    te, z = PERFIL[-1]
    g.extrude([(te - .15, z - .13), (te - .02, z - .04), (te + .45, z - .16), (te + .78, z - .42), (te + .86, z - .68), (te + .72, z - .92), (te + .35, z - 1.03),
               (T1 - .1, z - 1.03), (T1 - .1, z - .13)], S0 - 1.33, S1 + 1.33, "alero_blanco")
    zc = z - 1.03
    te, z = PERFIL[0]
    g.extrude([(te + .02, z - .13), (te + .02, z - .42), (T0 + .1, z - 1.32), (T0 + .1, z - .16)], S0 - 1.33, S1 + 1.33, "gris_oscuro")

    # ---- town-side facade
    f = c.ciudad(muros, T1)
    pc.wall(f, S0, EJES[0], pc.FOUNDATION, zc + .05, "crema", inside="interior_crema")
    c.perforado(f, -534.9, -526.75, .14, 2.52, .16, "panel_azul", "hoja_azul", 1.16, 7, 21)
    c.perforado(f, -534.9, -526.75, 2.52, 3.42, .16, "panel_verde", "hoja_verde", 1.16, 7, 22)
    f.box(-534.9, -526.75, 0, .10, pc.FOUNDATION, .16, "gris_muro")
    # doors: eight white leaves and blue sign
    x0, x1 = EJES[0] + .2, EJES[1] - .2
    d0, d1 = -525.3, -517.9
    pc.curtain_wall(f, x0, d0, 0, zc + .04, .9, levels=(2.35,), glass="vidrio", frame="acero_claro", depth=.05, plinth="gris_muro")
    pc.curtain_wall(f, d1, x1, 0, zc + .04, .9, levels=(2.35,), glass="vidrio", frame="acero_claro", depth=.05, plinth="gris_muro")
    paso = (d1 - d0) / 4
    for i in range(4):
        pc.door(f.at(0, 0, PISO), d0 + paso * i, d0 + paso * (i + 1), 2.3, 2, "acero_claro", glass="vidrio", depth=.02)
    pc.curtain_wall(f, d0, d1, 2.36, zc + .04, paso / 2, levels=(), glass="vidrio", frame="acero_claro", depth=.05)
    f.box(d0 + .8, d1 - .8, -.03, .16, 2.62, 3.22, "azul_mostrador")
    f.text("Entrada 2", .38, (d0 + d1) / 2, 2.92, "ink_white", .168)
    # glazing
    for a0, a1, k in ((EJES[1] + .2, EJES[2] - .2, 6), (EJES[2] + .2, -502.75, 3)):
        f.box(a0, a1, -.18, .02, pc.FOUNDATION, .30, "crema", "concrete_light")
        pc.curtain_wall(f, a0, a1, .30, zc + .04, (a1 - a0) / k, levels=(1.35, 2.45), glass="vidrio", frame="acero_claro", depth=.05)
    v = [(-502.3, -500.95, 2.55, 3.25), (-500.8, -499.5, 2.55, 3.25)]
    pc.wall(f, -502.75, S1, pc.FOUNDATION, zc + .05, "crema", v, inside="interior_crema")
    for o in v:
        pc.window(f, o, 2, (), "vidrio_oscuro", "metal_dark", sill=None)
    f.box(-502.75, S1, 0, .03, -.3, .30, "franja_parda")
    for s in EJES:
        f.box(s - .2, s + .2, -.30, .22, pc.FOUNDATION, zc + .05, "gris_columna")
    f.box(-502.55, -500.35, .0, .07, .75, 2.4, "panel_verde")                          # "En nuestro aeropuerto..." sign
    f.text("En nuestro aeropuerto", .17, -501.45, 2.14, "ink_white", .078)
    f.text("puedes encontrar", .17, -501.45, 1.92, "ink_white", .078)
    f.box(-502.35, -500.55, .06, .076, .92, 1.72, "ink_white")
    f.box(-500.2, -499.55, 0, .07, .6, 2.35, "azul_tablero")

    # ---- gable ends: cream wall, strip of dark windows
    q = c.sur(muros, S1)
    v = [(-178.35, -175.85, 2.45, 3.6), (-175.6, -173.6, 2.45, 3.6), (-173.4, -169.8, 2.45, 3.6)]
    pc.wall(q, -T1, -169.65, pc.FOUNDATION, 4.0, "crema", v, inside="interior_crema")
    for o, k in zip(v, (3, 2, 4)):
        pc.window(q, o, k, (), "vidrio_oscuro", "acero_claro", sill=None)
    # large sign and tile board (2025-12 video)
    q.box(-177.8, -173.5, 0, .05, .72, 2.22, "panel_verde")
    for i, x in enumerate(("En nuestro", "aeropuerto", "puedes", "encontrar:")):
        q.text(x, .21, -176.75, 1.96 - .25 * i, "ink_white", .058)
    q.box(-173.5, -171.3, 0, .045, .55, 2.08, "panel_verde")
    for x, z in ((-174.1, 1.62), (-173.95, 1.0), (-173.4, 1.5), (-172.75, 1.5), (-172.1, 1.5), (-173.3, .85), (-172.6, .85)):
        q.box(x, x + .52, .04, .062, z, z + .5, "ink_white")
        q.box(x + .1, x + .42, .06, .07, z + .16, z + .3, "gris_muro")
    q.box(-172.0, -171.55, .04, .062, .58, 1.0, "ink_black")
    pc.wall(q, -169.65, -T0, pc.FOUNDATION, 4.0, "crema", inside="interior_crema")
    c.hastial(muros, PERFIL, S1 - .22, S1, 4.0, "crema", t0=T0, t1=T1)
    q = c.norte(muros, S0)
    v = [(171.6, 173.8, 2.9, 3.7), (174.2, 176.4, 2.9, 3.7)]
    pc.wall(q, T0, T1, pc.FOUNDATION, 4.0, "crema", v, inside="interior_crema")
    for o in v:
        pc.window(q, o, 2, (), "vidrio_oscuro", "metal_dark")
    c.hastial(muros, PERFIL, S0, S0 + .22, 4.0, "crema", t0=T0, t1=T1)

    # ---- apron side: high wall with windows and, at the northwest, two floors
    r = c.rampa(muros, T0)
    alto = PERFIL[0][1] - 1.30
    altas = [(a, a + 1.1, 8.0 - .05, 8.0) for a in ()]
    pisos = [(a, a + w, z0, z1) for a, w in ((519.4, 2.1), (524.6, 2.8), (529.1, 2.85), (532.6, 2.05)) for z0, z1 in ((1.15, 3.2), (5.2, 7.45))]
    pc.wall(r, 518.7, -S0, pc.FOUNDATION, alto + .05, "crema", pisos, inside="interior_crema")
    for o in pisos:
        pc.window(r, o, 3, (.5,), "vidrio_oscuro", "acero_claro")
    pc.wall(r, -S1, 518.7, pc.FOUNDATION, alto + .05, "crema", inside="interior_crema")
    r.box(518.7, -S0, 0, .05, 3.35, 3.6, "gris_muro")
    for a in (499.0, 508.5, 518.6, 528.2, 535.2):
        r.box(a - .2, a + .2, -.1, .18, pc.FOUNDATION, alto + .1, "gris_columna")
    for a in (503.2, 513.4):                                                            # small air conditioning units on the high wall
        r.box(a, a + .85, .0, .38, 7.55 + .28, 8.35, "light_grey")
    r.box(529.2, 534.4, 0, 1.1, 3.62, 3.76, "gris_muro")                                # ledge with condenser units, seen in 2026
    for a in (529.6, 531.4, 533.2):
        r.box(a, a + .9, .25, .65, 3.76, 4.4, "light_grey")
        r.tube((a + .45, .652, 4.08), (a + .45, .668, 4.08), .24, "grille", 14)

    # ---- floors and lobby
    dentro.box(T0 + .05, T1 - .15, S0 + .2, S1 - .2, -.3, PISO, "concrete", "piso_blanco")
    k = c.ciudad(dentro, 160.2, PISO)                                                   # check-in wall, with a loft
    k.box(S0 + .3, S1 - .3, -.2, 0, 0, 4.55, "interior_crema")
    k.box(-528.6, -500.4, -.2, 2.3, 2.75, 4.55, "interior_crema", "piso_blanco")
    pc.railing(k, [(-528.4, 2.2), (-500.6, 2.2)], 4.55, .95, "steel", 2.2, (.3, .6))
    k.text("Área Check in", .62, -515.5, 4.05, "tinta_gris", 2.312)
    k.text("Check in area", .30, -515.5, 3.56, "tinta_gris", 2.312)
    m = c.ciudad(muebles, 160.2, PISO)
    m.box(-528.0, -501.2, 2.2, 2.42, 2.05, 2.75, "azul_mostrador")                      # blue frieze with the numbers 14 to 1
    for i in range(14):
        a = -527.0 + 1.915 * i
        m.text(str(14 - i), .5, a, 2.4, "ink_white", 2.43)
        pc.counter(m, a - .85, 1.75, 1.05, i % 2 == 0, "white", "azul_mostrador")
    for a, marca, ancho in ((-524.2, "clic", .42), (-518.4, "satena", 1.0), (-512.6, "moon", .82), (-506.8, "avianca", 1.0)):
        m.box(a - .55, a + .55, 2.26, 2.34, 1.72, 2.04, "white")                         # hanging signs of the airlines that check in here today
        m.art(c.logo(marca, {"ink_white": "logo_avianca"}), ancho, a, 1.88, 2.35)
    for a in (-520.0, -517.8, -511.0):
        pc.screen(m, a, 2.4, 1.0, .55, b=2.45)
        m.box(a - .05, a + .05, 2.25, 2.47, 2.6, 2.84, "black")
    for a in (-525.6, -520.2, -514.6, -509.0, -503.6):
        for t in (166.4, 169.6):
            pc.seats(c.rampa(muebles, t, PISO), -a - 1.5, 0, 5, "azul_silla", True)
    pc.queue(m, [(-526, 4.0), (-521, 4.0), (-516, 4.0), (-511, 4.0), (-506, 4.0), None, (-526, 5.4), (-521, 5.4), (-516, 5.4), (-511, 5.4), (-506, 5.4)], "azul_silla")
    x = c.libre(muebles)
    for s in (-530.8, -521.6, -512.4, -503.6):                                          # simple columns and trusses
        for t in (163.6, 172.4):
            x.box(s - .15, s + .15, t - .15, t + .15, -.1, c.alto(PERFIL, t) - .1, "gris_columna")
        pts = [(t, c.alto(PERFIL, t) - .30) for t in (160.2, 163.4, 166.6, 169.8, 173.0, 176.2, 178.5)]
        for i, ((t0, z0), (t1, z1)) in enumerate(zip(pts, pts[1:])):
            x.tube((s, t0, z0), (s, t1, z1), .05, "gris_columna", 5)
            x.tube((s, t0, z0 - .75), (s, t1, z1 - .75), .05, "gris_columna", 5)
            x.tube((s, t0, z0 - (.75 if i % 2 else 0)), (s, t1, z1 - (0 if i % 2 else .75)), .03, "gris_columna", 4)
            x.tube((s, t1, z1), (s, t1, z1 - .75), .03, "gris_columna", 4)
    z = c.alto(PERFIL, 166.0) - 1.6
    x.tube((-534.6, 166.0, z), (-499.2, 166.0, z), .36, "tuberia", 14)                   # round silver duct
    for s in (-530.8, -521.6, -512.4, -503.6):
        x.tube((s, 166.0, z + .3), (s, 166.0, c.alto(PERFIL, 166.0) - .06), .015, "steel", 4)
        for t in (164.6, 170.4, 175.2):
            h = c.alto(PERFIL, t) - .05
            x.tube((s + 2.2, t, h), (s + 2.2, t, h - 1.14), .012, "steel", 4)
            x.tube((s + 2.2, t, h - 1.12), (s + 2.2, t, h - 1.45), .10, "light_grey", 10, .22)
            x.tube((s + 2.2, t, h - 1.47), (s + 2.2, t, h - 1.45), .19, "lamp_vestibulo", 10)
    for m_ in (muros, techo, dentro, muebles):
        m_.done(32)
