# darshini-viz

**What if every chart had to make a point, instead of just showing numbers?**
darshini-viz is a small matplotlib library I built that beautifies ordinary charts: it applies one opinionated design system so any plot reads like an editorial graphic — whatever data you bring.

## The five charts

The library covers the everyday chart types. The *style* — typeface, no box, dotted gridlines, labels on the data, grey for context — is identical across all of them; only the **colour** changes to fit what a chart is arguing. The images below are just illustrative demos on made-up numbers.

### Line chart
`highlight()` — draw many series, colour only the one that's the story; the rest stay grey.
**Best for** change over an ordered axis (usually time) — several series moving together, where one of them is the point.

![line chart demo](assets/highlight.png)

### Bar chart
`ranked_bars()` — sorted horizontal bars with the value at the end of each, and one bar called out.
**Best for** comparing one measure across categories and ranking them — when the order and the size of the gaps are the story.

![bar chart demo](assets/ranked_bars.png)

### Scatter plot
`scatter_labeled()` — every point in the cloud, but only the few you name get a ring and a label.
**Best for** the relationship between two numeric variables — whether they move together, and which points break the pattern.

![scatter plot demo](assets/scatter.png)

### Histogram
`distribution()` — a histogram that colours only the region past a threshold you choose.
**Best for** the shape of a single variable — where values cluster, how spread out they are, and how many fall past a line.

![histogram demo](assets/distribution.png)

### Dumbbell plot
`paired_dots()` — two values per row joined by a bar with the gap printed on it, plus optional mean / standard-deviation bands.
**Best for** a before-and-after or two-group comparison per category, where the change — the gap — matters more than either value alone.

![dumbbell plot demo](assets/paired_dots.png)

## Install

```bash
pip install "git+https://github.com/DarshiniMH/visualizations.git@main"
```

Not on PyPI yet, so I install straight from GitHub — this works anywhere, including a Colab notebook. The only dependencies are matplotlib and numpy, and every function takes plain array-likes (lists, numpy arrays, pandas columns).

## Quickstart

Paste this and you get a chart — swap in your own arrays:

```python
import numpy as np
import darshini_viz as dv

x = np.arange(12)
series = {
    "Series A": np.linspace(3, 7, 12),
    "Series B": 5 + np.sin(x / 2),
}

fig, ax = dv.canvas()
ax.set_xlim(0, 11); ax.set_ylim(2, 8)
dv.highlight(ax, x, series, focus="Series A", accent=dv.TEAL)  # colour only Series A
dv.frame(fig, ax, "Line chart", "one series in focus, the rest as context")
dv.save(fig, "chart.png")
```

Every chart takes an `accent=` colour, so I match the colour to the story — `dv.CLAY` for a shortfall, `dv.GREEN` for good news, `dv.AMBER` to spotlight exceptions, or any hex.

## How it works

The point is that the style is a system I don't get to re-decide per chart; only the colour flexes.

1. **Grey is context, colour is the claim.** Everything not being argued about is grey, so the eye finds the point first.
2. **Colour is semantic, and per chart.** The skeleton is identical everywhere; the accent changes to fit the data.
3. **Labels sit on the data, never in a legend** — at the end of a line, next to a dot.
4. **No box. Dotted grey gridlines on one axis. Units in words on one tick. Only the extremes labelled.**

The palette is one muted, editorial saturation so the accents harmonise:

| Colour | For | | Colour | For |
|---|---|---|---|---|
| `TEAL` (default) | a steady claim | | `GREEN` | the good-news majority |
| `CLAY` | a shortfall | | `BLUE` | a cool / neutral series |
| `AMBER` | the exceptions | | `VIOLET` | a distinct marker |

## What's in the repo

| Path | What it is |
|---|---|
| `src/darshini_viz/core.py` | the whole library — one 200-line module |
| `tests/test_smoke.py` | smoke tests |
| `examples/` | a runnable notebook that applies the library to a real dataset |
| `assets/` | the demo images in this README |

## Notes & caveats

- **Not on PyPI yet** — install from GitHub.
- **matplotlib + numpy only, on purpose.** No maps or geographic charts; that needs a heavy geo dependency and I chose to keep the library small.
- **Fonts.** The house font is Lato; on a machine without it (like Colab) it falls back to DejaVu Sans. That's deliberate — a fallback chain beats a broken chart.

## What I took away

The hardest part wasn't drawing the charts — it was deciding what to *remove*. Once the style was fixed, every chart got easier, because I wasn't re-litigating fonts and gridlines each time; I only picked a colour. I also learned the difference between a script and a library the hard way: my charts looked right locally because I happened to have Lato installed, and fell back to a different font the moment anyone else ran them. A library has to work on someone else's machine, not just mine.

## License

[MIT](LICENSE)
