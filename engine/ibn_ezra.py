"""Ibn Ezra — bounds variants + lunar mansions (8th-orb table).

Source: systems/hebrew-ibn-ezra/data.json (BoW ch.1-2, ch.9; S6.5).
Bounds variants: 'egyptian' and 'ptolemaic' as Ibn Ezra transmits
them — his Ptolemy differs from Robbins' Tetrabiblos in 6 signs
(X12); never substituted silently.
"""
from __future__ import annotations

import json
from pathlib import Path

from .natal import SIGNS

DATA = Path(__file__).resolve().parent.parent / "systems" / "hebrew-ibn-ezra" / "data.json"
_D = json.loads(DATA.read_text(encoding="utf-8"))
_BOUNDS = _D["bounds"]
_MANSIONS = _D["lunar_mansions"]


def bound_ruler(lon: float, variant: str = "egyptian") -> str:
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    deg = lon % 30.0
    acc = 0.0
    for planet, span in _BOUNDS[variant][sign]:
        acc += span
        if deg < acc:
            return planet
    return _BOUNDS[variant][sign][-1][0]


def mansion_of(lon: float) -> dict:
    """8th-orb mansion by sign + end-mark (S6.5 table)."""
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    deg = lon % 30.0
    for m in _MANSIONS:
        if m["sign"] == sign and deg < m["end_mark_deg_in_sign"]:
            return m
    return [m for m in _MANSIONS if m["sign"] == sign][-1]


def part_of_fortune(asc: float, sun: float, moon: float, sect: str) -> float:
    """BoW ch.9: sect-reversed (contra Ptolemy, X8)."""
    if sect == "diurnal":
        return (asc + (moon - sun)) % 360.0
    return (asc + (sun - moon)) % 360.0
