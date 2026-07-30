"""Charts that argue a point: grey for context, one colour per claim.

The *style* is a fixed system -- one typeface, one title hierarchy, no box,
dotted grey gridlines, labels on the data. The *colour* is chosen per chart to
match what the data is about: pass ``accent=`` a hue from the semantic palette
(TEAL, CLAY, AMBER, GREEN, BLUE, VIOLET) or any hex. Grey always means context.
"""
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Resolve a real font chain so charts look identical on a clean install, not
# just on the machine they were built on. "Lato" first, then graceful fallbacks.
matplotlib.rcParams["font.sans-serif"] = ["Lato", "Helvetica Neue", "Arial",
                                          "Liberation Sans", "DejaVu Sans"]

PAPER, INK = "#FFFFFF", "#121212"                      # ground, type
FAINT, MUTED, GRID, SUB = "#BDBDBD", "#8F8F8F", "#C9C9C9", "#6E6E6E"  # context greys

# Semantic accents -- one muted, editorial hue family. Pick per chart by meaning.
TEAL = ACCENT = "#0C7F76"   # default claim / steady improvement
CLAY = "#C0492E"            # alarm, a shortfall, heat
AMBER = "#C67B18"           # attention, the exceptions
GREEN = "#3E8E5A"           # growth, the good-news majority
BLUE = "#2E6F9E"            # cool, calm, the past
VIOLET = "#6A4C93"          # a distinct editorial marker

FONT, DOT = "sans-serif", (0, (1, 3))

__all__ = ["canvas", "frame", "highlight", "ranked_bars", "scatter_labeled",
           "distribution", "paired_dots", "label_point", "threshold", "save"]


def canvas(w=7.0, h=4.4, dpi=170):
    """A blank figure already set to the house ground colour."""
    fig, ax = plt.subplots(figsize=(w, h), dpi=dpi)
    fig.patch.set_facecolor(PAPER); ax.set_facecolor(PAPER)
    return fig, ax


def frame(fig, ax, title, subtitle=None, source=None, unit=None, grid="y",
          zero=False, spines=("bottom",), ylab=None, xlab=None, source_pad=0.185):
    """Strip the box, dot the gridlines, set the title block and source note."""
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(s in spines)
        if s in spines:
            ax.spines[s].set_color(MUTED); ax.spines[s].set_linewidth(0.9)
    if zero:
        ax.spines["bottom"].set_visible(False)
        ax.axhline(0, color=INK, lw=1.0, zorder=5)
    if grid in ("y", "both"):
        ax.yaxis.grid(True, color=GRID, lw=0.7, ls=DOT, zorder=0)
    if grid in ("x", "both"):
        ax.xaxis.grid(True, color=GRID, lw=0.7, ls=DOT, zorder=0)
    ax.set_axisbelow(True); ax.tick_params(length=0, colors=SUB, labelsize=9)
    for lb in ax.get_xticklabels() + ax.get_yticklabels(): lb.set_family(FONT)
    _t(ax, 0, 1.235, title, 13.5, INK, weight="bold")
    if subtitle: _t(ax, 0, 1.145, subtitle, 9.5, SUB)
    if unit: _t(ax, 0, 1.025, unit, 8.8, SUB)
    if ylab: _t(ax, 0, 1.025, ylab, 9.2, INK, weight="bold")
    if xlab: _t(ax, 1.0, -0.135, xlab, 9.2, INK, weight="bold", ha="right")
    if source: _t(ax, 0, -source_pad, source, 8, SUB)


def _t(ax, x, y, s, size, color, weight="normal", ha="left"):
    """Place text in axes coordinates, so long strings are never clipped."""
    return ax.text(x, y, s, transform=ax.transAxes, ha=ha, va="bottom",
                   fontsize=size, fontweight=weight, family=FONT, color=color)


def _spread(values, gap):
    """Push overlapping labels apart, tallest first, by a minimum gap."""
    ys = np.asarray(values, dtype=float).copy()
    order = np.argsort(-ys)
    for i in range(1, len(order)):
        hi, lo = order[i - 1], order[i]
        if ys[hi] - ys[lo] < gap: ys[lo] = ys[hi] - gap
    return ys


def highlight(ax, x, series, focus, pad=0.02, gap=None, accent=None):
    """Draw every series but colour only `focus`; label the line ends."""
    accent = accent or ACCENT
    names = list(series)
    span = np.ptp(ax.get_ylim())
    ys = _spread([series[n][-1] for n in names], gap or span * 0.062)
    xoff = np.ptp(ax.get_xlim()) * pad
    for name, ylab in zip(names, ys):
        on = name == focus
        ax.plot(x, series[name], color=accent if on else FAINT,
                lw=2.4 if on else 1.4, zorder=4 if on else 2,
                solid_capstyle="round")
        ax.text(x[-1] + xoff, ylab, name.upper() if on else name,
                color=accent if on else MUTED, va="center", family=FONT,
                fontsize=10 if on else 9, zorder=4,
                fontweight="bold" if on else "normal")


