"""Neighboring houses. The footprint and number of floors come from OpenStreetMap (ODbL) and the roof color was read from the satellite image; the facades,
doors and windows are generic for the neighborhood: colored plaster, exposed block, zinc and concrete slabs. One city block per object."""
import json
import math
import os
import random

from aptkit import geom, pieces as pc
from aptkit.mesh import Mesh

HONDO, PISO = -2.4, 2.85
MUROS = ("casa_blanca", "casa_crema", "casa_crema", "casa_verde", "casa_azul", "casa_rosada", "casa_naranja", "casa_bloque", "casa_bloque", "casa_ladrillo", "casa_madera")
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "casas.json"), encoding="utf-8") as _f:
    MANZANAS = {b["nombre"]: b for b in json.load(_f)}


def techo_de(rgb, r):
    """Roof material from the color that was read; with no reading, by what is most common in the neighborhood."""
    if not rgb:
        return r.choice(("zinc_claro", "zinc_claro", "zinc_viejo", "zinc_oxidado", "zinc_oxidado", "zinc_rojo"))
    a, g, b = rgb
    claro = (a + g + b) / 3
    if b > a + 28 and b > g + 14:
        return "techo_azul"
    if a > g + 9:
        return "zinc_rojo" if a > g + 26 else "zinc_oxidado"
    return "zinc_claro" if claro > 150 else "zinc_viejo" if claro > 88 else "zinc_oxidado"


def rectangulo(o):
    """Minimum-area rectangle covering the footprint: (center, long axis, half length, half width)."""
    mejor = None
    for p, q in zip(o, o[1:] + o[:1]):
        k = math.dist(p, q)
        if k < .5:
            continue
        u = ((q[0] - p[0]) / k, (q[1] - p[1]) / k)
        a = [x * u[0] + y * u[1] for x, y in o]
        b = [-x * u[1] + y * u[0] for x, y in o]
        la, lb = max(a) - min(a), max(b) - min(b)
        if mejor is None or la * lb < mejor[0]:
            ca, cb = (max(a) + min(a)) / 2, (max(b) + min(b)) / 2
            c = (ca * u[0] - cb * u[1], ca * u[1] + cb * u[0])
            mejor = (la * lb, c, u, la / 2, lb / 2)
    area, c, u, la, lb = mejor
    return (c, u, la, lb, area) if la >= lb else (c, (-u[1], u[0]), lb, la, area)


def fachada(f, largo, alto, pisos, muro, r, libre, puerta):
    """Wall of one side with framed glass windows; libre(a) tells whether no other house is attached there."""
    marco = r.choice(("white", "wood", "dark_grey", "metal_grey"))
    for k in range(pisos):
        z = .12 + k * PISO
        n = int((largo - .8) / 2.6)
        for i in range(n):
            a = .4 + (largo - .8) * (i + .5) / n
            if not libre(a):
                continue
            if puerta and k == 0 and i == n // 2:
                ancho = min(1.0, largo / 3)
                f.box(a - ancho / 2 - .08, a + ancho / 2 + .08, -.05, .05, z - .3, z + 2.13, marco)
                f.box(a - ancho / 2, a + ancho / 2, -.04, .07, z - .28, z + 2.05, r.choice(("wood", "metal_grey", "casa_puerta")))
                f.box(a - ancho / 2 - .3, a + ancho / 2 + .3, -.05, .75, HONDO, z - .02, "concrete")
                if r.random() < .6:
                    f.box(a - ancho / 2 - .5, a + ancho / 2 + .5, -.05, .95, z + 2.3, z + 2.38, r.choice(("zinc_viejo", "zinc_claro", "concrete_light")))
            elif r.random() < .8:
                w = r.choice((.9, 1.1, 1.35))
                w = min(w, (largo - .8) / n - .35)
                f.box(a - w / 2 - .07, a + w / 2 + .07, -.05, .045, z + .88, z + 2.12, marco)
                f.box(a - w / 2, a + w / 2, -.04, .060, z + .95, z + 2.05, "glass_black")
                f.box(a - .02, a + .02, -.03, .075, z + .94, z + 2.06, marco)
                f.box(a - w / 2 - .12, a + w / 2 + .12, -.05, .10, z + .80, z + .89, "concrete_light")


