"""Unit tests for Lab 10 plotting helpers in src/plots.py."""

from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.image as mpimg  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

from plots import (  # noqa: E402
    plot_gc_histogram,
    plot_group_scatter,
    plot_qc_counts,
    save_figure,
)


def test_plot_gc_histogram():
    values = [42.0, 48.5, 51.2, 55.0, 60.3, 68.1]
    fig, ax = plt.subplots()
    before_count = len(plt.get_fignums())

    returned_ax = plot_gc_histogram(values, ax=ax)

    assert returned_ax is ax
    assert len(plt.get_fignums()) == before_count
    assert "GC" in ax.get_xlabel() and "%" in ax.get_xlabel()
    assert ax.get_ylabel() != ""
    assert ax.get_title() != ""
    assert sum(patch.get_height() for patch in ax.patches) == len(values)
    plt.close(fig)


def test_plot_group_scatter():
    df = pd.DataFrame(
        {
            "gene_A": [1.0, 2.0, 5.0, 6.0, 8.0],
            "gene_B": [4.0, 3.5, 2.0, 1.5, 1.0],
            "condition": ["control", "control", "treated", "treated", "treated"],
        }
    )

    ax = plot_group_scatter(df, "gene_A", "gene_B", "condition")
    legend = ax.get_legend()

    assert len(ax.collections) == 2
    assert legend is not None
    legend_labels = {text.get_text() for text in legend.get_texts()}
    assert legend_labels == {"control", "treated"}
    assert ax.get_xlabel() == "gene_A"
    assert ax.get_ylabel() == "gene_B"
    assert ax.get_title() != ""
    plt.close(ax.figure)


def test_plot_qc_counts():
    counts = {"A": 950, "B": 960, "C": 955}

    ax = plot_qc_counts(counts)

    assert [patch.get_height() for patch in ax.patches] == [950, 960, 955]
    assert [tick.get_text() for tick in ax.get_xticklabels()] == ["A", "B", "C"]
    assert ax.get_ylim()[0] == 0
    assert ax.get_ylabel() != ""
    assert ax.get_title() != ""
    plt.close(ax.figure)


def test_save_figure(tmp_path):
    ax = plot_qc_counts({"pass": 6, "flagged": 4})
    fig = ax.figure

    low_path = save_figure(fig, tmp_path / "nested" / "low.png", dpi=50)
    high_path = save_figure(fig, tmp_path / "nested" / "high.png", dpi=150)

    assert isinstance(low_path, Path)
    assert isinstance(high_path, Path)
    assert low_path.exists() and low_path.stat().st_size > 0
    assert high_path.exists() and high_path.stat().st_size > 0

    low_img = mpimg.imread(low_path)
    high_img = mpimg.imread(high_path)
    assert high_img.shape[0] > low_img.shape[0]
    assert high_img.shape[1] > low_img.shape[1]
    assert high_path.stat().st_size > low_path.stat().st_size
    plt.close(fig)
