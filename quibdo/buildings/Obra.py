"""Four-story building under construction, with torn green netting, next to the cargo terminal (2024-09 take-off video with solved camera). The faces
toward the apron and toward the cargo side are visible; the other two are assumed."""
import random

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

T0, T1, S0, S1, PISO = 146.0, 160.0, -399.4, -376.6, 2.8


def build(ap, b):
    m = Mesh("Obra", b["name"])
    ejes_t, ejes_s = (T0 + .3, T0 + 4.8, T0 + 9.2, T1 - .3), [S0 + .3 + (S1 - S0 - .6) * i / 4 for i in range(5)]
    for k in range(4):
        z = PISO * k
        if not k:
            c.cimiento(m, T0 + .02, T1 - .02, S0 + .02, S1 - .02, -1.8, -.03)
        m.box(T0, T1, S0, S1, z - .22 if k else -.05, z + (.04 if k else .07), "rosado" if k else "concreto_crudo", "concrete_old")
        if k:                                                                                 # floor parapets
            m.box(T0 + .02, T0 + .16, S0 + .1, S1 - .1, z, z + 1.05, "rosado")
            m.box(T0 + .1, T1 - .1, S0 + .02, S0 + .16, z, z + 1.05, "rosado")
            m.box(T0 + .1, T1 - .1, S1 - .16, S1 - .02, z, z + 1.05, "rosado")
            m.box(T1 - .16, T1 - .02, S0 + .1, S1 - .1, z, z + 1.05, "rosado")
        m.box(T0 + 8.4, T0 + 8.6, S0 + .3, S1 - .3, z, z + PISO - .2, "concreto_crudo")         # inner wall: you cannot see through from side to side
    alto = lambda t: 11.45 + min(t - T0, T1 - t) * .16
    for t in ejes_t:
        for s in ejes_s:
            m.box(t - .2, t + .2, s - .2, s + .2, -1.8, alto(t) - .05, "concreto_crudo")
    r = random.Random(3)

    def pano(f, a0, a1, bajos, z1=11.55):
        """Hanging netting: `bajos` gives the height of the lower edge at evenly spread points; where it is high, the netting is torn."""
        n = max(4, round((a1 - a0) / 1.15))
        q = [(a0 + (a1 - a0) * i / n) for i in range(n + 1)]
        w = [i / n * (len(bajos) - 1) for i in range(n + 1)]
        bajo = [bajos[int(x)] + (bajos[min(int(x) + 1, len(bajos) - 1)] - bajos[int(x)]) * (x - int(x)) + r.uniform(-.25, .25) for x in w]
        b0, b1 = [r.uniform(.16, .5) for _ in q], [r.uniform(.12, .36) for _ in q]
        for i in range(n):
            zm = [(bajo[j] + z1) / 2 for j in (i, i + 1)]
            f.mesh.double([f.p(q[i], b0[i], bajo[i]), f.p(q[i + 1], b0[i + 1], bajo[i + 1]), f.p(q[i + 1], b1[i + 1], zm[1]), f.p(q[i], b1[i], zm[0])], "malla_obra")
            f.mesh.double([f.p(q[i], b1[i], zm[0]), f.p(q[i + 1], b1[i + 1], zm[1]), f.p(q[i + 1], .10, z1), f.p(q[i], .10, z1)], "malla_obra")
        f.box(a0, a1, -.02, .12, z1 - .1, z1 + .02, "metal_grey")

    pano(c.rampa(m, T0), -S1, -S0, [1.2, 8.8, 8.4, 3.6, 7.6, 2.0, 1.1, 1.0, 1.0, 1.2, 1.0, 1.1])
    pano(c.norte(m, S0), T0, T1, [1.0, 1.4, 1.0, 2.2, 1.5])
    pano(c.sur(m, S1), -T1, -T0, [6.5, 8.0, 5.0])
    g = c.libre(m)
    pc.roof_sheet(g, S0 - .7, S1 + .7, [(T0 - .7, alto(T0) - .02), ((T0 + T1) / 2, alto((T0 + T1) / 2)), (T1 + .7, alto(T1) - .02)], .12, "alero_blanco", ribs=False)
    # concrete terrace in front, on the embankment
    c.cimiento(m, 133.52, T0 + .1, -387.58, S1 - 1.02, -1.8, -.03)
    m.box(133.5, T0 + .1, -387.6, S1 - 1.0, -.05, .85, "concreto_crudo", "concrete_old")
    m.done()
