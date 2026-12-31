"""Figures for the sound map."""

import textwrap

import matplotlib.pyplot as plt
import matplotlib.patheffects as patheffects
import numpy as np
from matplotlib.cm import ScalarMappable
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Polygon, Rectangle

from exp_music_props.analysis.sound_trends.sound_map import AHEAD, DECADES, share_between_years, smooth
from exp_music_props.general_utils.songs import MAP_FEATURES, SOUND, compare_with_all
from exp_music_props.general_utils.style import (
    BASELINE,
    BLUE,
    CORRELATION_COLORS,
    GRID,
    MUTED_TEXT,
    PERIOD_COLORS,
    TEXT,
    apply_style,
    save_figure,
)

METHODS_FILE = "methods/sound_trends/sound_map.md"
MAIN_SHARE = 0.1  # share of an axis that each of the ten features would have if all counted equally
ARROW_SCALE = 6.5  # length of an arrow for a share of 100%, in map units
FAINT = "#949494"  # for shares below MAIN_SHARE, and lines to the example songs
RED = CORRELATION_COLORS(0.0)
# What each axis of the map means: the features with at least 10% of it, except energy (12% of axis 1)
AXIS_MEANING = {"x": ("More acoustic, shorter, quieter", "less acoustic, longer, louder"),
                "y": ("Longer, quieter, more cheerful", "shorter, louder, wordier, gloomier")}
# Where the name of each decade goes relative to its diamond
DECADE_LABELS = {1960: (0, 16), 1970: (4, 16), 1980: (-34, -14), 1990: (6, -21), 2000: (-36, 2), 2010: (34, 4), 2020: (34, 12)}
# Three typical, well-known hits per decade, and three existing hits that already sound like the forecast
FORECAST = "Recent hits closest to the forecast"
EXAMPLES = {
    1960: ["My Girl, The Temptations", "Happy Together, The Turtles", "Stop! In The Name Of Love, The Supremes"],
    1970: ["What's Going On, Marvin Gaye", "Love Train, The O'Jays", "Sir Duke, Stevie Wonder"],
    1980: ["I Just Called To Say I Love You, Stevie Wonder", "Everybody Wants To Rule The World, Tears For Fears",
           "Sweet Dreams (Are Made Of This), Eurythmics"],
    1990: ["Runaway Train, Soul Asylum", "Fantasy, Mariah Carey", "Say You'll Be There, Spice Girls"],
    2000: ["How To Save A Life, The Fray", "Since U Been Gone, Kelly Clarkson", "She Will Be Loved, Maroon 5"],
    2010: ["Thank U, Next, Ariana Grande", "Circles, Post Malone", "Can't Feel My Face, The Weeknd"],
    2020: ["Snooze, SZA", "Vampire, Olivia Rodrigo", "Please Please Please, Sabrina Carpenter"],
    FORECAST: ["Luther, Kendrick Lamar & SZA", "All The Way, BigXthaPlug Featuring Bailey Zimmerman", "Tit For Tat, Tate McRae"],
}
# Where the name of the decade that a feature heads towards goes relative to its dot in feature_directions
TARGET_LABELS = {"log_duration": (-13, 0), "speechiness": (13, 5), "acousticness": (-11, 8), "danceability": (13, 5)}
# The upper left corner of each list of songs (map units)
LIST_PLACES = {1960: (-4.1, 4.8), FORECAST: (-2.15, 4.8), 2020: (-0.1, 4.8), 2010: (1.85, 4.8),
               1970: (-4.1, -3.85), 1980: (-2.15, -3.85), 1990: (-0.1, -3.85), 2000: (1.85, -3.85)}
LIST_WIDTH, LIST_HEIGHT = 1.8, 1.45  # map units
# The summary figure. Purple and gray instead of blue and red, because there the decade colours stand for time only
MORE_COLORS = LinearSegmentedColormap.from_list("more", ["#5d5d5d", "#f0eeee", "#7a3fb5"])
PURPLE = MORE_COLORS(1.0)
SUMMARY_LIMITS = {"x": (-3.55, 2.75), "y": (-3.2, 3.15)}  # part of the map that is shown (map units)
# Where the example song of each decade goes: the upper left corner of its text (map units)
SONG_PLACES = {1960: (-3.45, 2.75), FORECAST: (-1.95, 3.0), 2020: (-0.15, 3.05), 2010: (1.75, 2.95),
               1970: (-3.2, -2.05), 1980: (-1.75, -2.5), 1990: (0.35, -2.6), 2000: (1.75, -2.2)}
