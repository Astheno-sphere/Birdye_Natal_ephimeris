"""Ephemeris cross-check — Swiss Ephemeris vs Skyfield/JPL DE440s.

Frame discipline: both computed in J2000 mean ecliptic. Swiss
apparent true-of-date (engine default) differs by precession
(~0.376 deg at 2026) — a frame difference, not an error.
Measured 2026-12-04: Moon diff 0.22 arcsec, Sun diff 0.03 arcsec.
Requires de440s.bsp locally (32 MB, NAIF); not in git.
"""
from __future__ import annotations

import datetime as _dt
from pathlib import Path

BSP = Path(__file__).resolve().parent.parent / "de440s.bsp"


def available() -> bool:
    return BSP.exists()


def compare(when_utc: _dt.datetime) -> dict:
    """Return JPL-vs-Swiss longitude differences in arcseconds (J2000)."""
    import swisseph as swe
    from skyfield.api import load

    ts = load.timescale()
    eph = load(str(BSP))
    earth = eph["earth"]
    t = ts.from_datetime(when_utc)
    jd = swe.julday(when_utc.year, when_utc.month, when_utc.day,
                    when_utc.hour + when_utc.minute / 60.0 + when_utc.second / 3600.0)
    out = {}
    for name, code in [("moon", swe.MOON), ("sun", swe.SUN)]:
        _, lon, _ = earth.at(t).observe(eph[name]).apparent().ecliptic_latlon()
        pos, _ = swe.calc_ut(jd, code, swe.FLG_J2000)
        out[name] = {"jpl_lon": lon.degrees, "swiss_j2000_lon": pos[0],
                     "diff_arcsec": (lon.degrees - pos[0]) * 3600.0}
    return out
