import cmath
from typing import List, Sequence, Tuple, Union
import numpy as np

Number = Union[int, float]
ComplexOrFloat = Union[float, complex]


def solve_quadratic(a: Number, b: Number, c: Number) -> Tuple[ComplexOrFloat, ComplexOrFloat]:
    """Solve ax^2 + bx + c = 0 and return roots (root1, root2)."""
    for val, name in [(a, "a"), (b, "b"), (c, "c")]:
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            raise ValueError(f"Coefficient {name} must be a number.")
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in a quadratic equation.")

    disc = b**2 - 4 * a * c
    if disc >= 0:
        r1 = (-b + disc**0.5) / (2 * a)
        r2 = (-b - disc**0.5) / (2 * a)
        return float(r1), float(r2)
    else:
        sqrt_disc = cmath.sqrt(disc)
        r1_c = (-b + sqrt_disc) / (2 * a)
        r2_c = (-b - sqrt_disc) / (2 * a)
        return complex(r1_c), complex(r2_c)


def solve_linear(a: Number, b: Number) -> float:
    """Solve ax + b = 0 for x."""
    for val, name in [(a, "a"), (b, "b")]:
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            raise ValueError(f"Parameter {name} must be a number.")
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero in ax + b = 0.")
    return float(-b / a)


def eval_polynomial(coefficients: Sequence[Number], x: Number) -> float:
    """Evaluate polynomial with coefficients [a_n, ..., a_1, a_0] at point x."""
    if not isinstance(coefficients, (list, tuple)) or len(coefficients) == 0:
        raise ValueError("Coefficients must be a non-empty list or tuple of numbers.")
    if not isinstance(x, (int, float)) or isinstance(x, bool):
        raise ValueError("Value x must be a number.")

    clean_coeffs: List[float] = []
    for c in coefficients:
        if not isinstance(c, (int, float)) or isinstance(c, bool):
            raise ValueError("All coefficients must be numbers.")
        clean_coeffs.append(float(c))

    poly = np.poly1d(clean_coeffs)
    return float(poly(float(x)))
