"""Helpers for palms and shrubs: solid leaves, no transparent textures. They are loaded by the palma_* and bush_* models."""
import math


def hoja(m, base, giro, sube, largo, ancho, cae, mats, r, foliolos=14, tramos=4):
    """Palm frond: arched midrib with leaflets on both sides that droop a little. Each leaflet is a single rhombus: the bake adds its other face."""
    c, k = math.cos(giro), math.sin(giro)
    pts, z, x, e = [], base[2], 0.0, sube
    for _ in range(tramos + 1):
        pts.append((base[0] + c * x, base[1] + k * x, z))
        e -= cae / tramos / 2
        x += largo / tramos * math.cos(e)
        z += largo / tramos * math.sin(e)
        e -= cae / tramos / 2
    m.pipe(pts, .022, mats[0], 3)
    h = largo / foliolos * .36                                                  # half width of the leaflet: together they cover almost the whole length of the midrib
    for i in range(1, foliolos + 1):
        f = (i - .35) / foliolos
        j = min(tramos - 1, int(f * tramos))
        g = f * tramos - j
        p = [pts[j][n] + (pts[j + 1][n] - pts[j][n]) * g for n in range(3)]
        d = [(pts[j + 1][n] - pts[j][n]) / (largo / tramos) for n in range(3)]
        w = ancho * math.sin(math.pi * min(1, .12 + f * .84)) ** .7
        for s in (-1, 1):
            t = (p[0] - k * s * w + c * w * .55, p[1] + c * s * w + k * w * .55, p[2] - w * r.uniform(.25, .6))
            q = [p[n] + (t[n] - p[n]) * .38 for n in range(3)]
            m.face([p, tuple(q[n] + d[n] * h for n in range(3)), t, tuple(q[n] - d[n] * h for n in range(3))], r.choice(mats))


def palma(m, r, alto, tronco, hojas, largo, mats, inclina=.3, ancho=.55, foliolos=14):
    punta = (inclina, inclina * .3, alto)
    m.pipe([(0, 0, -.5), (.02, 0, alto * .2), (inclina * .35, 0, alto * .55), punta], tronco, "tronco", 8)
    m.tube((0, 0, -.5), (.01, 0, .35), tronco * 1.7, "tronco", 8, tronco * 1.1)
    for i in range(hojas):
        hoja(m, punta, i * 2.39996, math.radians(78 - 105 * i / hojas), r.uniform(.88, 1.08) * largo, ancho, math.radians(r.uniform(62, 85)), mats, r, foliolos)


def mata(m, r, radio, alto, mats, hojas=62):
    """Shrub of broad, pointed leaves that fan out from the ground."""
    m.tube((0, 0, -.25), (0, 0, alto * .3), radio * .16, mats[0], 7, radio * .06)
    for i in range(hojas):
        a, e = i * 2.39996, math.radians(r.uniform(4, 82))
        c, s, l = math.cos(a), math.sin(a), r.uniform(.6, 1.0)
        rr, zz = radio * l * math.cos(e), alto * l * math.sin(e)
        w = .09 + .05 * r.random()
        p, q = (0, 0, alto * .02), (c * rr * .6, s * rr * .6, alto * .08 + zz * .8)
        t = (c * rr, s * rr, alto * .1 + zz * (.75 if e < .9 else .95))
        mat = r.choice(mats)
        m.double([p, (q[0] - s * w, q[1] + c * w, q[2]), t, (q[0] + s * w, q[1] - c * w, q[2])], mat)


def carga():
    return None
