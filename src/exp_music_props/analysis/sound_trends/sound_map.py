"""Where do hit songs sit on a map of sound, and how has that moved over time?"""

import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter

from exp_music_props.general_utils.songs import MAP_FEATURES, compare_with_all

DECADES = range(1960, 2030, 10)  # the 2020s run to 2025
CELL = 0.05  # width of a grid cell for the typical areas, in map units
BLUR = 0.3  # smoothing of the typical areas, in map units
AHEAD = 10  # years to forecast
WINDOW = 10  # years used to measure the recent trend
FIRST_ORIGIN = 1972  # the first year from which past forecasts are made, so that each has at least 15 years of data
COVERAGE = 0.8  # share of past forecasts whose error fits in the range
MIN_RANGE = 0.5  # a feature is followed if its highest and lowest decade differ by at least this much (standard deviations)
UNCHANGED = 0.1  # up to this distance from the 2020s, a forecast counts as unchanged (standard deviations)
# How much of each year's step is left in the next year
METHODS = {"Stays where it is": 0, "Trend slows down": 0.8, "Trend continues": 1}


def find_axes(averages):
    """The two directions along which the yearly averages differ the most (PCA). Returns (loadings, share of variance per axis).

    Every year counts equally. The direction of a PCA axis is arbitrary, so energy points right and speechiness points up.
    """
    centered = averages - averages.mean(axis=0)
    _, sizes, directions = np.linalg.svd(centered, full_matrices=False)
    loadings = directions[:2].T
    loadings = loadings * np.sign([loadings[MAP_FEATURES.index("energy"), 0], loadings[MAP_FEATURES.index("speechiness"), 1]])
    return loadings, sizes**2 / (sizes**2).sum()


def build_map(songs):
    """A map that shows how years differ. Returns (songs with x and y, loadings, share of the variance between years per axis).

    The axes come from the yearly averages of the standardized features. Every song is then placed on them.
    """
    values = compare_with_all(songs, MAP_FEATURES)
    loadings, variance = find_axes(average_features(songs).to_numpy())
    positions = values.to_numpy() @ loadings
    return songs.assign(x=positions[:, 0], y=positions[:, 1]), pd.DataFrame(loadings, index=MAP_FEATURES, columns=["x", "y"]), variance


def trace_path(mapped):
    """The average position of each year's hits."""
    return mapped.groupby("chart_year")[["x", "y"]].mean()


def average_features(songs):
    """The average of each standardized feature per year. This is the table from which the map is built."""
    return compare_with_all(songs, MAP_FEATURES).set_axis(MAP_FEATURES, axis=1).groupby(songs["chart_year"]).mean()


def share_between_years(songs):
    """Share of all differences between songs (in the ten features) that are differences between the averages of the years."""
    values = compare_with_all(songs, MAP_FEATURES)
    averages = values.groupby(songs["chart_year"]).transform("mean")
    return averages.var().sum() / values.var().sum()


def smooth(table):
    """Centred 5-year average."""
    return table.rolling(5, center=True, min_periods=3).mean()


