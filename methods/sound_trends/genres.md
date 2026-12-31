# Genres on the sound map: methods

**Technique:** comparison of group averages, on the axes of a principal component analysis (PCA)

**Analysis:** `sound_trends`, part `genres`

What it found: [results/sound_trends/genres/genres.md](../../results/sound_trends/genres/genres.md). The map itself is explained in [sound_map.md](sound_map.md).

## Question

The sound map follows the centre of *all* hits. Does that hide large differences between genres? There are three possible answers:

- Genres sound alike and moved alike, so one map describes them all.
- Genres sound different, but moved in a similar direction, so one map describes the change but not the level of each genre.
- Genres moved in different directions, so the path of all hits describes none of them.

## The idea in plain English

We do two simple things for each of five genres.

1. **Follow it on the same map.** We take only the songs of one genre, find their centre in each decade, and draw its path. Behind it we draw the path of all *other* hits. If the two have the same shape, the genre changed like the rest of the charts.
2. **Describe its sound.** We compare the genre's songs with all hits of the same year, for each of the ten sound features. This shows what sets the genre apart, whatever the year.

The other hits leave the genre out, because otherwise a large genre would partly be compared with itself.

As a check, we also ask how well the shared map suits each genre. PCA finds the two axes that show the most change between years. We let it find the best two axes for each genre alone and see how much more of the genre's change they show.

## Key variables and parameters

### Dependent variable

There is no dependent variable in the strict sense, because nothing is predicted. Two quantities take its place:

| | Position of a genre | Sound of a genre |
|---|---|---|
| Name in the code | `x` and `y`, from `trace_genres()` | One value per feature, from `describe_sound()` |
| One value belongs to | One genre in one decade | One genre and one feature, over all years |
| Unit | Map units (no everyday meaning) | Standard deviations: 1 is a typical difference between songs |
| High and low | `x`: right is less acoustic, longer, louder. `y`: up is shorter, louder, wordier, gloomier | Above 0: more of the feature than the hits of the same years. Below 0: less |

### From raw data to the values used

**Raw data**

| Variable | Column | Source | Unit | Already relative to other songs? |
|---|---|---|---|---|
| Genre tags | `genres` | Spotify, via TidyTuesday | List of narrow genres of the *artist* | No |
| Ten sound features | `MAP_FEATURES` | Spotify, see [sound_map.md](sound_map.md) | Differs per feature | No |
| First week on the chart | `first_week` | Billboard | Date | No |

**Transformations made by us**, in this order

| Raw | New | What is done | Compared with | Why | Function |
|---|---|---|---|---|---|
| `duration_ms` | `log_duration` | Natural logarithm | No other songs | A few very long songs would dominate | `add_sound()` |
| Ten features | Same names, standardized | Minus the average, divided by the standard deviation | All 26,576 songs of 1958 to 2025 | Puts all features on one scale | `compare_with_all()` |
| Standardized features | `x`, `y` | Weighted sum, with the weights of the shared map (`loadings`) | Same reference | Places the songs on the map | `build_map()` |
| `genres` | `genre` | Narrow genres are sorted into broad groups by their words (`GENRE_GROUPS`). The group that matches most often is used, and ties go to the group that comes first | No other songs | Hundreds of narrow genres are too many to compare | `group_genre()` |
| `chart_year` | Decade | Rounded down to ten years | No other songs | Gives enough songs per genre | `trace_genres()` |
| `x`, `y` | Centre of a genre, and of the other hits | Average per decade | Same reference: 0 is the average of all hits | Gives the paths | `trace_genres()` |
| Standardized features | Difference from the year | Minus the average of all hits of the same `chart_year` | All hits of that year, of every genre | Genres were popular at different times | `describe_sound()` |
| Difference from the year | Bars | Average over all songs of a genre | Same reference | Gives the sound of the genre | `describe_sound()` |

In the code the standardized features keep their raw names, such as `speechiness`, after `place_genres()`.

**Example (real song):** "Lean Back" by Terror Squad (2004) has the genres "bronx hip hop" and "hardcore hip hop". Both match Hip hop, so `genre` is Hip hop. Its standardized speechiness is 4.94: it is 4.94 standard deviations above the average of all hits. The hits of 2004 have an average of 0.39, so its difference from the year is 4.94 - 0.39 = 4.55. This value is averaged with those of all other hip hop hits.

### What each value is compared with

- **Positions** are compared with all songs of all years. 0 is their average. This way both time and genre can be seen.
- **Bars** are compared with all hits of the same year, including the genre itself and the songs outside the five genres. Change over time can no longer be seen in them.

