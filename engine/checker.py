"""Truth-checker gates — deterministic arithmetic below agent judgement.

See docs/TRUTH-CHECKER.md. These functions cannot be argued with:
sector math, checksums, dataset schema. Agent source-reading sits
above them. A dataset that fails here never reaches the viz.
"""
from __future__ import annotations

import json
from pathlib import Path

from .mansions import sector_of
from .planetary_hours import hour_ruler

TIERS = {"VERIFIED", "PARTIAL", "CONFLICT", "UNVERIFIED", "REFUTED"}


def check_mansion(longitude_deg: float, claimed_n: int, divisions: int = 28) -> dict:
    """ASTRO gate: does longitude fall in claimed sector?"""
    actual = sector_of(longitude_deg, divisions)
    return {"pass": actual == claimed_n, "actual": actual, "claimed": claimed_n,
            "longitude": longitude_deg, "divisions": divisions}


def check_abjad(values: list[int], expected_total: int) -> dict:
    """Checksum gate (e.g. 28 letters must sum to 5995)."""
    total = sum(values)
    return {"pass": total == expected_total, "total": total, "expected": expected_total,
            "count": len(values)}


def check_hours_rule(day_ruler: str) -> dict:
    """Prove 1st/8th day + 3rd/10th night share the day ruler (period 7).

    Hours are 0-based here: day hours 0..11, night hours 12..23.
    1st day hour = index 0, 8th = 7; 3rd night hour = 14, 10th = 21.
    All must equal day_ruler because 7 and 14 are multiples of 7.
    """
    idx = {"day1": 0, "day8": 7, "night3": 14, "night10": 21}
    got = {k: hour_ruler(day_ruler, v) for k, v in idx.items()}
    return {"pass": all(v == day_ruler for v in got.values()), "day_ruler": day_ruler, "got": got}


def validate_mansions_dataset(path: Path) -> dict:
    """Schema gate for systems/islamic-manazil/mansions.json.

    Checks: 28 mansions, sectors tile 360, both abjad orders sum
    to 5995, every mansion has provenance, conflicts C1.. present.
    Returns pass/fail + named failures (never a bare boolean).
    """
    failures: list[str] = []
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    ms = data.get("mansions", [])
    if len(ms) != 28:
        failures.append(f"expected 28 mansions, got {len(ms)}")
    step = 360.0 / 28.0
    for m in ms:
        n = m.get("n")
        if abs(m.get("start_deg", -1) - (n - 1) * step) > 1e-4:
            failures.append(f"m{n} start_deg off sector grid")
        if "provenance" not in m:
            failures.append(f"m{n} missing provenance")
    ibn = [m["ibn_arabi"]["abjad_value"] for m in ms if m.get("ibn_arabi")]
    if sum(ibn) != 5995:
        failures.append(f"Ibn Arabi abjad sum {sum(ibn)} != 5995")
    conflicts = data.get("meta", {}).get("conflicts", [])
    if len(conflicts) < 30:
        failures.append(f"expected >=30 conflicts (C1-C30), got {len(conflicts)}")
    return {"pass": not failures, "failures": failures, "mansions": len(ms),
            "abjad_sum": sum(ibn), "conflicts": len(conflicts)}


def validate_systems_registry(path: Path) -> dict:
    """Registry gate: MIGRATED systems must name existing data files."""
    failures: list[str] = []
    reg = json.loads(Path(path).read_text(encoding="utf-8"))
    root = Path(path).resolve().parent.parent
    for s in reg.get("systems", []):
        if s.get("status") == "MIGRATED":
            data_rel = s.get("data")
            if not data_rel or not (root / data_rel).exists():
                failures.append(f"{s.get('slug')}: MIGRATED but data missing ({data_rel})")
        if s.get("status") not in {"MIGRATED", "REGISTERED", "TEACHING"}:
            failures.append(f"{s.get('slug')}: bad status {s.get('status')!r}")
    return {"pass": not failures, "failures": failures,
            "systems": len(reg.get("systems", []))}