SUMMARY_TEXTS = {
    "title": "Hit songs have moved to a new sound, not back to an old one",
    "subtitle": "{songs:,} songs that entered the Billboard Hot 100 from August 1958 to December 2025, placed on a map by how they sound",
    "cartoon": "Spotify scores every song on ten sound features (three are shown). We look for the two axes that explain the most variance between "
               "the years: together about {variance:.0%}. Each axis is a blend of all ten features, and the maps below show how the six main "
               "ones contribute.",
    "features": "The same map as on the right, with the same songs, coloured by one feature at a time. Each hexagon is the average of the songs at "
                "that spot. Arrows point to where songs have more of the feature. The further an arrow reaches along an axis, the more the "
                "feature contributes to that axis.",
    "map": "Each small dot is one song, coloured by the year it first charted. Outlines hold the most typical half of each decade's songs, and "
           "diamonds mark the centre of each decade's songs (their average position). The white diamond is a forecast for 2035. Named songs are "
           "examples from close to these points. Songs vary widely in any year: only about {between:.0%} of the differences between songs are "
           "differences between years. The map follows how the centre of the charts moved.",
    "axes": "Axes. Both axes are blends of ten sound features, so they have no unit. Left to right mostly runs from acoustic, short and quiet "
            "to less acoustic, long and loud. Bottom to top mostly runs from long, quiet and cheerful to short, loud, wordy and gloomy. "
            "About {outside:.0%} of songs, the most unusual ones, fall outside the frame.",
    "trends": "Each dot is the average of all songs that first charted in that year, and the line is a 5-year average. Up means more of the "
              "feature. The scale is in standard deviations (a typical difference between songs), and 0 is the average of all songs of all years.",
    "data": "Data. Charts: Billboard Hot 100, via TidyTuesday (14 September 2021; compiled by Sean Miller, Data.World) up to May 2021, and via "
            "utdata/rwd-billboard-data from June 2021. Sound features: Spotify, via TidyTuesday up to May 2021, and via ReccoBeats (matched "
            "through Deezer) from June 2021. Holiday songs and songs without features are left out. Features are Spotify's automatic "
            "estimates. Positive mood is Spotify's \"valence\", and speechiness is the amount of spoken word, such as rap.",
}


def group_features(loadings):
    """The features with at least 10% of an axis, grouped by the axis that they shape, largest share first."""
    shares = (loadings ** 2).round(2)  # the squared loadings of an axis add up to 1
    main = shares[shares.max(axis=1) >= MAIN_SHARE]
    main = main.loc[main.max(axis=1).sort_values(ascending=False).index]
    both = main.min(axis=1) >= MAIN_SHARE
    return {"Mainly shape the left-right axis": list(main.index[~both & (main["x"] > main["y"])]),
            "Shape both axes": list(main.index[both]),
            "Mainly shape the up-down axis": list(main.index[~both & (main["y"] > main["x"])])}


