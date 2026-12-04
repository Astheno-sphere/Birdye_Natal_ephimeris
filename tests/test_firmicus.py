"""Firmicus gates — X13 terms variants, X14 Leo decan variant."""
from engine import firmicus as fm, medieval as med


def test_terms_egyptian_except_three_signs():
    # Aries identical to Egyptian
    assert fm.term_ruler(3.0) == med.term_ruler(3.0) == "jupiter"
    # Gemini 17 deg: Firmicus Venus (13-18), Egyptian Mars (18-24 boundary: 17 -> Venus 12-16? Egyptian Venus 12-17 span5 -> 12..17)
    # Egyptian Gemini: Mercury 0-6, Jupiter 6-12, Venus 12-17, Mars 17-24, Saturn 24-30
    assert fm.term_ruler(60.0 + 17.5) == "venus"   # Firmicus Venus 12-18
    assert med.term_ruler(60.0 + 17.5) == "mars"   # Egyptian Mars from 17


def test_decan_leo_variant_x14():
    leo3 = 120.0 + 25.0
    assert fm.decan_ruler(leo3) == "venus"
    assert med.decan_ruler(leo3) == "mars"
    # all other decans agree
    for i in range(36):
        lon = i * 10.0 + 5.0
        if abs(lon - leo3) < 1:
            continue
        assert fm.decan_ruler(lon) == med.decan_ruler(lon), lon
