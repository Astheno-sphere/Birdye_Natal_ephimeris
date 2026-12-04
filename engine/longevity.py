"""Longevity (Albohali) — hyleg selection, alcochoden, years tier.

Source: Albohali Judgments of Nativities ch.2-4 (ALBOHALI_JN_C02..C04),
the Abu Ali procedure behind Bonatti/Zoller §10. Years VALUES come from
the medieval table (engine.medieval.planetary_years); Albohali's text
here gives tiers/conversions, not numbers — recorded, not invented.

Conventions (labelled): aspect = Ptolemaic within moiety (Zoller orbs);
house class from quadrant cusps (angle 1/4/7/10, succedent 2/5/8/11,
cadent 3/6/9/12); oriental = rises before Sun ((sun-planet)%360 in
(0,180)); combust = within 8.5 deg of Sun (Zoller PLA-0023 range end).
"""
from __future__ import annotations

from . import medieval as med
from .natal import SIGNS

ANGLES = {1, 4, 7, 10}
SUCCEDENTS = {2, 5, 8, 11}
ASPECTS = [0, 60, 90, 120, 180]
BENEFICS = {"jupiter", "venus"}
MALEFICS = {"saturn", "mars"}


def house_of(lon: float, cusps: list[float]) -> int:
    lon %= 360.0
    cs = [c % 360.0 for c in cusps]
    for i in range(12):
        a, b = cs[i], cs[(i + 1) % 12]
        if (lon - a) % 360.0 < (b - a) % 360.0:
            return i + 1
    return 12


def house_class(house: int) -> str:
    return "angle" if house in ANGLES else "succedent" if house in SUCCEDENTS else "cadent"


def aspects(lon1: float, lon2: float, p1: str, p2: str) -> int | None:
    """Ptolemaic aspect angle if within moiety, else None."""
    sep = abs((lon1 - lon2 + 180.0) % 360.0 - 180.0)
    m = med.moiety(p1, p2) if p1 in med._ORBS and p2 in med._ORBS else 5.0
    for a in ASPECTS:
        if abs(sep - a) <= m:
            return a
    return None


def dignity_lords(lon: float, sect: str) -> dict[str, list[str]]:
    sign = med.sign_name(lon)
    info = med._SIGN[sign]
    lords = {"domicile": [info["ruler"]], "term": [med.term_ruler(lon)],
             "decan": [med.decan_ruler(lon)],
             "triplicity": med.triplicity_rulers(sign, sect)}
    lords["exaltation"] = [info["exaltation"]["planet"]] if info["exaltation"] else []
    return lords


def _lord_aspects(lon: float, bodies: dict, sect: str) -> list[str]:
    out = []
    for group in dignity_lords(lon, sect).values():
        for p in group:
            if p in bodies and aspects(lon, bodies[p]["lon"], "sun", p) is not None:
                if p not in out:
                    out.append(p)
    return out


def _gender_ok(planet: str, lon: float) -> bool:
    g = med._SIGN[med.sign_name(lon)]["gender"]
    return (planet == "sun" and g == "masculine") or (planet == "moon" and g == "feminine")


def find_hyleg(chart: dict, sect: str, syzygy_lon: float, fortune_lon: float,
               prenatal: str) -> dict:
    """Albohali ch.2 order. prenatal: 'new' or 'full' (syzygy type)."""
    bodies = chart["bodies"]
    cusps = chart["house_cusps_lon"]
    asc = chart["ascendant"]["lon"]
    if sect == "diurnal":
        order = [("sun", bodies["sun"]["lon"]), ("moon", bodies["moon"]["lon"])]
        order.append(("ascendant", asc) if prenatal == "new" else ("fortune", fortune_lon))
        order.append(("syzygy", syzygy_lon))
    else:
        order = [("moon", bodies["moon"]["lon"]), ("sun", bodies["sun"]["lon"])]
        order.append(("fortune", fortune_lon) if prenatal == "full" else ("syzygy", syzygy_lon))
        order.append(("syzygy", syzygy_lon))
    seen = []
    for name, lon in order:
        if name in seen:
            continue
        seen.append(name)
        hc = house_class(house_of(lon, cusps))
        if hc == "cadent":
            continue
        if name in ("sun", "moon") and not _gender_ok(name, lon):
            continue
        lords = _lord_aspects(lon, bodies, sect)
        if lords:
            return {"hyleg": name, "lon": lon, "house_class": hc, "aspecting_lords": lords}
        # Self-alcochoden luminary exceptions still need a lord aspect
        # to BE hyleg per ch.2; ch.3 exception is about alcochoden.
    return {"hyleg": None, "note": "no eligible hyleg — native frail/short-lived (ch.2)"}


