"""Viz gates — payload structure from gated data only."""
import datetime as dt
import json
import re

from viz.build_bird_eye import build

REF = dt.datetime(2026, 12, 4, 11, 36, tzinfo=dt.timezone.utc)


def test_bird_eye_payload():
    out = build(REF)
    html = out.read_text(encoding="utf-8")
    m = re.search(r"const P = (\{.*?\});", html, re.S)
    p = json.loads(m.group(1))
    assert len(p["rings"]["zodiac"]) == 12
    assert len(p["rings"]["manazil"]) == 28
    assert len(p["rings"]["decans"]) == 36
    assert len(p["rings"]["terms"]) == 60
    assert p["moon_mansion"] == 16  # REF sky: Moon 201.11 in manzil 16
    assert p["countdowns_h"]["next_manzil"] > 0
