# darshini-viz

**What if every chart had to make a point, instead of just showing numbers?**
darshini-viz is a small matplotlib library I built that enforces exactly one visual argument per chart.

![My five house charts, one design language](assets/gallery.png)
<sup>The five charts, rendered on Gapminder life-expectancy data.</sup>

## What it does

I wanted charts that argue a claim the way good newspaper graphics do — where your eye lands on the point before you read a word. So I fixed the *style* and made *colour* the only thing that changes, chosen per chart to fit the story. Grey always means context; the one colour is the claim. The result is five charts that read as one family:

| Function | I reach for it when… | Kind |
|---|---|---|
| `highlight()` | many lines and one of them is the story | line |
| `ranked_bars()` | I'm comparing magnitudes across categories | bar |
| `scatter_labeled()` | a relationship where a few points deserve names | scatter |
| `distribution()` | one variable with a threshold worth arguing about | histogram |
| `paired_dots()` | two values per row and the gap is the point | dumbbell |

On the Gapminder demo they surface the story without me labelling everything: China gained **29 years** of life expectancy from 1952 to 2007, **58%** of countries crossed **70**, and Zimbabwe *lost* **5 years** while Oman gained **38**.

## Install

```bash
pip install "git+https://github.com/DarshiniMH/visualizations.git"
```

Not on PyPI yet, so I install straight from GitHub — this works anywhere, including a Colab notebook. The only dependencies are matplotlib and numpy.

## Quickstart

Paste this and you get a chart:

```python
import numpy as np
import darshini_viz as dv

years = np.arange(1952, 2008, 5)
lifeexp = {
    "China":         [44, 51, 45, 58, 63, 64, 66, 67, 69, 70, 72, 73],
    "United States": [68, 69, 70, 71, 71, 73, 75, 75, 76, 77, 77, 78],
}

fig, ax = dv.canvas()
ax.set_xlim(1952, 2007); ax.set_ylim(40, 82)
dv.highlight(ax, years, lifeexp, focus="China", accent=dv.TEAL)  # colour only China
dv.frame(fig, ax, "China nearly caught up in fifty years",
         "Life expectancy at birth", source="Source: Gapminder", unit="years")
dv.save(fig, "china.png")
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
| `CLAY` | a shortfall | | `BLUE` | the past |
| `AMBER` | the exceptions | | `VIOLET` | a distinct marker |

## What's in the repo

| Path | What it is |
|---|---|
| `src/darshini_viz/core.py` | the whole library — one 200-line module |
| `tests/test_smoke.py` | smoke tests |
| `examples/gapminder_presentation.ipynb` | a Colab notebook that reproduces all five charts |
| `assets/` | the images in this README |

## Notes & caveats

- **Not on PyPI yet** — install from GitHub.
- **matplotlib + numpy only, on purpose.** No maps or geographic charts; that needs a heavy geo dependency and I chose to keep the library small.
- **Fonts.** The house font is Lato; on a machine without it (like Colab) it falls back to DejaVu Sans. That's deliberate — a fallback chain beats a broken chart.
- **The Gapminder demo data stops at 2007**, so it's historical, not current.

## What I took away

The hardest part wasn't drawing the charts — it was deciding what to *remove*. Once the style was fixed, every chart got easier, because I wasn't re-litigating fonts and gridlines each time; I only picked a colour. I also learned the difference between a script and a library the hard way: my charts looked right locally because I happened to have Lato installed, and fell back to a different font the moment anyone else ran them. A library has to work on someone else's machine, not just mine.

## References

- Data: [Gapminder](https://www.gapminder.org/)
- License: [MIT](LICENSE)