def casa(m, h, origen, vecinas, r):
    c = h["c"]
    o = [(c[0] + x, c[1] + y) for x, y in h["g"]]
    o = geom.ccw(o)
    try:
        q = geom.offset(o, .03 + r.random() * .03, True)
        o = q if len(q) == len(o) else o
    except Exception:                                                                        # footprints with almost straight corners: left as they are
        pass
    pisos = min(max(h["n"], 1), 5)
    muro = r.choice(MUROS if pisos < 3 else MUROS[:9])
    alto = .12 + pisos * PISO + h.get("dz", 0)                                                # dz: eaves of two adjoining houses, not in the same plane
    zocalo = .12 + r.random() * .22
    m.prism(o, zocalo - .02, alto, muro, "concrete_old")
    base = geom.offset(o, -.02, True)
    m.prism(base, -.05, zocalo, "concrete", "concrete")
    m.prism(base, HONDO, -.03, "cimiento", "cimiento")                                        # separate foundation: underground it uses no texture
    lados = list(zip(o, o[1:] + o[:1]))
    largo_max = max(math.dist(p, q) for p, q in lados)
    libres = []
    for p, q in lados:
        k = math.dist(p, q)
        f = pc.Frame(m, p, (q[0] - p[0], q[1] - p[1]), 0)
        libre = lambda a, f=f: not any(geom.inside(f.p(a, .9)[:2], v) for v in vecinas)
        libres.append((k > 2.2 and sum(libre(k * x) for x in (.25, .5, .75)) >= 2, k, f, libre))
    con_puerta = max((i for i, x in enumerate(libres) if x[0]), key=lambda i: -abs(libres[i][1] - 6.5), default=None)
    for i, (ok, k, f, libre) in enumerate(libres):
        if ok:
            fachada(f, k, alto, pisos, muro, r, libre, i == con_puerta)
    if pisos >= 2:                                                                           # exposed floor slab
        for j in range(1, pisos):
            z = .12 + j * PISO + h.get("dz", 0)
            m.prism(geom.offset(o, -.05, True), z - .14, z + .02, "concrete_light", "concrete_light")
    ctr, u, la, lb, area = rectangulo(o)
    lleno = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in lados)) / 2 / area
    techo = techo_de(h["rgb"], r)
    if pisos >= 3 and r.random() < .6 or lleno < .72:                                          # flat slab with parapet and water tank
        m.prism(geom.offset(o, -.25, True), alto - .08, alto + .16, "concrete_light", "concrete_old")
        for p, q in lados:
            f = pc.Frame(m, p, (q[0] - p[0], q[1] - p[1]), alto)
            f.box(.02, math.dist(p, q) - .02, -.16, -.02, -.07, .95, muro, "concrete_light")
        ctr = (sum(p[0] for p in o) / len(o), sum(p[1] for p in o) / len(o))
        if r.random() < .7 and geom.inside(ctr, geom.offset(o, .7, True)):
            m.box(ctr[0] - .72, ctr[0] + .72, ctr[1] - .72, ctr[1] + .72, alto - .12, alto + .30, "concrete_light")
            m.tube((*ctr, alto + .2), (*ctr, alto + 1.5), .62, r.choice(("tanque_azul", "black", "tanque_azul")), 12, .56)
        return
    f = pc.Frame(m, ctr, u, alto)
    v = .45 if pisos < 3 else .3
    if lb < 2.6 or r.random() < .35:                                                          # single slope
        caida = 2 * lb * .13
        signo = r.choice((-1, 1))
        zeta = lambda x: .14 + caida * (1 + signo * x / lb) / 2
        quiebres = [-lb, lb]
    else:                                                                                     # gable roof
        sube = lb * r.uniform(.24, .36)
        zeta = lambda x: .14 + sube * (1 - abs(x) / lb)
        quiebres = [-lb, 0, lb]
    perfil = [(x, zeta(x)) for x in [-lb - v] + quiebres[1:-1] + [lb + v]]
    dentro = [min(max(x, -lb + .03), lb - .03) for x in quiebres]
    cierre = [(dentro[0], -.05), (dentro[-1], -.05)] + [(x, zeta(x) - .035) for x in dentro[::-1]]     # the sheet goes 3 cm into the wall
    f.extrude(cierre, -la + .04, la - .04, muro)
    pc.roof_sheet(f, -la - .35, la + .35, perfil, .07, techo, "zinc_viejo", ribs=False)


def build(ap, b):
    z = MANZANAS[b["name"]]
    m = Mesh(b["name"], b["name"])
    plantas = {i: [(h["c"][0] + x, h["c"][1] + y) for x, y in h["g"]] for k in MANZANAS.values() for i, h in
               ((f"{k['nombre']}_{j}", h) for j, h in enumerate(k["casas"]))}
    for j, h in enumerate(z["casas"]):
        yo = f"{z['nombre']}_{j}"
        cerca = [p for i, p in plantas.items() if i != yo and math.dist(p[0], h["c"]) < 45]
        casa(m, h, z["origen"], cerca, random.Random("%.1f %.1f" % tuple(h["c"])))
    m.done()
