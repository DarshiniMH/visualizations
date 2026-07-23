"""Horizontal distribution histograms for EDA (pandas + matplotlib only)."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter

__all__ = ["distribution_histogram", "THEMES"]

# Validated, colour-blind-safe theme tokens.
THEMES = {
    "light": {"surface": "#fcfcfb", "ink": "#0b0b0b", "sub": "#52514e",
              "muted": "#898781", "grid": "#e1e0d9", "axis": "#c3c2b7",
              "series": "#2a78d6", "accent": "#f2a900", "accent_ink": "#3a2c00"},
    "dark": {"surface": "#1a1a19", "ink": "#ffffff", "sub": "#c3c2b7",
             "muted": "#898781", "grid": "#2c2c2a", "axis": "#383835",
             "series": "#3987e5", "accent": "#eda100", "accent_ink": "#1a1400"},
}


def _series(data, column):
    """Coerce a Series / DataFrame+column / sequence to a clean numeric Series."""
    if isinstance(data, pd.DataFrame):
        if column is None:
            raise ValueError("`column` is required when `data` is a DataFrame.")
        s = data[column]
    elif isinstance(data, pd.Series):
        s = data
    else:
        s = pd.Series(list(data))
    return pd.to_numeric(s, errors="coerce").dropna()


def distribution_histogram(data, column=None, *, bins=30, theme="light",
                           color=None, highlight="median", title=None,
                           subtitle=None, value_label=None, count_label="Count",
                           value_format="{:,.0f}", ax=None):
    """Draw a horizontal histogram of ``data`` with a highlighted statistic.

    ``data`` may be a Series, a DataFrame (with ``column``), or a numeric
    sequence. ``highlight`` is ``"median"``, ``"mean"``, a number, or ``None``.
    Returns ``(fig, ax)``.
    """
    t = THEMES[theme]
    s = _series(data, column)
    if s.empty:
        raise ValueError("No numeric data to plot.")

    lo, hi = float(s.min()), float(s.max())
    step = (hi - lo) / bins or 1.0
    edges = [lo + step * i for i in range(bins + 1)]
    counts = pd.cut(s, bins=edges, include_lowest=True).value_counts(sort=False)
    centers = [(iv.left + iv.right) / 2 for iv in counts.index]

    if ax is None:
        fig, ax = plt.subplots(figsize=(6.4, 6.2))
    else:
        fig = ax.figure

    # Theme: recessive grid, thin axes, muted ticks.
    fig.set_facecolor(t["surface"])
    ax.set_facecolor(t["surface"])
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(t["axis"])
    ax.tick_params(colors=t["muted"], labelcolor=t["sub"], length=0)
    ax.xaxis.grid(True, color=t["grid"], linewidth=1.0)
    ax.set_axisbelow(True)

    ax.barh(centers, counts.to_numpy(), height=step * 0.86,
            color=color or t["series"], edgecolor=t["surface"],
            linewidth=0.6, zorder=2)

    # Highlight band (a single, direct-labelled summary statistic).
    stat = {"median": s.median(), "mean": s.mean()}.get(highlight, highlight)
    if isinstance(stat, (int, float)):
        name = highlight.upper() if isinstance(highlight, str) else "VALUE"
        ax.axhspan(stat - step * 0.48, stat + step * 0.48,
                   color=t["accent"], zorder=3)
        ax.text(counts.max() * 0.015, stat, f"{name}  {value_format.format(stat)}",
                va="center", ha="left", color=t["accent_ink"], fontsize=9,
                fontweight="bold", zorder=4)

    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: value_format.format(v)))
    ax.set_xlabel(count_label, color=t["sub"], fontsize=9)
    if value_label:
        ax.set_ylabel(value_label, color=t["sub"], fontsize=9)
    if subtitle:
        ax.text(0, 1.02, subtitle, transform=ax.transAxes, color=t["sub"],
                fontsize=9.5, va="bottom")
    if title:
        ax.text(0, 1.075, title, transform=ax.transAxes, color=t["ink"],
                fontsize=13, fontweight="bold", va="bottom")
    return fig, ax
