"""Gray cargo terminal sign, with blue legs and crossbar (2025-12 video)."""
import importlib.util
import os

_e = importlib.util.spec_from_file_location("aviso_azul_base", os.path.join(os.path.dirname(os.path.abspath(__file__)), "aviso_azul.py"))
_b = importlib.util.module_from_spec(_e)
_e.loader.exec_module(_b)


def build(ap):
    _b.aviso(ap, "aviso_carga", (("Terminal", .15), ("de carga", .13), ("Cargo terminal", .065)), "azul_tablero", "arriba")
