"""Low wing: waiting lounge facing the apron and link between the old and the new terminal.

Sources: 2015-12 photo from the apron (glazing, columns, eave), 2017 photo from the shopping center (link and booth), 2024-09 take-off.
A single vault t 141.2..174.1, ridge z 6.5 with a concrete parapet on top (2025-12 video, solved camera). Between s -518.5 and -498.3 only the apron half exists, and it dies into the wall of the old terminal."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PERFIL = c.curva([(141.2, 5.1), (149.0, 6.2), (157.2, 6.6), (166.6, 6.1), (174.1, 4.98)], 16)
NO, VIEJO, NUEVO = -518.4, -498.35, -475.62                # northwest end, old terminal wall, new terminal wall
FRENTE, FONDO, CIUDAD = 143.5, 153.9, 169.6
EJES = (-517.6, -508.5, -499.6, -490.9, -482.3, -476.1)
PISO, ZOCALO, VIDRIO = .06, .48, 3.42


def build(ap, b):
    n = b["name"]
    muros, techo, dentro = Mesh("Sala_muros", n), Mesh("Sala_techo", n), Mesh("Sala_interior", n)

    # ---- roof
    media = c.tramo(PERFIL, PERFIL[0][0], FONDO + .05)
    c.cubierta(techo, media, NO - .25, VIEJO)
    c.cubierta(techo, PERFIL, VIEJO, NUEVO + .02)
    c.testero(techo, media, NO - .85, NO - .05, .85)
    za = c.alero(techo, PERFIL, -1, NO - .8, NUEVO, FRENTE, blanco=.38, gris=.62, meter=.55)
    zc = c.alero(techo, PERFIL, 1, VIEJO + .02, NUEVO, 171.6, blanco=.42, gris=.5, meter=.3)
    # gray parapet on the ridge, with joints every 2.3 m, and a low concrete box behind it
    y = c.libre(techo)
    y.box(VIEJO + .02, NUEVO, 154.55, 154.80, 6.30, 7.22, "concrete")
    y.box(VIEJO + .02, NUEVO, 154.50, 154.85, 7.20, 7.28, "concrete_light")
    for i in range(1, 10):
        for t in (154.535, 154.80):
            y.box(VIEJO + 2.3 * i - .02, VIEJO + 2.3 * i + .02, t, t + .015, 6.45, 7.20, "gris_oscuro")
    r = c.rampa(techo, PERFIL[0][0])
    for a in (506.0, 506.7, 479.5, 480.2):                                          # floodlights in pairs on the eave
        r.tube((a, -.12, 4.9), (a, -.12, 5.32), .03, "metal_grey", 6)
        pc.flood_light(r, a, 5.32, b=-.14, reach=.12)

    # ---- apron facade: three glazed bays, a stretch of wall and another bay
    f = c.rampa(muros, FRENTE)
    vanos = list(zip(EJES, EJES[1:]))
    for i, (s0, s1) in enumerate(vanos):
        a0, a1 = -s1 + .16, -s0 - .16
        if i == 3:
            v = [(a0 + .8, a0 + 3.2, 1.2, 2.6), (a1 - 2.2, a1 - .9, 0, 2.3)]
            pc.wall(f, a0, a1, pc.FOUNDATION, za + .06, "crema", v, inside="interior_crema")
            pc.window(f, v[0], 3, (.5,), "vidrio_oscuro", "acero_claro")
            pc.door(f, v[1][0], v[1][1], 2.3, 1, "metal_grey")
            continue
        puerta = (510.45, 512.25) if i == 0 else None
        tramos = [(a0, a1)] if not puerta else [(a0, puerta[0]), (puerta[1], a1)]
        for x0, x1 in tramos:
            f.box(x0, x1, -.18, .02, pc.FOUNDATION, ZOCALO, "crema", "concrete_light")
            pc.curtain_wall(f, x0, x1, ZOCALO, VIDRIO, 1.6, levels=(2.35,), glass="vidrio", frame="acero_claro", depth=.05)
        if puerta:
            pc.door(f, *puerta, 2.35, 2, "acero_claro", glass="vidrio", depth=.02)
            pc.curtain_wall(f, *puerta, 2.35, VIDRIO, .9, glass="vidrio", frame="acero_claro", depth=.05)
        pc.wall(f, a0 - .02, a1 + .02, VIDRIO - .02, za + .06, "gris_columna")
    for s in EJES:
        f.box(-s - .19, -s + .19, -.28, .20, pc.FOUNDATION, za + .06, "gris_columna")
    f.box(-EJES[-1], 518.5, .0, .9, -.4, .10, "concrete")                             # sidewalk along the glass

    # ---- northwest closure: cream wall under the gable end, with the air conditioning units beside it
    g = c.norte(muros, NO)
    v = (149.2, 150.6, .06, 2.2)                                                     # threshold above the grass
    pc.wall(g, FRENTE - .1, FONDO, pc.FOUNDATION, 4.2, "crema", [v], inside="interior_crema")
    pc.door(g.at(0, 0, .06), 149.2, 150.6, 2.14, 1, "metal_grey")
    c.hastial(muros, PERFIL, NO, NO + .22, 4.2, "crema", t0=FRENTE - .1, t1=FONDO)
    q = c.libre(muros)
    muros.box(143.4, 153.2, -523.6, -519.6, pc.FOUNDATION, .16, "concrete")
    for t, w in ((144.0, 1.9), (146.8, 2.4)):
        q.box(-523.0, -520.6, t, t + w, .3, 1.95, "light_grey")
        q.box(-523.0, -520.6, t + .1, t + .3, .1, .32, "steel")
        q.box(-523.0, -520.6, t + w - .3, t + w - .1, .1, .32, "steel")
        for s in (-523.0, -520.6):
            q.box(s - .015, s + .015, t + .2, t + w - .2, .55, 1.7, "grille")
        for s in (-522.4, -521.2):
            q.tube((s, t + w / 2, 1.94), (s, t + w / 2, 2.12), .42, "light_grey", 16)
            q.tube((s, t + w / 2, 2.115), (s, t + w / 2, 2.13), .38, "void", 16)
    # light-colored ducts: they leave the units, climb the gable end and run along the old terminal wall
    # (2024-09 take-off, frames 748 and 755: two thick wrapped ducts and a rectangular one)
    for t in (151.55, 152.85):                                                          # two twin ducts over the roof, as far as the link
        q.box(-516.9, -495.3, t, t + .95, 6.78, 7.50, "tuberia")
    q.box(-495.32, -495.22, 151.5, 153.85, 6.72, 7.54, "tuberia")
    for s in (-515.8, -511.0, -506.2, -501.4, -496.6):
        q.box(s - .05, s + .05, 151.6, 153.75, 6.66, 6.80, "steel")
        for t in (151.75, 153.6):
            q.box(s - .05, s + .05, t - .05, t + .05, c.alto(PERFIL, t) - .05, 6.70, "steel")
    muros.pipe(c.codos([(152.0, -516.4, 7.14), (151.0, -517.0, 7.12), (145.0, -517.0, 6.62), (144.9, -520.9, 6.3), (144.9, -521.2, 1.9)], .9), .42, "tuberia", 14)
    for t, z in ((149.2, 6.95), (146.4, 6.72)):
        muros.box(t - .05, t + .05, -517.05, -516.95, c.alto(PERFIL, t) - .05, z - .3, "steel")
    muros.pipe(c.codos([(147.4, -521.8, 1.9), (147.4, -521.6, 4.1), (152.6, -520.9, 6.6), (154.1, -520.9, 6.75)], 1.0), .50, "tuberia", 16)
    muros.pipe(c.codos([(148.6, -522.7, 1.9), (148.6, -522.7, 5.9), (154.1, -522.4, 6.1)], .7), .34, "tuberia", 12)
    muros.tube((151.2, -521.05, 0.1), (151.2, -521.05, 5.5), .06, "steel", 8)
    for y in (3.2, 5.0):
        q.box(-522.9, -522.5, 148.2, 149.0, y, y + .06, "steel")

    # ---- town side of the link: cream parapet and three-pane windows (2025-12 video; the 2017 booth no longer exists)
    h = c.ciudad(muros, CIUDAD)
    v = [(-498.2 + 3.28 * i, -495.15 + 3.28 * i, 1.78, 3.14) for i in range(7)]
    v[-1] = (v[-1][0], NUEVO - .2, 1.78, 3.14)
    pc.wall(h, VIEJO + .02, NUEVO, pc.FOUNDATION, 4.5, "crema", v, inside="interior_crema")
    for x in v:
        pc.window(h, x, 3, (), "vidrio", "acero_claro", sill=None)
    c.libre(muros).extrude([(CIUDAD - .02, 4.45), (171.7, 4.02), (171.7, 5.2), (CIUDAD - .02, 5.6)], VIEJO + .02, NUEVO, "sofito_gris")

    # ---- lounge interior
    dentro.prism([(FRENTE - .1, NO + .1), (CIUDAD - .1, NO + .1), (CIUDAD - .1, NUEVO), (FRENTE - .1, NUEVO)][:0] or
                 [(FRENTE - .15, NO + .1), (FONDO, NO + .1), (FONDO, VIEJO), (CIUDAD - .1, VIEJO), (CIUDAD - .1, NUEVO), (FRENTE - .15, NUEVO)],
                 -.3, PISO, "concrete", "piso_blanco")
    w = c.rampa(dentro, FONDO, PISO)
    w.box(499.0, -NO - .1, -.02, .1, 0, 5.4, "interior_crema")
    w.box(-NUEVO + .3, 498.0, -.02, .1, 0, 6.05, "interior_crema")
    for a, t in ((505.0, "Sala 1"), (512.5, "Sala 2"), (493.0, "Sala 3")):
        c.tablero(w, a, 3.1, 1.9, .42, t, .24, b=.10)
        w.box(a - 1.0, a + 1.0, .095, .13, 0, 2.5, "vidrio_oscuro")
    x = c.libre(dentro)
    cielo = [(t, z - .5) for t, z in c.tramo(PERFIL, FRENTE + .3, FONDO)]
    pc.roof_sheet(x, NO + .3, NUEVO - .02, cielo, .05, "cielo", "cielo", "cielo", ribs=False)
    k = c.rampa(dentro, 0, PISO)
    for a in (478.4, 484.2, 493.6, 500.6, 505.0, 512.6):
        for t in (145.6, 148.6, 151.4):
            pc.seats(k.at(a, 0), 0, -t, 5, "azul_silla", True)
    for s in (-516, -511, -505.5, -500.5, -494.5, -488.5, -482.5, -478):
        for t in (145.5, 150.0):
            z = c.alto(cielo, t)
            x.box(s - .7, s + .7, t - .14, t + .14, z - .16, z - .04, "lamp_vestibulo")
    for s in EJES[1:-1]:
        x.box(s - .17, s + .17, 149.0, 149.34, -.1, c.alto(PERFIL, 149.2) - .1, "gris_columna")
    for a in (503.0, 509.2, 496.2):
        pc.screen(w, a, 2.7, 1.2, .7, b=.1)
    for m in (muros, techo, dentro):
        m.done(32)
