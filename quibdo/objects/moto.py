"""Parked light motorcycle (plaza motorcycle parking, 2024-03 photo)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def moto(nombre, color):
    m = Mesh(nombre, PROTOTYPE + nombre)
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    for y in (-.62, .62):
        m.tube((-.045, y, .30), (.045, y, .30), .30, "tyre", 16)
        m.tube((-.05, y, .30), (.05, y, .30), .17, "metal_grey", 10)
    m.pipe([(0, .62, .30), (0, .46, .78), (0, .36, 1.02)], .03, "metal_grey", 6)
    m.pipe([(-.34, .30, 1.04), (-.12, .38, 1.02), (.12, .38, 1.02), (.34, .30, 1.04)], .018, "metal_dark", 6)
    m.box(-.10, .10, -.10, .40, .62, .86, color)
    m.box(-.12, .12, -.70, -.05, .70, .80, "black")
    m.box(-.09, .09, -.88, -.50, .60, .71, color)
    m.box(-.13, .13, -.18, .22, .26, .60, "metal_dark")
    m.box(-.03, .03, -.64, .10, .32, .60, "metal_dark")
    m.tube((.11, -.12, .32), (.12, -.95, .40), .04, "metal_grey", 8)
    m.box(-.09, .09, .42, .56, .82, 1.00, color)
    m.tube((0, .55, .90), (0, .58, .90), .07, "light_grey", 10)
    m.tube((-.05, 0, .28), (-.24, 0, .0), .015, "metal_dark", 5)
    m.done()


def build(ap):
    moto("moto", "moto_color")
