"""Figure for the genres on the sound map."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import Normalize

from exp_music_props.general_utils.songs import SOUND
from exp_music_props.general_utils.style import (
    MUTED_TEXT,
    PERIOD_COLORS,
    TEXT,
    apply_style,
    save_figure,
)

METHODS_FILE = "methods/sound_trends/genres.md"
MORE, LESS = "#7a3fb5", "#8a8a8a"  # purple and gray as in the summary figure
OTHERS = "#c9c9c9"
LIMITS = {"x": (-2.8, 2.2), "y": (-1.75, 2.0)}  # part of the map that is shown (map units)
AXIS_ENDS = {"x": ("More acoustic,\nshorter, quieter", "less acoustic,\nlonger, louder"),
             "y": ("Longer, quieter,\nmore cheerful", "shorter, louder,\nwordier, gloomier")}


def draw_ends(ax, axis):
    """What each end of a map axis means, with an arrow towards it, outside the frame."""
    for text, side in zip(AXIS_ENDS[axis], [-1, 1]):
        start, tip, beside = [(0.5 + side * distance, -0.09) for distance in [0.02, 0.1, 0.12]]
        look = {"ha": "right" if side < 0 else "left", "va": "center"}
        if axis == "y":
            start, tip, beside = start[::-1], tip[::-1], beside[::-1]
            look = {"ha": "center", "va": "top" if side < 0 else "bottom", "rotation": 90}
        ax.annotate("", tip, start, xycoords="axes fraction", textcoords="axes fraction", annotation_clip=False,
                    arrowprops={"arrowstyle": "-|>", "color": TEXT, "linewidth": 2, "mutation_scale": 15, "shrinkA": 0, "shrinkB": 0})
        ax.text(*beside, text, transform=ax.transAxes, fontsize=10.5, fontweight="bold", linespacing=1.1, **look)


def draw_path(ax, genre, own, others):
    """The centre of the genre's songs in each decade, over the path of all other hits."""
    ax.plot(others["x"], others["y"], color=OTHERS, linewidth=7, solid_capstyle="round", solid_joinstyle="round", zorder=1)
    ax.plot(own["x"], own["y"], color=TEXT, linewidth=1.8, zorder=2)
    ax.scatter(own["x"], own["y"], c=own.index + 5, cmap=PERIOD_COLORS, norm=Normalize(1958, 2025), s=110, marker="D", edgecolor=TEXT,
               linewidth=1.2, zorder=3)
    for decade, above in [(own.index[0], own["y"].iloc[0] > -0.5), (own.index[-1], True)]:
        ax.annotate(f"{decade}s", own.loc[decade, ["x", "y"]], xytext=(0, 11 if above else -21), textcoords="offset points", ha="center",
                    fontsize=10.5, fontweight="bold", zorder=5)
    ax.set(xlim=LIMITS["x"], ylim=LIMITS["y"], xticks=[], yticks=[])
    ax.set_title(genre, fontsize=16, fontweight="bold", loc="center", pad=8)
    ax.spines[:].set_visible(True)
    ax.spines[:].set_color("#dddddd")
    draw_ends(ax, "x")
    draw_ends(ax, "y")


def plot_genre_paths(paths, sound, path):
    """One column per genre: its path on the sound map (top) and how it sounds (bottom)."""
    apply_style()
    fig, axes = plt.subplots(2, len(paths), figsize=(19, 11.6), gridspec_kw={"height_ratios": [1, 1.1], "hspace": 0.62, "wspace": 0.24,
                             "left": 0.11, "right": 0.985, "top": 0.8, "bottom": 0.085})
    sound = sound.loc[sound.abs().max(axis=1).sort_values().index]  # the feature that differs most between genres comes first
    rows = np.arange(len(sound))
    for (top, bottom), (genre, (own, others)) in zip(axes.T, paths.items()):
        draw_path(top, genre, own, others)
        bottom.barh(rows, sound[genre], color=np.where(sound[genre] > 0, MORE, LESS), height=0.62)
        bottom.axvline(0, color=TEXT, linewidth=1)
        bottom.set(xlim=(-1.1, 1.1), xticks=[-1, -0.5, 0, 0.5, 1], yticks=rows, yticklabels=[])
        bottom.set_title(genre, fontsize=13, fontweight="bold", loc="center", pad=6)
        bottom.set_xlabel("Less  \u2190  same-year hits (0)  \u2192  more\n(standard deviations)", fontsize=11.5, color=TEXT)
        bottom.grid(axis="x")
        bottom.tick_params(length=0, labelsize=11)
        bottom.spines[:].set_visible(False)
    axes[1, 0].set_yticklabels([SOUND[name] for name in sound.index], fontsize=12.5, color=TEXT)
    axes[1, 0].set_ylabel("Sound feature", fontsize=12.5, color=TEXT, labelpad=10)

    fig.text(0.012, 0.985, "Genres sound different, but moved in much the same direction", fontsize=26, fontweight="bold", va="top")
    for y, heading, text in [
        (0.925, "Where each genre was on the sound map", "Diamonds: the centre (average position) of the genre's songs in each decade, joined in "
         "order of time. Gray band: the same for all other hits, from the 1960s to the 2020s.\nThe map and its axes are those of the summary "
         "figure. Decades with fewer than 50 songs of a genre are left out. Genres are known up to May 2021, "
         "so the 2020s are only 2020 to May 2021."),
        (0.462, "How each genre sounds", "Bars: the average of the genre's songs, compared with all hits of the same year. Purple = more of the "
         "feature, gray = less. One "
         "standard deviation is a typical difference between songs."),
    ]:
        fig.text(0.012, y, heading, fontsize=16, fontweight="bold", va="top")
        fig.text(0.012, y - 0.027, text, fontsize=12.5, color=MUTED_TEXT, va="top", linespacing=1.35)
    save_figure(fig, path, METHODS_FILE)
