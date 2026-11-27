from typing import Union
import numpy as np

Number = Union[int, float]


def _check_angle(angle_degrees: Number) -> float:
    if not isinstance(angle_degrees, (int, float)) or isinstance(angle_degrees, bool):
        raise ValueError("Angle must be a number representing degrees.")
    return float(angle_degrees)


def sin_deg(angle_degrees: Number) -> float:
    """Compute the sine of an angle given in degrees."""
    deg = _check_angle(angle_degrees)
    rad = np.radians(deg)
    res = float(np.sin(rad))
    # Clean up floating point near integer values like sin(180) = 0
    if abs(res) < 1e-15:
        return 0.0
    return res


def cos_deg(angle_degrees: Number) -> float:
    """Compute the cosine of an angle given in degrees."""
    deg = _check_angle(angle_degrees)
    rad = np.radians(deg)
    res = float(np.cos(rad))
    if abs(res) < 1e-15:
        return 0.0
    return res


def tan_deg(angle_degrees: Number) -> float:
    """Compute the tangent of an angle given in degrees."""
    deg = _check_angle(angle_degrees)
    normalized = (deg - 90) % 180
    if abs(normalized) < 1e-9:
        raise ValueError(f"Tangent is undefined for angle {angle_degrees}°.")
    rad = np.radians(deg)
    res = float(np.tan(rad))
    if abs(res) < 1e-15:
        return 0.0
    return res
