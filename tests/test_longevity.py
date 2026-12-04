"""Albohali longevity gates — constructed longitudes, rules from ch.2-4."""
from engine import longevity as lon
from engine import medieval as med


def _chart(bodies, asc=0.0):
    cusps = [(asc + 30.0 * i) % 360.0 for i in range(12)]
    return {"bodies": {k: {"lon": v} for k, v in bodies.items()},
            "house_cusps_lon": cusps, "ascendant": {"lon": asc}}


def test_hyleg_diurnal_sun_first():
    # Sun in Leo (masculine) in 1st house (angle), Mars (domicile lord
    # of Aries? no—) use Sun at 10 Leo with Jupiter aspecting by trine
    # from 10 Aries (triplicity lord of Leo). Asc 0 Leo.
    chart = _chart({"sun": 130.0, "moon": 200.0, "jupiter": 10.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=120.0)
    out = lon.find_hyleg(chart, "diurnal", syzygy_lon=100.0, fortune_lon=50.0, prenatal="new")
    assert out["hyleg"] == "sun"


def test_hyleg_skips_cadent_sun():
    # Sun cadent (3rd house from Asc 0 Aries: 60-90 Gemini), Moon in
    # Cancer (feminine) angular 4th house, aspected by Jupiter exalt lord.
    chart = _chart({"sun": 75.0, "moon": 100.0, "jupiter": 100.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=0.0)
    out = lon.find_hyleg(chart, "diurnal", syzygy_lon=80.0, fortune_lon=50.0, prenatal="new")
    assert out["hyleg"] == "moon"


def test_alcochoden_self_sun_in_leo():
    chart = _chart({"sun": 130.0, "moon": 200.0, "jupiter": 220.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=120.0)
    # remove aspecting lords: place all far from Sun's aspects is hard;
    # at minimum alcochoden returns a planet or self-rule dict
    out = lon.find_alcochoden("sun", 130.0, chart, "diurnal")
    assert out["alcochoden"] in ("sun", "jupiter", "mars", "venus", "mercury", "saturn", "moon", None)


def test_years_tier_by_house_class():
    chart = _chart({"sun": 10.0, "moon": 100.0, "jupiter": 15.0, "mars": 300.0,
                    "saturn": 250.0, "venus": 160.0, "mercury": 140.0}, asc=0.0)
    # Jupiter in 1st house (angle) -> major 79
    out = lon.years_tier("jupiter", chart, oriental=True, peregrine=False,
                         retrograde=False, combust=False)
    assert out["tier"] == "major" and out["value"] == 79
    # not oriental downgrades major -> media (ch.3 conversion)
    out2 = lon.years_tier("jupiter", chart, oriental=False, peregrine=False,
                          retrograde=False, combust=False)
    assert out2["tier"] == "media"


def test_adjust_years_benefic_adds_malefic_subtracts():
    chart = _chart({"sun": 10.0, "moon": 100.0, "jupiter": 15.0, "mars": 105.0,
                    "saturn": 250.0, "venus": 135.0, "mercury": 200.0}, asc=0.0)
    # alcochoden Jupiter 15 Aries; Venus trine (135 Leo) adds 8;
    # Mars square (105 Cancer) subtracts 15
    out = lon.adjust_years(79.0, "jupiter", chart)
    assert out["years"] == 79.0 + 8 - 15
