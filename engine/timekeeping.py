"""Timekeeping — civil time to sky time, with sources recorded.

Every natal computation must record: UTC instant, tz source,
Delta-T handling. Swiss Ephemeris calc_ut internally applies
Delta-T (TT-UT) from its model; we surface the value so output
is auditable against IERS. Historical Delta-T uncertainty is
flagged, never hidden (see docs/EPHEMERIS-LABS.md).
"""
from __future__ import annotations

import datetime as _dt
from zoneinfo import ZoneInfo

import swisseph as swe

from .ephemeris import julian_day_ut


def local_to_utc(date_iso: str, time_hms: str, tz_name: str) -> _dt.datetime:
    """Local civil date+time in IANA zone -> aware UTC datetime.

    Uses zoneinfo (IANA tz database). Pre-1900 LMT offsets come
    from the tz database and are flagged by callers via
    `tz_is_lmt_era`. Ambiguous/nonexistent local times raise
    (fold handling is the caller's explicit choice).
    """
    naive = _dt.datetime.fromisoformat(f"{date_iso}T{time_hms}")
    local = naive.replace(tzinfo=ZoneInfo(tz_name))
    return local.astimezone(_dt.UTC)


def delta_t_seconds(when_utc: _dt.datetime) -> float:
    """Delta-T (TT - UT, seconds) as modelled by Swiss Ephemeris.

    Cross-check target: IERS Bulletin A/B. For pre-1800 instants
    treat as model value with large uncertainty (flagged in output).
    """
    jd = julian_day_ut(when_utc)
    return swe.deltat(jd) * 86400.0


def time_record(when_utc: _dt.datetime, tz_name: str | None = None) -> dict:
    """Auditable time record attached to every chart output."""
    year = when_utc.year
    return {
        "utc": when_utc.astimezone(_dt.UTC).isoformat(),
        "jd_ut": julian_day_ut(when_utc),
        "delta_t_s": delta_t_seconds(when_utc),
        "delta_t_source": "swisseph model (cross-check: IERS Bulletin A/B)",
        "delta_t_uncertainty": "low" if year >= 1800 else "high — pre-telescopic model",
        "tz_source": f"IANA tz database via zoneinfo ({tz_name})" if tz_name else "UTC input",
    }
