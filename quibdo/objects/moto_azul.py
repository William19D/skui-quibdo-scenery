"""Parked motorcycle, another color (2025-12 video)."""
import importlib.util
import os

_e = importlib.util.spec_from_file_location("moto_base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "moto.py"))
_b = importlib.util.module_from_spec(_e)
_e.loader.exec_module(_b)


def build(ap):
    _b.moto("moto_azul", "azul_mueble")
