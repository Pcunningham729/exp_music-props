"""Prepare the cleaned songs for the sound_trends analysis. Nothing is saved here."""

import re

import pandas as pd

from exp_music_props.general_utils.clean import load_clean_songs
from exp_music_props.general_utils.songs import (
    add_sound,
    is_right_recording,
)

# Spotify lists many narrow genres per artist. The group matching most of them is used; ties go to the first group
GENRE_GROUPS = {
    "Hip hop": r"\brap\b|hip hop|\btrap\b|drill|crunk|g funk",
    "Country": r"country|nashville|honky|bluegrass|red dirt",
    "R&B and soul": r"r&b|soul|funk|motown|disco|quiet storm|new jack|urban contemporary|doo-wop",
    "Dance": r"\bedm\b|house|electro|techno|hi-nrg|freestyle|eurodance|\bdance\b(?! pop| rock)",
    "Rock": r"rock|metal|punk|grunge|new wave|mellow gold|british invasion|indie",
    "Easy listening and jazz": r"adult standards|easy listening|lounge|jazz|swing|brill building|space age",
    "Pop": r"pop|boy band|girl group|idol",
}
GENRES_END = "2021-06-01"  # the songs added from this date on have no genres


def load_songs():
    """Return every hit with sound features. A song belongs to the year in which it first charted."""
    df = load_clean_songs()
    return add_sound(df[~df["is_holiday"] & is_right_recording(df)])


def group_genre(genres):
    """Turn Spotify's list of narrow genres into one broad group."""
    if pd.isna(genres):
        return "Unknown"
    matches = {name: len(re.findall(pattern, genres)) for name, pattern in GENRE_GROUPS.items()}
    best = max(matches, key=matches.get)
    return best if matches[best] else "Other"
