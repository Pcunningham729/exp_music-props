"""Collect the songs that charted after the TidyTuesday data ends (29 May 2021), up to the end of 2025.

Run it with: uv run python -m exp_music_props.general_utils.collect
It saves two raw files next to the TidyTuesday files, with the same column names. If it is interrupted, run it again:
songs that are already in the features file are skipped. Then run the clean subcommand.

Weekly charts come from github.com/utdata/rwd-billboard-data. Each song is found by name on Deezer, which gives the
code of its recording (ISRC). ReccoBeats gives the sound features that belong to this code.
"""

import json
import re
import time
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

import pandas as pd

from exp_music_props.general_utils.clean import CHART_FILE, FEATURES_FILE, NEW_CHART_FILE, NEW_FEATURES_FILE

CHARTS_URL = "https://raw.githubusercontent.com/utdata/rwd-billboard-data/main/data-out/hot-100-current.csv"
DEEZER = "https://api.deezer.com/search?limit=10&q="
RECCOBEATS = "https://api.reccobeats.com/v1/"
LAST_DAY = "2025-12-31"
CHUNK = 200  # songs per save
BATCH = 40  # recordings per request, the most that ReccoBeats accepts
SAME_TITLE = 0.85  # how similar two titles must be (0 to 1)
# Same title and artist as an older hit, but a different song
DIFFERENT_SONGS = ["ForeverLil Baby Featuring Fridayy"]
# Listings of one song that differ in title or lead artist, found because they have the same Spotify track: later listing -> first listing
SAME_SONGS = {
    "Fuk Sumn\u00a5$: Ye & Ty Dolla $ign": "Fuk Sumn\u00a5$: Kanye West & Ty Dolla $ign",
    "Burn\u00a5$: Ye & Ty Dolla $ign": "Burn\u00a5$: Kanye West & Ty Dolla $ign",
    "Carnival\u00a5$: Ye & Ty Dolla $ign Featuring Rich The Kid & Playboi Carti": "Carnival\u00a5$: Kanye West & Ty Dolla $ign",
    "Soak City310babii": "Soak City (Do It)310babii",
    "You're Losing Me (From The Vault)Taylor Swift": "You're Losing MeTaylor Swift",
    "Think I'm In Love With YouChris Stapleton": "I Think I'm In Love With YouChris Stapleton",
    "Area CodesKaliii": "Area CodesKali",
}
OTHER_VERSIONS = re.compile(r"\b(karaoke|tribute|remix|live|sped up|slowed|instrumental|acoustic|cover|made famous|version)\b", re.I)
SHORT_PARTS = re.compile(r"\b(intro|outro|interlude|poem|skit|reprise)\b", re.I)
FEATURES = ["danceability", "energy", "key", "loudness", "mode", "speechiness", "acousticness", "instrumentalness",
            "liveness", "valence", "tempo"]


def simplify(text):
    """Lower case, without accents, brackets, featured artists and punctuation."""
    text = unicodedata.normalize("NFKD", str(text)).encode("ascii", "ignore").decode().lower()
    text = re.sub(r"\(.*?\)|\[.*?\]", " ", text)
    text = re.sub(r"\b(feat|featuring|ft)\b.*", "", text).replace("&", " and ").replace("$", "s")
    return " ".join(re.sub(r"[^a-z0-9 ]", "", text).split())


def get_lead_artist(performer):
    """The first artist named."""
    name = performer.lower().removeprefix("\u00a5$: ")
    return re.split(r" featuring | feat\.? | ft\.? | & | and | with |, | / | x | \(|\+|: ", name)[0].strip()


def name_song(title, performer):
    """A name that is the same for different spellings and credits of one song."""
    return re.sub(r"[^a-z0-9]", "", title.lower()) + "|" + re.sub(r"[^a-z0-9]", "", get_lead_artist(performer))


def collect_charts():
    """Save the new chart weeks. A song that is listed under several spellings or credits gets the first one."""
    old = pd.read_csv(CHART_FILE, usecols=["week_id", "song", "performer", "song_id"])
    old["week"] = pd.to_datetime(old["week_id"], format="%m/%d/%Y")
    charts = pd.read_csv(CHARTS_URL).rename(columns={"title": "song", "current_week": "week_position"})
    charts["week"] = pd.to_datetime(charts["chart_week"])
    charts = charts[(charts["week"] > old["week"].max()) & (charts["week"] <= LAST_DAY)].sort_values(["week", "week_position"])
    charts["song_id"] = charts["song"] + charts["performer"]
    charts["week_id"] = charts["week"].dt.strftime("%m/%d/%Y")

    known = old.sort_values("week").drop_duplicates("song_id", keep="last")
    changed = ~charts["song_id"].isin(known["song_id"]) & ~charts["song_id"].isin(DIFFERENT_SONGS)
    both = pd.concat([known, charts[changed].drop_duplicates("song_id")])
    both["name"] = [name_song(song, performer) for song, performer in zip(both["song"], both["performer"])]
    # The latest old listing of a song, or else its first new listing
    first = pd.concat([both.iloc[:len(known)].drop_duplicates("name", keep="last"), both.iloc[len(known):]]).drop_duplicates("name").set_index("name")
    names = both.iloc[len(known):].set_index("song_id")["name"]
    for column in ["song", "performer", "song_id"]:
        charts[f"first_{column}"] = charts["song_id"].map(names).map(first[column]).fillna(charts[column])
    for column in ["song", "performer", "song_id"]:
        charts[column] = charts[f"first_{column}"]
    details = charts.drop_duplicates("song_id").set_index("song_id")
    for later, earlier in SAME_SONGS.items():
        charts.loc[charts["song_id"] == later, ["song", "performer", "song_id"]] = [*details.loc[earlier, ["song", "performer"]], earlier]
    charts[["week_id", "week_position", "song", "performer", "song_id"]].to_csv(NEW_CHART_FILE, index=False)
    print(f"Saved {NEW_CHART_FILE}: {charts['week'].nunique()} weeks, {charts['song_id'].nunique():,} songs")
    return charts[~charts["song_id"].isin(known["song_id"])].drop_duplicates("song_id")[["song_id", "song", "performer"]]


