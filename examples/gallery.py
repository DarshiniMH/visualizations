"""Render the five house charts from real Gapminder data, for the README and slides.

Data: Gapminder (life expectancy, GDP per person, population; 142 countries,
1952-2007), bundled here as examples/gapminder.csv. Run from the repo root:

    python examples/gallery.py

pandas is used only to slice the data; the library itself needs only matplotlib
and numpy, and every function takes plain array-likes.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import darshini_viz as dv

df = pd.read_csv("examples/gapminder.csv")
d07 = df[df.year == 2007]
years = sorted(df.year.unique())


def col(country, year, field):
    return df[(df.country == country) & (df.year == year)][field].iloc[0]


# 1. LINE -- highlight() -- many lines, one is the story ---------------------
line_countries = ["Japan", "United States", "China", "India"]
series = {c: df[df.country == c].sort_values("year").lifeExp.to_numpy()
          for c in line_countries}
fig, ax = dv.canvas(7.0, 4.3)
ax.set_xlim(1952, 2007); ax.set_ylim(35, 86)
ax.set_xticks([1952, 1970, 1990, 2007]); ax.set_yticks([40, 50, 60, 70, 80])
dv.highlight(ax, years, series, focus="China", accent=dv.TEAL)
dv.frame(fig, ax, "China nearly caught the West in fifty years",
         "Life expectancy at birth, 1952-2007", "Source: Gapminder",
         unit="years")
fig.subplots_adjust(top=0.755, bottom=0.165, left=0.07, right=0.80)
dv.save(fig, "examples/highlight.png"); plt.close(fig)

# 2. BAR -- ranked_bars() -- comparing magnitudes across categories ----------
bar_countries = ["Japan", "United States", "China", "Brazil", "India",
                 "South Africa", "Afghanistan", "Swaziland"]
bar_life = [round(col(c, 2007, "lifeExp")) for c in bar_countries]
fig, ax = dv.canvas(7.0, 4.3); ax.set_xlim(0, 94)
dv.ranked_bars(ax, bar_countries, bar_life, focus="Swaziland", accent=dv.CLAY)
ax.set_xticks([0, 20, 40, 60, 80])
ax.set_xticklabels(["0", "20", "40", "60", "80 years"], family=dv.FONT)
dv.frame(fig, ax, "Where you are born can cost forty years of life",
         "Life expectancy at birth, 2007", "Source: Gapminder",
         grid="x", spines=())
fig.subplots_adjust(top=0.775, bottom=0.155, left=0.205, right=0.95)
dv.save(fig, "examples/ranked_bars.png"); plt.close(fig)

# 3. SCATTER -- scatter_labeled() -- relationship between two variables -------
fig, ax = dv.canvas(7.0, 4.4)
ax.set_xscale("log"); ax.set_xlim(220, 70000); ax.set_ylim(37, 86)
dv.scatter_labeled(ax, d07.gdpPercap.to_numpy(), d07.lifeExp.to_numpy(),
                   list(d07.country),
                   show={"China", "Norway", "Vietnam", "Botswana"}, accent=dv.AMBER)
ax.set_xticks([1000, 10000, 50000])
ax.set_xticklabels(["$1,000", "$10,000", "$50,000 per person"], family=dv.FONT)
ax.set_yticks([40, 50, 60, 70, 80])
dv.frame(fig, ax, "Money buys longer life -- up to a point",
         "GDP per person against life expectancy, 2007", "Source: Gapminder",
         grid=None, spines=("bottom", "left"), ylab="Years of life")
fig.subplots_adjust(top=0.755, bottom=0.155, left=0.085, right=0.97)
dv.save(fig, "examples/scatter.png"); plt.close(fig)

# 4. HISTOGRAM -- distribution() -- one variable, with a threshold -----------
fig, ax = dv.canvas(7.0, 3.8); ax.set_xlim(37, 86)
dv.distribution(ax, d07.lifeExp.to_numpy(), bins=24, mark=70,
                mark_label="past 70", above=True, accent=dv.GREEN)
ax.set_xticks([40, 50, 60, 70, 80])
ax.set_xticklabels(["40", "50", "60", "70", "80 years"], family=dv.FONT)
dv.frame(fig, ax, "By 2007, most of the world lived past seventy",
         "Life expectancy across 142 countries, 2007", "Source: Gapminder",
         grid=None)
fig.subplots_adjust(top=0.74, bottom=0.19, left=0.05, right=0.97)
dv.save(fig, "examples/distribution.png"); plt.close(fig)

# 5. DUMBBELL -- paired_dots() -- two values per category, the gap is the point
pd_countries = ["United States", "Oman", "Vietnam", "China", "Indonesia",
                "India", "Zimbabwe"]
a52 = [col(c, 1952, "lifeExp") for c in pd_countries]
b07 = [col(c, 2007, "lifeExp") for c in pd_countries]
fig, ax = dv.canvas(7.0, 4.4)
ax.set_xlim(33, 90); ax.set_ylim(-0.8, len(pd_countries) + 0.6)
dv.paired_dots(ax, pd_countries, a52, b07, a_name="1952", b_name="2007",
               show_values=(0,), accent=dv.VIOLET)
ax.set_xticks([40, 60, 80]); ax.set_xticklabels(["40", "60", "80 years"], family=dv.FONT)
dv.frame(fig, ax, "Fifty years added decades of life -- except in a few places",
         "Life expectancy at birth, 1952 vs 2007", "Source: Gapminder",
         grid="x", spines=())
fig.subplots_adjust(top=0.755, bottom=0.145, left=0.185, right=0.96)
dv.save(fig, "examples/paired_dots.png"); plt.close(fig)

print("rendered 5 charts")
