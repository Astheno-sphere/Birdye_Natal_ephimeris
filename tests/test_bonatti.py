"""Bonatti gates — variant differences vs Albohali pinned (X11, BN-C1)."""
from engine import bonatti, longevity as lon


def _chart(bodies, asc=0.0):
    cusps = [(asc + 30.0 * i) % 360.0 for i in range(12)]
    return {"bodies": {k: {"lon": v} for k, v in bodies.items()},
            "house_cusps_lon": cusps, "ascendant": {"lon": asc}}


def test_bonatti_sun_fit_11th_any_gender():
    # Sun in 11th house (Aquarius from Asc 0 Aries: 300-330), feminine? Aquarius masculine;
    # use Pisces 11th from Asc 30 Taurus: cusps 30..; Sun 330 Pisces (feminine) in 11th
    chart = _chart({"sun": 335.0, "moon": 100.0, "jupiter": 335.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=30.0)
    out = bonatti.find_hilaj_bonatti(chart, "diurnal", 80.0, 50.0, "new")
    assert out["hilaj"] == "sun"  # Bonatti: 11th fit regardless of sign gender


def test_albohali_rejects_same_sun():
    # Same Sun: Pisces feminine sign fails Albohali gender rule for Sun
    chart = _chart({"sun": 335.0, "moon": 100.0, "jupiter": 335.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=30.0)
    out = lon.find_hyleg(chart, "diurnal", 80.0, 50.0, "new")
    assert out["hyleg"] != "sun"  # X11 variant difference


def test_alcochoden_both_methods_reported():
    chart = _chart({"sun": 10.0, "moon": 100.0, "jupiter": 12.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=0.0)
    out = bonatti.alcochoden_both(10.0, chart, "diurnal")
    assert "method_a_proximity" in out and "method_b_fixed_order" in out
    # Jupiter at 12 Aries: term lord of 10 Aries is Mercury (Egyptian 12-19)? 10 Aries term = Venus (6-11)
    # Method B first checks term lord Venus — Venus 160 Leo trines 10 Aries? sep 150 no. Jupiter domicile? Aries domicile Mars.
    # Either way both keys exist and agree flag is boolean
    assert isinstance(out["agree"], bool)
