"""Medieval (Zoller) computable definitions — dignities, lots, time-lords.

Source: systems/western-medieval-zoller/data.json (rule-ID cited).
Tradition-internal RULEs are computed exactly as stated; this module
asserts arithmetic, not astrological efficacy. Faces tier PARTIAL
(Figure 5D absent; sequence matches 6 worked examples — see tests).
"""
from __future__ import annotations

import json
from pathlib import Path

from .natal import SIGNS

DATA = Path(__file__).resolve().parent.parent / "systems" / "western-medieval-zoller" / "data.json"
PLANETS7 = ["saturn", "jupiter", "mars", "sun", "venus", "mercury", "moon"]
CHALDEAN = PLANETS7  # slow -> fast (firdaria circle order, TIME-0105)


def load() -> dict:
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


_D = load()
_SIGN = {s["sign"]: s for s in _D["signs"]}
_TERMS = _D["egyptian_terms"]["terms"]
_TRIP = _D["triplicities_dorothean"]
_POINTS = _D["dignity_points"]
_ORBS = _D["orbs_deg"]
_YEARS = _D["planetary_years"]["years"]
_FIRD = _D["firdaria"]


def _sign_idx(lon: float) -> int:
    return int((lon % 360.0) // 30.0)


def sign_name(lon: float) -> str:
    return SIGNS[_sign_idx(lon)]


def term_ruler(lon: float) -> str:
    """Egyptian term ruler of a longitude (ZOD-0111)."""
    deg = lon % 30.0
    acc = 0.0
    for planet, span in _TERMS[sign_name(lon)]:
        acc += span
        if deg < acc:
            return planet
    return _TERMS[sign_name(lon)][-1][0]


def decan_ruler(lon: float) -> str:
    """Chaldean face ruler (PARTIAL: reconstructed, 6/6 examples)."""
    idx = int((lon % 360.0) // 10.0)
    start = CHALDEAN.index("mars")
    return CHALDEAN[(start + idx) % 7]


def triplicity_rulers(sign: str, sect: str) -> list[str]:
    """Ordered [sect ruler, other luminary ruler, participating] (ZOD-0100)."""
    el = _SIGN[sign]["element"]
    t = _TRIP[el]
    if sect == "diurnal":
        return [t["day"], t["night"], t["participating"]]
    if sect == "nocturnal":
        return [t["night"], t["day"], t["participating"]]
    raise ValueError("sect must be 'diurnal' or 'nocturnal'")


def _opposite(sign: str) -> str:
    return SIGNS[(SIGNS.index(sign) + 6) % 12]


def dignity_of(planet: str, lon: float, sect: str) -> dict:
    """Essential dignity breakdown for planet at longitude.

    Points: domicile 5, exaltation 4, triplicity 3, term 2, decan 1.
    Debilities: detriment (opp. domicile), fall (opp. exaltation).
    Peregrine: no dignity and no debility at that degree (ZOD-0123).
    """
    sign = sign_name(lon)
    info = _SIGN[sign]
    pts: dict[str, int] = {}
    if info["ruler"] == planet:
        pts["domicile"] = _POINTS["domicile"]
    ex = info["exaltation"]
    if ex and ex["planet"] == planet:
        pts["exaltation"] = _POINTS["exaltation"]
    if planet in triplicity_rulers(sign, sect):
        pts["triplicity"] = _POINTS["triplicity"]
    if term_ruler(lon) == planet:
        pts["term"] = _POINTS["term"]
    if decan_ruler(lon) == planet:
        pts["decan"] = _POINTS["decan"]
    detriment = _SIGN[_opposite(sign)]["ruler"] == planet
    opp_ex = _SIGN[_opposite(sign)]["exaltation"]
    fall = bool(opp_ex and opp_ex["planet"] == planet)
    total = sum(pts.values())
    state = ("detriment" if detriment else "fall" if fall
             else "dignified" if total > 0 else "peregrine")
    return {"planet": planet, "sign": sign, "points": pts, "total": total,
            "detriment": detriment, "fall": fall, "state": state}


def almuten_of_degree(lon: float, sect: str) -> dict:
    """Almuten (highest dignity score) of a degree (DEL-0057 method)."""
    scores = {p: dignity_of(p, lon, sect)["total"] for p in
              ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]}
    best = max(scores.values())
    winners = [p for p, s in scores.items() if s == best]
    return {"scores": scores, "almuten": winners, "score": best}


def sect_of(sun_lon: float, house_cusps_lon: list[float]) -> str:
    """Diurnal if Sun above horizon (houses 7-12), else nocturnal."""
    # House of Sun by cusp containment (cusps in zodiacal order from Asc).
    lon = sun_lon % 360.0
    cusps = [c % 360.0 for c in house_cusps_lon]
    for i in range(12):
        a, b = cusps[i], cusps[(i + 1) % 12]
        span = (b - a) % 360.0
        if (lon - a) % 360.0 < span:
            return "diurnal" if i + 1 >= 7 else "nocturnal"
    return "nocturnal"


def _lot(asc: float, frm: float, to: float) -> float:
    return (asc + (to - frm)) % 360.0


def part_of_fortune(asc: float, sun: float, moon: float, sect: str) -> float:
    """Day: Asc+(Moon-Sun); Night: Asc+(Sun-Moon) (LOT-0019/20)."""
    return _lot(asc, sun, moon) if sect == "diurnal" else _lot(asc, moon, sun)


def part_of_spirit(asc: float, sun: float, moon: float, sect: str) -> float:
    """Reciprocal of Fortune (LOT-0027/28)."""
    return _lot(asc, moon, sun) if sect == "diurnal" else _lot(asc, sun, moon)


def part_of_faith(asc: float, moon: float, mercury: float, sect: str) -> float:
    """Day: Asc+(Mercury-Moon); Night: Asc+(Moon-Mercury) (LOT-0030/31)."""
    return _lot(asc, moon, mercury) if sect == "diurnal" else _lot(asc, mercury, moon)


def part_hyleg(asc: float, moon: float, syzygy_lon: float) -> float:
    """Asc+(Moon - prenatal syzygy) (LOT-0029)."""
    return _lot(asc, syzygy_lon, moon)


def moiety(p1: str, p2: str) -> float:
    """Mean of two planetary orbs (PLA-0041)."""
    return (_ORBS[p1] + _ORBS[p2]) / 2.0


def planetary_years(planet: str) -> dict:
    return dict(_YEARS[planet])


def firdaria_at(age_years: float, sect: str) -> dict:
    """Firdar period + subperiod at age (75-year cycle, TIME-0101..05)."""
    seq = _FIRD["diurnal" if sect == "diurnal" else "nocturnal"]
    cycle = sum(y for _, y in seq)
    age = age_years % cycle
    acc = 0.0
    for ruler, years in seq:
        if age < acc + years:
            if ruler in ("north_node", "south_node"):
                return {"period": ruler, "subperiod": None,
                        "period_years": years, "age_in_period": age - acc}
            sub_len = years / 7.0
            sub_idx = int((age - acc) // sub_len)
            order = [r for r, _ in seq if r not in ("north_node", "south_node")]
            # Sub-rulers follow the firdaria circle from period ruler.
            circle = order  # diurnal/nocturnal planetary order as listed
            start = circle.index(ruler)
            sub = circle[(start + sub_idx) % 7]
            return {"period": ruler, "subperiod": sub,
                    "period_years": years, "age_in_period": age - acc,
                    "subperiod_years": sub_len}
        acc += years
    raise AssertionError("unreachable")


def profected_longitude(natal_lon: float, completed_years: int) -> float:
    """Profection: +30 deg per completed year (TIME-0031)."""
    return (natal_lon + 30.0 * completed_years) % 360.0
