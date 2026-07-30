# darshini-viz

**What if every chart had to make a point, instead of just showing numbers?**
darshini-viz is a small matplotlib library I built that enforces exactly one visual argument per chart.

## The five charts

Each is rendered on real [Gapminder](https://www.gapminder.org/) data. The style — typeface, no box, dotted gridlines, labels on the data, grey for context — is identical across all five; only the **colour** changes to fit what the chart is arguing.

### 1. `highlight()` — line
Many series, one is the story: everyone greyed except China, whose life expectancy climbed **29 years** and nearly caught the West.

![highlight — life expectancy lines, China in colour](assets/highlight.png)

### 2. `ranked_bars()` — bar
Sorted magnitudes with one bar in colour. In 2007, a life in Japan ran **43 years** longer than one in Swaziland.

![ranked_bars — 2007 life expectancy, Swaziland highlighted](assets/ranked_bars.png)

### 3. `scatter_labeled()` — scatter
A grey cloud where only a few points get named — the exceptions that make the point *"money buys longer life, up to a point."*

![scatter_labeled — GDP vs life expectancy, exceptions ringed](assets/scatter.png)

### 4. `distribution()` — histogram
Colours only the region past a threshold. By 2007, **58%** of countries were past 70.

![distribution — life expectancy histogram past 70 in colour](assets/distribution.png)

### 5. `paired_dots()` — dumbbell
Two values per row joined by a bar with the gap printed on it. Most countries gained decades between 1952 and 2007 — **Zimbabwe lost 5**.

![paired_dots — 1952 vs 2007 dumbbell with mean bands](assets/paired_dots.png)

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
| `assets/` | the five chart images in this README |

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
