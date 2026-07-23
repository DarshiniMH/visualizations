# simple-eda-project

A minimal exploratory data analysis (EDA) package.

## Project layout

```
simple-eda-project/
├── src/
│   └── simple_eda/
│       ├── __init__.py
│       └── core.py
├── README.md
├── pyproject.toml
└── LICENSE
```

## Installation

```bash
pip install -e .
```

## Usage

```python
from simple_eda.core import summarize

summarize([1, 2, 3, 4])
# {'count': 4, 'min': 1, 'max': 4, 'mean': 2.5}
```
