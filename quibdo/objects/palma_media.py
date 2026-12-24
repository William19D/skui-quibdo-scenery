"""6 m palm of the green area and the median (2024 and 2025 photos)."""
import importlib.util
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("uib_plantas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plantas.py"))
plantas = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plantas)


def build(ap):
    m = Mesh("palma_media", PROTOTYPE + "palma_media")
    plantas.palma(m, random.Random(8), 4.7, .13, 24, 2.2, ("hoja_palma", "hoja_clara", "hoja_palma"), .22, .58, 11)
    m.done()
