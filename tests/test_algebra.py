import pytest
import nslite


def test_solve_quadratic_real_roots():
    # x^2 - 5x + 6 = 0 -> roots 3.0 and 2.0
    r1, r2 = nslite.solve_quadratic(1, -5, 6)
    assert isinstance(r1, float)
    assert isinstance(r2, float)
    assert {round(r1, 2), round(r2, 2)} == {2.0, 3.0}


def test_solve_quadratic_complex_roots():
    # x^2 + 4 = 0 -> roots 2j and -2j
    r1, r2 = nslite.solve_quadratic(1, 0, 4)
    assert isinstance(r1, complex)
    assert isinstance(r2, complex)
    assert {r1, r2} == {2j, -2j}


def test_solve_quadratic_zero_a_error():
    with pytest.raises(ValueError, match="cannot be zero"):
        nslite.solve_quadratic(0, 4, 2)


def test_solve_linear():
    # 2x - 8 = 0 -> x = 4.0
    res = nslite.solve_linear(2, -8)
    assert isinstance(res, float)
    assert res == 4.0


def test_solve_linear_zero_a():
    with pytest.raises(ValueError, match="cannot be zero"):
        nslite.solve_linear(0, 5)


def test_eval_polynomial():
    # 2x^2 + 3x + 1 at x = 2 -> 2*(4) + 3*(2) + 1 = 15.0
    ans = nslite.eval_polynomial([2, 3, 1], 2)
    assert isinstance(ans, float)
    assert ans == 15.0


def test_eval_polynomial_empty_error():
    with pytest.raises(ValueError, match="non-empty"):
        nslite.eval_polynomial([], 2)
