"""Morinus determination hierarchy — house judgment ranking.

Source: Morinus MD S2.5/S2.3: physical house position first,
rulership second, aspects third (default, not absolute —
MOR-ASP-003 qualification preserved as flag).
"""
from __future__ import annotations

from . import longevity as lon
from . import medieval as med

OUTCOMES = ["realize", "prevent", "destroy", "cause_happiness_or_unhappiness"]


def determiners_for_house(chart: dict, house: int, sect: str) -> dict:
    bodies = chart["bodies"]
    cusps = chart["house_cusps_lon"]
    cusp_lon = cusps[house - 1]
    in_house = [p for p, b in bodies.items() if lon.house_of(b["lon"], cusps) == house]
    ruler = med._SIGN[med.sign_name(cusp_lon)]["ruler"]
    aspecting = [p for p in lon._lord_aspects(cusp_lon, bodies, sect)
                 if p not in in_house and p != ruler]
    ranked = ([{"planet": p, "rank": 1, "channel": "house_position"} for p in in_house]
              + [{"planet": ruler, "rank": 2, "channel": "rulership"}]
              + [{"planet": p, "rank": 3, "channel": "aspect"} for p in aspecting])
    return {"house": house, "cusp_lon": cusp_lon, "determiners": ranked,
            "hierarchy": "position > rulership > aspects (default; MOR-ASP-003 may override)",
            "outcomes": OUTCOMES}
