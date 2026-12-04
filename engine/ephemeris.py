"""Ephemeris core — Swiss Ephemeris (pyswisseph) wrapper.

Frame: tropical ecliptic, true-of-date (swisseph default for
calc_ut). Sidereal conversion is explicit via ayanamsa().
Units: degrees, degrees/day. Times: UTC in, Julian Day UT inside.
"""
from __future__ import annotations

import datetime as _dt

import swisseph as swe

BODIES = {
    "sun": swe.SUN,
    "moon": swe.MOON,
    "mercury": swe.MERCURY,
    "venus": swe.VENUS,
    "mars": swe.MARS,
    "jupiter": swe.JUPITER,
    "saturn": swe.SATURN,
    "uranus": swe.URANUS,
    "neptune": swe.NEPTUNE,
    "pluto": swe.PLUTO,
}

# Ayanamsa modes exposed by name — never a silent default in edges.
AYANAMSA = {
    "lahiri": swe.SIDM_LAHIRI,
    "fagan_bradley": swe.SIDM_FAGAN_BRADLEY,
    "krishnamurti": swe.SIDM_KRISHNAMURTI,
}


def julian_day_ut(when_utc: _dt.datetime) -> float:
    """Julian Day (UT) for a timezone-aware UTC datetime."""
    if when_utc.tzinfo is None:
        raise ValueError("datetime must be timezone-aware (UTC)")
    u = when_utc.astimezone(_dt.UTC)
    hour = u.hour + u.minute / 60.0 + u.second / 3600.0 + u.microsecond / 3.6e9
    return swe.julday(u.year, u.month, u.day, hour)


def body_position(when_utc: _dt.datetime, body: str) -> dict:
    """Geocentric tropical ecliptic position of `body` at `when_utc`.

    Returns lon/lat (deg), dist (AU, Moon in Earth radii via swe),
    lon_speed (deg/day). Raises KeyError for unknown body.
    """
    if body not in BODIES:
        raise KeyError(f"unknown body {body!r}; known: {sorted(BODIES)}")
    jd = julian_day_ut(when_utc)
    vals, _flags = swe.calc_ut(jd, BODIES[body])
    return {
        "body": body,
        "jd_ut": jd,
        "lon": vals[0] % 360.0,
        "lat": vals[1],
        "dist": vals[2],
        "lon_speed": vals[3],
        "frame": "tropical_geocentric_true_of_date",
    }


def ayanamsa_deg(when_utc: _dt.datetime, mode: str = "lahiri") -> float:
    """Ayanamsa (deg) for named sidereal mode at instant."""
    if mode not in AYANAMSA:
        raise KeyError(f"unknown ayanamsa {mode!r}; known: {sorted(AYANAMSA)}")
    swe.set_sid_mode(AYANAMSA[mode])
    return swe.get_ayanamsa_ut(julian_day_ut(when_utc))


def to_sidereal(tropical_lon: float, when_utc: _dt.datetime, mode: str = "lahiri") -> float:
    """Convert tropical longitude to sidereal for named ayanamsa."""
    return (tropical_lon - ayanamsa_deg(when_utc, mode)) % 360.0


def sun_moon(when_utc: _dt.datetime) -> dict:
    """Sun + Moon + elongation (phase angle, deg)."""
    sun = body_position(when_utc, "sun")
    moon = body_position(when_utc, "moon")
    elong = (moon["lon"] - sun["lon"]) % 360.0
    return {"sun": sun, "moon": moon, "elongation_deg": elong}
