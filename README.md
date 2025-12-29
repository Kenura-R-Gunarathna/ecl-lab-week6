# Week 6

A Python project using Marimo for interactive notebooks.

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager

## Getting Started

### Install Dependencies

```bash
uv sync
```

### Run Marimo Notebook

```bash
# Edit an existing notebook
uv run marimo edit notebook.py

# Create a new notebook
uv run marimo edit new_notebook.py

# Run a notebook as a read-only app
uv run marimo run notebook.py
```

## About Marimo

[Marimo](https://marimo.io/) is a reactive Python notebook that:

- **Reactive execution** - When you update a variable, all dependent cells automatically re-run
- **Pure Python** - Notebooks are stored as `.py` files, making them git-friendly
- **Interactive UI** - Built-in UI elements like sliders, dropdowns, and more
- **No hidden state** - What you see is what you get

## Project Structure

```
week-6/
├── notebook.py      # Example Marimo notebook
├── main.py          # Main Python script
├── pyproject.toml   # Project configuration
├── data.xlsx        # Data file
└── docs/            # Documentation
```
