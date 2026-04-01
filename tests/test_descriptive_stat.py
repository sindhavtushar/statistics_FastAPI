"""Testing module for descriptive statistics module"""

import pytest
from py_statistics import descriptive_stats as destat


def test_total():
    assert destat.total([1, 2, 3, 4, 5, 6]) == 21


def test_total_empty():
    assert destat.total([]) == 0


def test_mean_basic():
    assert destat.mean([1, 2, 3, 4, 5, 6]) == 3.5


def test_mean_single():
    assert destat.mean([5]) == 5


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        destat.mean([])


def test_median_odd():
    assert destat.median([3, 1, 2]) == 2


def test_median_even():
    assert destat.median([1, 2, 3, 4]) == 2.5