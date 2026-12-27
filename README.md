# SECB3203 Lab 10 - Visualization

Student: Tan Hui Shan, A24CS0197

## Setup
    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Run
    python -m pytest                 # all tests
    ruff check src                   # style check
    python src/make_figures.py       # writes results/*.png

## What is in this repository
- `src/plots.py` : plot_gc_histogram, plot_group_scatter, plot_qc_counts, save_figure (my code)
- `src/make_figures.py` : my script that makes the report figures into `results/`
- `data/` : synthetic qc_records.csv and expression_ml.csv
- `tests/` : visible tests and my own tests (`test_lab10_plots.py`)
- `AI_USE_LOG.md` : my AI prompt log (or nil return)

## Notes
All data are synthetic. After checking `results/gc_hist.png`, I added white edges (`edgecolor="white"`) to the histogram bars so adjacent GC content bins are clearly separated and easier to read, and I explicitly set `ax.set_ylim(bottom=0)` on `results/qc_counts.png` so the bar heights are compared honestly from zero.
