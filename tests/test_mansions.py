"""Mansion + hours gates — sector math and period-7 proof."""
import datetime as dt

import pytest

from engine.checker import check_hours_rule, check_mansion
from engine.mansions import hours_to_next_sector, moon_mansion_now, sector_bounds, sector_of
from engine.planetary_hours import DAY_RULER, unequal_hours

REF = dt.datetime(2026, 12, 4, 11, 36, tzinfo=dt.UTC)


def test_sector_edges():
    assert sector_of(0.0, 28) == 1
    assert sector_of(359.999, 28) == 28
    assert sector_of(201.1128, 28) == 16  # live-verified 2026-12-04


def test_sector_bounds_tile_circle():
    total = sum(sector_bounds(n, 28)[1] - sector_bounds(n, 28)[0] for n in range(1, 29))
    assert total == pytest.approx(360.0)


def test_check_mansion_pass_fail():
    assert check_mansion(201.1128, 16)["pass"] is True
    assert check_mansion(201.1128, 15)["pass"] is False


def test_ingress_positive_and_bounded():
    h = hours_to_next_sector(201.1128, 12.6295, 28)
    assert 0.0 < h < 30.0  # one sector ~24h at this speed


def test_live_moon_mansion_shape():
    mm = moon_mansion_now(REF)
    assert mm["mansion_n"] == 16
    assert mm["mansion"]  # dataset record resolved, not empty


def test_hours_rule_all_day_rulers():
    for ruler in set(DAY_RULER.values()):
        assert check_hours_rule(ruler)["pass"] is True


def test_unequal_hours_schedule_covers_day():
    # Worked example from al-Jawahir absorption: Molde, Wed 2026-11-11.
    sunrise = dt.datetime(2026, 11, 11, 8, 35, tzinfo=dt.UTC)
    sunset = dt.datetime(2026, 11, 11, 15, 54, tzinfo=dt.UTC)
    nxt = dt.datetime(2026, 11, 12, 8, 37, tzinfo=dt.UTC)
    out = unequal_hours(sunrise, sunset, nxt)
    assert out["day_ruler"] == "mercury"  # Wednesday
    assert out["day_hour_min"] == pytest.approx(36.58, abs=1.0)
    assert len(out["schedule"]) == 24
    # Mercury hours at day 1, day 8 (1-based) per Jawahir rule:
    assert out["schedule"][0]["ruler"] == "mercury"
    assert out["schedule"][7]["ruler"] == "mercury"
