"""Terminal command: uv run sound_trends (run it from the project folder).

To add a part or a figure to this analysis, add it to PARTS below. pyproject.toml does not change.
"""

from exp_music_props.general_utils.cli import run_command

# Each part runs main() in the file with the same name in this folder.
# Each figure runs the function with the same name in figures.py.
PARTS = {
    "sound_map": {
        "about": "Maps the sound of hit songs with PCA, follows it over time and forecasts it for 2035",
        "figures": {
            "summary": "The whole story on one page: the decades on the map, how to read it, and the features over time",
            "feature_maps": "The map coloured by the main features of each axis, and their share of it",
            "feature_trends": "How the main features of the map changed over time, year by year",
            "era_outlines": "All hits on one map, with the typical area, average and three example songs of each decade, and the forecast",
            "feature_directions": "Whether each feature stays as it is until 2035 or heads towards an earlier decade",
        },
    },
    "genres": {
        "about": "Compares the sound of five genres, and their paths on the sound map",
        "figures": {
            "genre_paths": "The path of each genre on the sound map, and how each genre sounds",
        },
    },
}


def main():
    run_command("sound_trends", PARTS)


if __name__ == "__main__":
    main()
