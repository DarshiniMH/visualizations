# darshini-viz

Charts that argue a point.

Most plotting libraries make every dataset look the same. This one enforces a small set
of rules about what to remove and what to label, so every chart makes an argument
instead of just displaying numbers.

![highlight chart example](examples/highlight.png)

## Install

```bash
pip install darshini-viz
```

Or straight from GitHub (handy in a Colab notebook):

```bash
pip install "git+https://github.com/DarshiniMH/visualizations.git"
```

## Use

```python
import numpy as np
import darshini_viz as dv

x = [1952, 1970, 1990, 2007]
series = {"Japan": ..., "United States": ..., "China": ..., "India": ...}

fig, ax = dv.canvas()
ax.set_xlim(1952, 2007); ax.set_ylim(35, 86)
dv.highlight(ax, x, series, focus="China", accent=dv.TEAL)
dv.frame(fig, ax, "China nearly caught the West in fifty years",
         "Life expectancy at birth, 1952-2007",
         source="Source: Gapminder", unit="years")
dv.save(fig, "lifeexp.png")
```

Every chart takes an `accent=` colour. The *style* is fixed; you choose the
*colour* to fit what the chart is about — `dv.CLAY` for a shortfall, `dv.GREEN`
for good news, `dv.AMBER` to spotlight exceptions, or any hex you like.

Works with pandas too — every function takes array-likes (lists, numpy arrays,
pandas Series), so no adapter is needed:

```python
import pandas as pd
df = pd.read_csv("gapminder.csv")
d07 = df[df.year == 2007]
dv.ranked_bars(ax, list(d07.country), list(d07.lifeExp), focus="Swaziland")
```

## Charts

Four everyday chart types, plus one that isn't in the usual toolkit:

| Function | Use it for | Kind |
|---|---|---|
| `highlight()` | Many lines, one of which is the story | line |
| `ranked_bars()` | Comparing magnitudes across categories | bar |
| `scatter_labeled()` | How two variables relate, naming a few points | scatter |
| `distribution()` | How one variable is spread, with a threshold | histogram |
| `paired_dots()` | Two values per category, where the gap is the point | dumbbell |

Support: `canvas()`, `frame()`, `label_point()`, `threshold()`, `save()`.

See [`examples/gallery.py`](examples/gallery.py) for all five rendered on real
Gapminder data.

## Design rules

The *style* is a fixed system; only *colour* changes from chart to chart.

1. **Grey is always context, colour is always the claim.** Whatever isn't being argued
   about is grey (`#BDBDBD`). Your eye finds the argument before you read a word.
2. **Colour is semantic, and per chart.** The skeleton is identical everywhere, but the
   accent is chosen to match the data — a shortfall gets clay red, good news gets green,
   exceptions get amber. So the five charts read as one family without looking uniform.
3. **No legends.** Labels sit on the data — at the end of the line, next to the point.
   A legend forces the reader to look away and come back.
4. **No box.** Top, right and usually left spines are removed. The frame isn't data.
5. **Gridlines are dotted and grey**, and only on the axis you actually read across.
6. **Units are words, on one tick.** "80 years" once, not "80" repeated.
7. **Label the extremes, not everything.** The peak and the latest value carry the story.

The semantic palette (all one muted, editorial saturation so they harmonise):

| Name | Hex | Use it for |
|---|---|---|
| `TEAL` (default) | `#0C7F76` | a steady claim or improvement |
| `CLAY` | `#C0492E` | alarm, a shortfall |
| `AMBER` | `#C67B18` | attention, the exceptions |
| `GREEN` | `#3E8E5A` | growth, the good-news majority |
| `BLUE` | `#2E6F9E` | cool, calm, the past |
| `VIOLET` | `#6A4C93` | a distinct marker |

## Development

```bash
python -m pip install -e .
python examples/gallery.py
pytest -q
```

## License

MIT
