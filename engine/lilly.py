"""Lilly (Christian Astrology) dignity scoring — essential + accidental.

Source: systems/western-renaissance-lilly/data.json (Book 1 ch.19,
Book 2 fortitudes table). Lilly follows Ptolemy: Ptolemaic
triplicities (Mars water day+night), Egyptian terms, Chaldean faces.
"""
from __future__ import annotations

from . import medieval as med
from . import ptolemy as pt
from .natal import SIGNS

POINTS = {"house": 5, "exaltation": 4, "triplicity": 3, "term": 2, "face": 1}
HOUSE_FORTITUDE = {10: 5, 1: 5, 7: 4, 4: 4, 11: 4, 2: 3, 5: 3, 9: 2, 3: 1}
HOUSE_DEBILITY = {12: 5, 8: 2, 6: 2}


def essential_dignity(planet: str, lon: float, sect: str) -> dict:
    sign = SIGNS[int((lon % 360.0) // 30.0)]
    info = med._SIGN[sign]
    got = {}
    if info["ruler"] == planet:
        got["house"] = POINTS["house"]
    if info["exaltation"] and info["exaltation"]["planet"] == planet:
        got["exaltation"] = POINTS["exaltation"]
    # Lilly/Ptolemy triplicity: sect ruler; Mars water day+night
    trip_ruler = pt.triplicity_ruler(sign, sect)
    if trip_ruler == planet or (planet == "mars" and sign in ("Cancer", "Scorpio", "Pisces")):
        got["triplicity"] = POINTS["triplicity"]
    if med.term_ruler(lon) == planet:
        got["term"] = POINTS["term"]
    if med.decan_ruler(lon) == planet:
        got["face"] = POINTS["face"]
    return {"total": sum(got.values()), "dignities": got}


def accidental_score(house: int, *, direct: bool = True, swift: bool = False,
                     oriental: bool = False, combust: bool = False,
                     peregrine: bool = False) -> dict:
    fort = HOUSE_FORTITUDE.get(house, 0)
    deb = HOUSE_DEBILITY.get(house, 0)
    if direct:
        fort += 4
    else:
        deb += 5  # retrograde
    if swift:
        fort += 2
    if oriental:
        fort += 2
    else:
        deb += 2  # occidental
    if not combust:
        fort += 5
    if peregrine:
        deb += 5
    return {"fortitudes": fort, "debilities": deb, "net": fort - deb}


def naibod_years(arc_degrees: float) -> float:
    """1 year = 59'08\" = 0.9855556 deg; years = arc / 0.9855556."""
    return arc_degrees / (59.0 / 60.0 + 8.0 / 3600.0)
