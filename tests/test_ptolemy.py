"""Ptolemy gates — tables recomputed, X6/X8/X9 conflicts pinned."""
import json
from pathlib import Path

import pytest

from engine import medieval as med
from engine import ptolemy as pt

ROOT = Path(__file__).resolve().parent.parent
ZOL = json.loads((ROOT / "systems/western-medieval-zoller/data.json").read_text())


def test_egyptian_table_equals_zoller_and_sums_to_major_years():
    for sign in pt._TERMS["egyptian"]:
        assert pt._TERMS["egyptian"][sign] == ZOL["egyptian_terms"]["terms"][sign]
    totals = pt.term_totals("egyptian")
    for planet, total in totals.items():
        assert ZOL["planetary_years"]["years"][planet]["major"] == total


def test_ptolemaic_totals_equal_egyptian():
    assert pt.term_totals("ptolemaic") == pt.term_totals("egyptian")


def test_chaldaean_totals_and_night_discrepancy():
    day = pt.term_totals("chaldaean_day")
    assert day == {"saturn": 78, "jupiter": 72, "mars": 69, "venus": 75, "mercury": 66}
    night = pt.term_totals("chaldaean_night_editor")
    # PT-C1: editor reversal yields 75/69, NOT Robbins-stated 66/78
    assert night["saturn"] == 75 and night["mercury"] == 69


def test_term_variants_differ_where_expected():
    # 20 Aries: Egyptian Mars (12-19 Mercury, 20-24 Mars); Ptolemaic Mars 5 after Mercury 7 -> 21 boundary
    assert pt.term_ruler(22.0, "egyptian") == "mars"
    assert pt.term_ruler(22.0, "ptolemaic") == "mars"
    assert pt.term_ruler(20.5, "ptolemaic") == "mercury"  # Ptolemaic Mercury 14-20
    assert med.term_ruler(22.0) == pt.term_ruler(22.0, "egyptian")


def test_fortune_conflict_x8():
    asc, sun, moon = 100.0, 10.0, 40.0
    assert pt.part_of_fortune_ptolemy(asc, sun, moon) == pytest.approx(
        med.part_of_fortune(asc, sun, moon, "diurnal"))
    # Ptolemy ignores sect; medieval night formula differs
    assert pt.part_of_fortune_ptolemy(asc, sun, moon) != pytest.approx(
        med.part_of_fortune(asc, sun, moon, "nocturnal"))


def test_direction_worked_example():
    # III.10: MC 58, Occident 70, 3 temporal hours -> 64
    assert pt.direction_interpolate((58.0, 70.0), 3.0) == pytest.approx(64.0)
    assert pt.direction_interpolate((58.0, 70.0), 0.0) == pytest.approx(58.0)


def test_ptolemaic_triplicity_no_participating():
    assert pt.triplicity_ruler("Aries", "diurnal") == "sun"
    assert pt.triplicity_ruler("Aries", "nocturnal") == "jupiter"
    # Dorothean (medieval) adds Saturn as participating — variant kept apart
    assert med.triplicity_rulers("Aries", "diurnal") == ["sun", "jupiter", "saturn"]
