"""Terminal command: uv run sound_trends analyze genres (run the clean subcommand first)."""

from pathlib import Path

from exp_music_props.analysis.sound_trends import genres as analysis
from exp_music_props.cleaning.sound_trends.prepare import GENRES_END, group_genre, load_songs
from exp_music_props.visualization.sound_trends import genres as figures

OUTPUT_FOLDER = Path("results/sound_trends/genres")


def main():
    songs, loadings = analysis.place_genres(load_songs(), group_genre, GENRES_END)
    print(f"{len(songs):,} songs up to May 2021. Songs per genre:\n" + songs["genre"].value_counts().to_string())
    print(f"Share of the songs in the five genres: {songs['genre'].isin(analysis.GENRES).mean():.1%}")
    print(f"Share of the differences between songs that are differences between genres: {analysis.share_between_genres(songs):.1%}", end="\n\n")

    sound = analysis.describe_sound(songs)
    print("Average of each genre, compared with all hits of the same year (standard deviations):\n" + sound.round(2).to_string(), end="\n\n")
    paths = analysis.trace_genres(songs)
    for genre, (own, others) in paths.items():
        print(f"{genre}, centre of each decade, next to all other hits:")
        print(own.join(others, rsuffix="_others").round(2).to_string(), end="\n\n")
    print("Share of the differences between years that a map keeps, and correlation of the genre's yearly path with that of all other hits:")
    print(analysis.compare_maps(songs, loadings).round(2).to_string(), end="\n\n")
    print("Move up from the 2000s to 2020-21, by the genre that is left out:\n" + analysis.find_climb(songs).round(2).to_string(), end="\n\n")

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    figures.plot_genre_paths(paths, sound, OUTPUT_FOLDER / "genre_paths.png")
    print(f"Saved figure to {OUTPUT_FOLDER}")
