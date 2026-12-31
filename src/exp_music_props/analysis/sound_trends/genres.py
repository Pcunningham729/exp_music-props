"""How different do genres sound, and did each of them move across the sound map in the same way?"""

import pandas as pd

from exp_music_props.analysis.sound_trends.sound_map import DECADES, build_map, find_axes
from exp_music_props.general_utils.songs import MAP_FEATURES, compare_with_all

GENRES = ["Pop", "R&B and soul", "Rock", "Country", "Hip hop"]  # the groups with enough songs to compare
SMALLEST_DECADE = 50  # songs that a genre needs in a decade to show its centre
SMALLEST_YEAR = 20  # songs that a genre needs in a year to count in compare_maps()


def place_genres(songs, group_genre, end):
    """Songs up to the end of the genre data, with their genre, position on the map of all songs and standardized features.

    Returns (songs, loadings of the map).
    """
    mapped, loadings, _ = build_map(songs)
    values = compare_with_all(songs, MAP_FEATURES).set_axis(MAP_FEATURES, axis=1)
    mapped = mapped.drop(columns=MAP_FEATURES).join(values).assign(genre=mapped["genres"].map(group_genre))
    return mapped[mapped["first_week"] < end], loadings


def describe_sound(songs):
    """Average of each feature per genre, in standard deviations from the average of all hits of the same year."""
    difference = songs[MAP_FEATURES] - songs.groupby("chart_year")[MAP_FEATURES].transform("mean")
    return difference.groupby(songs["genre"]).mean().loc[GENRES].T


def trace_genres(songs):
    """Centre of the songs of each decade, for each genre and for all other hits. Returns {genre: (own path, path of the others)}."""
    decades = songs["chart_year"] // 10 * 10
    paths = {}
    for genre in GENRES:
        own, others = [songs[chosen].groupby(decades[chosen])[["x", "y"]].agg(["mean", "size"])
                       for chosen in [songs["genre"] == genre, songs["genre"] != genre]]
        own, others = [pd.DataFrame({"x": path["x"]["mean"], "y": path["y"]["mean"], "songs": path["x"]["size"]}) for path in [own, others]]
        paths[genre] = own[(own["songs"] >= SMALLEST_DECADE) & own.index.isin(DECADES)], others[others.index.isin(DECADES)]
    return paths


def share_kept(averages, axes):
    """Share of the differences between years that two axes keep."""
    centred = (averages - averages.mean()).to_numpy()
    return ((centred @ axes) ** 2).sum() / (centred ** 2).sum()


def compare_maps(songs, loadings):
    """How much of each genre's change from year to year the shared map keeps, next to the best map for that genre alone."""
    rows = {}
    for genre in GENRES:
        own = songs[songs["genre"] == genre].groupby("chart_year")[MAP_FEATURES]
        averages = own.mean()[own.size() >= SMALLEST_YEAR]
        others = songs[songs["genre"] != genre].groupby("chart_year")[MAP_FEATURES].mean().loc[averages.index]
        rows[genre] = {"first_year": averages.index.min(), "last_year": averages.index.max(), "years": len(averages),
                       "shared_map": share_kept(averages, loadings.to_numpy()), "own_map": share_kept(averages, find_axes(averages.to_numpy())[0]),
                       "others_on_shared_map": share_kept(others, loadings.to_numpy())}
        for axis in ["x", "y"]:
            rows[genre][f"correlation_{axis}"] = (averages @ loadings[axis]).corr(others @ loadings[axis])
    return pd.DataFrame(rows).T


def share_between_genres(songs):
    """Share of all differences between songs that are differences between the averages of the five genres. Other songs are left out."""
    songs = songs[songs["genre"].isin(GENRES)]
    averages = songs.groupby("genre")[MAP_FEATURES].transform("mean")
    return averages.var().sum() / songs[MAP_FEATURES].var().sum()


def find_climb(songs):
    """How far up the centre of the charts moved from the 2000s to 2020-21, for all hits and without each genre."""
    decades = songs["chart_year"] // 10 * 10
    climbs = {}
    for left_out in ["None", *GENRES]:
        height = songs[songs["genre"] != left_out].groupby(decades)["y"].mean()
        climbs[left_out] = height[2020] - height[2000]
    return pd.Series(climbs)