def draw_shares(ax, loadings, x_limits, y_limits):
    """Two arrows from the average of all hits: the feature's share of the left-right axis (below the map) and of the up-down axis (left of it)."""
    below, beside = y_limits[0] - 0.9, x_limits[0] - 0.9
    ax.plot(x_limits, [below, below], color=GRID, linewidth=5, solid_capstyle="round", zorder=1)
    ax.plot([beside, beside], y_limits, color=GRID, linewidth=5, solid_capstyle="round", zorder=1)
    for axis, loading in loadings.items():
        share, side = loading ** 2, np.sign(loading)
        end = side * share * ARROW_SCALE
        color, weight = (TEXT, "bold") if round(share, 2) >= MAIN_SHARE else (FAINT, "normal")
        if share < 0.01:  # too small for an arrow
            place = (0.45, below - 0.05) if axis == "x" else (beside, 0.45)
            ax.plot(*((0, below) if axis == "x" else (beside, 0)), "o", color=FAINT, markersize=6, zorder=3)
            ax.text(*place, "<1%", color=FAINT, fontsize=10.5, va="center" if axis == "x" else "bottom", ha="left" if axis == "x" else "center",
                    zorder=4, path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
            continue
        if axis == "x":
            ax.plot([0, end], [below, below], color=color, linewidth=3.5, solid_capstyle="butt", zorder=2)
            ax.plot(end, below, marker=">" if side > 0 else "<", color=color, markersize=8, zorder=3)
            ax.text(end + side * 0.45, below - 0.05, f"{share:.0%}", color=color, fontweight=weight, fontsize=10.5, va="center",
                    ha="left" if side > 0 else "right", zorder=4, path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
        else:
            ax.plot([beside, beside], [0, end], color=color, linewidth=3.5, solid_capstyle="butt", zorder=2)
            ax.plot(beside, end, marker="^" if side > 0 else "v", color=color, markersize=8, zorder=3)
            ax.text(beside, end + side * 0.4, f"{share:.0%}", color=color, fontweight=weight, fontsize=10.5, ha="center",
                    va="bottom" if side > 0 else "top", zorder=4, path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])


def plot_feature_maps(mapped, loadings, path):
    """The map coloured by one feature at a time, with arrows for the feature's share of each axis.

    One row for the features that mainly shape each axis, and one for those that shape both. Features with a small share of both axes are named but not drawn.
    """
    apply_style()
    largest = (loadings ** 2).round(2).max(axis=1).sort_values(ascending=False)
    rows = group_features(loadings)
    main = [name for group in rows.values() for name in group]
    values = compare_with_all(mapped, MAP_FEATURES)
    x_limits, y_limits = (mapped[axis].quantile([0.002, 0.998]).to_numpy() for axis in ["x", "y"])

    fig = plt.figure(figsize=(9, 14))
    grid = fig.add_gridspec(3, 2, left=0.02, right=0.98, top=0.885, bottom=0.105, wspace=0.08, hspace=0.3)
    for row, (title, group) in enumerate(rows.items()):
        for column, name in enumerate(group):
            ax = fig.add_subplot(grid[row, column])
            cells = ax.hexbin(mapped["x"], mapped["y"], C=values[f"alltime_{name}"], gridsize=28, mincnt=5, cmap=CORRELATION_COLORS,
                              vmin=-1.5, vmax=1.5, linewidths=0.2)
            draw_shares(ax, loadings.loc[name], x_limits, y_limits)
            ax.set(xlim=(x_limits[0] - 1.9, x_limits[1] + 0.9), ylim=(y_limits[0] - 1.5, y_limits[1] + 0.9), xticks=[], yticks=[])
            ax.set_title(SOUND[name], fontsize=12, pad=2)
            ax.spines[:].set_visible(False)
            if column == 0:
                ax.text(0, 1.12, title, transform=ax.transAxes, fontsize=13, fontweight="bold", va="bottom")
    fig.text(0.02, 0.97, "How sound features shape the two axes of the map", fontsize=15)
    fig.text(0.02, 0.065, "Arrow: more of the feature moves a song this way.\nNumber: the feature's share of that axis.", fontsize=10.5,
             va="top", linespacing=1.4)
    fig.text(0.54, 0.065, "Colour: how much of the feature the songs there have", fontsize=10.5, va="top")
    bar = fig.colorbar(cells, cax=fig.add_axes([0.54, 0.036, 0.4, 0.011]), orientation="horizontal", ticks=[-1.5, 0, 1.5])
    bar.ax.set_xticklabels(["Low (\u22121.5 SD)", "Average", "High (+1.5 SD)"])
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0)
    others = ", ".join(SOUND[name].lower() for name in largest.index if name not in main)
    fig.text(0.02, 0.005, f"Not shown, because each has at most {largest[largest < MAIN_SHARE].max():.0%} of either axis: {others}.", fontsize=9.5, color=MUTED_TEXT)
    save_figure(fig, path, METHODS_FILE)


def plot_feature_trends(averages, loadings, path):
    """One small chart per main feature of the map: its yearly average, blue above and red below the average of all hits."""
    apply_style()
    groups = group_features(loadings)
    fig, axes = plt.subplots(2, len(groups), figsize=(10.5, 6), sharex=True, sharey=True, layout="constrained")
    for column, (title, names) in zip(axes.T, groups.items()):
        for ax, name in zip(column, names):
            years, line = averages.index, smooth(averages[name])
            ax.axhline(0, color=BASELINE, linewidth=1.4, zorder=1)
            for side, color in [(line >= 0, BLUE), (line <= 0, RED)]:
                ax.fill_between(years, 0, line, where=side, interpolate=True, color=color, alpha=0.22, linewidth=0)
            ax.plot(years, averages[name], "o", color=MUTED_TEXT, markersize=2.6, alpha=0.55)
            ax.plot(years, line, color=TEXT, linewidth=2.2)
            ax.set_title(SOUND[name], fontsize=11.5, fontweight="bold")
            ax.set(ylim=(-1.6, 1.6), xticks=[1960, 1980, 2000, 2020])
            ax.grid(axis="y")
            ax.tick_params(length=0)
        column[0].annotate(title, (0, 1), xytext=(0, 24), xycoords="axes fraction", textcoords="offset points", fontsize=10, color=MUTED_TEXT)
    fig.supylabel("Average of the year's hits (standard deviations, 0 = average of all hits)", fontsize=10, color=MUTED_TEXT)
    fig.suptitle("How the features behind the map changed over time\nLine = 5-year average. Dots = single years. Blue = above the average of all hits, red = below",
                 x=0.01, ha="left", fontsize=12)
    save_figure(fig, path, METHODS_FILE)


