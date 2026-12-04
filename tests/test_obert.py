"""Obert cross-check gates — Dorothean triplicities + almuten scoring."""
from engine import medieval as med


def test_triplicity_table_matches_dorothean():
    # Obert Ch.14: fire Sun/Jupiter/Saturn, air Saturn/Mercury/Jupiter,
    # earth Venus/Moon/Mars, water Venus/Mars/Moon
    assert med.triplicity_rulers("Aries", "diurnal") == ["sun", "jupiter", "saturn"]
    assert med.triplicity_rulers("Gemini", "diurnal") == ["saturn", "mercury", "jupiter"]
    assert med.triplicity_rulers("Taurus", "diurnal") == ["venus", "moon", "mars"]
    assert med.triplicity_rulers("Cancer", "diurnal") == ["venus", "mars", "moon"]


def test_almuten_scoring_consistency():
    # 5/4/3/2/1 scoring: Jupiter at 10 Cancer diurnal = exaltation 4
    out = med.dignity_of("jupiter", 100.0, "diurnal")
    assert out["points"]["exaltation"] == 4
    alm = med.almuten_of_degree(100.0, "diurnal")
    # Moon: domicile 5 + triplicity (water day Venus/Mars/Moon participating 3) = 8
    assert alm["almuten"] == ["moon"] and alm["score"] == 8
