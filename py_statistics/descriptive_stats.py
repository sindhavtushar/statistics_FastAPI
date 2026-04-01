"""
Custom descriptive statistics module
"""

def total(values):
    result = 0
    for val in values:
        result += val
    return result


def mean(values):
    if len(values) == 0:
        raise ValueError("Cannot calculate mean of empty list")
    return total(values) / len(values)


def median(values):
    if not isinstance(values, (list, tuple)):
        raise TypeError("Input must be a list or tuple")

    values = sorted(values)
    n = len(values)

    if n == 0:
        raise ValueError("Cannot calculate median of empty list")

    mid = n // 2

    if n % 2 == 0:
        return (values[mid - 1] + values[mid]) / 2
    else:
        return values[mid]