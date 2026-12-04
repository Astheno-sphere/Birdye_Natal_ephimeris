"""Mansion/division math — equal-sector systems on the ecliptic.

Islamic manazil: 28 sectors x 360/28 deg, mansion 1 at 0 deg Aries
(tropical, medieval convention, dataset systems/islamic-manazil).
The same math serves nakshatra (27) and xiu (28) once their
datasets land — divisions are parameters, traditions are data.
"""
from __future__ import annotations

import datetime as _dt
import json
from pathlib import Path

from .ephemeris import body_position

DATASET = Path(__file__).resolve().parent.parent / "systems" / "islamic-manazil" / "mansions.json"


def sector_of(longitude_deg: float, divisions: int = 28) -> int:
    """1-based sector index for equal divisions from 0 deg."""
    if divisions <= 0:
        raise ValueError("divisions must be positive")
    step = 360.0 / divisions
    return int((longitude_deg % 360.0) // step) + 1


def sector_bounds(n: int, divisions: int = 28) -> tuple[float, float]:
    """(start_deg, end_deg) for 1-based sector n."""
    step = 360.0 / divisions
    return (n - 1) * step, n * step


def hours_to_next_sector(longitude_deg: float, speed_deg_day: float, divisions: int = 28) -> float:
    """Hours until longitude crosses next sector boundary (direct motion)."""
    if speed_deg_day <= 0:
        raise ValueError("speed must be positive for ingress countdown")
    step = 360.0 / divisions
    lon = longitude_deg % 360.0
    nxt = (int(lon // step) + 1) * step
    return (nxt - lon) / speed_deg_day * 24.0


def load_mansions(path: Path = DATASET) -> dict:
    """Load canonical mansions dataset (single source of truth)."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def moon_mansion_now(when_utc: _dt.datetime) -> dict:
    """Live Moon mansion (tropical M1) + dataset record + ingress."""
    moon = body_position(when_utc, "moon")
    n = sector_of(moon["lon"], 28)
    data = load_mansions()
    record = next(m for m in data["mansions"] if m["n"] == n)
    return {
        "moon_lon": moon["lon"],
        "moon_speed_deg_day": moon["lon_speed"],
        "mansion_n": n,
        "mansion": record["transliteration"],
        "arabic": record["arabic"],
        "meaning_en": record["meaning_en"],
        "hours_to_next": hours_to_next_sector(moon["lon"], moon["lon_speed"], 28),
        "method": "M1 tropical-degree (medieval convention)",
    }
