"""Hellenistic (Valens) computable definitions — distributions + zodiacal releasing.

Source: systems/western-hellenistic-valens/data.json (§4.1-§4.6).
Arithmetic only; interpretation per tradition. Loosing of the bond:
when a sign's allotment exceeds the 211-month cycle, excess continues
from the opposite sign (§4.4, Table 4.2 group 3).
"""
from __future__ import annotations

import json
from pathlib import Path

from .natal import SIGNS

DATA = Path(__file__).resolve().parent.parent / "systems" / "western-hellenistic-valens" / "data.json"
_D = json.loads(DATA.read_text(encoding="utf-8"))
_MINOR = _D["minor_periods"]
_ALLOT = _D["sign_allotments_zodiacal_releasing"]
RULER = {"Aries": "mars", "Taurus": "venus", "Gemini": "mercury", "Cancer": "moon",
         "Leo": "sun", "Virgo": "mercury", "Libra": "venus", "Scorpio": "mars",
         "Sagittarius": "jupiter", "Capricorn": "saturn", "Aquarius": "saturn",
         "Pisces": "jupiter"}


def distribution_days(planet: str) -> float:
    """17P/6 days (§4.3.1). Saturn 30 -> 85."""
    return 17.0 * _MINOR[planet] / 6.0


def _sequence_from(start_sign: str, total_months: int) -> list[tuple[str, int]]:
    """Sign/month allotments filling total_months, loosing bond at 211."""
    out: list[tuple[str, int]] = []
    idx = SIGNS.index(start_sign)
    remaining = total_months
    cycle_left = _ALLOT["cycle_months"]
    while remaining > 0:
        sign = SIGNS[idx % 12]
        months = min(_ALLOT[sign], remaining, cycle_left)
        if months > 0:
            out.append((sign, months))
            remaining -= months
            cycle_left -= months
        idx += 1
        if cycle_left == 0 and remaining > 0:
            # Loose the bond: jump to opposite of start sign (§4.4).
            idx = SIGNS.index(start_sign) + 6
            cycle_left = _ALLOT["cycle_months"]
    return out


def zodiacal_releasing(start_sign: str, age_years: float) -> dict:
    """L1 sign + L2 sign at age, releasing from a Lot's sign (§4.4)."""
    if start_sign not in SIGNS:
        raise ValueError(f"unknown sign {start_sign}")
    age_m = age_years * 12.0
    idx = SIGNS.index(start_sign)
    # L1: successive signs each allot their years, cycling zodiacally.
    l1_sign, l1_elapsed = start_sign, 0.0
    while True:
        span_m = _ALLOT[l1_sign] * 12
        if age_m < l1_elapsed + span_m:
            break
        l1_elapsed += span_m
        idx += 1
        l1_sign = SIGNS[idx % 12]
    sub = _sequence_from(l1_sign, _ALLOT[l1_sign] * 12)
    pos = age_m - l1_elapsed
    acc = 0
    l2_sign = sub[-1][0]
    for sign, months in sub:
        if pos < acc + months:
            l2_sign = sign
            break
        acc += months
    return {"l1_sign": l1_sign, "l1_ruler": RULER[l1_sign],
            "l2_sign": l2_sign, "l2_ruler": RULER[l2_sign],
            "l1_years": _ALLOT[l1_sign]}


def subperiods_of(sign: str) -> list[tuple[str, int]]:
    """Full L2 sequence for an L1 sign (Table 4.2 gate)."""
    return _sequence_from(sign, _ALLOT[sign] * 12)
