"""Generate synthetic data and render three distribution histograms.

    python examples/demo.py   ->   examples/images/distributions.png
"""

from __future__ import annotations

import math
import random
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from simple_eda.plots import distribution_histogram


def make_data(seed: int = 7):
    """Three synthetic distributions: heights, salaries, exam scores."""
    rng = random.Random(seed)
    heights = [round(rng.gauss(172, 9), 1) for _ in range(1200)]
    salaries = [round(math.exp(rng.gauss(math.log(118_000), 0.26))
                      * rng.choice([0.8, 1.0, 1.0, 1.3, 1.7]) / 100) * 100
                for _ in range(1400)]
    scores = [max(0, min(100, round(rng.gauss(68, 14)))) for _ in range(1000)]
    return (pd.Series(heights, name="height_cm"),
            pd.Series(salaries, name="annual_base_salary"),
            pd.Series(scores, name="exam_score"))


def main() -> None:
    heights, salaries, scores = make_data()
    fig, axes = plt.subplots(1, 3, figsize=(16, 6.6))

    distribution_histogram(heights, bins=28, ax=axes[0], highlight=None,
                           color="#2a78d6", title="Adult heights",
                           subtitle="1,200 people", value_label="Height (cm)",
                           count_label="People", value_format="{:.0f}")
    distribution_histogram(salaries, bins=34, ax=axes[1], highlight="median",
                           color="#1f8a54", title="Current Annual Base Salary",
                           subtitle="1,400 employees",
                           value_label="Base salary (USD)",
                           count_label="Employees", value_format="${:,.0f}")
    distribution_histogram(scores, bins=24, ax=axes[2], highlight="mean",
                           color="#e34948", title="Exam scores",
                           subtitle="1,000 students", value_label="Score",
                           count_label="Students", value_format="{:.0f}")

    fig.tight_layout(w_pad=3)
    out = Path(__file__).parent / "images"
    out.mkdir(exist_ok=True)
    dest = out / "distributions.png"
    fig.savefig(dest, dpi=200, facecolor=fig.get_facecolor(), bbox_inches="tight")
    print(f"Saved {dest}")


if __name__ == "__main__":
    main()
