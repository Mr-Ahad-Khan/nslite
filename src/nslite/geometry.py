import math
from typing import Sequence, Tuple, Union
import numpy as np

Number = Union[int, float]
Point2D = Union[Tuple[Number, Number], Sequence[Number]]


def distance_2d(p1: Point2D, p2: Point2D) -> float:
    """Calculate the straight-line Euclidean distance between two 2D points (x1, y1) and (x2, y2)."""
    if len(p1) != 2 or len(p2) != 2:
        raise ValueError("Each point must contain exactly 2 coordinates (x, y).")
    for pt, name in [(p1, "p1"), (p2, "p2")]:
        for coord in pt:
            if not isinstance(coord, (int, float)) or isinstance(coord, bool):
                raise ValueError(f"Coordinates in {name} must be numbers.")

    arr1 = np.array([float(p1[0]), float(p1[1])])
    arr2 = np.array([float(p2[0]), float(p2[1])])
    return float(np.linalg.norm(arr1 - arr2))


def triangle_area(a: Number, b: Number, c: Number) -> float:
    """Calculate the area of a triangle given the lengths of its three sides using Heron's formula."""
    for val, name in [(a, "a"), (b, "b"), (c, "c")]:
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            raise ValueError(f"Side length '{name}' must be a number.")
        if val <= 0:
            raise ValueError(f"Side length '{name}' must be positive.")

    side_a, side_b, side_c = float(a), float(b), float(c)
    if (side_a + side_b <= side_c) or (side_a + side_c <= side_b) or (side_b + side_c <= side_a):
        raise ValueError("The given side lengths do not satisfy the triangle inequality theorem.")

    s = (side_a + side_b + side_c) / 2.0
    area = math.sqrt(s * (s - side_a) * (s - side_b) * (s - side_c))
    return float(area)


def circle_area(radius: Number) -> float:
    """Calculate the area of a circle for a given radius."""
    if not isinstance(radius, (int, float)) or isinstance(radius, bool):
        raise ValueError("Radius must be a number.")
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return float(math.pi * (float(radius) ** 2))


def circle_circumference(radius: Number) -> float:
    """Calculate the circumference of a circle for a given radius."""
    if not isinstance(radius, (int, float)) or isinstance(radius, bool):
        raise ValueError("Radius must be a number.")
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return float(2 * math.pi * float(radius))
