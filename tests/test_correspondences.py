"""Correspondence-graph gates — census vs source §1/§4, weave sanity."""
from engine import correspondences as corr


def test_census_matches_source():
    assert len(corr.RECORDS) == 4686
    assert len({r["id"] for r in corr.RECORDS}) == 4686
    assert len(corr.query(authority="Lilly")) == 1419
    assert len(corr.query(authority="Valens")) == 343
    assert len(corr.query(body="North Node")) > 0


def test_recurrence_mechanical_not_doctrinal():
    rec = corr.recurrent("Saturn", min_authorities=5)
    wordings = {r["correspondence"] for r in rec}
    assert "masculine" in wordings  # 5 authorities, mechanical repetition
    sun = corr.recurrent("Sun", min_authorities=6)
    assert any(r["correspondence"] == "gold" for r in sun)


def test_reverse_retrieval():
    hits = corr.find("spleen")
    bodies = {h["body"] for h in hits}
    # Saturn dominant (7 records); Moon also attests spleen (2) — data, not assumption
    assert bodies == {"Saturn", "Moon"}
    assert sum(1 for h in hits if h["body"] == "Saturn") > sum(1 for h in hits if h["body"] == "Moon")


def test_weave_links_migrated_systems():
    w = corr.weave()
    by_auth = {n["authority"]: n for n in w["nodes"]}
    assert by_auth["Valens"]["system"] == "western-hellenistic-valens"
    assert by_auth["Ptolemy"]["system"] == "greek-ptolemy"
    assert by_auth["Lilly"]["system"] == "western-renaissance-lilly"  # round 7 closure
    assert w["edges"][0]["shared_wordings"] >= w["edges"][-1]["shared_wordings"]
