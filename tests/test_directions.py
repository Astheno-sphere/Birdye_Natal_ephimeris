"""Directions gates — Ptolemy III.10 worked example (0 Aries -> 0 Gemini)."""
import pytest

from engine import directions as dirn, ptolemy as pt

# Longest day 14h -> latitude ~30.8 (Ptolemy's example latitude)
LAT_14H = 30.8


def test_ptolemy_worked_example():
    t = dirn.equinoctial_times(60.0, LAT_14H)
    # Ptolemy: rising 46, MC 58, setting 70 (relative to 0 Aries = 0)
    assert t["rising"] == pytest.approx(46, abs=1.5)
    assert t["mc"] == pytest.approx(58, abs=1.0)
    assert t["setting"] == pytest.approx(70, abs=1.5)


def test_direction_arc_positions():
    assert dirn.direction_arc(0.0, 60.0, LAT_14H, "rising") == pytest.approx(46, abs=1.5)
    assert dirn.direction_arc(0.0, 60.0, LAT_14H, "mc") == pytest.approx(58, abs=1.0)
    assert dirn.direction_arc(0.0, 60.0, LAT_14H, "setting") == pytest.approx(70, abs=1.5)


def test_interpolation_matches_ptolemy_function():
    # 3 temporal hours from rising (semi-arc fraction 0.5 of rising->MC half)
    arc = dirn.direction_arc(0.0, 60.0, LAT_14H, 0.25)
    expected = pt.direction_interpolate((46, 58), 3.0)  # 3 temporal hours rising->MC = 52
    assert arc == pytest.approx(expected, abs=2.0)


def test_equator_oa_equals_ra():
    t = dirn.equinoctial_times(60.0, 0.0)
    assert t["rising"] == pytest.approx(t["mc"], abs=0.01)
