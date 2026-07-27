import matplotlib
matplotlib.use("Agg")
import numpy as np
import darshini_viz as dv


def test_public_api_is_exported():
    for name in ("canvas", "frame", "highlight", "ranked_bars", "scatter_labeled",
                 "distribution", "paired_dots", "save"):
        assert hasattr(dv, name)


def test_highlight_draws_one_line_per_series():
    fig, ax = dv.canvas()
    ax.set_xlim(0, 3); ax.set_ylim(0, 10)
    series = {"a": np.array([1, 2, 3]), "b": np.array([4, 5, 6])}
    dv.highlight(ax, np.array([0, 1, 2]), series, focus="a")
    assert len(ax.lines) == 2


def test_ranked_bars_sorts_ascending():
    fig, ax = dv.canvas()
    ax.set_xlim(0, 10)
    dv.ranked_bars(ax, ["x", "y", "z"], [5, 1, 9], focus="z")
    heights = [p.get_width() for p in ax.patches]
    assert heights == sorted(heights)


def test_paired_dots_draws_two_dots_per_row():
    fig, ax = dv.canvas()
    ax.set_xlim(0, 100)
    dv.paired_dots(ax, ["p", "q"], [10, 20], [40, 30], a_name="then", b_name="now")
    # one PathCollection of "a" dots and one of "b" dots
    assert len(ax.collections) == 2
