"""Ramesey (Astrologia Restaurata) — Ptolemaic-variant dignity scoring.

Ramesey's table is 'according to Ptolomie': Ptolemaic terms,
Ptolemaic triplicities, Chaldean faces. Same 5/4/3/2/1 points.
"""
from __future__ import annotations

from . import medieval as med
from . import ptolemy as pt
from .natal import SIGNS

POINTS = {"house": 5, "exaltation": 4, "triplicity": 3, "term": 2, "face": 1}


def essential_dignity(planet: str, lon: float, sect: str) -> dict:
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    info = med._SIGN[sign]
    got = {}
    if info["ruler"] == planet:
        got["house"] = POINTS["house"]
    if info["exaltation"] and info["exaltation"]["planet"] == planet:
        got["exaltation"] = POINTS["exaltation"]
    if pt.triplicity_ruler(sign, sect) == planet or (
            planet == "mars" and sign in ("Cancer", "Scorpio", "Pisces")):
        got["triplicity"] = POINTS["triplicity"]
    if pt.term_ruler(lon, "ptolemaic") == planet:
        got["term"] = POINTS["term"]
    if med.decan_ruler(lon) == planet:
        got["face"] = POINTS["face"]
    return {"total": sum(got.values()), "dignities": got}