def find_alcochoden(hyleg_name: str, hyleg_lon: float, chart: dict, sect: str) -> dict:
    """Albohali ch.3: aspecting dignity lord, most dignities, closest."""
    bodies = chart["bodies"]
    sign = med.sign_name(hyleg_lon)
    if hyleg_name == "sun" and sign in ("Aries", "Leo"):
        if not _lord_aspects(hyleg_lon, {k: v for k, v in bodies.items() if k != "sun"}, sect):
            return {"alcochoden": "sun", "rule": "self (ch.3: Sun in Aries/Leo, no lord aspects)"}
    if hyleg_name == "moon" and sign in ("Cancer", "Taurus"):
        if not _lord_aspects(hyleg_lon, {k: v for k, v in bodies.items() if k != "moon"}, sect):
            return {"alcochoden": "moon", "rule": "self (ch.3: Moon in Cancer/Taurus)"}
    cands = []
    for p in _lord_aspects(hyleg_lon, bodies, sect):
        if p == hyleg_name:
            continue
        score = med.dignity_of(p, hyleg_lon, sect)["total"]
        dist = abs((bodies[p]["lon"] - hyleg_lon + 180.0) % 360.0 - 180.0)
        cands.append((score, -dist, p))
    if not cands:
        return {"alcochoden": None, "note": "no aspecting dignity lord"}
    cands.sort(reverse=True)
    return {"alcochoden": cands[0][2], "dignity_score_at_hyleg": cands[0][0]}


def years_tier(alcochoden: str, chart: dict, *, oriental: bool, peregrine: bool,
               retrograde: bool, combust: bool) -> dict:
    """Albohali ch.3 tiers + conversions. Values from medieval table."""
    lon = chart["bodies"][alcochoden]["lon"]
    hc = house_class(house_of(lon, chart["house_cusps_lon"]))
    tier = {"angle": "major", "succedent": "media", "cadent": "minor"}[hc]
    years = med.planetary_years(alcochoden)
    unit = "years"
    if not oriental and tier == "major":
        tier = "media"
    if not oriental and peregrine and tier == "media":
        tier = "minor"
    if not oriental and peregrine and retrograde and combust:
        unit = "months/days (converted from minor years/months)"
    return {"tier": tier, "value": years[tier], "unit": unit, "house_class": hc}


def adjust_years(base_years: float, alcochoden: str, chart: dict) -> dict:
    """Albohali ch.4 additions/subtractions (lesser years of aspecters)."""
    bodies = chart["bodies"]
    lon = bodies[alcochoden]["lon"]
    total = base_years
    notes = []
    for p, b in bodies.items():
        if p == alcochoden or p not in med._ORBS:
            continue
        a = aspects(lon, b["lon"], alcochoden, p)
        if a is None:
            continue
        lesser = med.planetary_years(p)["minor"]
        if p in BENEFICS and a in (0, 60, 120):
            total += lesser
            notes.append(f"+{lesser} {p} benefic {a}")
        elif p in MALEFICS and a in (0, 90, 180):
            total -= lesser
            notes.append(f"-{lesser} {p} malefic {a}")
        elif p == "mercury":
            notes.append("mercury follows company (ch.4) — caller decides sign")
    return {"years": total, "adjustments": notes}