def draw_examples(ax, title, songs, place, point, color):
    """A list of songs in free space outside the cloud, with a line to the average or forecast that they are close to."""
    left, top = place
    start = top + 0.1 if top < 0 else top - LIST_HEIGHT  # the side of the list that faces the cloud
    ax.add_patch(Rectangle((left, top - LIST_HEIGHT), LIST_WIDTH, LIST_HEIGHT, color="white", linewidth=0, zorder=2))  # hides single dots
    ax.plot([left + LIST_WIDTH / 3, point["x"]], [start, point["y"]], color=FAINT, linewidth=0.8, zorder=2.5)  # below the outlines and the trend line
    ax.text(left, top, title, fontsize=11, fontweight="bold", color=color, va="top")
    for row, (_, song) in enumerate(songs.iterrows()):
        height = top - 0.22 - 0.41 * row
        ax.text(left, height, song["song"], fontsize=9.5, va="top")
        ax.text(left, height - 0.19, f"{song['performer'].split(' Featuring ')[0]}, {song['chart_year']}", fontsize=8.5, color=MUTED_TEXT, va="top")


def draw_axis_label(ax, axis, position):
    """What each end of an axis means, with two arrows that start near 0. position is the place of the label on the other axis."""
    for text, side in zip(AXIS_MEANING[axis], [-1, 1]):
        ends = [(side * distance, position) for distance in [0.06, 0.42, 0.5]]  # start and tip of the arrow, start of the text
        start, tip, beside = ends if axis == "x" else [end[::-1] for end in ends]
        ax.annotate("", tip, start, annotation_clip=False, zorder=7,
                    arrowprops={"arrowstyle": "-|>", "color": TEXT, "linewidth": 3, "mutation_scale": 24, "shrinkA": 0, "shrinkB": 0})
        ax.text(*beside, text, fontsize=12.5, fontweight="bold", rotation=0 if axis == "x" else 90, zorder=6, bbox={"color": "white", "pad": 4},
                **({"ha": "right" if side < 0 else "left", "va": "center"} if axis == "x" else {"ha": "center", "va": "top" if side < 0 else "bottom"}))


def draw_decades(ax, mapped, areas, summary, forecast, dot_size=6, label_size=11):
    """All songs coloured by year, the typical area and average of each decade, and the forecast. Returns the year scale and the decade colours."""
    years = Normalize(mapped["chart_year"].min(), mapped["chart_year"].max())
    shown = mapped.sample(frac=1, random_state=1)  # random order, so that no period is drawn on top of the others
    ax.scatter(shown["x"], shown["y"], c=shown["chart_year"], cmap=PERIOD_COLORS, norm=years, s=dot_size, alpha=0.28, linewidth=0, rasterized=True)
    colors = {decade: PERIOD_COLORS(years(decade + 5)) for decade in DECADES}
    for decade, area in areas.items():
        for color, linewidth in [("white", 5), (colors[decade], 2.6)]:
            ax.contour(area["x"], area["y"], area["density"].T, levels=[area["border"]], colors=[color], linewidths=linewidth, zorder=3)
    for color, linewidth in [("white", 6), (TEXT, 2.6)]:
        ax.plot(summary["x"], summary["y"], color=color, linewidth=linewidth, zorder=4)
    last, end = summary.iloc[-1], forecast["forecast"]
    ax.plot([last["x"], end["x"]], [last["y"], end["y"]], color=TEXT, linewidth=2.6, linestyle=(0, (1, 1.2)), zorder=4)
    ax.plot(end["x"], end["y"], "D", color="white", markersize=12, markeredgecolor=TEXT, markeredgewidth=2.2, zorder=5)
    labels = {f"{decade}s": (row["x"], row["y"], DECADE_LABELS[decade]) for decade, row in summary.iterrows()}
    labels[f"{mapped['chart_year'].max() + AHEAD} forecast"] = (end["x"], end["y"], (-58, 6))
    for decade, row in summary.iterrows():
        ax.plot(row["x"], row["y"], "D", color=colors[decade], markersize=12, markeredgecolor=TEXT, markeredgewidth=1.8, zorder=5)
    for name, (x, y, offset) in labels.items():
        ax.annotate(name, (x, y), xytext=offset, textcoords="offset points", ha="center", va="center",
                    fontsize=label_size, fontweight="bold", zorder=6, path_effects=[patheffects.withStroke(linewidth=3.5, foreground="white")])
    return years, colors


