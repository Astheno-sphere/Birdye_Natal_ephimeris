"""Natal chart — all bodies + angles at a birth instant/place.

Output is JSON-first and auditable: UTC instant, Delta-T record,
frame stated. House systems are parameters (Placidus default is
a *labelled choice*, not a truth). Unknown birth time must be
flagged by callers — this module never guesses a time.
"""
from __future__ import annotations

import datetime as _dt

import swisseph as swe

from .ephemeris import BODIES, body_position, julian_day_ut
from .mansions import sector_of
from .timekeeping import time_record

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
         "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]

HOUSE_SYSTEMS = {"placidus": b"P", "whole_sign": b"W", "equal": b"E", "koch": b"K",
                 "alcabitius": b"B", "regiomontanus": b"R", "campanus": b"C"}


def sign_of(longitude_deg: float) -> dict:
    """Tropical sign + degree within sign."""
    lon = longitude_deg % 360.0
    idx = int(lon // 30.0)
    return {"sign": SIGNS[idx], "deg_in_sign": lon - idx * 30.0, "sign_index": idx}


def natal_chart(when_utc: _dt.datetime, lat: float, lon: float,
                house_system: str = "placidus", tz_name: str | None = None) -> dict:
    """Full natal positions. lat/lon in degrees (E+, N+)."""
    if house_system not in HOUSE_SYSTEMS:
        raise KeyError(f"unknown house system {house_system!r}")
    jd = julian_day_ut(when_utc)
    cusps, ascmc = swe.houses(jd, lat, lon, HOUSE_SYSTEMS[house_system])
    bodies = {}
    for name in BODIES:
        pos = body_position(when_utc, name)
        bodies[name] = {**pos, **sign_of(pos["lon"])}
    moon_lon = bodies["moon"]["lon"]
    return {
        "time": time_record(when_utc, tz_name),
        "place": {"lat": lat, "lon": lon},
        "house_system": house_system,
        "ascendant": {"lon": ascmc[0] % 360.0, **sign_of(ascmc[0])},
        "mc": {"lon": ascmc[1] % 360.0, **sign_of(ascmc[1])},
        "house_cusps_lon": [c % 360.0 for c in cusps],
        "bodies": bodies,
        "moon_mansion_tropical_28": sector_of(moon_lon, 28),
        "moon_nakshatra_sidereal_note": "sidereal division requires ayanamsa choice — see ephemeris.to_sidereal; not defaulted here",
        "frame": "tropical_geocentric_true_of_date",
    }
