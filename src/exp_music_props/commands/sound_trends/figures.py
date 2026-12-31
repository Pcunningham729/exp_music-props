"""Redraws one figure from the cleaned data and opens it: uv run sound_trends figures <function name>.

Each function reruns only the part of the analysis its figure needs. Run the clean subcommand first.
"""

from pathlib import Path

from exp_music_props.analysis.sound_trends import genres, sound_map
from exp_music_props.cleaning.sound_trends import prepare
from exp_music_props.general_utils.cli import draw_and_open
from exp_music_props.visualization.sound_trends import genres as genres_figures
from exp_music_props.visualization.sound_trends import sound_map as sound_map_figures

RESULTS = Path("results/sound_trends")


def feature_maps():
    mapped, loadings, _ = sound_map.build_map(prepare.load_songs())
    draw_and_open(lambda mapped, path: sound_map_figures.plot_feature_maps(mapped, loadings, path),
                  mapped, RESULTS / "sound_map" / "feature_maps.png")


def feature_trends():
    songs = prepare.load_songs()
    _, loadings, _ = sound_map.build_map(songs)
    draw_and_open(lambda averages, path: sound_map_figures.plot_feature_trends(averages, loadings, path),
                  sound_map.average_features(songs), RESULTS / "sound_map" / "feature_trends.png")


def era_outlines():
    mapped, _, _ = sound_map.build_map(prepare.load_songs())
    forecast, _ = sound_map.find_best_forecast(sound_map.trace_path(mapped))
    areas, summary = sound_map.find_typical_areas(mapped)
    draw_and_open(lambda mapped, path: sound_map_figures.plot_era_outlines(mapped, areas, summary, forecast, path),
                  mapped, RESULTS / "sound_map" / "era_outlines.png")


def feature_directions():
    draw_and_open(sound_map_figures.plot_feature_directions, sound_map.find_directions(prepare.load_songs()),
                  RESULTS / "sound_map" / "feature_directions.png")


def summary():
    songs = prepare.load_songs()
    mapped, loadings, variance = sound_map.build_map(songs)
    forecast, _ = sound_map.find_best_forecast(sound_map.trace_path(mapped))
    areas, decades = sound_map.find_typical_areas(mapped)
    draw_and_open(lambda mapped, path: sound_map_figures.plot_summary(mapped, loadings, variance, areas, decades, forecast,
                                                                      sound_map.average_features(songs), path),
                  mapped, RESULTS / "sound_map" / "summary.png")


def genre_paths():
    songs, _ = genres.place_genres(prepare.load_songs(), prepare.group_genre, prepare.GENRES_END)
    draw_and_open(lambda paths, path: genres_figures.plot_genre_paths(paths, genres.describe_sound(songs), path),
                  genres.trace_genres(songs), RESULTS / "genres" / "genre_paths.png")
