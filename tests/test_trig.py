import pytest
import nslite


def test_sin_deg():
    assert nslite.sin_deg(0) == 0.0
    assert round(nslite.sin_deg(30), 4) == 0.5
    assert nslite.sin_deg(90) == 1.0
    assert nslite.sin_deg(180) == 0.0


def test_cos_deg():
    assert nslite.cos_deg(0) == 1.0
    assert round(nslite.cos_deg(60), 4) == 0.5
    assert nslite.cos_deg(90) == 0.0
    assert nslite.cos_deg(180) == -1.0


def test_tan_deg():
    assert nslite.tan_deg(0) == 0.0
    assert round(nslite.tan_deg(45), 4) == 1.0


def test_tan_deg_asymptote_error():
    with pytest.raises(ValueError, match="undefined"):
        nslite.tan_deg(90)
    with pytest.raises(ValueError, match="undefined"):
        nslite.tan_deg(270)
