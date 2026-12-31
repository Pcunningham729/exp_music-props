"""Song details that any analysis can use: sound features, standardized values and which songs to leave out."""

import numpy as np

SOUND = {
    "danceability": "Danceability",
    "energy": "Energy",
    "loudness": "Loudness",
    "speechiness": "Speechiness",
    "acousticness": "Acousticness",
    "instrumentalness": "Instrumentalness",
    "liveness": "Liveness",
    "valence": "Positive mood",
    "tempo": "Tempo",
    "log_duration": "Duration",
    "mode": "Major key",
    "explicit": "Explicit",
}
# The features used for the sound map. Major key and explicit are left out because they are yes/no,
# and there are almost no explicit songs before 1990.
MAP_FEATURES = [name for name in SOUND if name not in ("mode", "explicit")]
WRONG_VERSIONS = r"karaoke|tribute|made famous|cover version"  # album names of recordings by someone else


def compare_with_all(df, columns):
    """New columns alltime_...: standard deviations from the average of all songs in the table."""
    return ((df[columns] - df[columns].mean()) / df[columns].std()).add_prefix("alltime_")


def is_right_recording(df):
    """False for songs whose Spotify match is doubtful: a shared track, or a karaoke or tribute album."""
    return ~df["shares_spotify_track"] & ~df["album"].str.contains(WRONG_VERSIONS, case=False, na=False)


def add_sound(df):
    """Add log duration, turn explicit into 0 or 1, and keep only the songs that have every sound feature."""
    df = df.assign(log_duration=np.log(df["duration_ms"]), explicit=df["explicit"].astype(float))
    return df.dropna(subset=list(SOUND)).reset_index(drop=True)
