# The sound of hits

How has the sound of Billboard hits changed since 1958, and where may it go?

## Data

The data comes from [TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-09-14): weekly Billboard Hot 100 charts (1958 to May 2021) with Spotify audio features and popularity. Download `billboard.csv` and `audio_features.csv` into `data/`, which is not in git.

Songs from June 2021 to December 2025 are added from three other sources: weekly charts from [utdata](https://github.com/utdata/rwd-billboard-data), recording codes from Deezer, and Spotify's audio features from ReccoBeats. Collecting them takes about 10 minutes, and no account is needed. If it is interrupted, run it again and it continues:

```
uv run python -m exp_music_props.general_utils.collect
```

Then make the cleaned dataset, `data/processed/songs.csv`:

```
uv run sound_trends clean
```

If `uv` reports "Access is denied" while installing, OneDrive is probably syncing `.venv`. Run the command again.

Columns added in cleaning:

| Column | Meaning |
|---|---|
| `first_week`, `chart_year` | When the song first charted |
| `peak_position`, `weeks_on_chart`, `weeks_in_top_10` | How big a hit it was |
| `history_cut_off` | The song was charting in the first or last week of the data, so its chart history may be incomplete |
| `is_holiday` | The title contains a holiday word, such as "Christmas" |
| `shares_spotify_track` | Another song has the same Spotify track, so one match may be wrong |

## Commands

Each analysis has its own command, named after its folder. Run commands from the project folder.

| Command | What it does |
|---|---|
| `uv run <analysis_name> list` | Shows every command for the analysis |
| `uv run <analysis_name> clean` | Cleans the raw data. Run this first |
| `uv run <analysis_name> analyze <part>` | Runs one part of the analysis, prints the numbers and saves its figures |
| `uv run <analysis_name> figures <figure>` | Redraws one figure and opens it |

## Analysis: sound_trends

How each part was done is in `methods/sound_trends/<part>.md`. What it found is in `results/sound_trends/<part>/<part>.md`.

| Command | What it does |
|---|---|
| `uv run sound_trends analyze sound_map` | Maps the sound of hit songs with PCA, follows it over time and forecasts it for 2035 |
| `uv run sound_trends analyze genres` | Compares the sound of five genres, and their paths on the sound map |

| Command | Figure |
|---|---|
| `uv run sound_trends figures summary` | `results/sound_trends/sound_map/summary.png` |
| `uv run sound_trends figures feature_maps` | `results/sound_trends/sound_map/feature_maps.png` |
| `uv run sound_trends figures feature_trends` | `results/sound_trends/sound_map/feature_trends.png` |
| `uv run sound_trends figures era_outlines` | `results/sound_trends/sound_map/era_outlines.png` |
| `uv run sound_trends figures feature_directions` | `results/sound_trends/sound_map/feature_directions.png` |
| `uv run sound_trends figures genre_paths` | `results/sound_trends/genres/genre_paths.png` |

## Code

Code lives in `src/exp_music_props/`. Each folder except `general_utils/` has one subfolder per analysis:

- `cleaning/<analysis_name>/`: prepares the cleaned data for that analysis
- `analysis/<analysis_name>/`: the statistics, one file per part
- `visualization/<analysis_name>/`: the figures, one file per part
- `commands/<analysis_name>/`: `main.py` lists the parts and figures, `figures.py` redraws single figures, and the other files run one part each

Code that any analysis can use is in `general_utils/`:

- `collect.py`: collects the songs from June 2021 to December 2025
- `clean.py`: joins and cleans the raw data and loads the cleaned data
- `songs.py`: song details that several analyses use, such as sound features and standardized values
- `style.py`: chart colours and defaults
- `cli.py`: builds the `list`, `clean`, `analyze` and `figures` subcommands
