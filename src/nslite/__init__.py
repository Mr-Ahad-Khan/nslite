"""nslite - School math tools powered by NumPy and SciPy."""

from nslite.stats import (
    mean,
    median,
    mode,
    std_dev,
    variance,
    num_range,
)
from nslite.algebra import (
    solve_quadratic,
    solve_linear,
    eval_polynomial,
)
from nslite.trig import (
    sin_deg,
    cos_deg,
    tan_deg,
)
from nslite.geometry import (
    distance_2d,
    triangle_area,
    circle_area,
    circle_circumference,
)

__version__ = "0.1.0"

__all__ = [
    "mean",
    "median",
    "mode",
    "std_dev",
    "variance",
    "num_range",
    "solve_quadratic",
    "solve_linear",
    "eval_polynomial",
    "sin_deg",
    "cos_deg",
    "tan_deg",
    "distance_2d",
    "triangle_area",
    "circle_area",
    "circle_circumference",
]
