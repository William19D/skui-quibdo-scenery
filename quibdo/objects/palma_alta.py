"""Tall 11 m palm, like the ones next to the tower and the road (2017 and 2024-09 videos)."""
import importlib.util
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("uib_plantas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantas.py"))
plantas = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plantas)


def build(ap):
    m = Mesh("palma_alta", PROTOTYPE + "palma_alta")
    plantas.palma(m, random.Random(5), 9.4, .17, 34, 3.3, ("hoja_palma", "hoja_oscura", "hoja_palma"), .45, .70)
    m.done()
