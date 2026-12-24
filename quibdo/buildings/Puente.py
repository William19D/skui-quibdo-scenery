"""Pedestrian bridge between the second floor of the terminal and that of the shopping center: two offset spans and a cross span joining them, gray lattice,
arches and smoked roof, with a staircase to the plaza.

Plan: satellite (spans at s -466.5 and -458.8, cross span at t 187..191). Heights: solved cameras of 2017 and 2024. Staircase, supports and arrival
at the shopping center: photo P02 (2025-04, taken from the tower). Supports on the terminal side: video V12 (2025-12).
Walkable from end to end: it leaves level with the terminal floor (4.45), rises evenly and enters level with the shopping center's second floor (6.50).
The four supports land on a planter, fence line or sidewalk, never on a roadway; `apt.py check quibdo sense` verifies it."""
import math

from mathutils import Vector

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c


def lamina(m, p, eje):
    """Smoked sheet: dark outside, lighter inside because it lets some light through. Opaque, so there is no transparency sorting."""
    p = [Vector([round(x * 500) / 500 for x in q]) for q in p]                         # on the 2 mm grid of the bake: that way it recognizes the two faces as a pair
    n = sum((a.cross(b) for a, b in zip(p, p[1:] + p[:1])), Vector())
    if n.dot(sum(p, Vector()) / len(p) - Vector(eje)) < 0:
        p, n = p[::-1], -n
    n *= .0007 / n.length
    for k in ((0, 1, 2), (0, 2, 3)):                                                   # same diagonal on both sides: otherwise the faces cross
        m.face([p[i] + n for i in k], "policarbonato")
        m.face([p[i] - n for i in k[::-1]], "policarbonato_dentro")


def tramo(m, eje, ancho, t0, t1, piso, abierto=(), paso=2.0, cruzado=False, balcon=(False, False), contra=(None, None)):
    """piso(t) gives the deck height; abierto = [(t0, t1, lado)] leaves the joint with the other span without railing. cruzado: the length runs along s
    (lado +1 is then the apron). balcon: end closed with a railing. contra: axis of the cross span that receives the roof."""
    n = max(2, round((t1 - t0) / paso))
    ts = [t0 + (t1 - t0) * i / n for i in range(n + 1)]
    w = ancho / 2
    P = (lambda t, u, h: (eje - u, t, piso(t) + h)) if cruzado else (lambda t, u, h: (t, eje + u, piso(t) + h))
    libre = lambda t, lado: any(a - .1 <= t <= b + .1 and lado == q for a, b, q in abierto)
    n3 = max(1, round((t1 - t0) / 14))                                                 # deck and sheets in long pieces: with one per bay they got lost from a distance
    largos = [t0 + (t1 - t0) * i / n3 for i in range(n3 + 1)]
    for a, b in zip(largos, largos[1:]):
        m.hexa([P(a, -w, -.22), P(b, -w, -.22), P(b, w, -.22), P(a, w, -.22)], [P(a, -w, 0), P(b, -w, 0), P(b, w, 0), P(a, w, 0)], "gris_columna", "concrete_light")
    arco = [(math.cos(x) * (w + .42), 2.2 + math.sin(x) * 2.35) for x in (math.radians(v) for v in range(0, 181, 18))]
    for lado in (-1, 1):
        u = lado * w
        for a, b in zip(largos, largos[1:]):
            m.tube(P(a, u, -.12), P(b, u, -.12), .13, "acero_claro", 6, caps=False)
        for a, b in zip(ts, ts[1:]):
            medio = (a + b) / 2
            if libre(medio, lado):
                continue
            m.tube(P(a, u, 1.30), P(b, u, 1.30), .085, "acero_claro", 6, caps=False)
            m.tube(P(a, u, .05), P(medio, u, .65), .05, "acero_claro", 4, caps=False)
            m.tube(P(medio, u, .65), P(b, u, 1.25), .05, "acero_claro", 4, caps=False)
            for h in (.42, .85, 1.75, 2.2):
                m.tube(P(a, u + lado * max(0, (h - 1.3) * .467), h), P(b, u + lado * max(0, (h - 1.3) * .467), h), .025, "acero_claro", 4, caps=False)
        for i, t in enumerate(ts):
            if libre(t, lado) and libre(min(t + paso, t1), lado) and libre(max(t - paso, t0), lado):
                continue
            m.tube(P(t, u, -.2), P(t, u, 1.32), .07, "acero_claro", 6)
            m.tube(P(t, u, 1.30), P(t, u + lado * .42, 2.2), .055, "acero_claro", 5)
    for t in ts:
        for (a, h), (b, k) in zip(arco, arco[1:]):
            m.tube(P(t, a, h), P(t, b, k), .055, "acero_claro", 5, caps=False)
    fuera = [(a * 1.02, h + .06) for a, h in arco[1:-1]]
    for i, (a, b) in enumerate(zip(largos, largos[1:])):
        # where the roof dies into that of the cross span, the cut follows the intersection of the two vaults
        ini = (lambda u: contra[0] + abs(u)) if i == 0 and contra[0] else (lambda u: a)
        fin = (lambda u: contra[1] - abs(u)) if i == n3 - 1 and contra[1] else (lambda u: b)
        for (u0, h0), (u1, h1) in zip(fuera, fuera[1:]):
            lamina(m, [P(ini(u0), u0, h0), P(fin(u0), u0, h0), P(fin(u1), u1, h1), P(ini(u1), u1, h1)], P((a + b) / 2, 0, 1.8))
    fino = [(a * 1.03, h + .075) for a, h in arco[1:-1]]                                   # flat bars that hold the sheets, seen from above
    n2 = max(2, round((t1 - t0) / 2.0))
    for i in range(n2 + 1):
        t = t0 + (t1 - t0) * i / n2
        for (u0, h0), (u1, h1) in zip(fino, fino[1:]):
            m.double([P(t - .045, u0, h0), P(t + .045, u0, h0), P(t + .045, u1, h1), P(t - .045, u1, h1)], "acero_claro")
    for t, si in zip((t0, t1), balcon):                                                 # straight end with a lattice railing
        if not si:
            continue
        for h, q in ((-.12, .13), (.42, .025), (.64, .025), (.85, .025), (1.06, .025), (1.30, .085)):
            m.tube(P(t, -w, h), P(t, w, h), q, "acero_claro", 6)
        for u in (-w / 3, w / 3):
            m.tube(P(t, u, -.1), P(t, u, 1.3), .05, "acero_claro", 6)
        for u in (-w, w):
            m.tube(P(t, u / 3, 1.25), P(t, u, .02), .045, "acero_claro", 5)


