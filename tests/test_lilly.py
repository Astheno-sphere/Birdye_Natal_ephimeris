"""Lilly gates — points cross-verified vs Zoller; face examples confirm Chaldean sequence."""
import pytest

from engine import lilly, medieval as med


def test_points_identical_to_zoller():
    assert lilly.POINTS == {"house": 5, "exaltation": 4, "triplicity": 3, "term": 2, "face": 1}
    # Jupiter in Cancer diurnal: exaltation 4 (Zoller worked almuten DEL-0057 basis)
    out = lilly.essential_dignity("jupiter", 100.0, "diurnal")
    assert out["dignities"]["exaltation"] == 4


def test_lilly_face_examples_confirm_chaldean_sequence():
    # Lilly ch.19.3: Mars first 10 Aries, Mercury first 10 Taurus
    assert med.decan_ruler(5.0) == "mars"
    assert med.decan_ruler(35.0) == "mercury"
    assert lilly.essential_dignity("mars", 5.0, "diurnal")["dignities"]["face"] == 1


def test_mars_water_triplicity_day_and_night():
    for sect in ("diurnal", "nocturnal"):
        out = lilly.essential_dignity("mars", 220.0, sect)  # Scorpio
        assert out["dignities"].get("triplicity") == 3


def test_accidental_worked_example_spot():
    # Book 2 worked example: Saturn in 3rd house, retrograde, slow, occidental, peregrine
    out = lilly.accidental_score(3, direct=False, swift=False, oriental=False,
                                 combust=False, peregrine=True)
    # fortitudes: 3rd house 1 + free from combustion 5 = 6 (matches Lilly's 6)
    assert out["fortitudes"] == 6
    # debilities: peregrine 5 + retrograde 5 + occidental 2 = 12 (+slow 2 in Lilly = 14; slow not modelled)
    assert out["debilities"] == 12


def test_naibod():
    assert lilly.naibod_years(0.9855556) == pytest.approx(1.0, abs=0.001)
    assert lilly.naibod_years(30.0) == pytest.approx(30.44, abs=0.01)
