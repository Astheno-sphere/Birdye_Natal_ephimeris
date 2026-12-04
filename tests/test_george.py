"""George cross-check gates — secondary synthesis verified vs primaries."""
from engine import hellenistic as h


def test_george_chart1_releasing_reproduced():
    # George Ch.34 Chart I, Fortune in Leo: boundaries 19/39/47/62/74
    cases = [(10, "Leo", "sun"), (25, "Virgo", "mercury"), (42, "Libra", "venus"),
             (55, "Scorpio", "mars"), (65, "Sagittarius", "jupiter")]
    for age, sign, ruler in cases:
        out = h.zodiacal_releasing("Leo", age)
        assert out["l1_sign"] == sign and out["l1_ruler"] == ruler