PISO_T, PISO_X, PISO_C = 4.47, 4.93, 6.50                                                # terminal, cross span, shopping center
T_CRUCE = (187.0, 191.4)
S_GRADAS, HUELLA, PASOS = -470.9, .28, 27


def pata(m, t, s, z, suelo=0.0, sube_t=1.0, jardinera=(1.7, 1.5)):
    """Lattice support: narrow at the bottom and wide at the top, two cross-braced frames and two crossbeams. `suelo`: terrain height at that point."""
    zb = suelo - 1.0                                                                   # the tubes continue underground
    q = lambda d, e, h: (t + d * (.55 + (sube_t - .55) * h), s + e * (1.05 + 1.0 * h), zb + (z - zb) * h)
    for d in (-1, 1):
        for e in (-1, 1):
            m.tube(q(d, e, 0), q(d, e, 1), .13, "acero_claro", 8)
        m.tube(q(d, -1, .98), q(d, 1, .98), .11, "acero_claro", 6)
        for lo, hi in ((.24, .60), (.60, .97)):                                         # cross braces of each frame
            m.tube(q(d, -1, lo), q(d, 1, hi), .06, "acero_claro", 5)
            m.tube(q(d, 1, lo), q(d, -1, hi), .06, "acero_claro", 5)
    for h in (.24, .60, .97):
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            m.tube(q(*a, h), q(*b, h), .07, "acero_claro", 6)
    if jardinera:
        a, b = jardinera
        m.box(t - a, t + a, s - b, s + b, suelo - 3.0, suelo + .20, "concrete", "concrete_light")
        m.box(t - a + .15, t + a - .15, s - b + .15, s + b - .15, suelo + .1, suelo + .24, "soil")


def gradas(n):
    """Straight staircase from the northwest end of the cross span to the paved sidewalk: 27 risers."""
    m = Mesh("Puente_gradas", n)
    t0, t1 = 188.95, 191.35
    h = PISO_X / PASOS
    pie = S_GRADAS - HUELLA * (PASOS - 1)
    alto = lambda s: PISO_X + (s - S_GRADAS) / HUELLA * h                               # line of the step nosings
    for i in range(1, PASOS):
        z, s = PISO_X - h * i, S_GRADAS - HUELLA * (i - 1)
        m.box(t0 + .08, t1 - .08, s - HUELLA - .02, s, z - .05, z, "gris_columna", "concrete_light")
        m.box(t0 + .08, t1 - .08, s - .02, s, z - .02, z + h - .04, "gris_oscuro")
    m.box(t0 + .08, t1 - .08, pie - .02, pie, 0, h - .04, "gris_oscuro")
    for t in (t0, t1):
        a, b = S_GRADAS + .02, pie
        m.hexa([(t - .05, b, -.35), (t + .05, b, -.35), (t + .05, a, alto(a) - .42), (t - .05, a, alto(a) - .42)],
               [(t - .05, b, alto(b) + .12), (t + .05, b, alto(b) + .12), (t + .05, a, alto(a) + .10), (t - .05, a, alto(a) + .10)], "acero_claro")
        for k in (1.30, 1.02, .76, .50, .26):
            m.tube((t, a, alto(a) + k), (t, b, alto(b) + k), .06 if k == 1.30 else .025, "acero_claro", 6 if k == 1.30 else 4)
        for i in range(6):
            s = a + (b - a) * i / 5
            m.tube((t, s, alto(s) - .1), (t, s, alto(s) + 1.32), .05, "acero_claro", 6)
        s = -474.6                                                                     # support halfway up the staircase
        m.tube((t, s, -1.2), (t, s, alto(s) - .25), .09, "acero_claro", 8)
    m.tube((t0, -474.6, alto(-474.6) - .36), (t1, -474.6, alto(-474.6) - .36), .08, "acero_claro", 6)
    m.box(t0 - .25, t1 + .25, pie - 1.3, pie + .05, pc.FOUNDATION, .05, "concrete", "concrete_light")
    return m


