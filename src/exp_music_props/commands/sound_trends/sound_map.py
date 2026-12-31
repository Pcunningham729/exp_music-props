"""Terminal command: uv run sound_trends analyze sound_map (run the clean subcommand first)."""

from pathlib import Path

import pandas as pd

from exp_music_props.analysis.sound_trends import sound_map as analysis
from exp_music_props.cleaning.sound_trends.prepare import load_songs
from exp_music_props.general_utils.songs import MAP_FEATURES, compare_with_all
from exp_music_props.visualization.sound_trends import sound_map as figures

OUTPUT_FOLDER = Path("results/sound_trends/sound_map")


def main():
    songs = load_songs()
    mapped, loadings, variance = analysis.build_map(songs)
    values = compare_with_all(songs, MAP_FEATURES).set_axis(MAP_FEATURES, axis=1)
    kept = mapped[["x", "y"]].var().sum() / values.var().sum()
    print(f"{len(songs):,} songs, {songs['chart_year'].min()}-{songs['chart_year'].max()}")
    print("Share of the differences between years per axis:", variance.round(3))
    print(f"Share of the differences between songs that the map keeps: {kept:.1%}")
    print(f"Share of the differences between songs that are differences between years: {analysis.share_between_years(songs):.1%}", end="\n\n")
    print("Loadings:\n" + loadings.round(2).to_string(), end="\n\n")
    print("Share of each axis due to each feature (squared loading, %):")
    print((loadings ** 2 * 100).round(1).to_string(), end="\n\n")

    averages = analysis.average_features(songs)
    lines = analysis.smooth(averages)
    print("Average of each feature (5-year average, standard deviations):")
    print(lines.loc[[1958, *range(1960, 2021, 10), lines.index[-1]]].round(2).to_string(), end="\n\n")
    print("Year of the highest and lowest 5-year average:\n" + lines.agg(["idxmax", "max", "idxmin", "min"]).T.round(2).to_string(), end="\n\n")

    areas, summary = analysis.find_typical_areas(mapped)
    print("Average of each decade's songs, and share of them inside the typical area of each decade:")
    print(summary.round(2).to_string(), end="\n\n")

    path = analysis.trace_path(mapped)
    forecast, errors = analysis.find_best_forecast(path)
    print(f"Average error of past forecasts {analysis.AHEAD} years ahead:\n" + errors.round(2).to_string(), end="\n\n")
    print("Centre of the hits of the last years:\n" + path.iloc[-11:].round(2).T.to_string(), end="\n\n")
    print(f"Best forecast for {path.index[-1] + analysis.AHEAD}, with its 80% range:\n" + forecast.to_string(float_format="%.2f"), end="\n\n")

    names = songs["song"] + ", " + songs["performer"]
    for group, examples in figures.EXAMPLES.items():
        print(f"Example songs, {group}:\n" + mapped[names.isin(examples)][["song", "chart_year", "x", "y"]].round(2).to_string(index=False), end="\n\n")
    slow = analysis.METHODS["Trend slows down"]
    print("Forecast of each feature, and the average of the three hits closest to the forecast (standard deviations):")
    print(pd.DataFrame({"forecast": {name: analysis.forecast(averages[name].to_numpy(), slow)[-1] for name in MAP_FEATURES},
                        "hits": values[names.isin(figures.EXAMPLES[figures.FORECAST])].mean()}).round(2).to_string(), end="\n\n")

    directions = analysis.find_directions(songs)
    print("Average of each feature per decade, forecast and direction (standard deviations):")
    print(directions.round(2).to_string(), end="\n\n")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    figures.plot_feature_maps(mapped, loadings, OUTPUT_FOLDER / "feature_maps.png")
    figures.plot_feature_trends(averages, loadings, OUTPUT_FOLDER / "feature_trends.png")
    figures.plot_era_outlines(mapped, areas, summary, forecast, OUTPUT_FOLDER / "era_outlines.png")
    figures.plot_feature_directions(directions, OUTPUT_FOLDER / "feature_directions.png")
    figures.plot_summary(mapped, loadings, variance, areas, summary, forecast, averages, OUTPUT_FOLDER / "summary.png")
    print(f"Saved figures to {OUTPUT_FOLDER}")
