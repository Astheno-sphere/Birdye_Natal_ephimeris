"""Valens gates — expected values from Anthologies §1.3, §4.1-§4.6."""
import json
from pathlib import Path

import pytest

from engine import hellenistic as hel

ROOT = Path(__file__).resolve().parent.parent
VAL = json.loads((ROOT / "systems/western-hellenistic-valens/data.json").read_text())
ZOL = json.loads((ROOT / "systems/western-medieval-zoller/data.json").read_text())


def test_terms_eleven_signs_match_zoller_libra_conflicts():
    for sign, rows in VAL["terms_valens"]["ranges"].items():
        spans = [[p, b - a + 1] for p, a, b in rows]
        assert sum(s for _, s in spans) == 30, sign
        if sign == "Libra":
            assert spans != ZOL["egyptian_terms"]["terms"][sign]  # X6 kept
        else:
            assert spans == ZOL["egyptian_terms"]["terms"][sign], sign


def test_minor_periods_match_zoller_minor_years():
    for planet, years in VAL["minor_periods"].items():
        if planet == "source":
            continue
        assert ZOL["planetary_years"]["years"][planet]["minor"] == years


def test_distribution_days_formula():
    assert hel.distribution_days("saturn") == pytest.approx(85.0)  # §4.3.1
    assert hel.distribution_days("venus") == pytest.approx(22 + 2 / 3, abs=0.01)


def test_zodiacal_releasing_table_4_2():
    g1 = hel.subperiods_of("Aries")
    assert sum(m for _, m in g1) == 180  # Table 4.2 group 1
    assert g1[:3] == [("Aries", 15), ("Taurus", 8), ("Gemini", 20)]
    assert ("Capricorn", 27) in g1  # §4.6 special allotment
    g3 = hel.subperiods_of("Gemini")
    assert sum(m for _, m in g3) == 240  # group 3 with loosing of bond
    signs3 = [s for s, _ in g3]
    assert signs3.count("Sagittarius") == 2  # bond loosed to opposite


def test_releasing_lookup():
    r = hel.zodiacal_releasing("Aries", 1.0)
    assert r["l1_sign"] == "Aries" and r["l2_sign"] == "Aries"  # first 15 months
    r2 = hel.zodiacal_releasing("Aries", 16.0)
    assert r2["l1_sign"] == "Taurus"  # Aries L1 = 15 years (§4.4)


def test_major_years_venus_conflict_recorded():
    assert VAL["major_years_valens"]["venus"] == 84
    assert ZOL["planetary_years"]["years"]["venus"]["major"] == 82  # X7
