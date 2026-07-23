"""Core exploratory data analysis helpers."""

from __future__ import annotations


def summarize(data):
    """Return a simple summary of a numeric sequence.

    Parameters
    ----------
    data:
        An iterable of numbers.

    Returns
    -------
    dict
        Basic descriptive statistics (count, min, max, mean).
    """
    values = list(data)
    if not values:
        return {"count": 0, "min": None, "max": None, "mean": None}

    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": sum(values) / len(values),
    }
