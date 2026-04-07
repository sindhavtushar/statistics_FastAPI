"""
Custom descriptive statistics module
"""

import math
from typing import Iterable, List, Union

Number = Union[int, float]


def _validate(values: Iterable[Number]) -> List[Number]:
    """Convert input to list and validate it's not empty."""
    try:
        vals = list(values)
    except TypeError:
        raise TypeError("Input must be an iterable of numbers")

    if len(vals) == 0:
        raise ValueError("Input cannot be empty")

    return vals


def mean(values: Iterable[Number]) -> float:
    vals = _validate(values)
    return sum(vals) / len(vals)


def median(values: Iterable[Number]) -> float:
    vals = sorted(_validate(values))
    n = len(vals)
    mid = n // 2

    if n % 2 == 0:
        return (vals[mid - 1] + vals[mid]) / 2
    return vals[mid]


def mode(values: Iterable[Number]) -> List[Number]:
    vals = _validate(values)

    counts = {}
    for val in vals:
        counts[val] = counts.get(val, 0) + 1

    max_count = max(counts.values())

    # Detect amodal (all frequencies equal and >1 unique values)
    if len(counts) > 1 and len(set(counts.values())) == 1:
        return []  # consistent return type

    return [k for k, v in counts.items() if v == max_count]


def data_range(values: Iterable[Number]) -> Number:
    vals = _validate(values)
    return max(vals) - min(vals)


def variance(values: Iterable[Number], sample_data: bool = False) -> float:
    vals = _validate(values)

    if sample_data and len(vals) < 2:
        raise ValueError("Sample variance requires at least two data points")

    m = mean(vals)
    squared_diff = [(x - m) ** 2 for x in vals]

    if sample_data:
        return sum(squared_diff) / (len(vals) - 1)
    return sum(squared_diff) / len(vals)


def std_dev(values: Iterable[Number], sample_data: bool = False) -> float:
    return math.sqrt(variance(values, sample_data=sample_data))