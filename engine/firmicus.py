"""Firmicus (Matheseos) — terms + decans variants.

Source: systems/latin-firmicus/data.json (Matheseos 2.4, 2.6).
Terms: Egyptian with 3 sign variants (X13). Decans: Chaldean
sequence with Leo-3rd variant (X14). Variants explicit, never merged.
"""
from __future__ import annotations

import json
from pathlib import Path

from .natal import SIGNS

DATA = Path(__file__).resolve().parent.parent / "systems" / "latin-firmicus" / "data.json"
_D = json.loads(DATA.read_text(encoding="utf-8"))


def term_ruler(lon: float) -> str:
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    deg = lon % 30.0
    acc = 0.0
    for planet, span in _D["terms"][sign]:
        acc += span
        if deg < acc:
            return planet
    return _D["terms"][sign][-1][0]


def decan_ruler(lon: float) -> str:
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    return _D["decans"][sign][int((lon % 30.0) // 10.0)]
