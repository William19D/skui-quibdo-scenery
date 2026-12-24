"""Cream stop of the taxi bay with two bollards of the same color (2024-03 photo, 2025-12 video)."""
from aptkit import pieces as pc
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("tope_taxi", PROTOTYPE + "tope_taxi")
    f = pc.Frame(m, (0, 0), (-1, 0))                       # b toward the front (+y), a toward the left
    m.hexa([(-.12, -.85, -.05), (.12, -.85, -.05), (.12, .85, -.05), (-.12, .85, -.05)], [(-.07, -.80, .14), (.07, -.80, .14), (.07, .80, .14), (-.07, .80, .14)], "crema_vial", "crema_vial")
    for y in (-1.02, 1.02):
        m.tube((0, y, -.3), (0, y, .72), .055, "crema_vial", 10)
        m.tube((0, y, .72), (0, y, .76), .055, "crema_vial", 10, .02)
    m.done()
