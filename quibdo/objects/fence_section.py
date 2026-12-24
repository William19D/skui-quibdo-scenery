"""2.5 m section of the fence: 2.1 m gray chain-link mesh with a tube post and three barbed wires on an outward arm (+x).
2025-09 video of the avenue. The post is at the origin and the mesh runs toward +y."""
from aptkit.mesh import PROTOTYPE, Mesh

PASO, MONTA = 2.5, .07


def build(ap):
    m = Mesh("fence_section", PROTOTYPE + "fence_section")
    fin = PASO + MONTA
    m.tube((0, 0, -.6), (0, 0, 2.12), .03, "metal_grey", 6)
    m.tube((0, 0, 2.10), (.28, 0, 2.44), .022, "metal_grey", 6)
    m.box(-.09, .09, 0, fin, -.5, .10, "concrete_old")
    m.double([(0, 0, .06), (0, fin, .06), (0, fin, 2.08), (0, 0, 2.08)], "chainlink")
    m.tube((0, 0, 2.08), (0, fin, 2.08), .018, "metal_grey", 5)
    for k in range(1, 4):
        a = (.09 * k, 2.10 + .108 * k)
        m.tube((a[0], 0, a[1]), (a[0], fin, a[1]), .004, "steel", 3)
    m.done()
