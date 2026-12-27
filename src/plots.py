"""Week 11 - honest, reusable figure functions (they accept and return an Axes)."""
from pathlib import Path

import matplotlib.pyplot as plt

BRAND = "#8A0D3C"


def _axes(ax):
    if ax is None:
        _, ax = plt.subplots()
    return ax


def plot_gc_histogram(values, ax=None):
    """Draw a histogram of GC percentage values on an Axes."""
    ax = _axes(ax)
    ax.hist(values, bins=10, color=BRAND, edgecolor="white")
    ax.set_xlabel("GC content (%)")
    ax.set_ylabel("Number of records")
    ax.set_title("GC Content Distribution")
    return ax


def plot_group_scatter(df, x: str, y: str, group: str, ax=None):
    """Draw a scatter plot of two columns coloured by group with a legend."""
    ax = _axes(ax)
    for name, sub in df.groupby(group):
        ax.scatter(sub[x], sub[y], label=str(name))
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(f"{y} vs {x} by {group}")
    ax.legend()
    return ax


def plot_qc_counts(counts: dict[str, int], ax=None):
    """Draw a bar chart of QC counts with a linear y-axis starting at zero."""
    ax = _axes(ax)
    ax.bar(list(counts.keys()), list(counts.values()), color=BRAND)
    ax.set_ylim(bottom=0)
    ax.set_ylabel("Number of records")
    ax.set_title("QC Record Counts")
    return ax


def save_figure(fig, path, dpi: int = 300) -> Path:
    """Save a figure to disk, creating parent folders if needed, and return its Path."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=dpi, bbox_inches="tight")
    return out
