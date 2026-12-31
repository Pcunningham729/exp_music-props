"""Clean the raw Billboard and Spotify data and load the cleaned data, with one row per song.

Every analysis uses the same cleaned data. Run it with: uv run <analysis_name> clean
Without an analysis: uv run python -m exp_music_props.general_utils.clean
"""

from pathlib import Path

import pandas as pd

CHART_FILE = Path("data/billboard.csv")
FEATURES_FILE = Path("data/audio_features.csv")
# The same for June 2021 to December 2025, made by collect.py
NEW_CHART_FILE = Path("data/billboard_2021-2025.csv")
NEW_FEATURES_FILE = Path("data/audio_features_2021-2025.csv")
CLEAN_FILE = Path("data/processed/songs.csv")

AUDIO_FEATURES = [
    "danceability", "energy", "key", "loudness", "mode", "speechiness", "acousticness",
    "instrumentalness", "liveness", "valence", "tempo", "time_signature",
]
NEW_NAMES = {
    "spotify_genre": "genres",
    "spotify_track_duration_ms": "duration_ms",
    "spotify_track_explicit": "explicit",
    "spotify_track_album": "album",
    "spotify_track_popularity": "popularity",
}
# Words in a title that mark a holiday song
HOLIDAY_WORDS = (
    r"christmas|xmas|x-mas|santa|jingle|sleigh|noel|navidad|reindeer|rudolph|holy night|silent night|mistletoe|"
    r"winter wonderland|drummer boy|nutcracker|let it snow|frosty the snow|auld lang syne|happy holiday"
)


def tidy_charts(charts):
    """Add the date of each week, and keep one row per song and week."""
    charts = charts.assign(week=pd.to_datetime(charts["week_id"], format="%m/%d/%Y"))
    # A few songs are listed twice in one week. Keep the better position.
    return charts.sort_values(["week", "week_position"]).drop_duplicates(["song_id", "week"])


def summarise_charts(charts):
    """Turn weekly chart positions into one row per song."""
    charts = tidy_charts(charts)
    songs = charts.groupby("song_id").agg(
        song=("song", "first"),
        performer=("performer", "first"),
        first_week=("week", "min"),
        last_week=("week", "max"),
        peak_position=("week_position", "min"),
        weeks_on_chart=("week", "size"),
        weeks_in_top_10=("week_position", lambda positions: (positions <= 10).sum()),
    ).reset_index()
    songs["chart_year"] = songs["first_week"].dt.year
    songs["history_cut_off"] = (songs["first_week"] == charts["week"].min()) | (songs["last_week"] == charts["week"].max())
    return songs


def clean_features(features):
    """Return one row of Spotify data per song."""
    # Repeats of a song differ by a point or two of popularity at most, so the first one is kept
    df = features.drop_duplicates("song_id").rename(columns=NEW_NAMES)
    df[AUDIO_FEATURES] = df[AUDIO_FEATURES].mask(df["tempo"] == 0)  # tempo 0 means that Spotify's analysis failed
    df["genres"] = df["genres"].mask(df["genres"] == "[]")
    df["shares_spotify_track"] = df["spotify_track_id"].notna() & df["spotify_track_id"].duplicated(keep=False)
    return df.drop(columns=["song", "performer", "spotify_track_preview_url"])


def clean_songs(charts, features):
    """Run every cleaning step. Songs without a Spotify match are kept, with blanks."""
    songs = summarise_charts(charts).merge(clean_features(features), on="song_id", how="left", validate="one_to_one")
    songs["shares_spotify_track"] = songs["shares_spotify_track"].eq(True)
    songs["is_holiday"] = songs["song"].str.contains(HOLIDAY_WORDS, case=False)
    return songs


def load_clean_songs():
    """Read the cleaned songs."""
    return pd.read_csv(CLEAN_FILE, parse_dates=["first_week", "last_week"])


def main():
    """Clean the raw data and save it."""
    charts = pd.concat([pd.read_csv(CHART_FILE), pd.read_csv(NEW_CHART_FILE)], ignore_index=True)
    features = pd.concat([pd.read_csv(FEATURES_FILE, low_memory=False), pd.read_csv(NEW_FEATURES_FILE)], ignore_index=True)
    songs = clean_songs(charts, features)
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    # utf-8-sig lets Excel show accented letters correctly
    songs.to_csv(CLEAN_FILE, index=False, encoding="utf-8-sig")
    print(f"Saved {CLEAN_FILE}: {len(songs):,} songs, {len(songs.columns)} columns")
    print(f"{songs['popularity'].notna().sum():,} have Spotify popularity, {songs['energy'].notna().sum():,} have audio features")
    print(f"{songs['is_holiday'].sum()} look like holiday songs")


if __name__ == "__main__":
    main()
