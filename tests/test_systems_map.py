"""Map gates — self-adjusting viz builders read registry + edges."""
import json

from viz.build_systems_map import build_map, build_tree, build_architecture


def test_systems_map_covers_registry():
    m = build_map()
    reg = json.load(open("data/systems.json", encoding="utf-8"))
    ids = {c["id"] for c in m["components"]}
    for s in reg["systems"]:
        assert s["slug"] in ids
    assert len(m["connections"]) >= 30
    assert any(c.get("variant") == "emphasis" for c in m["connections"])  # conflicts present


def test_tree_and_architecture_specs():
    t = build_tree()
    assert t["diagram_type"] == "tree"
    assert len(t["nodes"]) >= 25
    a = build_architecture()
    assert {c["id"] for c in a["components"]} >= {"l1", "l2", "l3", "l4", "l5"}
