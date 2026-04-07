"""Testing module for descriptive statistics module"""

import pytest
from py_statistics import descriptive_stats as destat


# -----------------------
# Mean
# -----------------------

def test_mean_basic():
    assert destat.mean([1, 2, 3, 4, 5, 6]) == 3.5

def test_mean_single():
    assert destat.mean([5]) == 5

def test_mean_empty_raises():
    with pytest.raises(ValueError):
        destat.mean([])


# -----------------------
# Median
# -----------------------

def test_median_odd():
    assert destat.median([3, 1, 2]) == 2

def test_median_even():
    assert destat.median([1, 2, 3, 4]) == 2.5

def test_median_empty():
    with pytest.raises(ValueError):
        destat.median([])


# -----------------------
# Mode
# -----------------------

def test_mode_empty():
    with pytest.raises(ValueError):
        destat.mode([])

def test_mode_amodal():
    assert destat.mode([1, 2, 3, 4]) == []

def test_mode_single_element():
    assert destat.mode([5]) == [5]

def test_mode_all_identical():
    assert destat.mode([7, 7, 7, 7]) == [7]

def test_mode_single_mode():
    assert destat.mode([1, 2, 2, 3]) == [2]

def test_mode_multiple_modes():
    result = destat.mode([1, 1, 2, 2, 3])
    assert set(result) == {1, 2}

def test_mode_negative_numbers():
    assert destat.mode([-1, -1, 0, 1]) == [-1]

def test_mode_floats():
    assert destat.mode([1.1, 2.2, 1.1]) == [1.1]

def test_mode_mixed_types():
    result = destat.mode([1, '1', 1])
    assert result == [1]

def test_mode_large_dataset():
    data = list(range(1000)) + [500] * 10
    assert destat.mode(data) == [500]

def test_mode_unhashable_elements():
    with pytest.raises(TypeError):
        destat.mode([[1], [1], [2]])


# -----------------------
# Range
# -----------------------

def test_range_basic():
    assert destat.data_range([1, 2, 3, 4]) == 3

def test_range_single():
    assert destat.data_range([5]) == 0

def test_range_empty():
    with pytest.raises(ValueError):
        destat.data_range([])


# -----------------------
# Variance
# -----------------------

def test_variance_population():
    data = [1, 2, 3, 4]
    assert destat.variance(data) == pytest.approx(1.25)

def test_variance_sample():
    data = [1, 2, 3, 4]
    assert destat.variance(data, sample_data=True) == pytest.approx(1.6666667)

def test_variance_single_sample_error():
    with pytest.raises(ValueError):
        destat.variance([5], sample_data=True)

def test_variance_empty():
    with pytest.raises(ValueError):
        destat.variance([])


# -----------------------
# Standard Deviation
# -----------------------

def test_std_dev_population():
    data = [1, 2, 3, 4]
    assert destat.std_dev(data) == pytest.approx(1.1180339887)

def test_std_dev_sample():
    data = [1, 2, 3, 4]
    assert destat.std_dev(data, sample_data=True) == pytest.approx(1.2909944487)


# -----------------------
# Iterable Support
# -----------------------

def test_tuple_input():
    assert destat.mean((1, 2, 3)) == 2

def test_generator_input():
    gen = (i for i in range(1, 4))
    assert destat.mean(gen) == 2