def read_json(url):
    """Read a web service. Waits and tries again if it is busy, and stops the run if it stays unavailable."""
    for wait in [2, 5, 10, 20, None]:
        try:
            answer = json.load(urlopen(Request(url, headers={"Accept": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=30))
            if "error" not in answer:
                return answer
            problem = answer["error"]
        except HTTPError as error:
            if error.code in (400, 404):  # nothing found
                return {}
            problem = error
        except OSError as error:
            problem = error
        if wait is None:
            raise RuntimeError(f"No answer from {url[:60]}: {problem}")
        time.sleep(wait)


def is_same(song, performer, title, artist):
    """Is this search result the song itself, and not a remix, a live version or somebody else's?"""
    # Titles are compared with and without a subtitle, as in "Song - From the film"
    similar = any(SequenceMatcher(None, simplify(song), simplify(found)).ratio() >= SAME_TITLE for found in [title, title.split(" - ")[0]])
    names = simplify(artist)
    same_artist = bool(names) and (names in simplify(performer) or simplify(get_lead_artist(performer)) in names)
    other_version = OTHER_VERSIONS.search(title) and not OTHER_VERSIONS.search(song)
    same_part = bool(SHORT_PARTS.search(title)) == bool(SHORT_PARTS.search(song))
    return similar and same_artist and same_part and not other_version


def find_recording(row):
    """Find a song on Deezer. Returns its recording code, album and whether it is explicit."""
    results = read_json(DEEZER + quote(f"{simplify(get_lead_artist(row.performer))} {simplify(row.song)}")).get("data", [])
    time.sleep(0.25)
    for result in results:
        if result.get("isrc") and is_same(row.song, row.performer, result["title"], result["artist"]["name"]):
            return {"isrc": result["isrc"], "spotify_track_album": result["album"]["title"], "spotify_track_explicit": result["explicit_lyrics"]}
    return {}


def read_features(codes):
    """Features, length and popularity per recording code. If Spotify lists a recording several times, the most popular one is used."""
    codes = sorted(set(codes))
    requests = [(kind, ",".join(codes[i:i + BATCH])) for kind in ["audio-features", "track"] for i in range(0, len(codes), BATCH)]
    with ThreadPoolExecutor(3) as pool:
        answers = list(pool.map(lambda request: read_json(f"{RECCOBEATS}{request[0]}?ids={request[1]}").get("content", []), requests))
    features, tracks = ({item["id"]: item for (kind, _), items in zip(requests, answers) if kind == wanted for item in items}
                        for wanted in ["audio-features", "track"])
    found = {}
    for track in sorted(tracks.values(), key=lambda track: track["popularity"] or 0):
        if track["id"] in features:
            found[track["isrc"]] = {**{name: features[track["id"]].get(name) for name in FEATURES},
                                    "spotify_track_id": track["href"].split("/")[-1], "spotify_track_duration_ms": track["durationMs"],
                                    "spotify_track_popularity": track["popularity"]}
    return found


def collect_features(songs):
    """Look up every song and save its features, a few hundred songs at a time."""
    columns = list(pd.read_csv(FEATURES_FILE, nrows=0).columns)
    done = pd.read_csv(NEW_FEATURES_FILE)["song_id"] if NEW_FEATURES_FILE.exists() else []
    songs = songs[~songs["song_id"].isin(done)]
    for start in range(0, len(songs), CHUNK):
        chunk = songs.iloc[start:start + CHUNK]
        with ThreadPoolExecutor(4) as pool:
            recordings = pd.DataFrame(list(pool.map(find_recording, chunk.itertuples())), index=chunk.index,
                                      columns=["isrc", "spotify_track_album", "spotify_track_explicit"])
        found = read_features(recordings["isrc"].dropna())
        table = pd.concat([chunk, recordings, pd.DataFrame([found.get(code, {}) for code in recordings["isrc"]], index=chunk.index)], axis=1)
        table.reindex(columns=columns).to_csv(NEW_FEATURES_FILE, mode="a", header=not NEW_FEATURES_FILE.exists(), index=False)
        print(f"{start + len(chunk):,} of {len(songs):,} songs, {table['energy'].notna().mean():.0%} of the last {len(chunk)} with features", flush=True)


if __name__ == "__main__":
    collect_features(collect_charts())