def build(ap, b):
    n = b["name"]
    a, d = Mesh("Puente_terminal", n), Mesh("Puente_avenida", n)
    t0, t1 = 171.9, T_CRUCE[0]
    sale = lambda t: PISO_T + (PISO_X - PISO_T) * min(1, max(0, (t - t0) / (t1 - t0)))
    cruza = lambda t: PISO_X
    sube = lambda t: PISO_X + (PISO_C - PISO_X) * max(0.0, t - T_CRUCE[1]) / (249.0 - T_CRUCE[1])
    tramo(a, -466.5, 4.6, t0, t1 - .05, sale, contra=(None, 189.2))
    tramo(a, 189.2, 4.4, S_GRADAS, -456.3, cruza, abierto=[(-468.9, -464.1, 1), (-461.1, -456.4, -1)], cruzado=True, balcon=(False, True))
    tramo(d, -458.8, 4.3, T_CRUCE[1] + .05, 248.6, sube, contra=(189.2, None))
    # the staircase end is closed only up to where the steps begin
    for h, q in ((-.12, .13), (.42, .025), (.64, .025), (.85, .025), (1.06, .025), (1.30, .085)):
        a.tube((T_CRUCE[0], S_GRADAS, PISO_X + h), (188.95, S_GRADAS, PISO_X + h), q, "acero_claro", 6)
    a.tube((188.95, S_GRADAS, PISO_X - .1), (188.95, S_GRADAS, PISO_X + 1.32), .07, "acero_claro", 6)
    # arrival at the terminal: threshold level with the second floor, over the canopy
    a.box(169.60, 171.95, -468.85, -464.15, 4.05, PISO_T, "gris_columna", "concrete_light")
    for s in (-468.8, -464.2):
        for z in (.42, .85, 1.30):
            a.tube((169.75, s, PISO_T + z), (171.95, s, PISO_T + z), .03 if z < 1.3 else .06, "acero_claro", 5)
        a.tube((169.75, s, PISO_T - .05), (169.75, s, PISO_T + 1.32), .05, "acero_claro", 6)
    # supports: two in the planter at the sidewalk edge, one on the avenue fence line and one on the shopping center sidewalk
    a.box(188.75, 190.65, -470.4, -458.3, pc.FOUNDATION, .20, "concrete", "concrete_light")
    a.box(188.90, 190.50, -470.25, -458.45, .1, .24, "soil")
    for s in (-468.0, -460.2):
        pata(a, 189.65, s, PISO_X - .22, 0, 1.3, None)
    pata(d, 208.2, -458.8, sube(208.2) - .22, 0, 1.0, (1.35, 1.7))
    pata(d, 231.5, -458.8, sube(231.5) - .22, 0, 1.0, (1.5, 1.7))
    g = gradas(n)
    # lamps and signs
    for i in range(4):                                                                 # each lamp hangs from an arch
        x = t0 + 15.05 / 8 * (1 + 2 * i)
        a.box(x - .65, x + .65, -466.6, -466.4, sale(x) + 4.38, sale(x) + 4.53, "lamp_warm")
    for i in range(3):
        x = -470.9 + 14.6 / 7 * (1 + 2 * i)
        a.box(189.1, 189.3, x - .65, x + .65, PISO_X + 4.38, PISO_X + 4.53, "lamp_warm")
    for i in range(14):
        x = 191.45 + 57.15 / 29 * (1 + 2 * i)
        d.box(x - .65, x + .65, -458.9, -458.7, sube(x) + 4.38, sube(x) + 4.53, "lamp_warm")
    for f, x in ((c.sur(d, -456.4), -217.5), (c.norte(d, -461.2), 217.5)):              # maximum height 4.70, seen in 2025
        z = sube(217.5) - .18
        f.box(x - 1.7, x + 1.7, -.22, .06, z - .32, z + .32, "white")
        f.text("Altura", .26, x, z + .13, "tinta_gris", .068)
        f.text("máxima", .26, x, z - .15, "tinta_gris", .068)
        for k in (-1.3, 1.3):
            f.tube((x + k, .05, z), (x + k, .068, z), .27, "logo_rojo", 18)
            f.tube((x + k, .06, z), (x + k, .074, z), .20, "ink_white", 16)
            f.text("4.70", .15, x + k, z, "ink_black", .08)
    for m in (a, d, g):
        m.done(32)
