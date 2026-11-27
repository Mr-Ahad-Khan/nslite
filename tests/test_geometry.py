import math
import pytest
import nslite


def test_distance_2d():
    # Distance between points (0, 0) and (3, 4) in meters
    d = nslite.distance_2d((0, 0), (3, 4))
    assert isinstance(d, float)
    assert d == 5.0


def test_distance_2d_invalid_shape():
    with pytest.raises(ValueError, match="2 coordinates"):
        nslite.distance_2d((1, 2, 3), (4, 5))  # type: ignore


def test_triangle_area_heron():
    # 3-4-5 right triangle has area 6.0
    area = nslite.triangle_area(3, 4, 5)
    assert isinstance(area, float)
    assert area == 6.0


def test_triangle_area_invalid_sides():
    with pytest.raises(ValueError, match="triangle inequality"):
        nslite.triangle_area(1, 2, 10)


def test_triangle_area_negative_or_zero():
    with pytest.raises(ValueError, match="must be positive"):
        nslite.triangle_area(0, 4, 5)


def test_circle_area_and_circumference():
    radius_cm = 7.0
    area = nslite.circle_area(radius_cm)
    circ = nslite.circle_circumference(radius_cm)
    assert isinstance(area, float)
    assert isinstance(circ, float)
    assert round(area, 2) == round(math.pi * 49, 2)
    assert round(circ, 2) == round(2 * math.pi * 7, 2)


def test_circle_negative_radius():
    with pytest.raises(ValueError, match="cannot be negative"):
        nslite.circle_area(-5)
    with pytest.raises(ValueError, match="cannot be negative"):
        nslite.circle_circumference(-5)
