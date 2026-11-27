import pytest
import nslite


def test_mean_physics_pendulum_period():
    # Measured oscillation periods in seconds
    timings = [2.02, 2.05, 1.98, 2.01, 2.04]
    m = nslite.mean(timings)
    assert isinstance(m, float)
    assert round(m, 3) == 2.020


def test_mean_empty_error():
    with pytest.raises(ValueError, match="empty list"):
        nslite.mean([])


def test_mean_invalid_element():
    with pytest.raises(ValueError, match="All elements must be numbers"):
        nslite.mean([10, "bad", 12])  # type: ignore


def test_median_odd_and_even_exam_marks():
    odd_scores = [64, 78, 85, 92, 99]
    assert nslite.median(odd_scores) == 85.0
    even_scores = [64, 78, 84, 88, 92, 99]
    assert nslite.median(even_scores) == 86.0


def test_mode_rainfall_measurements():
    rainfall_mm = [12, 15, 12, 18, 12, 25, 30]
    res = nslite.mode(rainfall_mm)
    assert res == 12
    assert isinstance(res, (int, float))


def test_std_dev_and_variance_lab_samples():
    measurements = [10.0, 12.0, 14.0, 16.0, 18.0]
    var_val = nslite.variance(measurements)
    sd_val = nslite.std_dev(measurements)
    assert isinstance(var_val, float)
    assert isinstance(sd_val, float)
    assert round(var_val, 2) == 10.0
    assert round(sd_val, 3) == 3.162


def test_std_dev_single_element_error():
    with pytest.raises(ValueError, match="at least 2 numbers"):
        nslite.std_dev([42])


def test_num_range_temperatures():
    daily_highs_celsius = [18.5, 21.0, 24.5, 17.0, 22.0]
    r = nslite.num_range(daily_highs_celsius)
    assert isinstance(r, float)
    assert round(r, 2) == 7.5