def ranked_bars(ax, labels, values, focus=None, fmt="{:,.0f}", accent=None):
    """Horizontal, sorted, with each value printed at the end of its bar."""
    accent = accent or ACCENT
    order = np.argsort(values)
    labels = [labels[i] for i in order]; values = np.asarray(values)[order]
    ax.barh(np.arange(len(labels)), values, height=0.72, zorder=3,
            color=[accent if l == focus else FAINT for l in labels])
    ax.set_yticks(np.arange(len(labels)))
    ax.set_yticklabels(labels, family=FONT, fontsize=9.5)
    for i, (label, v) in enumerate(zip(labels, values)):
        on = label == focus
        ax.text(v + np.ptp(ax.get_xlim()) * 0.012, i, fmt.format(v), zorder=5,
                va="center", fontsize=9, family=FONT, color=accent if on else SUB,
                fontweight="bold" if on else "normal")
    ax.tick_params(axis="y", colors=INK)


def scatter_labeled(ax, x, y, names=None, show=(), rings=True, alpha=0.85,
                    accent=None):
    """Every point in ink; only the named few get a coloured ring and a name."""
    accent = accent or ACCENT
    ax.scatter(x, y, s=16, color=INK, alpha=alpha, edgecolor="none", zorder=3)
    idx = [i for i, n in enumerate(names if names is not None else []) if n in show]
    if not idx: return
    span = np.ptp(ax.get_ylim())
    ys = _spread([y[i] for i in idx], span * 0.052)
    for j, i in enumerate(idx):
        if rings:
            ax.scatter([x[i]], [y[i]], s=74, facecolor="none", edgecolor=accent,
                       lw=1.5, zorder=5)
            ax.scatter([x[i]], [y[i]], s=13, color=accent, zorder=6)
        ax.text(x[i], ys[j] + span * 0.030, names[i], ha="center", zorder=6,
                fontsize=8.8, fontweight="bold", family=FONT, color=accent)


def distribution(ax, values, bins=28, mark=None, mark_label=None, above=True,
                 accent=None):
    """A histogram that colours only the region under discussion."""
    accent = accent or ACCENT
    counts, edges = np.histogram(values, bins=bins)
    mids = (edges[:-1] + edges[1:]) / 2
    cols = [accent] * len(mids) if mark is None else \
           [accent if ((m >= mark) == above) else FAINT for m in mids]
    ax.bar(mids, counts, width=(edges[1] - edges[0]) * 0.92, color=cols, zorder=3)
    ax.set_yticks([])
    if mark is None: return
    ax.axvline(mark, color=INK, lw=0.9, zorder=5)
    if mark_label:
        ax.set_ylim(0, max(counts) * 1.20)      # headroom so the label clears the bars
        ax.text(mark + np.ptp(ax.get_xlim()) * 0.01, max(counts) * 1.06,
                mark_label, fontsize=8.8, family=FONT, color=INK, va="bottom", zorder=6)


def paired_dots(ax, labels, a, b, a_name="A", b_name="B", accent=None, start=None,
                show_delta=True, bands=False):
    """Two dots joined by a thick rounded bar; the gap is printed on the bar.

    Set bands=True to shade each series' mean +/- one standard deviation, with a
    line at the mean -- a compact reference for where each group typically sits.
    """
    accent = accent or ACCENT
    start = start or VIOLET
    a = np.asarray(a, dtype=float); b = np.asarray(b, dtype=float)
    y = np.arange(len(labels))[::-1]
    if bands:
        for s, col in ((a, start), (b, accent)):
            m, sd = s.mean(), s.std()
            ax.axvspan(m - sd, m + sd, color=col, alpha=0.07, zorder=0)
            ax.axvline(m, color=col, lw=1.1, alpha=0.5, zorder=1)
    for i, yy in enumerate(y):
        ax.plot([a[i], b[i]], [yy, yy], color="#DADADA", lw=7.5,
                solid_capstyle="round", zorder=2)
        if show_delta:
            ax.text((a[i] + b[i]) / 2, yy, f"Δ {abs(b[i] - a[i]):.0f}",
                    ha="center", va="center", fontsize=7, family=FONT,
                    color=SUB, zorder=3)
    ax.scatter(a, y, s=95, color=start, edgecolor=PAPER, lw=1.0, zorder=4)
    ax.scatter(b, y, s=95, color=accent, edgecolor=PAPER, lw=1.0, zorder=5)
    ax.set_yticks(y); ax.set_yticklabels(labels, family=FONT, fontsize=9)
    ax.tick_params(axis="y", colors=INK)
    for val, name, col in ((a, a_name, start), (b, b_name, accent)):
        ax.text(val.mean(), len(labels) - 0.4, name, ha="center", va="bottom",
                fontsize=9, fontweight="bold", family=FONT, color=col)


def label_point(ax, x, y, text, dy=0.03, bold=True):
    """Name a single point, normally the peak or the latest value."""
    ax.text(x, y + dy * np.ptp(ax.get_ylim()), text, ha="center", fontsize=9,
            family=FONT, color=INK, zorder=6,
            fontweight="bold" if bold else "normal")


def threshold(ax, xv, text, frac=0.96):
    """A vertical rule that explains itself."""
    y0, y1 = ax.get_ylim()
    ax.axvline(xv, color=INK, lw=0.9, zorder=4)
    ax.text(xv + np.ptp(ax.get_xlim()) * 0.02, y0 + (y1 - y0) * frac, text,
            fontsize=8.8, family=FONT, color=INK, va="top", zorder=6)


def save(fig, path, **kw):
    """Save on the house ground, so nothing comes out transparent."""
    fig.savefig(path, facecolor=PAPER, **kw)
