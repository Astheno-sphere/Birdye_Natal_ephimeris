"""Brady predictive methods — secondary progressions + solar arc.

Source: Brady MD S3.9 (secondary progressions: 1 day = 1 year,
orb ~1 deg, climax zone 12' either side) and S3.13 (solar arc).
Modern predictive layer; kept separate from traditional defaults
per the MD's own instruction.
"""
from __future__ import annotations

import datetime as _dt

from . import ephemeris as eph

BODIES = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn",
          "uranus", "neptune", "pluto"]


def progressed_positions(birth_utc: _dt.datetime, age_years: float) -> dict:
    """Secondary progression: ephemeris at birth + age_years days."""
    when = birth_utc + _dt.timedelta(days=age_years)
    return {b: eph.body_position(when, b) for b in BODIES}


def solar_arc(birth_utc: _dt.datetime, age_years: float) -> float:
    """Solar arc = progressed Sun longitude - natal Sun longitude."""
    natal = eph.body_position(birth_utc, "sun")["lon"]
    prog = progressed_positions(birth_utc, age_years)["sun"]["lon"]
    return (prog - natal) % 360.0


def progression_phase(orb_deg: float) -> str:
    """Brady S3.9.2: climax zone 12' either side of exactness."""
    if abs(orb_deg) <= 12.0 / 60.0:
        return "climax"
    return "waxing" if orb_deg < 0 else "waning"
