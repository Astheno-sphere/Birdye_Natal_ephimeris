"""Ephemeris gates — known-sky values pinned from live computation.

Reference instant: 2026-12-04 11:36 UTC (verified live on VM,
Swiss Ephemeris 2.10.03). Tolerances are tight enough to catch
a wrong body/frame, loose enough for ephemeris-file updates.
Direction derived from data first (AGENTS.md rule 4): Moon moves
east ~12.6 deg/day, so +1 day must increase longitude (mod 360).
"""
import datetime as dt

import pytest

from engine.ephemeris import body_position, sun_moon, to_sidereal

REF = dt.datetime(2026, 12, 4, 11, 36, tzinfo=dt.UTC)


def test_moon_longitude_reference():
    moon = body_position(REF, "moon")
    assert moon["lon"] == pytest.approx(201.11, abs=0.5)
    assert moon["lon_speed"] > 0  # direct motion, eastward


def test_sun_longitude_reference():
    sun = body_position(REF, "sun")
    assert sun["lon"] == pytest.approx(252.32, abs=0.5)


def test_moon_moves_east_next_day():
    a = body_position(REF, "moon")["lon"]
    b = body_position(REF + dt.timedelta(days=1), "moon")["lon"]
    delta = (b - a) % 360.0
    assert 10.0 < delta < 16.0  # ~12.6 deg/day, never retrograde


def test_elongation_consistent():
    sm = sun_moon(REF)
    assert 0.0 <= sm["elongation_deg"] < 360.0


def test_sidereal_is_west_of_tropical():
    trop = body_position(REF, "moon")["lon"]
    sid = to_sidereal(trop, REF, "lahiri")
    offset = (trop - sid) % 360.0
    assert 20.0 < offset < 28.0  # ayanamsa ~24 deg in 2026


def test_unknown_body_rejected():
    with pytest.raises(KeyError):
        body_position(REF, "vulcan")
