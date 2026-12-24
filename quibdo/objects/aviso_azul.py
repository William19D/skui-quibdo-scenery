"""Gray plaza sign for the passenger terminal, with a blue band at the foot and two legs (2025-12 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def aviso(ap, nombre, lineas, patas, flecha):
    m = Mesh(nombre, PROTOTYPE + nombre)
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    for a in (-.52, .52):
        f.box(a - .03, a + .03, -.03, .03, -.5, 1.05, patas)
    f.box(-.56, .56, -.045, .045, 1.05, 2.45, "tinta_gris")
    f.box(-.56, .56, -.047, .047, 1.00, 1.06, "azul_tablero")
    if patas == "azul_tablero":
        f.box(-.52, .52, -.02, .02, .55, .60, patas)
    for g in (f, f.at(0, 0, 0, 180)):
        for (texto, alto), z in zip(lineas, (2.05, 1.87, 1.72)):
            g.text(texto, alto, -.03, z, "ink_white", .049)
        if flecha == "arriba":
            g.box(-.43, -.41, .04, .052, 2.20, 2.36, "ink_white")
            g.box(-.47, -.37, .04, .052, 2.32, 2.345, "ink_white")
        else:
            g.box(-.49, -.33, .04, .052, 2.27, 2.295, "ink_white")
            g.box(-.48, -.455, .04, .052, 2.23, 2.335, "ink_white")
    m.done()


def build(ap):
    aviso(ap, "aviso_azul", (("Terminal", .15), ("de pasajeros", .13), ("Passengers terminal", .065)), "black", "izquierda")
