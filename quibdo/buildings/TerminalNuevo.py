"""New terminal (two floors, 2013-2017). Measured with solved cameras: video from the shopping center (2024-09), 2017 photo and take-off (2024-09).

Vault t 141..171, s -476..-442; apron eave z 8.5, ridge z 11, town-side eave z 7.4. Upper floor slab z 4.2-4.45."""
from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c

T0, T1, S0, S1 = 142.6, 169.6, -475.6, -443.2
PERFIL = c.curva([(141.0, 8.35), (156.0, 10.85), (171.0, 7.4)], 14)
PISO, LOSA0, LOSA1 = .06, 4.18, 4.45
EJES_C = (-453.3, -458.6, -463.9, -469.2, -474.5)          # columns of the town-side facade: one bay is three glass panes
EJES_R = (-449.9, -455.6, -460.5, -465.5)                  # high apron window wall
TINTE = "vidrio"
PUERTA_PUENTE = (-468.07, -465.03)                         # second floor door to the pedestrian bridge (photo from inside, UIB airport)
GRADA_T, GRADA_S = (161.1, 166.4), -473.3                  # opening of the interior staircase, against the northwest wall (assumed: no photo shows it)
REPISA = 4.68                                              # top face of the roof at the foot of the window wall (corner at t 141.2, s -449.95)
TV = 143.5                                                 # apron window wall, set back from the wall (cameras solved in the 2026-05 and 2026-06 videos)


def bajo_techo(t):
    return c.alto(PERFIL, t) - .10


