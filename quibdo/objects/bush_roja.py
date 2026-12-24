"""Red-leaved shrub next to the avenue fence (2025-09 video)."""
import importlib.util
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("uib_plantas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantas.py"))
plantas = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plantas)


def build(ap):
    m = Mesh("bush_roja", PROTOTYPE + "bush_roja")
    plantas.mata(m, random.Random(4), .85, 1.35, ("hoja_roja", "hoja_vino", "hoja_oscura"))
    m.done()
