"""Generate Lab 10 report figures from the CSV datasets in data/."""

from pathlib import Path

import matplotlib
import pandas as pd


def main() -> None:
    """Build and save the three Lab 10 figures into results/."""
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from plots import (
        plot_gc_histogram,
        plot_group_scatter,
        plot_qc_counts,
        save_figure,
    )

    data_dir = Path("data")
    results_dir = Path("results")

    qc_df = pd.read_csv(data_dir / "qc_records.csv")
    expr_df = pd.read_csv(data_dir / "expression_ml.csv")

    ax_gc = plot_gc_histogram(qc_df["gc_percent"])
    save_figure(ax_gc.figure, results_dir / "gc_hist.png", dpi=150)
    plt.close(ax_gc.figure)

    ax_scatter = plot_group_scatter(expr_df, "gene_A", "gene_B", "condition")
    save_figure(ax_scatter.figure, results_dir / "group_scatter.png", dpi=150)
    plt.close(ax_scatter.figure)

    passed = int(((qc_df["length"] >= 500) & (qc_df["n_count"] <= 10)).sum())
    flagged = int(len(qc_df) - passed)
    qc_counts = {"pass": passed, "flagged": flagged}
    ax_qc = plot_qc_counts(qc_counts)
    save_figure(ax_qc.figure, results_dir / "qc_counts.png", dpi=150)
    plt.close(ax_qc.figure)


if __name__ == "__main__":
    main()
