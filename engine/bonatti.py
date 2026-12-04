"""Bonatti hilaj/al-kadukhadah — variant of the Albohali procedure.

Source: HILAJ-0005..0031 (Bonatti MD section 2.6.7). Differences vs
Albohali (engine.longevity) are the point: Bonatti house fitness
(1/11/10 any gender; 7/8/9 masculine), Moon fit in 3rd, and TWO
alcochoden methods (A proximity, B fixed order) reported side by
side per HILAJ-0031 — never silently reconciled.
"""
from __future__ import annotations

from . import longevity as lon
from . import medieval as med


def _sun_fit(house: int, sign_gender: str) -> bool:
    if house in (1, 11, 10):
        return True
    if house in (7, 8, 9):
        return sign_gender == "masculine"
    return False


def find_hilaj_bonatti(chart: dict, sect: str, syzygy_lon: float,
                       fortune_lon: float, prenatal: str) -> dict:
    bodies = chart["bodies"]
    cusps = chart["house_cusps_lon"]
    asc = chart["ascendant"]["lon"]
    first, second = ("sun", "moon") if sect == "diurnal" else ("moon", "sun")
    order = [(first, bodies[first]["lon"]), (second, bodies[second]["lon"])]
    order.append(("ascendant", asc) if prenatal == "new" else ("fortune", fortune_lon))
    order.append(("fortune", fortune_lon) if prenatal == "new" else ("ascendant", asc))
    order.append(("syzygy", syzygy_lon))
    seen = []
    for name, l in order:
        if name in seen:
            continue
        seen.append(name)
        house = lon.house_of(l, cusps)
        gender = med._SIGN[med.sign_name(l)]["gender"]
        if name == "sun" and not _sun_fit(house, gender):
            continue
        if name == "moon" and not (lon.house_class(house) != "cadent" or house == 3):
            continue
        if name in ("ascendant", "fortune", "syzygy") and lon.house_class(house) == "cadent" and name != "ascendant":
            continue
        lords = lon._lord_aspects(l, bodies, sect)
        if lords or name == "ascendant":
            return {"hilaj": name, "lon": l, "house": house, "aspecting_lords": lords}
    return {"hilaj": None, "note": "hilaj useless — short life (HILAJ-0014)"}


def alcochoden_both(hilaj_lon: float, chart: dict, sect: str) -> dict:
    """Method A (proximity) and Method B (fixed order), HILAJ-0031."""
    bodies = chart["bodies"]
    lords = lon.dignity_lords(hilaj_lon, sect)
    aspecting = lon._lord_aspects(hilaj_lon, bodies, sect)
    # Method A: closest aspecting; tie -> most dignities
    a = None
    if aspecting:
        scored = sorted(aspecting, key=lambda p: (
            abs((bodies[p]["lon"] - hilaj_lon + 180.0) % 360.0 - 180.0),
            -med.dignity_of(p, hilaj_lon, sect)["total"]))
        a = scored[0]
    # Method B: bound, domicile, exaltation, triplicity, face
    b = None
    for group in ("term", "domicile", "exaltation", "triplicity", "decan"):
        for p in lords.get(group, []):
            if p in aspecting:
                b = p
                break
        if b:
            break
    return {"method_a_proximity": a, "method_b_fixed_order": b,
            "agree": a == b, "discrepancy": "BN-C1/HILAJ-0031" if a != b else None}