The difference matters. Most hip hop hits are recent, and recent hits are louder than older ones. Compared with all years, hip hop would look loud partly because it is recent. Compared with the same year, only the difference between genres is left. For example, with invented numbers: a song with a loudness of 0.5 is at +0.8 in a year with an average of -0.3, but at 0 in a year with an average of 0.5.

A large genre is part of its own comparison group, which makes its bars slightly smaller.

### Key parameters (estimated)

| Parameter | Name in the code | Meaning | How to interpret it |
|---|---|---|---|
| **Share kept by the shared map** | `shared_map` | How much of the genre's differences between years the two shared axes show | 100%: everything. Low: the genre changed in ways that the map does not show |
| **Share kept by its own map** | `own_map` | The same, for the best two axes for this genre alone | The highest value possible with two axes. If it is close to `shared_map`, a separate map would add little |
| **Others on the shared map** | `others_on_shared_map` | The same, for all other hits of the same years | Shows whether a low share is due to the genre or to its years |
| **Correlation of the paths** | `correlation_x`, `correlation_y` | Whether the genre and the other hits moved together from year to year | 1: in step. 0: unrelated. Negative: in opposite directions. It ignores a constant distance |
| **Share between genres** | `share_between_genres()` | How much of all differences between songs is due to the genre | 0%: all genres have the same average. 100%: all songs of a genre are alike |
| **Climb** | `find_climb()` | How far up the centre of the charts moved from the 2000s to 2020-21, with each genre left out in turn | Much smaller without a genre: that genre contributed much of it |

### Settings (chosen by us)

| Setting | Value | Why |
|---|---|---|
| Genres (`GENRES`) | Pop, R&B and soul, Rock, Country, Hip hop | The five largest groups. Dance, and Easy listening and jazz, have too few hits in most decades |
| Songs per decade (`SMALLEST_DECADE`) | 50 | With fewer, single artists would move the centre |
| Songs per year (`SMALLEST_YEAR`) | 20 | The same reason, for the check of the maps |
| End of the genre data (`GENRES_END`) | June 2021 | Later songs have no genres |

## Data

The songs are those of the sound map, up to May 2021: 23,869 songs. The five genres have 83% of them. The others are Dance, Easy listening and jazz, artists whose tags fit no group ("Other"), and artists without tags ("Unknown"). They have no panel of their own, but count as "other hits".

The map is not built again. It still comes from all 26,576 songs up to 2025, so positions are the same as in the figures of the sound map.

## Steps

### 1. Sort songs into genres and place them on the map

**What and why:** `place_genres()` takes the map as it is, adds the genre and drops the songs without genre data.

**Example (invented):** an artist has the tags "pop rap", "rap" and "dance pop". Hip hop matches twice ("rap" and "rap") and Pop twice ("pop" and "pop"). On a tie the first group in the list is used, which is Hip hop.

**How to interpret it:** the genre describes the artist and not the song. A ballad by a rapper counts as Hip hop.

### 2. Follow each genre

**What and why:** `trace_genres()` averages the positions per decade:

$$c_{gd} = \frac{1}{n_{gd}} \sum_{i \in g,d} t_i$$

| Symbol | In the code | Meaning |
|---|---|---|
| $t_i$ | `x`, `y` | Position of song $i$ |
| $n_{gd}$ | `songs` | Songs of genre $g$ in decade $d$ |
| $c_{gd}$ | rows of the genre's path | Centre of the genre in that decade |

**Example (invented):** three songs at `x` = 0.2, 0.6 and 1.0 have their centre at 0.6.

**How to interpret it:** compare the *shape* of the genre's path with that of the other hits. A constant distance only says that the genre sounds different.

### 3. Describe the sound of each genre

**What and why:** `describe_sound()` subtracts the average of the year and averages the rest:

$$b_{gj} = \frac{1}{n_g} \sum_{i \in g} (z_{ij} - \bar{z}_{t(i)j})$$

| Symbol | In the code | Meaning |
|---|---|---|
| $z_{ij}$ | standardized feature columns | Feature $j$ of song $i$ |
| $\bar{z}_{t(i)j}$ | average per `chart_year` | Average of feature $j$ over all hits of the year of song $i$ |
| $n_g$ | songs per `genre` | Songs of genre $g$ |
| $b_{gj}$ | result of `describe_sound()` | Length of the bar |

