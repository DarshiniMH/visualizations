# simple-eda-project

A tiny, installable exploratory data analysis (EDA) visualization library built
on **pandas + matplotlib**. Its centrepiece is `distribution_histogram` — a
horizontal histogram of a distribution with a highlighted summary statistic
(median / mean), styled after clean editorial distribution charts.

![Three distribution histograms](examples/images/distributions.png)

## Project layout

```
simple-eda-project/
├── src/
│   └── simple_eda/
│       ├── __init__.py
│       ├── core.py
│       └── plots.py      # the visualization library
├── examples/
│   └── demo.py           # generates data + renders 3 charts
├── README.md
├── pyproject.toml
└── LICENSE
```

## Install

```bash
pip install -e .
```

This pulls in `pandas` and `matplotlib` and makes `simple_eda` importable.

## Usage

```python
from simple_eda import distribution_histogram

fig, ax = distribution_histogram(
    df,                       # a DataFrame, Series, or numeric sequence
    column="annual_base_salary",
    highlight="median",       # "median" | "mean" | a number | None
    color="#1f8a54",
    title="Current Annual Base Salary",
    value_format="${:,.0f}",
)
fig.savefig("salary.png")
```

## Run the demo

```bash
python examples/demo.py      # -> examples/images/distributions.png
```

The demo synthesises three distributions (heights, salaries, exam scores) and
renders them as horizontal histograms — no external data required.
