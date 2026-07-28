# darshini-viz

A tiny matplotlib wrapper. It is a design system, not a plotting engine.

## Rules
- Ground is white. Font is Lato with a sans fallback.
- The style system (type, weights, gridlines, no box, labels on data) is fixed.
  Only colour varies: grey is always context; the claim colour is chosen per chart
  from the semantic palette (TEAL default, CLAY, AMBER, GREEN, BLUE, VIOLET), passed
  as `accent=`. All accents share one muted, editorial saturation so they harmonise.
- Never add a legend to any chart function. Labels go on the data.
- No box; dotted grey gridlines; units in words on one tick; label extremes only.

## Scope
- Five house charts: highlight (line), ranked_bars (bar), scatter_labeled
  (scatter), distribution (histogram), paired_dots (dumbbell).
  Support: canvas, frame, label_point, threshold, save. Kept deliberately small.

## Constraints
- src/ layout. Import name uses underscores (darshini_viz), install name uses hyphens.
- Dependencies are matplotlib and numpy only. Do not add pandas as a hard dependency.
- Functions take array-likes and return None after drawing on a passed-in `ax`.

## Commands
- Install: python -m pip install -e .
- Tests: pytest -q
- Build: python -m build && python -m twine check dist/*
- Demo: examples/gapminder_presentation.ipynb (Colab notebook)