**Example (invented):** two songs are 0.3 and 0.7 above their years. The bar is 0.5.

**How to interpret it:** about 0.2 is small, 0.5 clear and 0.8 large. It describes the genre as a group. Single songs vary far more.

### 4. Check the shared map

**What and why:** `compare_maps()` makes a table of yearly averages for each genre and calculates how much of its differences between years two axes keep:

$$K = \frac{\sum_t \lVert (\bar{z}_t - \bar{z}) W \rVert^2}{\sum_t \lVert \bar{z}_t - \bar{z} \rVert^2}$$

| Symbol | In the code | Meaning |
|---|---|---|
| $\bar{z}_t$ | `averages` | The ten features of the genre, averaged over year $t$ |
| $\bar{z}$ | `averages.mean()` | The average of these years |
| $W$ | `axes` | The two axes: those of the shared map, or the best ones for the genre |
| $K$ | `share_kept()` | Share kept |

**Example (invented):** the yearly averages differ by 10 units in total, and 8 of them can be seen on the map. The share is 80%.

**How to interpret it:** small genres have noisier yearly averages. Random noise points in all directions, which lowers both shares, so compare `shared_map` with `own_map` and not with 100%.

`share_between_genres()` divides the variance of the genre averages by that of the songs, over the five genres. `find_climb()` repeats the average height per decade without each genre.

## How this answers the question

| Possible answer | What we would expect to see |
|---|---|
| Genres sound and moved alike | Short bars, and coloured paths on top of the gray bands |
| Genres sound different but moved alike | Long bars, and paths with the same shape as the gray bands, perhaps next to them |
| Genres moved differently | Paths with other shapes or directions, and `shared_map` far below `own_map` |

## How to read the figures

**`genre_paths`:** *How different are the genres, and did they change in the same way?* One column is one genre.

**Upper row: where each genre was on the sound map**

- **Diamond:** the centre of the genre's songs in one decade, coloured by time from blue (1960s) to red (2020s). The black line joins the decades in order. Only the first and the last are named. Decades with fewer than 50 songs are missing, and the 2020s are only 2020 to May 2021.
- **Gray band:** the same path for all other hits, always from the 1960s to the 2020s. It differs a little between panels, because each leaves out another genre. Its width has no meaning.
- **Axes:** right is less acoustic, longer and louder. Up is shorter, louder, wordier (more spoken words) and gloomier. Each axis mixes several features. They have no numbers, because map units have no everyday meaning. All panels show the same part of the map.
- **One mark in words:** a red diamond above the end of the gray band means that the genre's hits of 2020-21 were shorter, louder, wordier or gloomier than the other hits of that time.
- **Look for:** whether the black line has the same shape as the gray band.

**Lower row: how each genre sounds**

- **Bar:** the average of one feature over all songs of the genre, compared with all hits of the same year. Purple is more, gray is less.
- **Horizontal axis:** standard deviations. 0 (the black line) is the average of the hits of the same year.
- **Vertical axis:** the ten features. The one with the longest bar in any genre comes first.
- **One mark in words:** a purple bar to 0.5 at danceability means that the genre's hits were, on average, half a standard deviation more danceable than the other hits of their year.
- **Look for:** the long bars. Very short ones should not be read, because the figure shows no uncertainty.

## What this analysis cannot tell us

- **Whether a song belongs to its genre.** Spotify's tags describe artists, and they describe them today, not at the time of the hit.
- **Anything after May 2021.**
- **How varied a genre is.** Only centres are shown.
- **How genres influence each other.** If pop borrows from hip hop, this counts as a change within pop.
- **How certain small differences are.** There are no intervals.

## Code

Run `uv run sound_trends clean`, then `uv run sound_trends analyze genres`. `uv run sound_trends figures genre_paths` redraws the figure.

| File in `src/exp_music_props/` | Purpose |
|---|---|
| `cleaning/sound_trends/prepare.py` | `load_songs()`: sample. `group_genre()` and `GENRE_GROUPS`: genres (step 1) |
| `analysis/sound_trends/genres.py` | `place_genres()` (step 1), `trace_genres()` (step 2), `describe_sound()` (step 3), `compare_maps()`, `share_kept()`, `share_between_genres()` and `find_climb()` (step 4) |
| `analysis/sound_trends/sound_map.py` | `build_map()` and `find_axes()`: the map |
| `visualization/sound_trends/genres.py` | `plot_genre_paths()`: the figure |
| `commands/sound_trends/genres.py` | Runs the analysis, prints the numbers and saves the figure |