def plot_era_outlines(mapped, areas, summary, forecast, path):
    """All songs on one map, coloured by year, with the typical area, average and three example songs of each decade, and the forecast with examples."""
    apply_style()
    fig, ax = plt.subplots(figsize=(13, 10.4), layout="constrained")
    years, colors = draw_decades(ax, mapped, areas, summary, forecast)
    end = forecast["forecast"]
    names = mapped["song"] + ", " + mapped["performer"]
    for group, place in LIST_PLACES.items():
        songs = mapped[names.isin(EXAMPLES[group])].sort_values("chart_year")
        draw_examples(ax, group if group == FORECAST else f"{group}s", songs, place,
                      end if group == FORECAST else summary.loc[group], colors.get(group, MUTED_TEXT))
    # Leave out the few most extreme songs, and make room for the songs above and below the cloud
    ax.set(xlim=(-4.4, 3.6), ylim=(-5.35, 5.0), xticks=[], yticks=[])
    # The left-right label is directly below the cloud, so that the songs do not come between it and the data
    draw_axis_label(ax, "x", -3.35)
    draw_axis_label(ax, "y", -4.55)
    ax.spines[:].set_visible(False)
    ax.set_title("Where the hits of each decade sit on the sound map, and where they may go\n"
                 "Dot = one song, coloured by its year. Outline = the area with the most typical half of a decade's songs. Diamond = the centre of the decade's songs.\n"
                 "Listed songs = typical hits of each decade, and existing hits that are close to the forecast",
                 pad=10, fontsize=11)
    fig.colorbar(ScalarMappable(years, PERIOD_COLORS), ax=ax, shrink=0.5, pad=0.01, label="Year of the song").outline.set_visible(False)
    save_figure(fig, path, METHODS_FILE)


def plot_feature_directions(table, path):
    """One row per feature: its decades from top to bottom, the forecast, and whether it heads towards an earlier decade."""
    apply_style()
    fig, ax = plt.subplots(figsize=(11.5, 10), layout="constrained")
    years = Normalize(1958, 2025)  # the same decade colours as in era_outlines
    heights = np.linspace(-0.36, 0.36, len(DECADES) + 1)  # places inside a row, one per decade and one for the forecast
    ax.axvline(0, color=BASELINE, linewidth=1.4, zorder=1)
    for row, (name, feature) in enumerate(table.iterrows()):
        background = "#f6f6f6" if row % 2 == 0 else "white"
        ax.axhspan(row - 0.5, row + 0.5, color=background, linewidth=0, zorder=0)
        values = [*feature[list(DECADES)], feature["forecast"]]
        places = row + heights
        ax.plot(values[:-1], places[:-1], "o-", color="#b0b0b0", linewidth=1.8, markersize=6.5, zorder=2)
        ax.plot(values[-2:], places[-2:], color=TEXT, linewidth=1.8, linestyle=(0, (1, 1)), zorder=3)
        ax.plot(values[-1], places[-1], "D", color="white", markeredgecolor=TEXT, markeredgewidth=2, markersize=9, zorder=6)
        side = -1 if values[-1] < values[-2] else 1  # the two labels go on opposite sides
        labels = [("2035", values[-1], places[-1], (13 * side, -1), {"fontweight": "bold"}), ("Now", values[-2], places[-2], (-11 * side, 2), {})]
        verdict = {"text": feature["direction"].capitalize(), "color": MUTED_TEXT if feature["direction"] == "unchanged" else TEXT}
        if feature["direction"] == "towards":
            decade = int(feature["decade"])
            color, place = PERIOD_COLORS(years(decade + 5)), places[list(DECADES).index(decade)]
            ax.plot(feature[decade], place, "o", color=color, markersize=14, zorder=5)
            labels.append((f"{decade}s", feature[decade], place, TARGET_LABELS.get(name, (13, 5)), {"fontweight": "bold", "color": color}))
            verdict = {"text": f"Towards the {decade}s", "color": color}
        for text, x, y, offset, style in labels:
            ax.annotate(text, (x, y), xytext=offset, textcoords="offset points", ha="right" if offset[0] < 0 else "left", va="center",
                        fontsize=10.5, zorder=7, bbox={"color": background, "pad": 0.4}, **style)
        ax.text(1.15, row, verdict["text"], color=verdict["color"], fontsize=14, va="center",
                fontweight="normal" if feature["direction"] == "unchanged" else "bold")
    ax.text(1.15, -0.72, "In 2035", fontsize=11, fontweight="bold", va="center")
    ax.set(xlim=(-1.15, 1.85), ylim=(len(table) - 0.4, -1), xticks=[-1, -0.5, 0, 0.5, 1], yticks=range(len(table)))
    ax.set_yticklabels([SOUND[name] for name in table.index], fontsize=12, color=TEXT)
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    ax.set_xlabel("Less  \u2190  average of all hits (0)  \u2192  more (standard deviations)", loc="left")
    ax.set_title("Dots = decades, from the 1960s (top) to now (2020-25). Diamond = forecast for 2035.\n"
                 "Towards = the closest earlier decade in the direction of the forecast (coloured dot). Unchanged = the forecast is almost the same as now",
                 fontsize=11, loc="left")
    fig.suptitle("The features that are still changing head back to different decades, not to one", x=0.01, ha="left", fontsize=15, fontweight="bold")
    save_figure(fig, path, METHODS_FILE)


