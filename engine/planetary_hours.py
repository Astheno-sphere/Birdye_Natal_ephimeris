"""Planetary (unequal) hours — Chaldean order, sunrise/sunset division.

Day hours: sunrise->sunset / 12. Night hours: sunset->next sunrise / 12.
Ruler sequence (Chaldean): Saturn, Jupiter, Mars, Sun, Venus,
Mercury, Moon — repeating. First hour of a day belongs to the
day's ruler (Sun=Sunday, Moon=Monday, Mars=Tuesday, Mercury=
Wednesday, Jupiter=Thursday, Venus=Friday, Saturn=Saturday).
The 1st/8th day + 3rd/10th night rule (al-Jawahir) follows from
the period-7 cycle; tests prove it arithmetically.
"""
from __future__ import annotations

import datetime as _dt

CHALDEAN = ["saturn", "jupiter", "mars", "sun", "venus", "mercury", "moon"]
DAY_RULER = {  # Python weekday(): Mon=0 .. Sun=6
    0: "moon",
    1: "mars",
    2: "mercury",
    3: "jupiter",
    4: "venus",
    5: "saturn",
    6: "sun",
}


def hour_ruler(day_ruler: str, hour_index: int) -> str:
    """Ruler of hour `hour_index` (0-based from day's first hour)."""
    start = CHALDEAN.index(day_ruler)
    return CHALDEAN[(start + hour_index) % 7]


def unequal_hours(sunrise: _dt.datetime, sunset: _dt.datetime, next_sunrise: _dt.datetime) -> dict:
    """Day/night hour lengths (minutes) + ruler schedule (24 hours)."""
    day_min = (sunset - sunrise).total_seconds() / 60.0
    night_min = (next_sunrise - sunset).total_seconds() / 60.0
    ruler0 = DAY_RULER[sunrise.weekday()]
    schedule = []
    t = sunrise
    for i in range(24):
        length = day_min / 12.0 if i < 12 else night_min / 12.0
        schedule.append(
            {
                "hour": i + 1,
                "period": "day" if i < 12 else "night",
                "ruler": hour_ruler(ruler0, i),
                "start": t.isoformat(),
                "length_min": length,
            }
        )
        t = t + _dt.timedelta(minutes=length)
    return {
        "day_ruler": ruler0,
        "day_hour_min": day_min / 12.0,
        "night_hour_min": night_min / 12.0,
        "schedule": schedule,
    }
