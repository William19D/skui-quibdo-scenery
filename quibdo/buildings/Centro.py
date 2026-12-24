"""El Caraño shopping center and Mia Hotel, across the avenue. Volumes measured with the solved cameras of 2024-09 and the footprint in the
satellite image: brick band, cream fascia, ribbon windows under a green eave, set-back upper floor, blue vaults.

The bridge landing and the main entrance below it come from photo P02 (2025-04). The bridge enters level with the second floor (6.50) into a corridor
of shops with a light floor and white ceiling, as in the interior photo published by the airport; the shop windows carry no brands. The rest of the
interior is not modeled."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

PISO = -2.0
HONDO = -6.0                                               # the walls continue underground: the simulator terrain can drop 2 m here
SEGUNDO = 6.50                                             # corridor floor, same as the bridge deck
PUENTE = (-462.0, -455.9)
ENTRADA = (-463.4, -446.6)                                 # main glazing, between white columns
FRENTE = c.curva([(253.6, 14.55), (281.0, 17.3), (309.0, 14.9)], 14)
FONDO = c.curva([(308.2, 14.2), (333.0, 16.2), (358.6, 13.4)], 10)
OESTE1 = c.curva([(294.2, 12.4), (321.0, 16.4), (348.8, 12.6)], 12)
OESTE2 = c.curva([(-567.6, 11.2), (-553.0, 14.0), (-538.5, 13.2)], 8)


def franja(m, s0, s1, t=249.0):
    """One stretch of the front: brick plinth (interrupted at the entrance), cream fascia, windows and green eave."""
    f = c.rampa(m, t)
    a0, a1 = -s1, -s0
    e0, e1 = -ENTRADA[1], -ENTRADA[0]
    for x0, x1 in ((a0, min(a1, e0)), (max(a0, e1), a1)):
        if x1 - x0 > .3:
            f.box(x0, x1, -.6, -.35, HONDO, 5.0, "centro_ladrillo")
    f.box(a0, a1, -6.4, .10, 4.95, 6.7, "centro_crema")
    n = max(1, round((a1 - a0) / 8.2))
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        f.box(max(a0, a - .25), min(a1, a + .25), -.75, .02, 6.68, 10.6, "centro_crema")
        if not e0 - .3 < a < e1 + .3:
            f.box(max(a0, a - .22), min(a1, a + .22), -.62, -.28, HONDO, 4.97, "centro_crema")
    f.box(a0, a1, -.72, -.62, 6.68, 8.9, "vidrio_oscuro")
    k = max(2, round((a1 - a0) / 1.35))
    for i in range(1, k):
        a = a0 + (a1 - a0) * i / k
        f.box(a - .03, a + .03, -.64, -.55, 6.68, 8.9, "dark_grey")
    f.box(a0, a1, -6.0, -.75, 6.72, 6.80, "dark_grey")
    f.extrude([(.32, 8.55), (.32, 8.68), (-.55, 10.55), (-.75, 10.55), (-.75, 8.85), (.10, 8.55)], a0 + .02, a1 - .02, "banda_verde")
    f.box(a0, a1, -.80, -.42, 10.5, 11.7, "centro_crema")


FIN = 272.0                                                # as far as the corridor can be seen


def vitrina(f, a0, a1, z, alto=2.75, letrero="azul_tablero"):
    """Shop unit: framed glass, light back wall and sign band without a brand."""
    f.box(a0, a1, 0, .06, z, z + .18, "gris_columna")
    f.box(a0, a1, -.02, .02, z + .18, z + alto, "vidrio_oscuro")
    n = max(2, round((a1 - a0) / 1.5))
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        f.box(a - .035, a + .035, 0, .06, z + .18, z + alto, "alero_blanco")
    f.box(a0 - .04, a1 + .04, 0, .14, z + alto, z + alto + .55, letrero)
    f.box(a0 + .3, a1 - .3, .14, .16, z + alto + .16, z + alto + .39, "lamp_vestibulo")


def corredor(m, f, p0, p1):
    """Second floor where the bridge arrives: open glass door, shops on both sides and one at the end."""
    z = SEGUNDO
    m.box(249.42, FIN, PUENTE[0], PUENTE[1], z - .35, z, "centro_crema", "piso_beige")
    m.box(249.42, 255.2, PUENTE[0], PUENTE[1], 4.95, z - .35, "centro_crema")
    for s0, s1 in ((PUENTE[0] - .25, PUENTE[0]), (PUENTE[1], PUENTE[1] + .25)):               # walls between the front and the main volume
        m.box(249.75, 255.3, s0, s1, z - .4, 10.5, "interior_crema")
    m.box(FIN, FIN + .3, PUENTE[0], PUENTE[1], z - .1, 10.5, "interior_crema")
    g = c.rampa(m, 251.0)                                                                  # glass closure with the passage open in the middle
    q0, q1 = (p0 + p1) / 2 - 1.3, (p0 + p1) / 2 + 1.3
    for x0, x1 in ((p0 + .02, q0), (q1, p1 - .02)):
        pc.curtain_wall(g, x0, x1, z, 10.42, 1.0, levels=(z + 2.5,), glass="vidrio", frame="gris_columna", depth=.06)
    pc.curtain_wall(g, q0, q1, z + 2.5, 10.42, 1.3, glass="vidrio", frame="gris_columna", depth=.06)
    for a in (q0, q1):
        g.box(a - .05, a + .05, -.08, .08, z, z + 2.6, "gris_columna")
    for lado, w, sg in ((PUENTE[0], c.sur, -1), (PUENTE[1], c.norte, 1)):
        h = w(m, lado)
        for i, (t0, t1) in enumerate(((255.8, 261.2), (262.0, 266.8), (267.6, 271.4))):
            vitrina(h, *sorted((sg * t0, sg * t1)), z, letrero=("azul_tablero", "gris_columna", "banda_verde")[(i + (sg > 0)) % 3])
    vitrina(c.rampa(m, FIN), p0 + .5, p1 - .5, z, letrero="gris_columna")
    for t in (253.0, 257.0, 261.0, 265.0, 269.0):
        m.box(t - .15, t + .15, PUENTE[0] + 1.2, PUENTE[1] - 1.2, 10.41, 10.45, "lamp_vestibulo")


def entrada(m):
    """Main entrance under the bridge: set-back glazing, white columns, short lobby and steps in case the terrain drops."""
    e0, e1, z = -ENTRADA[1], -ENTRADA[0], .14
    m.box(249.0, 255.2, ENTRADA[0], ENTRADA[1], HONDO, z, "concrete", "piso_beige")
    for s0, s1 in ((ENTRADA[0] - .25, ENTRADA[0]), (ENTRADA[1], ENTRADA[1] + .25)):
        m.box(249.4, 255.3, s0, s1, HONDO, 5.0, "interior_crema")
    f = c.rampa(m, 249.0)
    for a in (e0 + .55, (e0 + e1) / 2, e1 - .95):
        f.tube((a, -.05, HONDO), (a, -.05, 4.97), .30, "alero_blanco", 14)
    v = c.rampa(m, 250.6)
    n = round((e1 - e0) / 1.4)
    x = [e0 + (e1 - e0) * i / n for i in range(n + 1)]
    pasos = [(x[2], x[4]), (x[n - 5], x[n - 3])]
    pc.curtain_wall(v, e0, e1, z, 4.92, (e1 - e0) / n, levels=(z + 2.5,), glass="vidrio", frame="alero_blanco", doors=[(p, q, z + 2.5) for p, q in pasos], depth=.06)
    for p, q in pasos:                                                                     # sliding leaves left open: you can walk in
        for x0, x1 in ((p, p + .55), (q - .55, q)):
            v.panel(x0 + .05, x1, z + .05, z + 2.45, -.12, "vidrio")
            v.box(x0, x0 + .05, -.15, -.09, z, z + 2.48, "gris_columna")
            v.box(x1 - .05, x1, -.15, -.09, z, z + 2.48, "gris_columna")
    k = c.rampa(m, 255.2)
    for x0, x1, q in ((e0 + .6, e0 + 5.4, "gris_columna"), (e0 + 6.2, e1 - 6.2, "azul_tablero"), (e1 - 5.4, e1 - .6, "banda_verde")):
        vitrina(k, x0, x1, z, letrero=q)
    for a in range(5):
        s = -(e0 + (e1 - e0) * (a + .5) / 5)
        m.box(251.6, 254.6, s - .15, s + .15, 4.90, 4.94, "lamp_vestibulo")
    pc.stairs(f, e0, e1, 0, -2.2, z - .16, .32, "concrete", "concrete_light")


def build(ap, b):
    n = b["name"]
    m, techo = Mesh("Centro_muros", n), Mesh("Centro_techos", n)
    # ---- front toward the avenue, split by the arrival of the pedestrian bridge
    franja(m, -503.5, PUENTE[0])
    franja(m, PUENTE[1], -418.0)
    f = c.rampa(m, 249.0)
    p0, p1 = -PUENTE[1], -PUENTE[0]
    f.box(p0, p1, -.42, .42, 4.95, SEGUNDO, "centro_crema", "piso_beige")                  # parapet and threshold: the bridge ends on top of it
    f.box(p0 - .05, p1 + .05, -.80, -.42, 10.3, 11.7, "centro_crema")
    corredor(m, f, p0, p1)
    entrada(m)
    # solid volume behind the front; northwest and southeast sides
    m.box(255.2, 308.4, -503.5, PUENTE[0], HONDO, 11.0, "centro_crema", "placa_gris")
    m.box(255.2, 308.4, PUENTE[1], -418.0, HONDO, 11.0, "centro_crema", "placa_gris")
    m.box(255.2, 308.4, PUENTE[0], PUENTE[1], HONDO, 4.9, "centro_crema")
    m.box(FIN + .3, 308.4, PUENTE[0], PUENTE[1], 4.9, 11.0, "centro_crema", "placa_gris")
    m.box(249.5, FIN + .3, PUENTE[0] - .02, PUENTE[1] + .02, 10.45, 11.0, "cielo", "placa_gris")   # slab over the corridor
    m.box(249.5, 255.4, -503.5, -503.2, HONDO, 11.7, "centro_crema")
    m.box(249.5, 255.4, -418.3, -418.0, HONDO, 11.7, "centro_crema")
    m.box(249.7, 255.3, -503.3, -418.2, 10.85, 11.02, "placa_gris")
    # ---- set-back upper floor, with columns and ribbon windows, and the blue vault
    f = c.rampa(m, 255.6)
    for i in range(9):
        a = 431.6 + (496.4 - 431.6) * i / 8
        f.box(a - .3, a + .3, -.3, .32, 10.9, 14.6, "centro_crema")
    f.box(431.5, 496.5, -.25, -.10, 11.0, 14.6, "vidrio_oscuro")
    f.box(431.5, 496.5, -.3, .1, 10.9, 11.9, "centro_crema")
    for i in range(1, 48):
        a = 431.5 + 65 * i / 48
        f.box(a - .03, a + .03, -.12, -.05, 11.9, 14.6, "dark_grey")
    c.hastial(m, FRENTE, -496.7, -496.4, 10.9, "centro_crema", t0=255.5, t1=308.2)
    c.hastial(m, FRENTE, -431.6, -431.3, 10.9, "centro_crema", t0=255.5, t1=308.2)
    c.cubierta(techo, FRENTE, -497.4, -430.8, paso=2.0)
    c.libre(techo).extrude([(253.7, 14.45), (253.45, 14.35), (253.45, 13.9), (255.5, 14.1), (255.5, 14.62)], -497.4, -430.8, "alero_gris")
    # ---- rear volume and northwest blocks
    m.box(308.3, 358.2, -508.0, -410.0, PISO, 13.0, "centro_crema", "placa_gris")
    c.hastial(m, FONDO, -507.9, -507.6, 12.9, "centro_crema", t0=309, t1=358)
    c.hastial(m, FONDO, -410.4, -410.1, 12.9, "centro_crema", t0=309, t1=358)
    c.cubierta(techo, FONDO, -508.7, -409.4, paso=2.0)
    m.box(295.0, 348.0, -543.0, -512.0, PISO, 11.6, "centro_crema", "placa_gris")
    c.hastial(m, OESTE1, -542.9, -542.6, 11.5, "centro_crema", t0=295.2, t1=347.8)
    c.hastial(m, OESTE1, -512.4, -512.1, 11.5, "centro_crema", t0=295.2, t1=347.8)
    c.cubierta(techo, OESTE1, -543.6, -511.4, paso=2.0)
    m.box(333.0, 378.0, -566.8, -542.8, PISO, 10.9, "centro_crema", "placa_gris")
    t = [(p[0], p[1]) for p in OESTE2]
    g = pc.Frame(techo, (0, 0), (1, 0), 0)                                                # a = t, b = -s
    pc.roof_sheet(g, 332.4, 378.6, [(-s, z) for s, z in t[::-1]], .14, "alero_blanco", "sofito_gris", "alero_blanco", ribs=False)
    m.box(333.2, 377.8, -539.2, -538.9, 10.8, 13.1, "centro_crema")
    m.box(348.0, 385.0, -512.2, -478.0, PISO, 9.0, "centro_crema", "placa_gris")
    m.box(308.0, 333.4, -512.1, -507.9, PISO, 9.5, "centro_crema", "placa_gris")
    for s in range(-540, -512, 6):                                                          # high windows of the rear block
        c.rampa(m, 295.0).box(-s - 3.2, -s - .8, -.1, .03, 8.2, 9.6, "vidrio_oscuro")

    # ---- hotel: narrow six-story slab with open corridors toward the northwest
    h = Mesh("Hotel", n)
    h.box(255.0, 300.0, -424.8, -413.0, PISO, 27.4, "centro_crema", "placa_gris")
    h.box(299.8, 311.0, -427.2, -413.0, PISO, 31.2, "concreto_crudo", "placa_gris")
    f = c.norte(h, -424.8)
    for k in range(6):
        z = 11.0 + 2.75 * k
        f.box(255.0, 299.9, -.1, 2.2, z - .12, z + .12, "centro_crema")
        f.box(255.0, 299.9, 2.08, 2.2, z + .10, z + 1.0, "centro_crema") if k in (1, 3) else pc.railing(f, [(255.1, 2.14), (299.8, 2.14)], z + .12, 1.0, "acero_claro", 2.2, (.5,))
        for i in range(11):
            a = 256.2 + 4.1 * i
            f.box(a, a + 1.0, -.06, .03, z + .12, z + 2.2, "dark_grey")
            f.box(a + 1.5, a + 2.9, -.06, .03, z + 1.0, z + 2.1, "vidrio_oscuro")
    for i in range(12):
        a = 255.2 + 4.07 * i
        f.box(a - .18, a + .18, 1.9, 2.24, PISO, 27.5, "centro_crema")
    f.box(255.0, 300.0, -.1, 2.35, 27.3, 27.9, "centro_crema")
    for t0 in (268.0, 281.0):                                                               # two projecting boxes with windows
        f.box(t0, t0 + 7.0, 2.0, 2.9, 18.8, 24.0, "centro_crema")
        for q in (0, 1):
            f.box(t0 + .6, t0 + 6.4, 2.88, 2.93, 19.3 + 2.5 * q, 21.0 + 2.5 * q, "vidrio_oscuro")
    f = c.norte(h, -427.2)
    for k in range(6):
        for a in (307.6, 309.2):
            f.box(a, a + .8, -.05, .03, 12.2 + 2.75 * k, 13.4 + 2.75 * k, "vidrio_oscuro")
    f = c.rampa(h, 255.0)                                                                    # end facing the airport
    for k in range(6):
        for a in (414.6, 418.2, 421.8):
            f.box(a, a + 1.6, -.05, .03, 12.1 + 2.75 * k, 13.5 + 2.75 * k, "vidrio_oscuro")
    h.box(255.2, 262.0, -424.6, -413.2, 27.3, 30.0, "rosado", "placa_gris")
    f = c.sur(h, -413.0)
    for k in range(6):
        for i in range(12):
            a = -(256.6 + 3.7 * i)
            f.box(a - 1.6, a, -.05, .03, 12.0 + 2.75 * k, 13.4 + 2.75 * k, "vidrio_oscuro")
    for mesh in (m, techo, h):
        mesh.done()
