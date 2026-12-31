"""Colours, chart defaults and figure saving shared by every figure."""

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLUE = "#257de0"
TEXT = "#191919"
MUTED_TEXT = "#666666"
GRID = "#e7e7e7"
BASELINE = "#c2c2c2"

# Red = negative, gray = zero, blue = positive
CORRELATION_COLORS = LinearSegmentedColormap.from_list("correlation", ["#ec4647", "#efefef", BLUE])
# Blue = early, red = late. For telling several periods apart in one chart
PERIOD_COLORS = LinearSegmentedColormap.from_list("period", ["#1f4fa3", "#2a93b0", "#5aa36a", "#d99a1e", "#c4261d"])


def apply_style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"],
        "text.color": TEXT,
        "axes.labelcolor": MUTED_TEXT,
        "axes.edgecolor": BASELINE,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.titlelocation": "left",
        "xtick.color": MUTED_TEXT,
        "ytick.color": MUTED_TEXT,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "legend.frameon": False,
        "savefig.dpi": 160,
        "savefig.bbox": "tight",
    })


def save_figure(fig, path, methods_file):
    """Save a figure with a note at the bottom naming the write-up that explains it."""
    fig.text(0.01, -0.01, f"Methods: {methods_file}", fontsize=8, color=MUTED_TEXT, va="top")
    fig.savefig(path)
    plt.close(fig)
