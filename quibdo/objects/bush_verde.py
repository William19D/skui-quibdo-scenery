"""Green ornamental shrub, 1.2 m."""
import importlib.util
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("uib_plantas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantas.py"))
plantas = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plantas)


def build(ap):
    m = Mesh("bush_verde", PROTOTYPE + "bush_verde")
    plantas.mata(m, random.Random(3), .75, 1.2, ("hoja_oscura", "hoja_palma", "hoja_clara"))
    m.done()
