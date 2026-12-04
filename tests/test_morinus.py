"""Morinus gates — determination hierarchy ordering."""
from engine import morinus


def _chart(bodies, asc=0.0):
    cusps = [(asc + 30.0 * i) % 360.0 for i in range(12)]
    return {"bodies": {k: {"lon": v} for k, v in bodies.items()},
            "house_cusps_lon": cusps, "ascendant": {"lon": asc}}


def test_hierarchy_position_before_ruler():
    # House 10 cusp = 270 Capricorn (ruler Saturn); Jupiter in 10th at 275
    chart = _chart({"sun": 10.0, "moon": 100.0, "jupiter": 275.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0})
    out = morinus.determiners_for_house(chart, 10, "diurnal")
    ranks = [(d["planet"], d["rank"]) for d in out["determiners"]]
    assert ranks[0] == ("jupiter", 1)
    assert ("saturn", 2) in ranks
    assert out["outcomes"] == morinus.OUTCOMES
