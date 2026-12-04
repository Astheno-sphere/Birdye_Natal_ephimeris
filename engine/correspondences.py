"""Correspondence graph — the neural weave over 4,686 CORR records.

Source: systems/correspondence-graph/data.json (full text in inbox/).
Rules adopted from source §1: authorities stay separate; recurrence
is mechanical repetition, not proof; not-located != absent.
"""
from __future__ import annotations

import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "systems" / "correspondence-graph" / "data.json"
_D = json.loads(DATA.read_text(encoding="utf-8"))
RECORDS = _D["records"]
RECURRENCE = _D["recurrence_index"]
COATTEST = _D["authority_coattestation"]
SYSTEM_LINKS = _D["meta"]["system_links"]


def query(body: str | None = None, category: str | None = None,
          authority: str | None = None) -> list[dict]:
    out = RECORDS
    if body:
        out = [r for r in out if r["body"].lower() == body.lower()]
    if category:
        out = [r for r in out if category.lower() in r["category"].lower()]
    if authority:
        out = [r for r in out if r["authority"].lower() == authority.lower()]
    return out


def find(text: str) -> list[dict]:
    """Reverse retrieval: correspondence wording -> bodies/authorities."""
    t = text.lower()
    return [r for r in RECORDS if t in r["correspondence"].lower()]


def recurrent(body: str, min_authorities: int = 3) -> list[dict]:
    return [r for r in RECURRENCE
            if r["body"].lower() == body.lower() and r["count"] >= min_authorities]


def weave() -> dict:
    """Neural graph: authority nodes weighted by shared wordings,
    each linked to its Birdye system where migrated."""
    nodes = [{"authority": a, "system": SYSTEM_LINKS.get(a),
              "records": _D["meta"]["authority_counts"][a]}
             for a in _D["meta"]["authority_counts"]]
    return {"nodes": nodes, "edges": COATTEST}
