"""Cardan gates — index integrity against the pushed full text."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "systems/western-renaissance-cardan/data.json").read_text())
TEXT = (ROOT / "inbox/western--cardan-seven-segments.md").read_text(encoding="utf-8")


def test_index_matches_full_text():
    found = re.findall(r"^#### \d+\.\d+\.\d+\. Aphorism (\d+)\.(\d+):", TEXT, re.M)
    assert len(found) == 243 == len(DATA["aphorism_index"])
    assert [(int(a), int(b)) for a, b in found] == [
        (x["chapter"], x["n"]) for x in DATA["aphorism_index"]]


def test_numbering_contiguous_per_chapter():
    from collections import defaultdict
    bych = defaultdict(list)
    for x in DATA["aphorism_index"]:
        bych[x["chapter"]].append(x["n"])
    assert sorted(bych) == list(range(1, 10))
    for ns in bych.values():
        assert ns == list(range(1, max(ns) + 1))


def test_index_lines_point_at_headings():
    lines = TEXT.splitlines()
    for x in DATA["aphorism_index"][:20] + DATA["aphorism_index"][-5:]:
        assert f"Aphorism {x['chapter']}.{x['n']}:" in lines[x["line"] - 1]
