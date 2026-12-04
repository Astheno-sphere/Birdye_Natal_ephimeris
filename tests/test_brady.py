"""Brady gates — progression rate is ephemeris-true (ASTRO claim)."""
import datetime as dt

import pytest

from engine import brady, ephemeris as eph

BIRTH = dt.datetime(1990, 1, 1, 11, 0, tzinfo=dt.timezone.utc)


def test_secondary_progression_sun_rate():
    natal = eph.body_position(BIRTH, "sun")["lon"]
    prog = brady.progressed_positions(BIRTH, 30.0)["sun"]["lon"]
    delta = (prog - natal) % 360.0
    # 30 days of Sun motion: mean 29.6 deg, January perihelion faster (30.54 measured)
    assert 28.5 < delta < 31.5


def test_solar_arc_matches_progression():
    assert brady.solar_arc(BIRTH, 30.0) == pytest.approx(30.5, abs=1.0)
    assert brady.solar_arc(BIRTH, 0.0) == pytest.approx(0.0, abs=0.01)


def test_progression_phase_climax_zone():
    assert brady.progression_phase(0.1) == "climax"
    assert brady.progression_phase(-0.5) == "waxing"
    assert brady.progression_phase(0.5) == "waning"
