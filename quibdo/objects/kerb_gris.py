"""1.5 m curb of the cargo parking lot: dark side and concrete top (2025-12 video). The origin is one end; it runs toward +y and the roadway is on +x."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("kerb_gris", PROTOTYPE + "kerb_gris")
    m.box(-.12, .06, 0, 1.52, -.3, .17, "concrete_old", "concrete_light")
    m.box(.055, .075, 0, 1.52, -.3, .165, "asfalto_kerb")
    m.done()
