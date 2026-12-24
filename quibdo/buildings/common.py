"""Shared helpers for the El Caraño buildings.

Frames with airport coordinates, so measurements can be read without subtracting: in `ciudad` a = s, in `rampa` a = -s, in `norte` (runway 13 end)
a = t and in `sur` (runway 31 end) a = -t. `libre` sets a = s and b = t: used for roof profiles [(t, z), ...] extruded along s."""
import importlib.util
import os
import random


import numpy as np

from aptkit import geom, pieces as pc
from aptkit.mesh import logo_layers

pc.FOUNDATION = -1.6                  # the X-Plane 11 terrain drops up to 1 m along the terminal


def logo(nombre, tintas=None):
    """Official airline logo (logos.json) for Frame.art()."""
    return logo_layers(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos.json"), nombre, tintas)


def ciudad(m, t, z=0.0):
    return pc.Frame(m, (t, 0), (0, 1), z)


def rampa(m, t, z=0.0):
    return pc.Frame(m, (t, 0), (0, -1), z)


def sur(m, s, z=0.0):
    return pc.Frame(m, (0, s), (-1, 0), z)


def norte(m, s, z=0.0):
    return pc.Frame(m, (0, s), (1, 0), z)


def libre(m, z=0.0):
    return pc.Frame(m, (0, 0), (0, 1), z)


# ------------------------------------------------------------------ roof curves
def curva(puntos, n):
    """Smooth curve through the measured points: parabola with three, natural spline with more."""
    x, y = np.array(sorted(puntos), float).T
    q = np.linspace(x[0], x[-1], n + 1)
    if len(x) == 3:
        return [(float(a), float(b)) for a, b in zip(q, np.polyval(np.polyfit(x, y, 2), q))]
    h, k = np.diff(x), len(x)
    A, r = np.eye(k), np.zeros(k)
    for i in range(1, k - 1):
        A[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    c = np.linalg.solve(A, r)
    out = []
    for v in q:
        i = min(max(int(np.searchsorted(x, v)) - 1, 0), k - 2)
        a, b = x[i + 1] - v, v - x[i]
        out.append((float(v), float((c[i] * a ** 3 + c[i + 1] * b ** 3) / (6 * h[i]) + (y[i] / h[i] - c[i] * h[i] / 6) * a
                                    + (y[i + 1] / h[i] - c[i + 1] * h[i] / 6) * b)))
    return out


def alto(perfil, t):
    return float(np.interp(t, [p[0] for p in perfil], [p[1] for p in perfil]))


def tramo(perfil, t0, t1):
    """Part of a profile between two positions, with its exact ends."""
    return [(t0, alto(perfil, t0))] + [p for p in perfil if t0 + .01 < p[0] < t1 - .01] + [(t1, alto(perfil, t1))]


def cubierta(m, perfil, s0, s1, paso=.5, grueso=.12, mat="techo_azul", sofito="sofito_gris", juntas=True):
    g = libre(m)
    pc.roof_sheet(g, s0, s1, perfil, grueso, mat, sofito, "junta_azul" if mat == "techo_azul" else mat, ribs=False)
    if juntas:
        pc.roof_ribs(g, s0, s1, perfil, "junta_azul" if mat == "techo_azul" else mat, paso, .05, .07)


def cono_cubierta(m, perfil, t, s):
    """Orange cone on a dark base at the ridge of the roofs (2025-12 video)."""
    z = alto(perfil, t)
    m.box(t - .24, t + .24, s - .24, s + .24, z - .05, z + .11, "gris_oscuro")
    m.tube((t, s, z + .10), (t, s, z + .54), .19, "cono_naranja", 10, .06)


def testero(m, perfil, s0, s1, canto=.95, sube=.07, mat="alero_crema"):
    """Thick arched fascia that finishes one end of the vault: it covers the edge of the sheet and drops by `canto`."""
    pc.roof_sheet(libre(m), s0, s1, [(t, z + sube) for t, z in perfil], canto, mat, mat, mat, ribs=False)


def hastial(m, perfil, s0, s1, z0, mat, bajo=.10, t0=None, t1=None):
    """Closing wall under the vault, from z0 up to the sheet."""
    p = tramo(perfil, perfil[0][0] if t0 is None else t0, perfil[-1][0] if t1 is None else t1)
    libre(m).extrude([(p[0][0], z0), (p[-1][0], z0)] + [(t, z - bajo) for t, z in p[::-1]], s0, s1, mat)


def alero(m, perfil, lado, s0, s1, muro, blanco=.45, gris=.60, meter=.55, bajo=.11, hueco=None):
    """Long eave: vertical white edge and below it a gray band that runs in toward the wall. `lado`: +1 town side, -1 apron.
    hueco = (s0, s1): no gray band, so that a door fits."""
    g = libre(m)
    te, zt = perfil[-1] if lado > 0 else perfil[0]
    d = lado * .06
    ti = te - lado * 1.0
    zi = min(alto(perfil, ti), alto(perfil, te - lado * .5) + (alto(perfil, te - lado * .5) - zt)) - bajo - .02
    b = zt - bajo - .02
    g.extrude([(te - d, b), (te - d, b - blanco), (ti, b - blanco), (ti, max(zi, b))], s0, s1, "alero_blanco")
    z1, z2 = b - blanco + .01, b - blanco - gris
    tm = te - lado * meter
    for a, b_ in ((s0 + .02, hueco[0]), (hueco[1], s1 - .02)) if hueco else ((s0 + .02, s1 - .02),):
        g.extrude([(te - 2 * d, z1), (tm, z2), (muro - lado * .05, z2), (muro - lado * .05, z1)], a, b_, "alero_gris")
    return z2


# ------------------------------------------------------------------ perforated panels
def perforado(f, a0, a1, z0, z1, b, mat, hoja, modulo=1.22, densidad=9, semilla=1, grueso=.05, hojas=True):
    """Perforated sheet: jointed modules with (dark) cut-out leaves in a herringbone pattern, as on the facade."""
    f.box(a0, a1, b - grueso, b, z0, z1, mat)
    n = max(1, round((a1 - a0) / modulo))
    for i in range(1, n):
        a = a0 + (a1 - a0) * i / n
        f.box(a - .012, a + .012, b - .01, b + .004, z0 + .02, z1 - .02, hoja)
    if not hojas:
        return
    r = random.Random(semilla)
    w = (a1 - a0) / n
    alto_ = z1 - z0
    for i in range(n):
        x0 = a0 + w * i
        eje = x0 + w * r.uniform(.35, .65)
        giro = r.uniform(-.12, .12)
        k = int(densidad * w * alto_ / 2)
        for j in range(k):
            h = z0 + .12 + (alto_ - .24) * (j + .5) / k
            for lado in (-1, 1):
                largo, ancho = r.uniform(.13, .24), r.uniform(.035, .055)
                dx = r.uniform(.05, w / 2 - .12)
                cx = eje + giro * (h - z0) + lado * dx
                ang = .75 + r.uniform(-.25, .25)
                ca, sa = lado * np.cos(ang), np.sin(ang)
                cz = h + dx * .45 + r.uniform(-.05, .05)
                p = [(cx - ca * largo / 2, cz - sa * largo / 2), (cx + sa * lado * ancho, cz - ca * lado * ancho),
                     (cx + ca * largo / 2, cz + sa * largo / 2), (cx - sa * lado * ancho, cz + ca * lado * ancho)]
                if min(q[0] for q in p) < x0 + .03 or max(q[0] for q in p) > x0 + w - .03 or max(q[1] for q in p) > z1 - .03 \
                        or min(q[1] for q in p) < z0 + .03:
                    continue
                f.face([(x, b + .004, z) for x, z in geom.ccw(p)], hoja)


def tablero(f, a, z, ancho, alto_, texto="", cuerpo=.2, b=0.0, fondo="azul_tablero", tinta="ink_white", grueso=.12, segundo=None):
    """Dark airport sign, with an optional smaller second line."""
    f.box(a - ancho / 2, a + ancho / 2, b - .01, b + grueso, z - alto_ / 2, z + alto_ / 2, fondo)
    if texto:
        f.text(texto, cuerpo, a, z + (cuerpo * .32 if segundo else 0), tinta, b + grueso + .008)
    if segundo:
        f.text(segundo, cuerpo * .55, a, z - cuerpo * .55, tinta, b + grueso + .008)


class _Corrida:
    """Mesh with a shifted origin, to use the palms of objects/plantas.py inside a building."""

    def __init__(self, m, t, s, z):
        self.m, self.d = m, (t, s, z)

    def _p(self, q):
        return tuple(a + b for a, b in zip(q, self.d))

    def pipe(self, puntos, *a, **k):
        self.m.pipe([self._p(q) for q in puntos], *a, **k)

    def tube(self, a, b, *r, **k):
        self.m.tube(self._p(a), self._p(b), *r, **k)

    def face(self, puntos, *a, **k):
        self.m.face([self._p(q) for q in puntos], *a, **k)

    def double(self, puntos, *a, **k):
        self.m.double([self._p(q) for q in puntos], *a, **k)


def palma_en(m, t, s, semilla, alto, tronco, hojas, largo, ancho=.55, inclina=.3, z=0.0, falda=0, foliolos=11):
    """Palm right next to a building: the crown passes over its roof, so it goes in the building mesh and not as a separate object."""
    ruta = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "objects", "plantas.py")
    e = importlib.util.spec_from_file_location("uib_plantas_c", ruta)
    p = importlib.util.module_from_spec(e)
    e.loader.exec_module(p)
    p.palma(_Corrida(m, t, s, z), random.Random(semilla), alto, tronco, hojas, largo, ("hoja_palma", "hoja_oscura", "hoja_palma"), inclina, ancho, foliolos)
    r = random.Random(semilla + 1)
    for i in range(falda):                                                                   # old fronds hanging around the trunk
        p.hoja(_Corrida(m, t, s, z), (inclina, inclina * .3, alto - .15), i * 2.39996, -.55 - .5 * r.random(), largo * .62, ancho * .8, .5, ("hoja_oscura", "hoja_palma"), r, max(5, foliolos - 2), 3)


def cimiento(o, a0, a1, b0, b1, z0, z1):
    """Four underground faces, with no top or bottom: a top at ground level would end up under the grass. o: Mesh, or Frame with its axes a and b."""
    r = [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]
    if hasattr(o, "u") and o.u[0] * o.w[1] - o.u[1] * o.w[0] < 0:
        r = r[::-1]
    for p, q in zip(r, r[1:] + r[:1]):
        o.face([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], "cimiento")


def codos(puntos, radio, n=3):
    """Path with rounded corners, for ducts and thick pipes."""
    q = [np.array(p, float) for p in puntos]
    out = [tuple(q[0])]
    for a, b, c in zip(q, q[1:], q[2:]):
        u, v = a - b, c - b
        d = min(radio, np.linalg.norm(u) * .45, np.linalg.norm(v) * .45)
        p0, p1 = b + u / np.linalg.norm(u) * d, b + v / np.linalg.norm(v) * d
        for k in range(n + 1):
            x = k / n
            out.append(tuple(float(w) for w in (1 - x) ** 2 * p0 + 2 * x * (1 - x) * b + x * x * p1))
    return out + [tuple(q[-1])]
