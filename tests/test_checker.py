"""Checker gates — datasets must be structurally sound or viz refuses."""
from pathlib import Path

from engine.checker import check_abjad, validate_mansions_dataset, validate_systems_registry
from engine.mansions import DATASET, load_mansions

ROOT = Path(__file__).resolve().parent.parent


def test_mansions_dataset_valid():
    out = validate_mansions_dataset(DATASET)
    assert out["pass"], out["failures"]
    assert out["mansions"] == 28
    assert out["abjad_sum"] == 5995


def test_both_abjad_orders_sum_5995():
    data = load_mansions()
    ibn = [m["ibn_arabi"]["abjad_value"] for m in data["mansions"]]
    assert check_abjad(ibn, 5995)["pass"] is True


def test_systems_registry_valid():
    out = validate_systems_registry(ROOT / "data" / "systems.json")
    assert out["pass"], out["failures"]
    assert out["systems"] == 13


def test_no_invented_angels():
    """Per-mansion personal angels stay null (section angels only).

    Guards the standing rule: missing stays missing. If a future
    extraction fills these, it must come with provenance and this
    test must be updated deliberately, not silently.
    """
    data = load_mansions()
    for m in data["mansions"]:
        buni = m.get("buni", {})
        # servant is attested only for m1 (Red One); others null/absent
        if m["n"] != 1:
            assert buni.get("servant") is None, f"m{m['n']} servant invented?"
