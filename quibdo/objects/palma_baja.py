"""Young 3 m palm of the garden in front of the lounges and of the planters (2024-09 and 2025-09 videos)."""
import importlib.util
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("uib_plantas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantas.py"))
plantas = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plantas)


def build(ap):
    m = Mesh("palma_baja", PROTOTYPE + "palma_baja")
    plantas.palma(m, random.Random(11), 1.9, .08, 14, 1.7, ("hoja_palma", "hoja_clara"), .08, .36, 10)
    m.done()
