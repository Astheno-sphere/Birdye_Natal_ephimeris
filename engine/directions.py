"""Primary directions — Ptolemy III.10 equinoctial-times method.

Arc of direction between two ecliptic points at a given latitude,
by oblique ascension/descension with Ptolemy's interpolation
between rising (OA), culminating (RA) and setting (OD) positions.
Gated on Ptolemy's worked example (0 Aries -> 0 Gemini, longest
day 14h: rising 46, MC 58, setting 70 equinoctial times).
Rust port candidate for sweeps (Arshad's 2026-12-04 permission);
Python first for correctness.
"""
from __future__ import annotations

import math

OBLIQUITY = 23.4392911  # mean obliquity J2000, degrees (labelled choice)


def _rad(d: float) -> float:
    return math.radians(d)


def ra_decl(lon: float, obliquity: float = OBLIQUITY) -> tuple[float, float]:
    """Right ascension + declination of an ecliptic longitude (lat 0)."""
    l, e = _rad(lon % 360.0), _rad(obliquity)
    ra = math.degrees(math.atan2(math.sin(l) * math.cos(e), math.cos(l))) % 360.0
    dec = math.degrees(math.asin(math.sin(l) * math.sin(e)))
    return ra, dec


def ascensional_difference(lon: float, latitude: float,
                           obliquity: float = OBLIQUITY) -> float:
    _, dec = ra_decl(lon, obliquity)
    x = math.tan(_rad(latitude)) * math.tan(_rad(dec))
    x = max(-1.0, min(1.0, x))
    return math.degrees(math.asin(x))


def oblique_ascension(lon: float, latitude: float) -> float:
    ra, _ = ra_decl(lon)
    return (ra - ascensional_difference(lon, latitude)) % 360.0


def oblique_descension(lon: float, latitude: float) -> float:
    ra, _ = ra_decl(lon)
    return (ra + ascensional_difference(lon, latitude)) % 360.0


def equinoctial_times(lon: float, latitude: float) -> dict:
    """Ptolemy's three measures for a point: rising/MC/setting."""
    ra, _ = ra_decl(lon)
    return {"rising": oblique_ascension(lon, latitude),
            "mc": ra,
            "setting": oblique_descension(lon, latitude)}


def direction_arc(from_lon: float, to_lon: float, latitude: float,
                  position: str = "rising") -> float:
    """Arc of direction in equinoctial degrees at a stated position.

    position: 'rising' (OA), 'mc' (RA), 'setting' (OD), or a float
    0..1 fraction of the semi-arc for Ptolemy interpolation
    (0=rising, 0.5=MC, 1=setting).
    """
    a = equinoctial_times(from_lon, latitude)
    b = equinoctial_times(to_lon, latitude)
    if isinstance(position, (int, float)):
        def interp(t):
            if position <= 0.5:
                return t["rising"] + (t["mc"] - t["rising"]) * (position * 2)
            return t["mc"] + (t["setting"] - t["mc"]) * ((position - 0.5) * 2)
        va, vb = interp(a), interp(b)
    else:
        va, vb = a[position], b[position]
    return (vb - va) % 360.0
