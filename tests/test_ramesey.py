"""Ramesey gates — Ptolemaic terms variant pinned vs Lilly/Zoller Egyptian."""
import json
from pathlib import Path

from engine import medieval as med, ptolemy as pt, ramesey

ROOT = Path(__file__).resolve().parent.parent
ZOL = json.loads((ROOT / "systems/western-medieval-zoller/data.json").read_text())


def test_aries_term_boundaries_ptolemaic():
    # Ramesey ch.8: Jupiter 0-6, Venus 6-14, Mercury 14-21 in Aries
    assert pt.term_ruler(3.0, "ptolemaic") == "jupiter"
    assert pt.term_ruler(10.0, "ptolemaic") == "venus"
    assert pt.term_ruler(18.0, "ptolemaic") == "mercury"
    # Egyptian variant differs at 13 Aries (Mercury, not Venus)
    assert med.term_ruler(13.0) == "mercury"
    assert pt.term_ruler(13.0, "ptolemaic") == "venus"


def test_exaltation_degrees_match_zoller():
    signs = {s["sign"]: s for s in ZOL["signs"]}
    ex = signs["Aries"]["exaltation"]
    assert ex["planet"] == "sun" and ex["degree"] == 19
    ex2 = signs["Taurus"]["exaltation"]
    assert ex2["planet"] == "moon" and ex2["degree"] == 3


def test_ramesey_dignity_uses_ptolemaic_terms():
    # Venus at 13 Aries: term dignity under Ramesey, not under Zoller
    assert ramesey.essential_dignity("venus", 13.0, "diurnal")["dignities"].get("term") == 2
    assert med.dignity_of("venus", 13.0, "diurnal")["points"].get("term") is None


def test_faces_aries_chaldean():
    assert [med.decan_ruler(d) for d in (5.0, 15.0, 25.0)] == ["mars", "sun", "venus"]
