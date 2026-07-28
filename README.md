# darshini-viz

**Charts that argue a point** — a tiny matplotlib design system where every chart makes
an argument instead of just showing numbers.

![the five charts](assets/gallery.png)

Most plotting libraries make every dataset look the same. `darshini-viz` fixes the
*style* — one typeface, no box, dotted gridlines, labels sitting on the data, grey for
context — and lets you pick **one colour per chart** to match what it's arguing.

## Install

```bash
pip install "git+https://github.com/DarshiniMH/visualizations.git"
```

> Not on PyPI yet, so install straight from GitHub — this works anywhere, including a
> Colab notebook. Only dependencies are matplotlib and numpy.

## Quick start

A complete, runnable example — paste it and you get a chart:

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
dv.highlight(ax, years, lifeexp, focus="China", accent=dv.TEAL)   # colour only China
dv.frame(fig, ax, "China nearly caught up in fifty years",
         "Life expectancy at birth", source="Source: Gapminder", unit="years")
dv.save(fig, "china.png")
```

Every chart takes an `accent=` colour, so you choose the colour to fit the story:
`dv.CLAY` for a shortfall, `dv.GREEN` for good news, `dv.AMBER` to spotlight exceptions —
or any hex you like.

## The five charts

Four everyday chart types, plus one that isn't in the usual toolkit. Each is shown below
on real [Gapminder](https://www.gapminder.org/) data.

<table>
<tr>
<td width="50%"><img src="assets/highlight.png" alt="highlight"><br>
<b><code>highlight()</code></b> — line. Many series, one coloured; the rest greyed.</td>
<td width="50%"><img src="assets/ranked_bars.png" alt="ranked_bars"><br>
<b><code>ranked_bars()</code></b> — bar. Sorted magnitudes, one highlighted.</td>
</tr>
<tr>
<td width="50%"><img src="assets/scatter.png" alt="scatter_labeled"><br>
<b><code>scatter_labeled()</code></b> — scatter. A grey cloud; only a few points named.</td>
<td width="50%"><img src="assets/distribution.png" alt="distribution"><br>
<b><code>distribution()</code></b> — histogram. Colours only the region past a threshold.</td>
</tr>
<tr>
<td width="50%"><img src="assets/paired_dots.png" alt="paired_dots"><br>
<b><code>paired_dots()</code></b> — dumbbell. Two values per row; the gap is the point.</td>
<td width="50%"><b>Support:</b> <code>canvas()</code>, <code>frame()</code>,
<code>label_point()</code>, <code>threshold()</code>, <code>save()</code>.<br><br>
See <a href="examples/gapminder_presentation.ipynb">the notebook</a> to reproduce all
five in Colab.</td>
</tr>
</table>

## The idea

The *style* is a fixed system; only *colour* changes from chart to chart.

- **Grey is always context, colour is always the claim.** Whatever isn't being argued
  about is grey, so your eye finds the point before you read a word.
- **Colour is semantic, per chart.** The skeleton is identical everywhere; the accent is
  chosen to match the data. So the five read as one family without looking uniform.
- **No legends** — labels sit on the data. **No box.** **Dotted grey gridlines**, on one
  axis. **Units in words**, on one tick. **Label the extremes**, not everything.

The palette (all one muted, editorial saturation, so they harmonise):

| Name | Use it for | | Name | Use it for |
|---|---|---|---|---|
| `TEAL` (default) | a steady claim | | `GREEN` | good-news majority |
| `CLAY` | alarm, a shortfall | | `BLUE` | cool, the past |
| `AMBER` | the exceptions | | `VIOLET` | a distinct marker |

## Development

```bash
python -m pip install -e .
pytest -q
```

## License

MIT