def build(ap, b):
    n = b["name"]
    muros, techo, dentro, muebles = Mesh("TNuevo_muros", n), Mesh("TNuevo_techo", n), Mesh("TNuevo_interior", n), Mesh("TNuevo_muebles", n)

    # ---- roof
    c.cubierta(techo, PERFIL, S0 - .4, S1 + 1.2)
    for s in (-460.5, -444.3):
        c.cono_cubierta(techo, PERFIL, 156.6, s)
    c.testero(techo, PERFIL, S1 + .45, S1 + 1.25)
    c.testero(techo, PERFIL, S0 - .55, S0 + .35)
    zc = c.alero(techo, PERFIL, 1, S0 - .36, S1 + 1.16, T1, blanco=.42, gris=.62, meter=.38,
                 hueco=(PUERTA_PUENTE[0] - .06, PUERTA_PUENTE[1] + .06))             # with the gray band the bridge door ended up 1.75 m high
    zr = c.alero(techo, PERFIL, -1, S0 - .36, S1 + 1.16, T0, blanco=.42, gris=.55, meter=.4)

    # ---- town-side facade
    f = c.ciudad(muros, T1)
    pc.wall(f, S0, EJES_C[-1], pc.FOUNDATION, zc + .05, "crema", inside="interior_crema")
    puertas = [(-461.9, -460.1), (-468.2, -466.4)]
    for a0, a1 in zip(EJES_C[::-1], EJES_C[::-1][1:]):
        d = [(p + 0, q + 0, 2.55) for p, q in puertas if a0 < p < a1]
        pasos = [a0 + .13] + [x for p, q, _ in d for x in (p, q)] + [a1 - .13]
        for x0, x1 in zip(pasos, pasos[1:]):                                     # ground floor
            es = [(x0, x1, 2.55)] if d and abs(x0 - d[0][0]) < .01 else []
            pc.curtain_wall(f, x0, x1, 0, 4.16, 1.8, levels=(2.62, 3.5), glass=TINTE, frame="gris_columna", doors=es, depth=.06, plinth="gris_muro")
            for p, q, h in es:
                pc.door(f.at(0, 0, PISO), p + .03, q - .03, h - PISO, 2, "gris_columna", glass="vidrio", depth=.02)
        if a0 < PUERTA_PUENTE[0] < a1:                                          # the bay where the bridge arrives: open sliding door
            q0, q1 = PUERTA_PUENTE
            alto = zc + .55                                                      # just below the white edge: 2.33 m clear
            for x0, x1 in ((a0 + .13, q0), (q1, a1 - .13)):
                pc.curtain_wall(f, x0, x1, LOSA1 - .05, zc + .04, 1.0, levels=(5.5,), glass=TINTE, frame="alero_blanco", depth=.05)
            f.box(q0 - .06, q1 + .06, -.20, .10, alto, alto + .16, "gris_columna")
            for x in (q0 - .06, q1):                                             # jambs, up to the lintel
                f.box(x, x + .06, -.20, .10, LOSA1, alto + .16, "gris_columna")
            for x0, x1 in ((q0 - .92, q0 + .06), (q1 - .06, q1 + .92)):          # the two leaves, slid to the sides
                f.panel(x0 + .05, x1 - .05, LOSA1 + .08, alto - .06, -.13, "vidrio")
                for x in (x0, x1 - .05):
                    f.box(x, x + .05, -.155, -.105, LOSA1 + .01, alto - .02, "gris_columna")
                for z in (LOSA1 + .01, alto - .08):
                    f.box(x0 + .05, x1 - .05, -.15, -.11, z, z + .07, "gris_columna")
        else:
            pc.curtain_wall(f, a0 + .13, a1 - .13, LOSA1 - .05, zc + .04, 1.75, levels=(5.5,), glass=TINTE, frame="alero_blanco", depth=.05)
        f.box(a0, a1, -.16, .06, 4.12, LOSA1, "gris_columna")
    for a in EJES_C:
        f.box(a - .14, a + .14, -.20, .16, pc.FOUNDATION, zc + .05, "gris_columna")
    # signs over the doors and vinyl graphics
    for (p, q), t in zip(puertas, ("Entrada 4", "Entrada 3")):
        c.tablero(f, (p + q) / 2, 3.05, 2.5, .44, t, .24, b=.03)
    f.box(-465.6, -464.2, -.02, .075, 1.25, 2.45, "ink_white")                    # white and blue sign next to door 3
    for i in range(3):
        f.box(-465.5 + .46 * i, -465.28 + .46 * i, .070, .082, 1.33, 2.37, "logo_satena")
    # thin canopy from side to side, with the second floor railing
    f.box(S0 + .2, EJES_C[0] - .1, .04, 1.95, 4.20, 4.36, "acero_claro", "placa_gris")
    f.box(S0 + .2, EJES_C[0] - .1, 1.90, 2.02, 4.14, 4.42, "alero_blanco")
    for a in EJES_C:
        f.box(a - .06, a + .06, .1, 1.9, 4.04, 4.22, "gris_columna")
        for q in (-1.3, 1.3):
            if S0 + .6 < a + q < EJES_C[0] - .3:
                pc.downlight(f, a + q, 1.0, 4.196, .08, "lamp_warm")

    # ---- green and blue perforated box that wraps the corner
    p0, p1, fuera = EJES_C[0] + .1, S1 + .95, .72
    pc.wall(f, EJES_C[0], S1, pc.FOUNDATION, zc + .05, "gris_muro", inside="interior_crema")
    for z0, z1, mat, hoja, s in ((.12, 2.12, "panel_azul", "hoja_azul", 3), (2.16, 6.05, "panel_verde", "hoja_verde", 8)):
        c.perforado(f, p0, p1, z0, z1, fuera, mat, hoja, 1.2, 8, s)
        g = c.sur(muros, S1 + .95)
        c.perforado(g, -(T1 + fuera), -(T1 - 1.5), z0, z1, 0, mat, hoja, 1.1, 8, s + 1)
    f.box(p0, p1 - .04, 0, fuera - .04, pc.FOUNDATION, .13, "gris_muro")
    f.box(p0, p1 - .04, 0, fuera - .04, 6.02, 6.10, "gris_muro")
    f.box(p0 - .02, p0 + .06, 0, fuera, .1, 6.08, "gris_columna")
    f.box(S1 - .02, S1 + .90, -1.5, -.02, pc.FOUNDATION, .13, "gris_muro")
    f.box(S1 - .02, S1 + .92, -1.52, -1.44, .1, 6.08, "gris_columna")
    f.box(p0, p0 + 1.0, fuera - .02, fuera + .012, 2.14, 6.05, "panel_azul")       # blue band to the left of the green box
    f.text("Aeropuerto", 1.0, -451.55, 5.1, "ink_white", fuera + .012, depth=.05, align="LEFT")
    f.text("El Caraño", 1.45, -451.6, 3.92, "ink_white", fuera + .012, depth=.05, align="LEFT")
    f.box(-451.5, -445.4, fuera, fuera + .05, 2.4, 2.95, "white")
    for a, w in ((-450.5, 1.25), (-448.9, .5), (-447.7, .85), (-446.2, .7)):       # logo strip: gray silhouettes, without copying the brands
        f.box(a - w / 2, a + w / 2, fuera + .05, fuera + .056, 2.63, 2.71, "tinta_gris")

    # ---- southeast end wall, next to the cargo terminal
    g = c.sur(muros, S1)
    v = (-166.4, -163.2, 2.95, 4.55)
    pc.wall(g, -T1, -T0, pc.FOUNDATION, 5.2, "crema", [v], inside="interior_crema")
    pc.window(g, v, 3, (.5,), "vidrio_oscuro", "acero_claro")
    c.hastial(muros, PERFIL, S1 - .22, S1, 5.2, "crema", t0=T0, t1=T1)
    g.tube((-159.9, .16, .05), (-159.9, .16, 7.4), .085, "rojo_senal", 10)       # red fire main riser
    for z in (1.2, 3.6, 6.0):
        g.box(-160.02, -159.78, -.01, .18, z, z + .05, "metal_dark")
    # ---- northwest end wall
    g = c.norte(muros, S0)
    pc.wall(g, T0, T1, pc.FOUNDATION, 5.2, "crema", inside="interior_crema")
    c.hastial(muros, PERFIL, S0, S0 + .22, 5.2, "crema", t0=T0, t1=T1)

    # ---- apron facade: second floor with window wall and ledge, ground floor open to the baggage yard
    r = c.rampa(muros, T0)
    e0, e1 = -EJES_R[0], -EJES_R[-1]
    pc.wall(r, -S1, e0, pc.FOUNDATION, zr + .05, "gris_muro", [(445.4, 446.5, 0, 2.2)], inside="interior_crema")
    pc.door(r, 445.4, 446.5, 2.2, 1, "metal_grey")
    pc.wall(r, e1 + 4.6, -S0, pc.FOUNDATION, zr + .05, "gris_muro", inside="interior_crema")
    pc.wall(r, e1, e1 + 4.6, 3.55, zr + .05, "crema_gris", inside="interior_crema")
    pc.wall(r, e0, e1, 3.55, LOSA1 + .02, "gris_muro", inside="interior_crema")
    r.box(448.6, e0 - .02, 0, .03, 4.7, zr - .1, "crema")                          # cream panels on both sides of the window wall
    r.box(e1 + .02, e1 + 4.4, 0, .03, 4.7, zr - .1, "crema")
    # window wall set back almost a meter: it leaves a flat roof at the foot of the glass, with the tips of the round posts that carry it
    v = c.rampa(muros, TV)
    dz = T0 - TV
    for a0, a1 in zip(EJES_R, EJES_R[1:]):                                          # full panes from axis to axis: no mullion is visible from inside
        pc.curtain_wall(v, -a0 + .02, -a1 - .02, REPISA + .02, zr + .04, 6.0, levels=(), glass=TINTE, frame="gris_columna", depth=.07)
    v.box(e0, e1, -.16, .02, 3.92, REPISA + .04, "gris_muro")
    for a0, a1, dentro_ in ((e0 - .22, e0, 1), (e1, e1 + .22, -1)):                # jambs of the recess
        r.box(a0, a1, dz - .02, -.01, 3.9, zr + .05, "crema")
    r.box(e0 - .1, e1 + .1, dz - .02, -.02, zr - .02, zr + .10, "alero_blanco")    # ceiling of the recess
    r.box(e0, e1, -.20, 0, 3.55, REPISA - .13, "gris_muro")                                # edge beam
    r.box(e0 - .05, e1 + 2.4, -.01, 1.38, REPISA - .14, REPISA, "gris_muro", "placa_gris")
    r.box(e0, e1, dz + .01, 0, REPISA - .14, REPISA, "gris_muro", "placa_gris")
    r.box(e0 - .07, e1 + 2.42, 1.36, 1.41, REPISA - .16, REPISA + .02, "alero_blanco")
    for i in range(7):                                                             # cover strips over the sheet joints and rubber patches
        a = 452.2 + 2.4 * i
        fondo = dz + .08 if e0 + .2 < a < e1 - .2 else .02
        r.box(a - .07, a + .07, fondo, 1.34, REPISA - .01, REPISA + .015, "acero_claro")
        for b0 in (1.05, .55):
            r.box(a - .20, a + .20, b0, b0 + .16, REPISA - .01, REPISA + .008, "rubber") if (i + int(b0 * 10)) % 3 else None
    for a in (452.3, 455.9, 459.5, 463.1):
        r.tube((a, -.55, pc.FOUNDATION), (a, -.55, 5.60), .15, "gris_columna", 14)
    for a in [-x for x in EJES_R] + [e1 + 4.6]:
        if a in (-EJES_R[1], -EJES_R[2]):
            v.box(a - .10, a + .10, -.30, -.09, REPISA - .5, zr + .05, "gris_columna")
        else:
            r.box(a - .16, a + .16, -.32, .10, pc.FOUNDATION, zr + .05, "gris_columna")
    for a in (447.2, 468.0, 474.0):
        pc.flood_light(r, a, zr - .25, reach=.2)
    # baggage yard: back wall, ceiling, roller shutters
    c.rampa(muros, 149.2).box(e0 - .2, e1 + 4.8, -.2, 0, pc.FOUNDATION, 4.2, "crema_gris")
    p = c.rampa(muros, 149.2)
    for a in (452.6, 458.0, 463.4):
        p.box(a, a + 3.0, 0, .05, 0, 2.75, "shutter")
        p.box(a - .1, a + 3.1, 0, .16, 2.75, 3.05, "metal_grey")
    for a in (454.1, 459.5, 464.9, 468.6):
        pc.strip_light(r, a, -3.2, 4.175, 1.4)
    for s in (S1, S0):                                                           # side partitions of the yard
        pass
    c.norte(muros, -470.1).box(T0 + .02, 149.2, -.2, 0, pc.FOUNDATION, 4.2, "gris_muro")
    c.sur(muros, -450.7).box(-149.2, -T0 - .02, -.2, 0, pc.FOUNDATION, 4.2, "gris_muro")

    # ---- slabs and floors
    dentro.box(149.0, T1 - .12, S0 + .2, S1 - .2, -.3, PISO, "concrete", "piso_blanco")
    dentro.box(T0 + .02, 149.0, S0 + .2, S1 - .2, -.3, PISO - .01, "concrete", "concrete_light")
    for t0, t1, s0 in ((TV + .1, GRADA_T[0], S0 + .2), (GRADA_T[0], GRADA_T[1], GRADA_S), (GRADA_T[1], T1 - .12, S0 + .2)):
        dentro.box(t0, t1, s0, S1 - .2, LOSA0, LOSA1, "cielo", "piso_beige")
    e = c.ciudad(dentro, GRADA_T[0])
    fin = pc.stairs(e, S0 + .24, GRADA_S - .12, 0, PISO, LOSA1, .28, "concrete", "piso_beige")
    pc.railing(c.ciudad(muebles, GRADA_T[0]), [(GRADA_S - .16, .05, LOSA1), (GRADA_S - .16, fin - .1, PISO)], 0, .95, "steel", 1.2, (.45,))
    pc.railing(c.libre(muebles, LOSA1), [(GRADA_S + .06, GRADA_T[0] + .05), (GRADA_S + .06, GRADA_T[1] + .06), (S0 + .3, GRADA_T[1] + .06)], 0, 1.02, "steel", 1.6, (.45,))
    for s0, s1 in ((S0 + .2, -e1 - .02), (-e0 + .02, S1 - .2)):
        dentro.box(T0 + .1, TV + .1, s0, s1, LOSA0, LOSA1, "cielo", "piso_beige")
    for s in (-471.0, -462.0, -453.0):                                            # brown floor bands
        dentro.box(TV + .3, T1 - .4, s - .6, s + .6, LOSA1 - .02, LOSA1 + .006, "piso_pardo")
    # white ceiling of the second floor, under the vault
    cielo = [(t, z - .55) for t, z in c.tramo(PERFIL, TV + .1, T1 - 1.4)]
    pc.roof_sheet(c.libre(dentro), S0 + .25, S1 - .25, cielo, .05, "cielo", "cielo", "cielo", ribs=False)

    # ---- second floor: tree columns, tables, counter along the glass, shops with roller shutters
    g = c.libre(muebles, LOSA1)
    for s in (-470.4, -463.9, -457.0, -450.4):
        for t in (147.5, 156.0, 164.0):
            z = bajo_techo(t) - .52 - LOSA1
            g.box(s - .13, s + .13, t - .13, t + .13, -.02, z + .02, "gris_columna")
            for ds, dt in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                zz = c.alto(cielo, t + dt * 1.1) - LOSA1 - .06
                g.tube((s, t, z - 1.25), (s + ds * 1.1, t + dt * 1.1, zz + .03), .055, "gris_columna", 6)
    k = 0
    for s in (-472.6, -467.2, -460.4, -453.8, -447.4):
        for t in (146.4, 150.2, 153.2, 159.4, 162.2):
            k += 1
            if k % 6 == 0 or (s < -472 and 161 < t < 167):
                continue
            g.tube((s, t, 0), (s, t, .04), .24, "black", 10)
            g.tube((s, t, .03), (s, t, .72), .035, "steel", 6)
            g.box(s - .38, s + .38, t - .38, t + .38, .72, .75, "black")
            for ds, dt in ((.72, 0), (-.72, 0), (0, .72), (0, -.72)):
                x, y = s + ds, t + dt
                g.box(x - .2, x + .2, y - .2, y + .2, .42, .46, "black")
                g.box(x - (.2 if not ds else .02) + (.18 if ds > 0 else -.18 if ds < 0 else 0),
                      x + (.2 if not ds else .02) + (.18 if ds > 0 else -.18 if ds < 0 else 0),
                      y - (.2 if not dt else .02) + (.18 if dt > 0 else -.18 if dt < 0 else 0),
                      y + (.2 if not dt else .02) + (.18 if dt > 0 else -.18 if dt < 0 else 0), .44, .86, "black")
                for q in (-.17, .17):
                    g.tube((x + q, y + q, 0), (x + q, y + q, .43), .012, "steel", 4)
    q = c.rampa(muebles, TV, LOSA1)
    pc.railing(q, [(e0 + .3, -.55), (e1 - .3, -.55)], 0, 1.02, "steel", 1.6, (.45,))
    q = c.ciudad(muebles, T1, LOSA1)
    for x0, x1 in ((EJES_C[-1] + .3, PUERTA_PUENTE[0] - .95), (PUERTA_PUENTE[1] + .95, EJES_C[0] - .3)):    # opens in front of the bridge door
        pc.railing(q, [(x0, 0), (x0, -.45), (x1, -.45), (x1, 0)], 0, 1.02, "steel", 1.75, (.45,))
    for s, w in ((S0 + .24, c.sur), (S1 - .24, c.norte)):
        h = w(muebles, s, LOSA1)
        sg = -1 if w is c.sur else 1
        for t in (147.0, 152.2, 157.4, 162.6):
            if w is c.sur and t > 160:                                          # the staircase comes up here
                continue
            a = sg * t
            h.box(a - 1.9, a + 1.9, 0, .10, 0, 2.6, "metal_dark")
            h.box(a - 2.1, a + 2.1, 0, .30, 2.6, 3.05, "gris_columna")
    for s in (-472.5, -466.5, -460.0, -453.5, -447.0):
        for t in (146.0, 152.0, 160.0, 166.0):
            pc.downlight(g, s, t, c.alto(cielo, t) - LOSA1 - .055, .11, "lamp_vestibulo")

    # ---- ground floor: lobby, "Llegadas" (arrivals) partition, signs and chairs
    d = c.ciudad(muebles, 160.5, PISO)
    pc.curtain_wall(d, -474.8, -453.6, 0, 3.0, 2.12, levels=(2.3,), glass="glass", frame="gris_columna", depth=.05, plinth="gris_columna")
    d.box(-474.8, S1 - .3, -.10, .10, 3.0, 4.14, "crema")
    d.box(-453.6, S1 - .3, -.10, .10, 0, 3.0, "crema")
    for a in (-470.6, -462.1):
        c.tablero(d, a, 3.42, 2.3, .52, "Llegadas", .27, b=.10, segundo="Arrivals")
    for s in EJES_C[1:-1]:
        pc.column(muebles, 165.0, s, LOSA0 + .02, .34, "gris_columna", 14, base=0)
    h = c.ciudad(muebles, 163.4, PISO)
    for a in (-468.6, -457.6):
        pc.seats(h, a, 0, 5, "azul_silla", True)
    for a in (-473.0, -469.0, -465.0, -461.0, -457.0):
        for t in (152.0, 156.5, 163.0, 167.4):
            if a == -473.0 and t > 160:
                continue
            c.libre(muebles).box(a - .6, a + .6, t - .16, t + .16, LOSA0 - .03, LOSA0 + .01, "lamp_vestibulo")
    e = c.rampa(muebles, 160.3, PISO)                                             # baggage belt on the other side of the partition
    e.box(456.5, 470.5, 4.2, 5.6, 0, .34, "steel")
    e.box(456.6, 470.4, 4.3, 5.5, .34, .38, "rubber")
    for a in (459.0, 466.0):
        pc.screen(d, -a, 2.9, 1.3, .7, b=.11)
    # yellow kiosk next to the perforated box
    k = c.ciudad(muebles, 168.0, PISO)
    k.box(-456.4, -453.9, -.5, .3, 0, 1.0, "yellow", "white")
    k.box(-456.4, -453.9, -1.6, -1.45, 0, 2.6, "azul_tablero")

    for m in (muros, techo, dentro, muebles):
        m.done(32)