def find_typical_areas(mapped):
    """The smallest area of the map that holds half of each decade's songs. Returns (areas, summary).

    areas has, per decade, the grid, the density on it and the density at the border of the area.
    summary has each decade's average position and the share of its songs inside the area of every decade.
    """
    x_edges, y_edges = (np.arange(mapped[axis].min() - 1, mapped[axis].max() + 1, CELL) for axis in ["x", "y"])
    groups = {decade: mapped[mapped["chart_year"] // 10 * 10 == decade] for decade in DECADES}
    areas = {}
    for decade, group in groups.items():
        counts, _, _ = np.histogram2d(group["x"], group["y"], bins=(x_edges, y_edges))
        density = gaussian_filter(counts, BLUR / CELL)
        ranked = np.sort(density.ravel())[::-1]  # add the fullest cells first, until they hold half of the songs
        border = ranked[np.searchsorted(ranked.cumsum(), ranked.sum() / 2)]
        areas[decade] = {"x": x_edges[:-1] + CELL / 2, "y": y_edges[:-1] + CELL / 2, "density": density, "border": border}
    summary = pd.DataFrame({decade: group[["x", "y"]].mean() for decade, group in groups.items()}).T.assign(songs=[len(g) for g in groups.values()])
    for decade, area in areas.items():
        inside = area["density"] >= area["border"]
        summary[f"in_{decade}s"] = [inside[np.digitize(group["x"], x_edges) - 1, np.digitize(group["y"], y_edges) - 1].mean()
                                    for group in groups.values()]
    return areas, summary


def forecast(values, damping):
    """Forecast the next AHEAD years from yearly averages. damping 0 = no change, 1 = the trend continues."""
    if damping == 0:
        return np.full(AHEAD, values[-1])
    slope, start = np.polyfit(np.arange(WINDOW), values[-WINDOW:], 1)
    return start + slope * (WINDOW - 1) + slope * np.cumsum(damping ** np.arange(1, AHEAD + 1))


def test_forecasts(path):
    """Forecast every column (map axis or feature) from every past year, using only the years up to then, and compare with what happened."""
    rows = []
    for axis in path.columns:
        series = path[axis]
        for origin in range(FIRST_ORIGIN, series.index[-1]):
            for method, damping in METHODS.items():
                for ahead, value in enumerate(forecast(series.loc[:origin].to_numpy(), damping), start=1):
                    if origin + ahead in series.index:
                        rows.append({"axis": axis, "origin": origin, "method": method, "ahead": ahead, "year": origin + ahead,
                                     "forecast": value, "actual": series[origin + ahead]})
    tests = pd.DataFrame(rows)
    return tests.assign(error=(tests["forecast"] - tests["actual"]).abs())


def find_best_forecast(path):
    """Forecast the position AHEAD years after the last year, with the most accurate method of each axis.

    Returns (forecast, errors). forecast has one row per axis; its range (low to high) would have held 80% of the past outcomes.
    errors has the average error of every method AHEAD years ahead.
    """
    tests = test_forecasts(path)
    errors = tests[tests["ahead"] == AHEAD].pivot_table(index="axis", columns="method", values="error")[list(METHODS)]
    rows = {}
    for axis, method in errors.idxmin(axis=1).items():
        past = tests[(tests["axis"] == axis) & (tests["method"] == method)]
        margin = past.groupby("ahead")["error"].quantile(COVERAGE).max()  # a range never gets narrower further ahead
        value = forecast(path[axis].to_numpy(), METHODS[method])[-1]
        rows[axis] = {"method": method, "forecast": value, "low": value - margin, "high": value + margin}
    return pd.DataFrame.from_dict(rows, orient="index"), errors


def find_directions(songs):
    """Does the forecast of each feature stay near the 2020s, head towards an earlier decade, or go somewhere new?

    Returns one row per feature, in standard deviations: the average of every decade, the forecast, the move from the 2020s to it,
    the direction, the decade it heads towards and the distance to it. The largest move comes first, unchanged features last.
    """
    values = compare_with_all(songs, MAP_FEATURES).set_axis(MAP_FEATURES, axis=1)
    decades = values.groupby(songs["chart_year"] // 10 * 10).mean().loc[list(DECADES)]
    averages = average_features(songs)
    tests = test_forecasts(averages)
    tests = tests[(tests["ahead"] == AHEAD) & (tests["method"] == "Trend slows down")]
    rows = {}
    for name in decades.columns[decades.max() - decades.min() >= MIN_RANGE]:
        now, earlier = decades.loc[2020, name], decades[name].drop(2020)
        value = forecast(averages[name].to_numpy(), METHODS["Trend slows down"])[-1]
        ahead = earlier[(earlier > now) if value > now else (earlier < now)]  # earlier decades on the side to which the feature moves
        row = {**decades[name], "forecast": value, "move": value - now, "direction": "towards", "decade": None, "distance": None,
               "margin": tests.loc[tests["axis"] == name, "error"].quantile(COVERAGE)}  # 80% of past forecasts missed by no more than this
        if abs(value - now) <= UNCHANGED:
            row["direction"] = "unchanged"
        elif ahead.empty:
            row["direction"] = "new"
        else:
            row["decade"] = (ahead - value).abs().idxmin()
            row["distance"] = abs(ahead[row["decade"]] - value)
        rows[name] = row
    table = pd.DataFrame.from_dict(rows, orient="index")
    order = table.assign(still=table["direction"] == "unchanged", size=-table["move"].abs()).sort_values(["still", "size"]).index
    return table.loc[order]
