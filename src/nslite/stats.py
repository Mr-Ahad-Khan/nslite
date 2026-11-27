from typing import Iterable, List, Sequence, Union
import numpy as np
from scipy import stats as sp_stats

Number = Union[int, float]


def _to_clean_float_list(data: Sequence[Number]) -> List[float]:
    if not isinstance(data, (list, tuple)):
        raise ValueError("Data must be a list or tuple of numbers.")
    if len(data) == 0:
        raise ValueError("Cannot calculate statistics on an empty list.")
    cleaned: List[float] = []
    for item in data:
        if not isinstance(item, (int, float)) or isinstance(item, bool):
            raise ValueError(f"All elements must be numbers, got {type(item).__name__}.")
        cleaned.append(float(item))
    return cleaned


def mean(data: Sequence[Number]) -> float:
    """Return the arithmetic average of numbers in a list."""
    nums = _to_clean_float_list(data)
    result = float(np.mean(nums))
    return result


def median(data: Sequence[Number]) -> float:
    """Return the middle value of numbers in a list."""
    nums = _to_clean_float_list(data)
    result = float(np.median(nums))
    return result


def mode(data: Sequence[Number]) -> Union[int, float]:
    """Return the most frequently occurring value in a list."""
    nums = _to_clean_float_list(data)
    res = sp_stats.mode(nums, keepdims=False)
    val = float(res.mode)
    if val.is_integer():
        return int(val)
    return val


def std_dev(data: Sequence[Number]) -> float:
    """Return the sample standard deviation of numbers in a list."""
    nums = _to_clean_float_list(data)
    if len(nums) < 2:
        raise ValueError("Standard deviation requires at least 2 numbers.")
    result = float(np.std(nums, ddof=1))
    return result


def variance(data: Sequence[Number]) -> float:
    """Return the sample variance of numbers in a list."""
    nums = _to_clean_float_list(data)
    if len(nums) < 2:
        raise ValueError("Variance requires at least 2 numbers.")
    result = float(np.var(nums, ddof=1))
    return result


def num_range(data: Sequence[Number]) -> float:
    """Return the difference between the maximum and minimum numbers in a list."""
    nums = _to_clean_float_list(data)
    result = float(np.ptp(nums))
    return result
