"""Ptolemaic (Tetrabiblos) definitions — term variants, triplicities, Fortune.

Source: systems/greek-ptolemy/data.json (I.18-I.21, III.10).
Term variant is always explicit — Egyptian/Chaldaean/Ptolemaic are
never silently substituted (§3.3 discipline inherited from Zoller).
"""
from __future__ import annotations

import json
from pathlib import Path

from .natal import SIGNS

DATA = Path(__file__).resolve().parent.parent / "systems" / "greek-ptolemy" / "data.json"
_D = json.loads(DATA.read_text(encoding="utf-8"))
_TERMS = _D["terms"]
_TRIP = _D["triplicities_ptolemaic"]
VARIANTS = ("egyptian", "chaldaean_day", "chaldaean_night_editor", "ptolemaic")


def term_ruler(lon: float, variant: str = "egyptian") -> str:
    if variant not in VARIANTS:
        raise ValueError(f"variant must be one of {VARIANTS}")
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    deg = lon % 30.0
    acc = 0.0
    for planet, span in _TERMS[variant][sign]:
        acc += span
        if deg < acc:
            return planet
    return _TERMS[variant][sign][-1][0]


def term_totals(variant: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for rows in _TERMS[variant].values():
        for p, x in rows:
            out[p] = out.get(p, 0) + x
    return out


def triplicity_ruler(sign: str, sect: str) -> str:
    """Ptolemaic I.18: two rulers only (no participating)."""
    el = {"Aries": "fire", "Leo": "fire", "Sagittarius": "fire",
          "Taurus": "earth", "Virgo": "earth", "Capricorn": "earth",
          "Gemini": "air", "Libra": "air", "Aquarius": "air",
          "Cancer": "water", "Scorpio": "water", "Pisces": "water"}[sign]
    return _TRIP[el]["day" if sect == "diurnal" else "night"]


def part_of_fortune_ptolemy(asc: float, sun: float, moon: float) -> float:
    """III.10: day formula by night AND day (conflicts X8 — labelled)."""
    return (asc + (moon - sun)) % 360.0


def direction_interpolate(times_at_angles: tuple[float, float], temporal_hours_from_first: float) -> float:
    """III.10 interpolation: fraction of 6 temporal hours between angles.

    Worked example: MC 58, Occident 70, precedent 3h from MC -> 64.
    """
    a, b = times_at_angles
    frac = temporal_hours_from_first / 6.0
    return a + frac * (b - a)