def draw_cartoon(ax, variance):
    """A cartoon with invented points: songs in a space of three features are dropped onto the sheet spanned by two axes, which becomes the map.

    variance has the real share of the differences between years that each axis explains.
    """
    def flatten(points):  # draws three dimensions on paper
        points = np.atleast_2d(points)
        return np.column_stack([points[:, 0] * 1.15 - points[:, 1] * 0.5 + 0.25, points[:, 2] * 1.05 - points[:, 1] * 0.34 + 0.12])

    arrow = {"arrowstyle": "-|>", "shrinkA": 0, "shrinkB": 0}
    for end, name, offset, side in [((1.15, 0, 0), "Loudness", (2, -9), "center"), ((0, 0, 1.2), "Duration", (0, 7), "center"),
                                    ((0, 0.95, 0), "Acousticness", (8, -3), "left")]:
        tip = flatten(end)[0]
        ax.annotate("", tip, flatten((0, 0, 0))[0], arrowprops={**arrow, "color": MUTED_TEXT, "linewidth": 1.4})
        ax.annotate(name, tip, xytext=offset, textcoords="offset points", ha=side, va="center", fontsize=9.5, color=MUTED_TEXT)
    # The sheet is spanned by two directions, long and short. The third one points away from it
    long, center = np.array([0.72, 0.35, 0.6]), np.array([0.82, 0.3, 0.6])
    long = long / np.linalg.norm(long)
    short = np.array([-0.6, -0.2, 0.75])
    short = short - (short @ long) * long
    short = short / np.linalg.norm(short)
    away = np.cross(long, short)
    random = np.random.default_rng(2)
    places = random.uniform(-1, 1, (16, 2))
    on_sheet = center + np.outer(places[:, 0] * 0.5, long) + np.outer(places[:, 1] * 0.36, short)
    songs = on_sheet + np.outer(random.normal(0, 0.13, 16), away)
    corners = [center + a * 0.62 * long + b * 0.42 * short for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
    ax.add_patch(Polygon(flatten(corners), color=PURPLE, alpha=0.13, linewidth=0))
    for start, end in zip(flatten(on_sheet), flatten(songs)):
        ax.plot([start[0], end[0]], [start[1], end[1]], color=FAINT, linewidth=1, linestyle=":", zorder=2)
    ax.annotate("", (2.25, 0.55), (1.75, 0.55), arrowprops={**arrow, "color": TEXT, "linewidth": 2, "mutation_scale": 18})
    ax.add_patch(Rectangle((2.55, 0.02), 1.5, 1.08, color=PURPLE, alpha=0.13, linewidth=0))
    for points in [flatten(songs), np.column_stack([3.3 + places[:, 0] * 0.64, 0.56 + places[:, 1] * 0.45])]:
        ax.scatter(*points.T, s=42, color=PURPLE, edgecolor="white", linewidth=0.8, zorder=4)
    # The same two axes on the sheet and on the map
    lines = {"Axis 1": (flatten(center - 0.72 * long)[0], flatten(center + 0.78 * long)[0], (2.55, 0.56), (4.15, 0.56)),
             "Axis 2": (flatten(center - 0.5 * short)[0], flatten(center + 0.56 * short)[0], (3.3, 0.02), (3.3, 1.2))}
    for start, end, map_start, map_end in lines.values():
        for a, b in [(start, end), (map_start, map_end)]:
            ax.annotate("", b, a, arrowprops={**arrow, "color": TEXT, "linewidth": 1.8, "mutation_scale": 11}, zorder=3)
    bold = {"fontsize": 9.5, "fontweight": "bold", "zorder": 5}
    ax.text(*lines["Axis 1"][1] + [0.03, 0.05], "Axis 1", ha="center", va="bottom", **bold)
    ax.text(*lines["Axis 2"][1] + [0, 0.05], "Axis 2", ha="center", va="bottom", **bold)
    ax.text(3.3, 1.24, f"Axis 2: {variance[1]:.0%} of variance", ha="center", va="bottom", **bold)
    ax.text(3.3, -0.05, f"Axis 1: {variance[0]:.0%} of variance", ha="center", va="top", **bold)
    ax.set(xlim=(-0.35, 4.25), ylim=(-0.35, 1.55))
    ax.axis("off")


def draw_small_map(ax, mapped, values, name, loading):
    """The map coloured by one feature, with an arrow in the direction in which songs have more of it.

    The arrow is the feature's two loadings: its reach along an axis shows how much the feature contributes to that axis.
    """
    ax.hexbin(mapped["x"], mapped["y"], C=values, gridsize=24, mincnt=5, cmap=MORE_COLORS, vmin=-1.5, vmax=1.5, linewidths=0.2)
    tip = loading.to_numpy() * 2.4
    ax.annotate("", tip, -tip, zorder=5, arrowprops={"arrowstyle": "-|>", "color": TEXT, "linewidth": 2.4, "mutation_scale": 15, "shrinkA": 0,
                "shrinkB": 0, "path_effects": [patheffects.withStroke(linewidth=5.5, foreground="white")]})
    limits = {axis: mapped[axis].quantile([0.002, 0.998]).to_numpy() for axis in ["x", "y"]}
    ax.set(xlim=limits["x"] + [-0.6, 0.6], ylim=limits["y"] + [-0.5, 0.5], xticks=[], yticks=[])
    ax.set_title(SOUND[name], fontsize=10.5, fontweight="bold", pad=2, loc="center")
    ax.spines[:].set_visible(False)


def draw_small_trend(ax, averages, name, years):
    """The yearly averages of one feature (dots) and their 5-year average (line), in the colours of the years."""
    line = np.column_stack([averages.index, smooth(averages[name])])
    ax.axhline(0, color=BASELINE, linewidth=1.3, zorder=1)
    ax.scatter(averages.index, averages[name], c=averages.index, cmap=PERIOD_COLORS, norm=years, s=10, alpha=0.6, linewidth=0, zorder=2)
    ax.add_collection(LineCollection(np.stack([line[:-1], line[1:]], axis=1), array=averages.index[:-1], cmap=PERIOD_COLORS, norm=years,
                                     linewidth=3.2, capstyle="round", zorder=3))
    ax.set(xlim=(1956, 2027), ylim=(-1.6, 1.6), xticks=[1960, 1990, 2020], yticks=[-1, 0, 1])
    ax.set_title(SOUND[name], fontsize=12, fontweight="bold", pad=4)
    ax.grid(axis="y")
    ax.tick_params(length=0, labelsize=10)
    ax.spines[:].set_visible(False)


def draw_song(ax, title, song, place, point, color):
    """One example song in a sparse part of the map, with a line to the average or forecast that it is close to."""
    left, top = place
    style = {"va": "top", "zorder": 8, "path_effects": [patheffects.withStroke(linewidth=4, foreground="white")]}
    ax.plot([left + 0.32, point["x"]], [top - 0.42 if top > 0 else top + 0.04, point["y"]], color="#7d7d7d", linewidth=1, zorder=2.5)
    ax.text(left, top, title, fontsize=12.5, fontweight="bold", color=color, **style)
    ax.text(left, top - 0.135, song["song"], fontsize=11, **style)
    ax.text(left, top - 0.25, f"{song['performer']}, {song['chart_year']}", fontsize=10, color=MUTED_TEXT, **style)


def plot_summary(mapped, loadings, variance, areas, summary, forecast, averages, path):
    """The whole story on one page: how the map is made and what it sounds like (left), the decades on it (right) and the features over time (below)."""
    apply_style()
    fig = plt.figure(figsize=(19, 22.5))
    inside = mapped["x"].between(*SUMMARY_LIMITS["x"]) & mapped["y"].between(*SUMMARY_LIMITS["y"])
    texts = {name: text.format(songs=len(mapped), outside=1 - inside.mean(), variance=variance[:2].sum(),
                               between=share_between_years(mapped)) for name, text in SUMMARY_TEXTS.items()}
    features = [name for group in group_features(loadings).values() for name in group]

    def write(x, y, name, width, size):
        fig.text(x, y, textwrap.fill(texts[name], width), fontsize=size, color=MUTED_TEXT, va="top", linespacing=1.35)

    fig.text(0.015, 0.988, texts["title"], fontsize=29, fontweight="bold", va="top")
    fig.text(0.015, 0.963, texts["subtitle"], fontsize=15, color=MUTED_TEXT, va="top")
    for x, y, size, heading in [(0.015, 0.938, 13, "How ten features become a map"), (0.015, 0.735, 13, "How each feature shapes the axes"),
                                (0.215, 0.938, 17, "Seven decades of hits on one map"), (0.015, 0.225, 17, "How the sound changed, year by year")]:
        fig.text(x, y, heading, fontsize=size, fontweight="bold", va="top")
    write(0.015, 0.923, "cartoon", 41, 10.5)
    write(0.015, 0.720, "features", 41, 10.5)
    write(0.215, 0.921, "map", 172, 12.5)
    write(0.215, 0.268, "axes", 172, 12.5)
    write(0.015, 0.208, "trends", 235, 12)
    write(0.015, 0.035, "data", 255, 10.5)

    # Left: how the map is made, and how each feature shapes its axes
    draw_cartoon(fig.add_axes([0.007, 0.752, 0.195, 0.08]), variance)
    values = compare_with_all(mapped, MAP_FEATURES)
    for k, name in enumerate(features):
        ax = fig.add_axes([0.015 + k % 2 * 0.0855, 0.558 - k // 2 * 0.086, 0.0795, 0.068])
        draw_small_map(ax, mapped, values[f"alltime_{name}"], name, loadings.loc[name])
    bar = fig.colorbar(ScalarMappable(Normalize(-1.5, 1.5), MORE_COLORS), cax=fig.add_axes([0.045, 0.366, 0.105, 0.005]),
                       orientation="horizontal", ticks=[-1.5, 0, 1.5])
    bar.ax.set_xticklabels(["Less", "Average", "More"], fontsize=9.5)
    bar.ax.tick_params(length=0)
    bar.outline.set_visible(False)

    # Right: the main map
    ax = fig.add_axes([0.235, 0.275, 0.757, 0.615])
    years, colors = draw_decades(ax, mapped, areas, summary, forecast, dot_size=10, label_size=13.5)
    names = mapped["song"] + ", " + mapped["performer"]
    for group, place in SONG_PLACES.items():
        song = mapped[names == EXAMPLES[group][0]].iloc[0]
        draw_song(ax, "Close to the forecast" if group == FORECAST else f"{group}s", song, place,
                  forecast["forecast"] if group == FORECAST else summary.loc[group], colors.get(group, MUTED_TEXT))
    ax.set(xlim=SUMMARY_LIMITS["x"], ylim=SUMMARY_LIMITS["y"], xticks=[], yticks=[])
    ax.spines[:].set_visible(False)
    draw_axis_label(ax, "x", -3.1)
    draw_axis_label(ax, "y", -3.63)
    bar = fig.colorbar(ScalarMappable(years, PERIOD_COLORS), cax=fig.add_axes([0.45, 0.2145, 0.3, 0.007]), orientation="horizontal",
                       ticks=range(1960, 2030, 10))
    bar.ax.text(-0.02, 0.5, "Year the song first charted", transform=bar.ax.transAxes, fontsize=12.5, fontweight="bold", ha="right", va="center")
    bar.ax.tick_params(length=0, labelsize=11, top=False, labeltop=True, labelbottom=False)
    bar.outline.set_visible(False)

    # Below: the features over time
    for k, name in enumerate(features):
        ax = fig.add_axes([0.05 + k * 0.158, 0.058, 0.147, 0.108])
        draw_small_trend(ax, averages, name, years)
        ax.tick_params(labelleft=k == 0)
        if k == 0:
            ax.set_ylabel("Amount of the feature\n(standard deviations)", fontsize=11.5, color=TEXT)
    save_figure(fig, path, METHODS_FILE)
