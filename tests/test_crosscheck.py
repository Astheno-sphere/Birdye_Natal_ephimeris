"""Cross-check gates — Swiss vs JPL DE440s in J2000 frame."""
import datetime as dt

import pytest

from engine import crosscheck

pytestmark = pytest.mark.skipif(not crosscheck.available(),
                                reason="de440s.bsp not present locally")
REF = dt.datetime(2026, 12, 4, 11, 36, tzinfo=dt.timezone.utc)


def test_swiss_vs_jpl_j2000():
    out = crosscheck.compare(REF)
    assert abs(out["moon"]["diff_arcsec"]) < 2.0   # measured 0.22
    assert abs(out["sun"]["diff_arcsec"]) < 2.0    # measured 0.03
