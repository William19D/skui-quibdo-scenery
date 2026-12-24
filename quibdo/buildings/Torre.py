"""Control tower: shaft, flared body, cab, glass link, stair and elevator core joined by two bridges, and the white floor added at the base.

Measurements: five cameras solved together (2015-12 and 2024-03 from the apron, 2017 and 2025-12 from the shopping center), +-0.4 m.
Today's mosaic, panel by panel: apron faces from the 2024-09 take-off; town-side and southeast faces from the 2025-12 video. On the northwest
side and wherever the terminal hides it, the order of the tones is assumed. The white floor on columns on the northwest side only appears in the
2026-08 video: its plan and height are approximate (+-0.6 m)."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

T0, T1, S0, S1 = 138.0, 142.6, -531.8, -526.64                    # shaft
TB, SC = 141.8, -528.15                                           # recess of the shaft on the town side
P0, P1, PN, PS = 142.55, 144.35, -531.15, -528.90                 # glass link between the shaft and the bridges
A0, A1, B0, B1 = 149.50, 151.95, -531.15, -528.90                 # stair and elevator core
Z1, Z2, ZM = 13.9, 23.0, 20.4                                     # base and top of the flared body; end of the mosaic
NIVELES = (ZM, 19.07, 17.10, 15.15, 13.20, 11.20, 9.20, 7.30, 5.30, 3.60)
TONO = {"D": "torre_oscuro", "G": "torre_medio", "Y": "torre_amarillo", "N": "torre_dorado"}


def octagono(t0, t1, s0, s1, cp, cc=0.0):
    """Counterclockwise seen from above (t to the right, s up): cp, chamfer on the apron side; cc, on the town side at the southeast."""
    p = [(t0, s0 + cp), (t0 + cp, s0), (t1, s0)]
    p += [(t1, s1 - cc), (t1 - cc, s1)] if cc else [(t1, s1)]
    return p + [(t0 + cp, s1), (t0, s1 - cp)]


def recta(a, b, za, zb):
    """Point (t, s, z) on the edge that goes from a at za to b at zb."""
    return lambda z: (a[0] + (b[0] - a[0]) * (z - za) / (zb - za), a[1] + (b[1] - a[1]) * (z - za) / (zb - za), z)


def fija(t, s):
    return lambda z: (t, s, z)


def piel(m, izq, der, cortes, niveles, filas):
    """Mosaic seen from the front: izq(z) and der(z) are the edges, cortes the column limits from 0 to 1, filas from top to bottom; "." leaves the cell empty."""
    f = lambda x, z: tuple(a + (b - a) * x for a, b in zip(izq(z), der(z)))
    for z1, z0, fila in zip(niveles, niveles[1:], filas):
        for x0, x1, k in zip(cortes, cortes[1:], fila):
            if k != ".":
                m.face([f(x0, z0), f(x1, z0), f(x1, z1), f(x0, z1)], TONO[k])


def liso(m, izq, der, z0, z1, mat, x0=0, x1=1):
    f = lambda x, z: tuple(a + (b - a) * x for a, b in zip(izq(z), der(z)))
    m.face([f(x0, z0), f(x1, z0), f(x1, z1), f(x0, z1)], mat)


def iguales(n):
    return [i / n for i in range(n + 1)]


def franja(m, p, q, r, u, filas, aspas=(), vidrio="vidrio_oscuro", columnas=1, marco=.07):
    """High window, also sloped: glass, light frame, crossbars and X-bracing behind the glass."""
    f = lambda x, y: tuple((p[k] * (1 - x) + q[k] * x) * (1 - y) + (u[k] * (1 - x) + r[k] * x) * y for k in range(3))
    m.double([f(0, 0), f(1, 0), f(1, 1), f(0, 1)], vidrio)
    for i in range(columnas + 1):
        m.tube(f(i / columnas, 0), f(i / columnas, 1), marco, "torre_marco", 4)
    for j in range(filas + 1):
        m.tube(f(0, j / filas), f(1, j / filas), marco * (1.25 if j % 2 else .9), "torre_marco", 4)
    for j in aspas:
        m.tube(f(.05, j / filas), f(.95, (j + 1) / filas), .045, "gris_columna", 4)
        m.tube(f(.95, j / filas), f(.05, (j + 1) / filas), .045, "gris_columna", 4)


def build(ap, b):
    n = b["name"]
    cuerpo, base, cabina = Mesh("Torre_cuerpo", n), Mesh("Torre_base", n), Mesh("Torre_cabina", n)

    # ================================================================= straight shaft (five and a half rows of mosaic)
    bajo = (Z1,) + NIVELES[4:]
    piel(cuerpo, fija(T0, S1), fija(T0, S0), iguales(5), bajo, ("NNGDD", "YGYDG", "GYDGY", "NDGDG", "GYDGY", "GDYDD"))                 # apron
    piel(cuerpo, fija(T0, S0), fija(T1, S0), iguales(4), bajo, ("DYGD", "YGYD", "GYDY", "YDYG", "DGDY", "YDGD"))                       # northwest
    piel(cuerpo, fija(TB, S1), fija(T0, S1), (0, .15, .40, .65, .89, 1), bajo, ("GGDGD", "GYGYG", "DGDYD", "GNGDN", "DYDGD", "YGYDG"))  # southeast
    piel(cuerpo, fija(TB, SC), fija(TB, S1), (0, .45, 1), bajo, ("DD", "DD", "DY", "GD", "YG", "DY"))                                  # recess
    piel(cuerpo, fija(T1, SC), fija(TB, SC), (0, .62, 1), bajo, ("YG", "YN", "YG", "GD", "DY", "GN"))
    piel(cuerpo, fija(T1, PS), fija(T1, SC), (0, 1), bajo, ("D", "D", "Y", "D", "G", "D"))
    f = c.norte(cuerpo, S0)
    for z in (5.0, 7.95, 10.75, 13.35):                                             # horizontal windows on the northwest side
        f.box(139.0, 140.0, -.02, .05, z - .02, z + .36, "torre_marco")
        f.box(139.07, 139.93, .04, .06, z + .04, z + .30, "vidrio_oscuro")

    # ================================================================= flared body
    pie = dict(se=(143.40, -526.16), sp=(138.05, -526.16), ps=(136.80, -527.42), pn=(136.80, -531.10), np=(138.05, -532.36), nc=(143.25, -532.36), ci=(142.60, -528.98))
    alto = dict(se=(143.05, -525.40), sp=(137.20, -525.40), ps=(134.85, -527.76), pn=(134.85, -530.97), np=(137.20, -533.33), nc=(143.25, -533.33), ci=(142.60, -528.98))
    e = {k: recta(pie[k], alto[k], Z1, Z2) for k in pie}
    arriba = NIVELES[:4] + (Z1,)
    seis = iguales(6)
    piel(cuerpo, e["ci"], e["se"], (0, .42, .80, 1), arriba, ("NGD", "DYD", "GDD", "DDD"))
    piel(cuerpo, e["se"], e["sp"], seis, arriba, ("GDGDND", "NYDYGN", "GDY.ND", "GNGDGN"))
    liso(cuerpo, e["se"], e["sp"], 15.15, 17.10, "light_grey", 3 / 6, 4 / 6)                                                          # former window, covered up
    piel(cuerpo, e["sp"], e["ps"], iguales(3), arriba, ("DYN", "YYY", "YDY", "GDG"))
    piel(cuerpo, e["ps"], e["pn"], (0, .12, .38, .85, 1), arriba, ("DNGY", "DDND", "D..Y", "NNGD"))
    franja(cuerpo, *(tuple(a + (b_ - a) * x for a, b_ in zip(e["ps"](z), e["pn"](z))) for x, z in ((.13, 15.2), (.84, 15.2), (.84, 17.05), (.13, 17.05))), 1, vidrio="placa_gris")
    piel(cuerpo, e["pn"], e["np"], (0, .28, .60, 1), arriba, ("DGG", "YDY", "YYD", "DDG"))
    piel(cuerpo, e["np"], e["nc"], iguales(5), arriba, ("GDYGD", "YGDNG", "DYGDY", "GDYG."))
    # plain tones on top of the mosaic
    liso(cuerpo, e["ci"], e["se"], ZM, Z2, "torre_faldon")
    liso(cuerpo, e["sp"], e["ps"], ZM, Z2, "torre_oliva")
    liso(cuerpo, e["pn"], e["np"], ZM, Z2, "torre_medio")
    for a, b_, x0, x1, z0, z1 in ((e["se"], e["sp"], .44, .66, 20.62, 22.65), (e["np"], e["nc"], .24, .42, 20.45, 22.7)):              # high windows
        liso(cuerpo, a, b_, ZM, Z2, "torre_vivo", 0, x0)
        liso(cuerpo, a, b_, ZM, Z2, "torre_vivo", x1, 1)
        liso(cuerpo, a, b_, ZM, z0, "torre_vivo", x0, x1)
        liso(cuerpo, a, b_, z1, Z2, "torre_vivo", x0, x1)
        g = lambda x, z: tuple(u + (v - u) * x for u, v in zip(a(z), b_(z)))
        franja(cuerpo, g(x0, z0), g(x1, z0), g(x1, z1), g(x0, z1), 1, marco=.06)
    g = lambda x, z: tuple(u + (v - u) * x for u, v in zip(e["ps"](z), e["pn"](z)))                                                  # apron window wall
    liso(cuerpo, e["ps"], e["pn"], ZM, Z2, "gris_oscuro", 0, .10)
    liso(cuerpo, e["ps"], e["pn"], ZM, Z2, "torre_medio", .97, 1)
    franja(cuerpo, g(.10, ZM), g(.97, ZM), g(.97, Z2), g(.10, Z2), 2, columnas=2, marco=.075)
    # soffit and step on the northwest side, where the body covers the glass link
    zs = NIVELES[3]
    m = lambda k: e["np"](Z1)[k] + (e["nc"](Z1)[k] - e["np"](Z1)[k]) * .8
    q = (m(0), m(1))
    sof = [pie["ci"], pie["se"], pie["sp"], pie["ps"], pie["pn"], pie["np"], q, (q[0], -528.98)]
    cuerpo.face([(*v, Z1) for v in sof[::-1]], "gris_columna")
    r = e["np"](zs), e["nc"](zs)
    k = tuple(u + (v - u) * .8 for u, v in zip(*r))
    cuerpo.face([k, (k[0], PN + .05, zs), (r[1][0], PN + .05, zs), r[1]], "gris_columna")
    cuerpo.double([(q[0], q[1], Z1), (q[0], PN + .05, Z1), (k[0], PN + .05, zs), k], "torre_medio")
    piel(cuerpo, lambda z: (e["nc"](z)[0], e["nc"](z)[1], z), lambda z: (e["nc"](z)[0], PN + .05, z), (0, 1), NIVELES[:4], ("G", "D", "Y"))
    liso(cuerpo, lambda z: (e["nc"](z)[0], e["nc"](z)[1], z), lambda z: (e["nc"](z)[0], PN + .05, z), ZM, Z2, "torre_vivo")

    # ================================================================= glass link between the shaft and the bridges
    zb = 3.60
    col3, dos = iguales(3), (0, .58, 1)
    piel(cuerpo, fija(P1, PN), fija(P1, PS), col3, NIVELES, ("YDG", "DDD", "DYG", "GDN", "DYG", "GDY", "YGD", "DYG", "GDY"))            # town side
    piel(cuerpo, fija(P1, PS), fija(P0, PS), dos, NIVELES, ("NN", "DD", "YG", "GN", "DG", "GD", "DN", "YG", "GD"))                    # southeast
    f = c.norte(cuerpo, PN)
    franja(cuerpo, (P0, PN, zb), (P1, PN, zb), (P1, PN, Z2), (P0, PN, Z2), 13, marco=.06)
    cuerpo.box(P0 + .02, P1 - .10, PN + .10, PN + .14, zb, Z2, "gris_oscuro")
    liso(cuerpo, fija(P1, PN), fija(P1, PS), ZM, Z2, "torre_vivo")
    franja(cuerpo, (P1, PS, ZM), (P1 - 1.10, PS, ZM), (P1 - 1.10, PS, Z2), (P1, PS, Z2), 2, marco=.08)
    cuerpo.box(P1 - 1.10, P1 - .08, PS - .14, PS - .10, ZM, Z2, "gris_oscuro")
    liso(cuerpo, fija(P1 - 1.10, PS), fija(P0, PS), ZM, Z2, "torre_vivo")
    for z in (14.8, 16.8, 18.8):
        cuerpo.box(P0 + .05, P1 - .05, PN + .15, PS - .15, z, z + .1, "gris_muro")

    # ================================================================= balcony
    bal = octagono(134.10, 144.30, -534.05, -524.60, 2.70, 1.85)
    cuerpo.prism(bal, Z2, Z2 + .20, "alero_gris", "placa_gris", True)
    b2 = [(t + (.10 if t < 135 else -.10 if t > 144 else 0), s + (.10 if s < -533 else -.10 if s > -525 else 0)) for t, s in bal]
    orden = b2[3:] + b2[:3]                                                         # opens on the town side, where the ladder room is
    pc.railing(c.libre(cuerpo), [(s, t) for t, s in orden], Z2 + .19, 1.02, "torre_marco", 1.3, (.34, .68))

    # ================================================================= cab
    zf, zv, zt, zr = Z2 + .2, 25.15, 27.80, 28.95
    ba = octagono(135.75, 143.55, -532.25, -526.40, 1.55, 1.75)
    te = octagono(134.80, 144.20, -533.00, -525.65, 1.85, 2.05)
    n_ = len(ba)
    # faces in octagono() order: NW chamfer, northwest, town side, SE-town chamfer, southeast, SE chamfer, apron
    banda = ("torre_medio", "torre_vivo", "torre_vivo", "torre_faldon", "torre_vivo", "torre_oliva", "gris_oscuro")
    remate = ("torre_vivo", "torre_vivo", "torre_vivo", "torre_faldon", "torre_vivo", "torre_oliva", "torre_oliva")
    for i in range(n_):
        (at, as_), (bt, bs) = ba[i], ba[(i + 1) % n_]
        (ct, cs), (dt, ds) = te[i], te[(i + 1) % n_]
        cuerpo.face([(at, as_, zf - .02), (bt, bs, zf - .02), (bt, bs, zv), (at, as_, zv)], banda[i])
        x = lambda t, s: (t + (.08 if t < 139.6 else -.08), s + (.08 if s < -529.3 else -.08))
        cabina.face([(*x(bt, bs), zf), (*x(at, as_), zf), (*x(at, as_), zv), (*x(bt, bs), zv)], "interior_wall")
        largo = ((bt - at) ** 2 + (bs - as_) ** 2) ** .5
        franja(cabina, (at, as_, zv + .03), (bt, bs, zv + .03), (dt, ds, zt), (ct, cs, zt), 1, vidrio="vidrio_torre", columnas=max(2, round(largo / 1.35)), marco=.05)
        cabina.tube((at, as_, zv - .02), (ct, cs, zt), .10, "torre_marco", 6)
        cuerpo.face([(ct, cs, zt), (dt, ds, zt), (dt, ds, zr), (ct, cs, zr)], remate[i])
    cuerpo.prism([(t, s) for t, s in ba], zv - .02, zv + .05, "torre_marco", "white", True)
    borde = octagono(134.67, 144.33, -533.13, -525.52, 1.89, 2.08)
    cuerpo.prism(borde, zt - .10, zt + .10, "torre_marco", None, True)
    centro = octagono(135.10, 143.90, -532.70, -525.95, 1.72, 1.95)
    for i in range(n_):                                                             # inside of the roof parapet
        (at, as_), (bt, bs) = te[i], te[(i + 1) % n_]
        (ct, cs), (dt, ds) = centro[i], centro[(i + 1) % n_]
        cuerpo.face([(at, as_, zr), (bt, bs, zr), (dt, ds, zr), (ct, cs, zr)], "torre_marco")
        cuerpo.face([(dt, ds, zt + .25), (ct, cs, zt + .25), (ct, cs, zr), (dt, ds, zr)], "gris_muro")
    cuerpo.flat(centro, zt + .26, "placa_gris")
    # cab interior: floor, ceiling, console with screens and chairs
    cabina.flat([(t, s) for t, s in ba], zf + .03, "piso_beige")
    cabina.flat([(t, s) for t, s in te], zt - .12, "cielo", up=False)
    k = c.rampa(cabina, 136.60, zf + .02)
    k.box(527.5, 531.1, -.75, 0, .72, .78, "dark_grey")
    k.box(527.6, 531.0, -.10, -.04, 0, .74, "light_grey")
    for a in (528.0, 528.9, 529.8, 530.6):
        g = k.at(a, -.25, 0, 180)
        g.box(-.03, .03, -.03, .01, .77, 1.05, "black")
        pc.screen(g, 0, 1.18, .62, .40)
    for a in (528.4, 530.2):
        k.box(a - .24, a + .24, -1.55, -1.10, .44, .52, "black")
        k.box(a - .24, a + .24, -1.62, -1.55, .50, 1.02, "black")
        k.tube((a, -1.32, .02), (a, -1.32, .45), .04, "steel", 8)
        k.tube((a, -1.32, .02), (a, -1.32, .06), .27, "black", 10)
    for t, s in ((138.2, -530.6), (138.2, -528.2), (141.4, -529.4)):
        cabina.box(t - .3, t + .3, s - .3, s + .3, zt - .19, zt - .11, "lamp_warm")
    # above the link: gray room with white glazing, ladder to the roof and green door to the bridge roof
    cuerpo.box(143.30, P1 - .02, PN + .05, PS + .02, Z2 + .02, 25.35, "torre_marco", "placa_gris")
    f = c.sur(cuerpo, PS)
    franja(cuerpo, (P1 - .06, PS + .04, zf + .05), (143.32, PS + .04, zf + .05), (143.32, PS + .04, 25.2), (P1 - .06, PS + .04, 25.2), 1, columnas=2, marco=.05)
    q = c.ciudad(cuerpo, P1 - .02)
    q.box(-530.35, -529.55, .0, .04, zf + .08, zf + 2.0, "gris_oscuro")
    pc.ac_unit(c.libre(cuerpo), -525.45, 137.2, Z2 + .19, .5, 1.1, 1.05, 1, "light_grey")
    q = c.ciudad(cuerpo, 143.55)
    q.box(-532.0, -531.25, .0, .03, zf + .05, zf + 1.95, "torre_faldon")
    for a in (-530.55, -530.05):
        q.tube((a, .95, 25.30), (a, .95, zr + .75), .03, "torre_marco", 6)
        for z in (zt + .02, zr - .05):
            q.tube((a, .95, z), (a, .55, z), .025, "torre_marco", 6)
    for i in range(14):
        q.tube((-530.55, .95, 25.45 + .29 * i), (-530.05, .95, 25.45 + .29 * i), .015, "torre_marco", 5)
    for a in (-531.05, -529.2):                                                     # gray downpipes that follow the sloped glazing
        cuerpo.pipe([(143.71, a, 25.2), (144.38, a, zt - .05), (144.40, a, zr - .30), (144.05, a, zr - .12)], .075, "torre_marco", 6)
    # roof: antennas, dish and beacon (positions read from the 2025-12 video)
    zz = zt + .25
    for t, s, h, r in ((143.1, -529.6, 7.0, .04), (139.3, -529.6, 5.3, .035), (138.9, -529.2, 4.9, .03), (135.9, -529.0, 5.6, .03), (143.5, -531.9, 3.4, .025), (135.6, -527.6, 3.3, .02), (136.3, -526.6, 3.2, .02)):
        cuerpo.tube((t, s, zz), (t, s, zz + h), r, "metal_white", 6, r * .4)
        cuerpo.tube((t, s, zz), (t, s, zz + 1.7), r * 1.6, "steel", 6)
    for t, s, h in ((143.5, -531.9, 2.5), (135.6, -527.6, 2.2), (136.3, -526.6, 2.4)):
        for d in (-.32, .32):
            cuerpo.tube((t + d, s, zz + h - .35), (t + d, s, zz + h + .45), .018, "metal_white", 5)
        cuerpo.tube((t - .32, s, zz + h), (t + .32, s, zz + h), .02, "steel", 5)
    cuerpo.tube((138.0, -528.6, zz), (138.0, -528.6, zz + 3.2), .05, "steel", 8)
    cuerpo.tube((138.0, -528.55, zz + 2.75), (138.15, -528.2, zz + 2.80), .16, "white", 18, .74)
    cuerpo.tube((138.15, -528.2, zz + 2.80), (138.17, -528.14, zz + 2.81), .74, "white", 18)
    cuerpo.tube((139.3, -529.6, zz + 1.25), (139.3, -529.6, zz + 1.75), .10, "logo_rojo", 10)      # red and white obstruction light at the foot of the twin antennas
    cuerpo.tube((139.3, -529.6, zz + 1.75), (139.3, -529.6, zz + 1.90), .09, "white", 10)
    # the rotating beacon on its pedestal is placed by the exporter at (139.6, -530.4)

    # ================================================================= stair and elevator core
    za, zc = 24.85, 25.95
    ce, ci = (0, .45, .85, 1), (0, .16, .52, .88, 1)
    piel(cuerpo, fija(A1, B0), fija(A1, B1), ce, NIVELES, ("DDG", "DYG", "YGN", "GDD", "DYG", "GDN", "YGD", "DYG", "GDY"))
    piel(cuerpo, fija(A1, B1), fija(A0, B1), ci, NIVELES, ("GDNN", "GYDD", "NDGG", "DGYD", "GYDD", "NDGD", "DYNG", "GDYD", "YGDG"))
    piel(cuerpo, fija(A0, B1), fija(A0, B0), iguales(2), NIVELES, ("DG", "YD", "GN", "DY", "YG", "GD", "ND", "DG", "YD"))
    piel(cuerpo, fija(A0, B0), fija(A1, B0), iguales(2), NIVELES, ("YD", "GY", "DG", "ND", "GY", "DG", "YD", "GN", "DG"))
    for u, v in (((A1, B1), (A0, B1)), ((A0, B1), (A0, B0)), ((A0, B0), (A1, B0))):
        liso(cuerpo, fija(*u), fija(*v), ZM, za + .02, "torre_vivo")
    franja(cuerpo, (A1, B0 + .12, ZM), (A1, B1 - .12, ZM), (A1, B1 - .12, za), (A1, B0 + .12, za), 4, aspas=(0,), marco=.08, vidrio="vidrio_torre")
    cuerpo.box(A0 - .32, A1 + .04, B0 - .04, B1 + .04, za, zc, "torre_vivo", "placa_gris")
    for t, s in ((A0, B0), (A0, B1), (A1, B0), (A1, B1)):
        cuerpo.box(t - .08, t + .08, s - .08, s + .08, ZM - .02, za + .02, "torre_marco")
    for z in (21.0, 22.9):                                                          # landings visible through the glazing
        cuerpo.box(A0 + .02, A1 - .10, B0 + .02, B1 - .02, z, z + .14, "gris_muro")

    # ================================================================= bridges
    t0, t1 = P1 - .02, A0 + .02
    for z0, z1, zt_, niveles, filas in ((9.62, 13.90, 13.90, (13.90, 13.10, 11.10, 9.50), ("NGDND", "DYYDY", "NGDGD")), (18.45, 22.55, ZM, (ZM, 18.35), ("DYGYG",))):
        cuerpo.box(t0, t1, B0 + .08, B1 - .08, z0, z0 + .22, "gris_columna")                                  # floor
        cuerpo.box(t0, t1, B0, B1, z1 - .75, z1 - (.02 if z1 == zt_ else 0), "torre_amarillo", "placa_gris")   # parapet
        for s in (B0 + .06, B1 - .06):
            for z in (z0 + .11, z1 - .85):
                cuerpo.tube((t0, s, z), (t1, s, z), .10, "torre_marco", 6)
            for i in range(3):
                x = t0 + .1 + (t1 - t0 - .2) * i / 2
                cuerpo.tube((x, s, z0 + .1), (x, s, z1 - .80), .085, "torre_marco", 6)
            for i in range(2):
                ta, tb = (t0 + .1 + (t1 - t0 - .2) * (i + j) / 2 for j in (0, 1))
                cuerpo.tube((ta, s, z0 + .15), (tb, s, z1 - .90), .06, "gris_columna", 5)
                cuerpo.tube((tb, s, z0 + .15), (ta, s, z1 - .90), .06, "gris_columna", 5)
        # mosaic panels hung outside the lattice, with their gray backing
        for y, d, orden_ in ((B1 + .14, 1, 1), (B0 - .14, -1, -1)):
            u, v = (t1, t0) if d > 0 else (t0, t1)
            for x in (t0 + .35, (t0 + t1) / 2, t1 - .35):                           # brackets between the lattice and the panels
                for z in (niveles[-1] + .25, niveles[0] - .35):
                    cuerpo.box(x - .04, x + .04, min(y - d * .24, y - d * .03), max(y - d * .24, y - d * .03), z, z + .08, "gris_columna")
            piel(cuerpo, fija(u, y), fija(v, y), iguales(5), niveles, [k_[::orden_] for k_ in filas])
            cuerpo.box(t0, t1, min(y - d * .005, y - d * .055), max(y - d * .005, y - d * .055), niveles[-1], niveles[0], "gris_columna")
    for t, w in ((145.3, .9), (146.6, .9), (148.2, .7)):                            # air conditioning units on the upper bridge
        pc.ac_unit(c.libre(cuerpo), -530.6, t, 22.53, .8, w, .85, 1, "white")

    # ================================================================= base: 2015 terrace and new white floor
    R0, R1, Q0, Q1 = 137.4, 152.1, -533.6, -524.6                                  # terrace
    N0, N1, NS, NE = 138.5, 148.0, -540.7, -535.4                                   # extension to the northwest (2024-03 and 2024-09 cameras)
    base.box(R0 + .1, R1 - .1, NS + .1, Q1 - .1, pc.FOUNDATION, .10, "concrete", "concrete_light")
    for t0, t1, s0, s1 in ((R0, R1, Q0, Q1), (N0, N1, NS, NE), (N0 + 1.4, N1 - 1.0, NE - .02, Q0 + .02)):
        base.box(t0, t1, s0, s1, 3.1, 3.85, "white", "placa_gris")
    base.box(R0 - .04, R1 + .04, Q0 + .03, Q1 + .04, 3.80, 4.02, "gris_columna", "placa_gris")
    base.box(N0 - .04, N1 + .04, NS - .04, NE + .04, 3.42, 3.62, "gris_columna", "placa_gris")
    base.box(N0 + 1.36, N1 - .96, NE + .02, Q0 + .05, 3.80, 4.02, "gris_columna", "placa_gris")
    # louvered enclosure on the apron, southeast and town sides; the northwest side stays open under the extension
    for f, x0, x1, puerta in ((c.rampa(base, R0 + .25), 524.85, 533.4, None), (c.sur(base, Q1 - .25), -151.85, -137.65, (-149.2, -148.0)), (c.ciudad(base, R1 - .25), -533.4, -524.85, (-528.0, -526.8))):
        f.box(x0, x1, -.16, 0, pc.FOUNDATION, .55, "concrete", "concrete_light")
        m_ = max(1, round((x1 - x0) / 2.9))
        cortes = [x0 + (x1 - x0) * i / m_ for i in range(m_ + 1)]
        for i, (a, b_) in enumerate(zip(cortes, cortes[1:])):
            if puerta and a <= sum(puerta) / 2 <= b_:
                pc.wall(f, a + .08, b_ - .08, .54, 3.12, "gris_muro", [(puerta[0], puerta[1], .54, 2.75)], thickness=.14)
                pc.door(f.at(0, 0, .55), puerta[0], puerta[1], 2.2, 1, "metal_dark", depth=.06)
                f.box(puerta[0] - .1, puerta[1] + .1, -.02, .55, -.3, .50, "concrete", "concrete_light")
                f.box(puerta[0] - .1, puerta[1] + .1, .5, .85, -.3, .27, "concrete", "concrete_light")
                continue
            f.box(a + .08, b_ - .08, -.14, -.10, .5, 3.12, "gris_oscuro")
            for j in range(17):
                z = .62 + .145 * j
                f.face([(a + .08, .0, z), (b_ - .08, .0, z), (b_ - .08, -.09, z + .115), (a + .08, -.09, z + .115)], "acero_claro")
                f.face([(b_ - .08, .0, z), (a + .08, .0, z), (a + .08, -.09, z + .02), (b_ - .08, -.09, z + .02)], "acero_claro")
        for a in cortes:
            f.box(a - .09, a + .09, -.17, .05, pc.FOUNDATION, 3.12, "gris_columna")
    # columns and upper floor of the extension: detached single-slope block, joined to the terrace by a covered passage
    for t in (N0 + .2, 143.3, N1 - .2):
        for s in (NS + .2, NE - .2):
            base.box(t - .17, t + .17, s - .17, s + .17, pc.FOUNDATION, 3.12, "gris_columna")
    zp, zf, za = 3.60, 6.70, 8.15                                                   # floor, fascia and low eave, ridge next to the tower
    alto = lambda s: zf + (za - zf) * (s - NS) / (NE - NS)
    g = c.norte(base, NS + .05)
    v = (144.05, 147.2, 4.68, 6.0)
    pc.wall(g, N0 + .05, N1 - .05, zp, zf, "alero_crema", [v], inside="interior_wall")
    pc.window(g, v, 4, (), "vidrio_oscuro", "acero_claro")
    g.box(141.0, 141.85, .12, .46, 3.95, 4.62, "light_grey")
    g.tube((141.42, .465, 4.29), (141.42, .48, 4.29), .23, "grille", 14)
    for a in (141.02, 141.72):
        g.box(a, a + .12, -.02, .45, 3.88, 3.96, "steel")
    base.pipe([(141.45, NS - .25, 4.6), (141.45, NS, 4.9), (141.45, NS, 6.2)], .03, "light_grey", 5)
    h = c.rampa(base, N0 + .05)
    v = [(535.95, 537.35, 4.68, 6.0), (538.35, 539.8, 4.68, 6.0)]
    pc.wall(h, -NE + .05, -NS - .05, zp, zf, "alero_crema", v, inside="interior_wall")
    for o in v:
        pc.window(h, o, 2, (), "vidrio_oscuro", "acero_claro")
    h = c.ciudad(base, N1 - .05)
    v = (-539.2, -537.4, 4.68, 6.0)
    pc.wall(h, NS + .05, NE - .05, zp, zf, "alero_crema", [v], inside="interior_wall")
    pc.window(h, v, 2, (), "vidrio_oscuro", "acero_claro")
    g = c.sur(base, NE - .05)
    pc.wall(g, -N1 + .05, -N0 - .05, zp, za - .08, "alero_crema", [(-145.2, -144.2, zp + .28, zp + 2.4)], inside="interior_wall")
    pc.door(g.at(0, 0, zp + .28), -145.2, -144.2, 2.12, 1, "metal_grey")
    c.rampa(base, N0 + .05).sheet([(-NE + .05, 0, zf - .01), (-NS - .05, 0, zf - .01), (-NE + .05, 0, alto(NE) - .02)], "alero_crema")
    c.ciudad(base, N1 - .05).sheet([(NS + .05, 0, zf - .01), (NE - .05, 0, zf - .01), (NE - .05, 0, alto(NE) - .02)], "alero_crema")
    f = c.rampa(base, N0 + .05)
    f.box(-NE, -NS, -.02, .06, zf - .12, zf + .04, "gris_columna")
    for a in (-NE + .09, -NS - .09):
        f.box(a - .09, a + .09, -.04, .06, 3.3, zf, "gris_columna")
    g = c.norte(base, NS + .05)
    for t in (N0 + .09, 143.3, N1 - .09):
        g.box(t - .08, t + .08, -.04, .06, 3.3, zf, "gris_columna")
    g = c.norte(base, 0)                                                            # a = t, b = -s
    pc.roof_sheet(g, N0 - .45, N1 + .45, [(-NE - .12, alto(NE) + .10), (-NS + .5, alto(NS) - .04)], .10, "techo_azul", "sofito_gris", "junta_azul", ribs=True, pitch=.25)
    for t in (N0 - .43, N1 + .37):
        g.sheet([(t + (.0 if t < 140 else .06), -NE - .12, alto(NE) - .16), (t + (.0 if t < 140 else .06), -NS + .5, alto(NS) - .30), (t + (.0 if t < 140 else .06), -NS + .5, alto(NS) - .02), (t + (.0 if t < 140 else .06), -NE - .12, alto(NE) + .12)], "gris_oscuro")
    # covered passage to the terrace
    pc.roof_sheet(g, N0 + 1.2, N1 - .8, [(-Q0 - .25, 6.62), (-NE + .02, 6.38)], .08, "torre_faldon", "gris_oscuro", ribs=False)
    for t in (N0 + 1.5, N1 - 1.1):
        base.tube((t, Q0 - .2, 3.9), (t, Q0 - .2, 6.60), .05, "gris_columna", 8)
    pc.railing(c.libre(base), [(-533.45, 139.7), (-533.45, 137.55), (-524.75, 137.55), (-524.75, 151.95), (-533.45, 151.95), (-533.45, 147.2)], 4.0, 1.0, "torre_marco", 1.6, (.35, .68))
    # steel staircase from apron level to the terrace, under the extension
    j = c.norte(base, -534.4)
    for i in range(18):
        base.box(144.0 - .27 * i, 144.32 - .27 * i, -536.5, -535.4, .17 * (i + 1) - .02, .17 * (i + 1) + .03, "steel")
    for s in (-536.5, -535.4):
        base.tube((144.3, s, .05), (139.4, s, 3.12), .05, "gris_columna", 6)
        base.tube((144.3, s, 1.0), (139.4, s, 4.0), .025, "gris_columna", 6)
        for i in range(5):
            base.tube((144.2 - 1.15 * i, s, .12 + .72 * i), (144.2 - 1.15 * i, s, 1.05 + .72 * i), .02, "gris_columna", 5)
    for m_ in (cuerpo, base, cabina):
        m_.done(32)
