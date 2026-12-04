"""Ibn Ezra gates — X12 Ptolemaic-witness split, mansions, Fortune X8."""
import pytest

from engine import ibn_ezra as ie, medieval as med, ptolemy as pt


def test_egyptian_bounds_match_standard_except_leo_slip():
    # Taurus Egyptian = standard Egyptian table
    assert ie.bound_ruler(35.0, "egyptian") == "venus"
    assert ie.bound_ruler(45.0, "egyptian") == "jupiter"
    # Leo as printed sums 31 (IE-C1) — data keeps printed spans
    assert sum(x for _, x in ie._BOUNDS["egyptian"]["Leo"]) == 31


def test_ptolemaic_witness_split_x12():
    # Taurus 27 deg: Ibn Ezra Ptolemy -> Saturn (Mars 2 then Saturn 6 from 22)
    # Robbins Ptolemy -> Mars (Saturn 2 then Mars 6)
    assert ie.bound_ruler(57.0, "ptolemaic") == "saturn"
    assert pt.term_ruler(57.0, "ptolemaic") == "mars"


def test_mansions_8th_orb():
    m = ie.mansion_of(5.0)  # early Aries -> al-Nath
    assert m["n"] == 1 and m["name"] == "al-Nath"
    m2 = ie.mansion_of(200.0)  # Libra 20 -> al-Zubana (16)
    assert m2["n"] == 16
    # humid dagger mansions per al-Kindi present
    assert any("dagger" in x["quality"] for x in ie._MANSIONS)


def test_fortune_sect_reversed():
    asc, sun, moon = 100.0, 10.0, 40.0
    assert ie.part_of_fortune(asc, sun, moon, "diurnal") == pytest.approx(
        med.part_of_fortune(asc, sun, moon, "diurnal"))
    assert ie.part_of_fortune(asc, sun, moon, "nocturnal") != pytest.approx(
        pt.part_of_fortune_ptolemy(asc, sun, moon))
