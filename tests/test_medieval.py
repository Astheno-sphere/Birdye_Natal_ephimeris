"""Medieval (Zoller) gates — every expected value from the source MD.

Direction derived from data first: terms tile 30 deg/sign, firdaria
sums 75, Fortune worked example LOT-0015 must recompute exactly.
"""
import datetime as dt

import pytest

from engine import medieval as med
from engine.natal import natal_chart

D = med.load()


def test_egyptian_terms_tile_each_sign():
    for sign, terms in D["egyptian_terms"]["terms"].items():
        assert sum(s for _, s in terms) == 30, sign
        assert len(terms) == 5


def test_term_ruler_examples():
    # Mars term in Gemini 17-24 (ZOD-0105); Mercury term 19 Aries (LOT-0047)
    assert med.term_ruler(60 + 22) == "mars"
    assert med.term_ruler(19.17) == "mercury"
    assert med.term_ruler(0.5) == "jupiter"  # Aries term 1


def test_chaldean_faces_match_six_worked_examples():
    assert med.decan_ruler(19.17) == "sun"        # LOT-0047
    assert med.decan_ruler(60 + 15) == "mars"     # ZOD-0105 (Gemini decan 2)
    assert med.decan_ruler(240 + 17) == "moon"    # LIFE-0164 (17 Sag)
    assert med.decan_ruler(120 + 5) == "saturn"   # TRAN-0032 Leo decan 1
    assert med.decan_ruler(180 + 15) == "saturn"  # TRAN-0032 Libra middle
    assert med.decan_ruler(240 + 25) == "saturn"  # TRAN-0032 Sag decan


def test_dignity_scoring_worked_almutens():
    # DEL-0057: 3 Aries -> Sun almuten with 7 (exalt 4 + trip 3)
    out = med.almuten_of_degree(3.0, "diurnal")
    assert out["almuten"] == ["sun"] and out["score"] == 7
    # DEL-0179: 16 Capricorn -> Mars almuten with 8 (exalt4+trip3+decan1)
    out2 = med.almuten_of_degree(270 + 16, "diurnal")
    assert out2["almuten"] == ["mars"] and out2["score"] == 8


def test_dignity_states():
    assert med.dignity_of("sun", 15.0, "diurnal")["state"] == "dignified"  # exalted Aries
    assert med.dignity_of("mars", 180 + 15, "diurnal")["detriment"] is True  # Mars in Libra
    assert med.dignity_of("sun", 180 + 15, "diurnal")["fall"] is True  # Sun in Libra
    assert med.dignity_of("jupiter", 0.5, "diurnal")["points"].get("term") == 2


def test_part_of_fortune_worked_example():
    # LOT-0015: Sun 304d46, Moon 341d17, Asc 342d39, diurnal -> 19d10 Aries
    sun = 304 + 46 / 60
    moon = 341 + 17 / 60
    asc = 342 + 39 / 60
    pof = med.part_of_fortune(asc, sun, moon, "diurnal")
    assert pof == pytest.approx(19 + 10 / 60, abs=0.02)
    # Spirit is reciprocal (LOT-0048)
    assert med.part_of_spirit(asc, sun, moon, "diurnal") == pytest.approx(
        med.part_of_fortune(asc, sun, moon, "nocturnal"))


def test_firdaria_cycles_sum_75_and_lookup():
    for sect in ("diurnal", "nocturnal"):
        assert sum(y for _, y in D["firdaria"][sect]) == 75
    assert med.firdaria_at(5, "diurnal")["period"] == "sun"
    assert med.firdaria_at(65, "diurnal")["period"] == "mars"  # TIME-0109: Mars 63-70
    assert med.firdaria_at(35, "nocturnal")["period"] == "mars"  # TIME-0109: 32-39
    f = med.firdaria_at(0.5, "diurnal")
    assert f["subperiod"] == "sun"  # Sun/Sun first (TIME-0108)


def test_profection_and_years_and_moiety():
    assert med.profected_longitude(10.0, 12) == pytest.approx(10.0)
    assert med.profected_longitude(10.0, 1) == pytest.approx(40.0)
    assert med.planetary_years("sun")["major"] == 120
    assert med.moiety("mars", "jupiter") == pytest.approx(8.5)  # PLA-0041


def test_alcabitius_differs_from_placidus_and_sect():
    when = dt.datetime(1990, 1, 1, 11, 0, tzinfo=dt.UTC)
    alc = natal_chart(when, 62.74, 7.16, "alcabitius")
    pla = natal_chart(when, 62.74, 7.16, "placidus")
    assert alc["ascendant"]["lon"] == pytest.approx(pla["ascendant"]["lon"], abs=0.01)
    assert abs(alc["house_cusps_lon"][1] - pla["house_cusps_lon"][1]) > 5.0
    sect = med.sect_of(alc["bodies"]["sun"]["lon"], alc["house_cusps_lon"])
    assert sect in ("diurnal", "nocturnal")
