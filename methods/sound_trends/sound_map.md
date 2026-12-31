# Sound map: how has music moved through the space of sounds?

**Analysis:** principal component analysis (PCA) of the yearly averages of ten sound features, followed over time, with a forecast of the average position ten years ahead.

**Findings:** [results/sound_trends/sound_map/sound_map.md](../../results/sound_trends/sound_map/sound_map.md)

## Question

If every hit is placed on one map of sound, where is the centre of each year's hits? Has it moved steadily, stood still, or turned around? Which features of the music changed? And where may it go next? And does each feature stay as it is, head back towards an earlier decade, or go somewhere new?

## The idea in plain English

Spotify describes each song with numbers such as energy, loudness and danceability. We use ten of them. Nobody can picture ten dimensions at once, so we want a flat map with only two.

That works because the ten numbers overlap. When hits became less acoustic, for example, they also became more energetic, so one direction on a map can stand for both. **Principal component analysis (PCA)** finds the mixtures of features along which things differ the most. The first mixture becomes the left-right axis, and the second becomes the up-down axis.

**Which differences should the map show?** Our question is about time, so the map is built to show how *years* differ. First we average the ten features over the hits of each year. PCA then finds the two mixtures along which these yearly averages differ the most.

The alternative is to build the axes from single songs. We tried this first and gave it up. Songs of the same year differ in many ways that have nothing to do with time, and a map of these differences can miss a real change between years. On that map, hits of 2017-21 landed on the same spot as hits of the 1990s, although they are much shorter and contain more speech. A reader would take the same spot for the same sound.

We then do five things:

1. Place every song on the map, and work out what the two axes mean.
2. Average the hits of each decade. Joining these averages shows how the centre of the charts moved.
3. Follow each important feature by itself, year by year.
4. Forecast where the centre of the charts may be ten years after the data ends.
5. Check for each feature whether its forecast stays as it is now, heads towards an earlier decade, or goes somewhere new. Two hits can be close on a flat map for different reasons, so this has to be checked feature by feature.

The map is built once, from all years together. It never changes, so when the centre of the charts moves, the music has changed and not the map.

## Key variables and parameters

### Dependent variable

PCA has no dependent variable in the strict sense: it does not predict one thing from another. What takes its place is **the position of the centre of the charts**, which we follow over time. The *centre* of a group of songs is the average of their positions, or of their features. It describes the group and not a typical song: songs of the same year differ a lot, and no single song needs to sound like the centre.

| | |
|---|---|
| Name in the code | `x` (left-right) and `y` (up-down), averaged per year by `trace_path()` |
| One value belongs to | One year. It is the average position of all songs that first charted in that year |
| Made from | The ten sound features of each song (steps 1 and 2) |
| Unit | Map units. 98% of songs lie between -3.6 and 2.4 on `x`, and between -2.5 and 2.5 on `y` |
| High and low | Higher `x` is further right and higher `y` further up. Step 3 explains what that means for the sound |

**Example (real song):** "Lean Back" by Terror Squad sits at `x` = 2.90 and `y` = 2.12. It is one of the songs that make up the average of 2004.

### From raw data to the values used

The dataset has one fixed value per song, given by Spotify or counted from the Billboard charts. Except for chart positions, which are not used here, none of these values depends on other songs. **Every "above" or "below average" in this analysis was calculated by us.** The first table shows what comes with the dataset, and the second what we do to it.

**Raw data**

| Raw value | Column | Where it comes from | Unit | Already relative to other songs? |
|---|---|---|---|---|
| Seven sound features | `danceability`, `energy`, `speechiness`, `acousticness`, `instrumentalness`, `liveness`, `valence` | Spotify's software, from the recording | 0 to 1 | No. Each song is scored by itself, whatever its year |
| Loudness | `loudness` | Spotify's software, from the recording | Decibels | No |
| Tempo | `tempo` | Spotify's software, from the recording | Beats per minute | No |
| Length | `duration_ms` | Spotify | Milliseconds | No |
| Date of the first week | `first_week` | Counted from the Billboard Hot 100 | Date | No |

**Two sources.** For songs that first charted up to May 2021, the features come from the TidyTuesday download. For later songs they come from ReccoBeats, a service that provides the same Spotify features (see Data). The columns and units are the same.

Column names are those of the cleaned data (`data/processed/songs.csv`). In the downloaded file, `duration_ms` is `spotify_track_duration_ms`. Cleaning only renames these, it does not change their values.

**Transformations made by us, in this order**

| New value | Made from | What is done | Compared with which songs? | Why | Function |
|---|---|---|---|---|---|
| `chart_year` | `first_week` | The year is taken from the date | No other songs | Gives each song one year | `summarise_charts()` |
| `log_duration` | `duration_ms` | Natural logarithm | No other songs | Stops a few very long songs from dominating | `add_sound()` |
| **`alltime_...`** (e.g., `alltime_energy`), $z_{ij}$ | The ten features | Minus the average, divided by the standard deviation (step 1) | **All 26,576 songs of all years** | Puts decibels, beats per minute and 0-to-1 scores on one scale | `compare_with_all()` |
| Yearly averages of the features, $\bar{z}_{tj}$ | `alltime_...` | Average per `chart_year` (steps 2 and 4) | Same reference: 0 is the average of all hits | The axes are built from these 68 rows | `average_features()` |
| `x`, `y` | The ten standardized features of a song | Weighted sum, with the weights found from the yearly averages (step 2) | All songs of all years, through the standardized features | Turns ten numbers into two | `build_map()` |
| 5-year average of the features | Yearly averages of the features | Centred 5-year average (step 4) | Same reference | Shows the direction in `feature_trends` | `smooth()` |
| Yearly `x`, `y` | `x`, `y` of songs | Average per `chart_year` (step 4) | Same reference: 0 is still the average of all hits | Gives one centre per year | `trace_path()` |
| Decade average: `x`, `y` in `summary` | `x`, `y` of songs | Average over all songs of a decade, 1960s to 2020s (step 5). Each song counts once, so years with more songs count more | Same reference | Gives one centre per decade | `find_typical_areas()` |
| Forecast for 2035 | Yearly `x`, `y` | Trend of the last ten years, extended (step 6) | Same reference | Shows where the centre of the charts may go | `find_best_forecast()` |
| Decade averages of the features | `alltime_...` | Average over all songs of a decade, 1960s to 2020s (step 7) | Same reference: 0 is the average of all hits | Gives one level per feature and decade | `find_directions()` |
| `forecast` of a feature | Yearly averages of the feature | Trend of the last ten years, extended (steps 6 and 7) | Same reference | Shows where the feature may go | `find_directions()` |
| `move`, `distance` | Decade averages and `forecast` | Forecast minus the 2020s, and distance from the forecast to an earlier decade (step 7) | The songs of the 2020s, or of that decade | Shows whether and where a feature moves | `find_directions()` |
| `density` | `x`, `y` of songs | Songs of a decade counted on a fine grid, then smoothed (step 5) | Only songs of the same decade | Shows where a decade's songs concentrate | `find_typical_areas()` |

A value that Spotify could not measure (tempo of 0) is treated as missing, and the song is left out.

In the code, a column without a prefix (`energy`) is always the raw value.

**Example (real song):** "Lean Back" by Terror Squad (2004)

| Stage | Value | What it says |
|---|---|---|
| Raw `energy`, from Spotify | 0.922 | Very energetic on Spotify's scale of 0 to 1. Says nothing about other songs |
| Average and standard deviation of all songs | 0.6195 and 0.1956 | |
| `alltime_energy`, by us | (0.922 - 0.6195) / 0.1956 = **+1.55** | Clearly more energetic than the average of all hits of 1958-2025 |
| Position `x`, by us | **2.90** | Energy and the other nine features together put it far to the right |
| Position `y`, by us | **2.12** | Mainly its many spoken words and its loudness put it far up |
| Average `x` of 2004 | 1.13 | The song is one of 283 behind this number |

### What each value is compared with

**All 26,576 songs of all years together, not only songs of the same year.** A value of 0 is the average of all hits of 1958-2025. This is needed here: we want to see years move. If every song were compared with its own year, each year's average would be exactly 0 and the path would be a single point.

### Key variables (measured)

| Variable | Column | Meaning | How to read it |
|---|---|---|---|
| Danceability | `danceability` | How suitable for dancing, from tempo, rhythm and beat | 0 to 1, higher = more danceable |
| Energy | `energy` | How intense and active it feels | 0 to 1, higher = more intense |
| Loudness | `loudness` | Average loudness in decibels | Usually -20 to 0, closer to 0 = louder |
| Speechiness | `speechiness` | How much spoken word, such as rap | 0 to 1, higher = more speech |
| Acousticness | `acousticness` | Confidence that the song is acoustic | 0 to 1, higher = more likely acoustic |
| Instrumentalness | `instrumentalness` | Confidence that there are no vocals | 0 to 1, higher = more likely without vocals |
| Liveness | `liveness` | Signs of an audience | 0 to 1, higher = more likely live |
| Positive mood | `valence` | How cheerful it sounds | 0 to 1, higher = more cheerful |
| Tempo | `tempo` | Speed | Beats per minute |
| Duration | `log_duration` | Length, as the natural logarithm of milliseconds (`duration_ms`) | Higher = longer. The logarithm stops a few very long songs from dominating |
| Chart year | `chart_year` | Year in which the song first charted | |

All features are Spotify's automatic estimates, not listeners' judgements.

### Key parameters (estimated)

| Parameter | Symbol, name in the code | Meaning | How to interpret it |
|---|---|---|---|
| **Position** | $t_{i1}$, $t_{i2}$: `x`, `y` | Where a song sits on the map | 0 is the average of all songs. Positive `x` is right and positive `y` is up. Songs close together are alike on these two axes |
| **Loading** | $w_{jk}$: `loadings` | How strongly a feature pulls a song along an axis | Positive: more of the feature moves a song right (or up). Negative: left (or down). Near 0: the feature hardly matters for that axis |
| **Share of an axis** | $w_{jk}^2$: `loadings ** 2` | How much of an axis comes from one feature | 0% to 100%. The ten shares of an axis add up to 100%, so 10% is what each feature would have if all counted equally. The share has no direction: that comes from the sign of the loading |
| **Share of variance** | `variance` | How much of the differences between years an axis keeps | 0% to 100%. A low total means that the map leaves out a lot |
| **Share between years** | `share_between_years()` | How much of all differences between songs, in the ten features, is due to the year. It is the variance of the yearly averages (each year counted once per song) divided by the variance of the songs | 0%: all years have the same centre. 100%: all songs of a year are alike. The rest is variety within the years |
| **Typical area** | `areas`, with its border in `border` | The smallest area of the map that holds half of a decade's songs | Its place shows the usual sound of the decade. A large area means that the usual hits were varied, a small one that they were alike |
| **Forecast** | `forecast`, with `low` and `high` | Predicted position of the centre of the charts in 2035, with its 80% range | Map units. If the range includes the position of 2025, staying in place is possible |
| **Move** | $m_j$: `move` | Forecast of a feature minus its average in the 2020s | Standard deviations. Positive: more of the feature than now. Negative: less. Near 0: no change expected |
| **Direction** | `direction`, with `decade` and `distance` | Where the forecast heads: "unchanged", "towards" an earlier decade, or "new" | "Towards" names the closest earlier decade on the side to which the feature moves. It need not reach that decade. "New" means that no earlier decade lies on that side |
| **Margin** | `margin` | 80% of past ten-year forecasts of this feature missed by no more than this | Standard deviations. If the move is smaller than the margin, the direction is only a best guess |
| **Share inside an area** | `in_1960s` to `in_2020s` | Share of one decade's songs that lie in the typical area of another | About 50%: the songs fit there as well as that decade's own songs. Near 0%: hardly any of them do |

### Settings (chosen by us)

| Setting | Value | Why |
|---|---|---|
| Features | 10 (`MAP_FEATURES`) | Major key and explicit are left out because they are yes/no, and there are almost no explicit songs before 1990 |
| Years behind the axes | All 68, each counting equally | A year with many songs should not shape the axes more than one with few |
| Smoothing | 5 years | Single years jump around. A 5-year average shows the direction |
| Share inside a typical area | Half of a decade's songs | Large enough to describe the usual hit, small enough to leave out the unusual ones |
| Grid and smoothing of the typical areas | Cells of 0.05 (`CELL`), Gaussian smoothing of 0.3 (`BLUR`), in map units | Smooth outlines that do not follow single songs |
| Example songs | Three per decade and three for the forecast (`EXAMPLES`) | Makes the map easier to imagine. They are illustrations and enter no calculation |
| Years ahead (`AHEAD`) | 10 | Long enough to be interesting, short enough to test on the past |
| Years for the trend (`WINDOW`) | 10 | As long as the forecast, so it does not depend on single years |
| Speed kept per year (`METHODS`) | 0.8 for "Trend slows down" | A common choice for forecasts that slow down |
| First past forecast (`FIRST_ORIGIN`) | 1972 | Gives each past forecast at least 15 years of data |
| Smallest range (`MIN_RANGE`) | 0.5 standard deviations between the highest and the lowest decade | Leaves out features that hardly changed since the 1960s |
| Unchanged (`UNCHANGED`) | A move of at most 0.1 standard deviations | Small, so that slow changes still count as changes. With 0.15 or more, fewer features count as changing. It was chosen after seeing the results |
| Range (`COVERAGE`) | 80% | There are too few separate past decades for a 95% range |

## Background

[Mauch et al. (2015)](https://arxiv.org/abs/1502.05417) analysed 30-second clips of Hot 100 songs from 1960 to 2010. They found continuous change with three faster periods, around 1964, 1983 and 1991, and no evidence that hits were steadily becoming more alike. [Serrà et al. (2012)](https://arxiv.org/abs/1205.5651) studied western popular music more broadly, and reported fewer kinds of pitch transitions, more similar timbres and growing loudness. Both had access to pitch or timbre, which this dataset does not contain.

## Data

The data is joined from two periods:

| First charted | Weekly charts | Sound features |
|---|---|---|
| August 1958 to May 2021 | TidyTuesday | TidyTuesday, from Spotify |
| June 2021 to December 2025 | [utdata's Billboard archive](https://github.com/utdata/rwd-billboard-data) | ReccoBeats, collected in December 2026 by `general_utils/collect.py` |

Spotify stopped giving its features to new users in November 2024, so the later songs needed another source. `collect.py` finds each song by title and artist on Deezer, which gives the code of the recording (ISRC), and asks ReccoBeats for the features of this code. A result counts only if title and lead artist match, and if it is not a remix, live or other version.

**Do the two sources agree?** We tested this on 96 random songs of 2015 to 2021 that are in both. The correlation (1 = perfect agreement) was 0.96 or higher for every feature, and the averages differed by at most 0.03 standard deviations. For 49 number-one hits since June 2021, another dataset has Spotify's own values for six of the features. The correlation was 0.97 or higher for five of them and 0.88 for acousticness.

**One song under two names.** The later charts sometimes list a song under several spellings or credits, for example with and without a guest artist. `collect_charts()` treats the same title by the same lead artist as one song, which belongs to the year of its first listing. A song that had already charted before June 2021 keeps its old year.

`uv run sound_trends clean` makes one row per song. Each song counts once, in the year it first charted. These songs are left out:

- songs without Spotify audio features
- holiday songs (`is_holiday`)
- songs that share a Spotify track with another song (`shares_spotify_track`), because one match may be wrong
- songs whose album name suggests a karaoke or tribute recording

- songs without the label "explicit", which the shared preparation step requires although this analysis does not use it

This leaves 26,576 songs: 223 to 608 per year. 1958 starts in August. Of the 2,834 songs that are new since June 2021, 96% have features.

## Steps

### 1. Put all features on the same scale

**What and why:** loudness is measured in decibels and danceability from 0 to 1. Without a common scale, the feature with the largest numbers would take over the map. Each feature is therefore turned into "how unusual is this song?", counted in **standard deviations**. A standard deviation is a typical distance from the average.

$$
z_{ij} = \frac{x_{ij} - \bar{x}_j}{s_j}
$$

| Symbol | In the code | Meaning |
|---|---|---|
| $x_{ij}$ | the feature columns above | Value of feature $j$ for song $i$ |
| $\bar{x}_j$, $s_j$ | `mean()`, `std()` | Average and standard deviation of feature $j$ over all songs |
| $z_{ij}$ | the `alltime_...` columns, from `compare_with_all()` | How far song $i$ is from the average of all songs |

**Example (real song):** "Lean Back" by Terror Squad has an energy of 0.922. The average of all songs is 0.6195, with a standard deviation of 0.1956. Its standardized energy is (0.922 - 0.6195) / 0.1956 = **1.55**, so it is about one and a half typical distances more energetic than average.

**How to read it:** 0 is average, 1 is clearly above average, 2 or more is unusual, and negative values are below average.

### 2. Build the map

**What and why:** first, `build_map()` averages each standardized feature over the songs of each year. That gives a table with 68 rows (years) and ten columns (features). PCA (`find_axes()`) then looks for the mixture of features that spreads the *years* out the most. That is axis 1. Axis 2 is the mixture that spreads them out the most among those unrelated to axis 1.

The weights of a mixture are called **loadings**. With them, any song can be placed on the map: its position on an axis is the weighted sum of its ten standardized features.

$$
t_{ik} = \sum_{j=1}^{10} w_{jk}\, z_{ij}
$$

| Symbol | In the code | Meaning |
|---|---|---|
| $t_{ik}$ | `x` (axis 1), `y` (axis 2) | Position of song $i$ on axis $k$ |
| $w_{jk}$ | `loadings` | Loading of feature $j$ on axis $k$. The squares of the ten loadings of an axis add up to 1 |
| $z_{ij}$ | the `alltime_...` columns | Standardized feature from step 1 |

The average position of a year's songs is exactly the position of the centre of that year's hits, because averages of weighted sums are weighted sums of averages.

PCA does not know which way is "right" or "up", so we flip each axis if needed: energy points right and speechiness points up. This changes nothing about the distances between songs or years.

**Example (two real songs, axis 1):** each feature adds its loading times the song's standardized value.

| Feature | Loading | "Lean Back", Terror Squad: value, adds | "Someone Like You", Adele: value, adds |
|---|---|---|---|
| `acousticness` | -0.53 | -0.57, +0.30 | 2.17, -1.15 |
| `log_duration` | 0.48 | 0.59, +0.28 | 1.10, +0.53 |
| `loudness` | 0.43 | 1.42, +0.61 | 0.06, +0.03 |
| `energy` | 0.34 | 1.55, +0.53 | -1.48, -0.50 |
| `speechiness` | 0.21 | 4.94, +1.04 | -0.57, -0.12 |
| The other five together | | +0.14 | +0.26 |
| **Position (`x`)** | | **2.90** | **-0.95** |

Adele's piano ballad goes left because it is acoustic and calm, although its length pulls it a little to the right. Notice how a negative loading works: being *less* acoustic than average pushes "Lean Back" to the right.

**How much of an axis is one feature?** The squares of the ten loadings of an axis add up to 1, so each square can be read as a share:

$$
\text{share}_{jk} = w_{jk}^2
$$

**Example (real loadings):** `energy` has a loading of 0.34 on axis 1. Its share is 0.34 × 0.34 = 0.12, or 12% of the axis. `speechiness` has 0.21 and a share of about 4%.

**Not the same as the share of variance.** The share of variance says how much of the differences between *years* an axis keeps. The share of an axis says how much of the *axis* is made of one feature.

### 3. Work out what the axes mean

**What and why:** PCA returns numbers, not names. We name an axis after the features with the largest loadings, and say in which direction each one points.

**Example (invented numbers):** suppose an axis has loadings of 0.8 for tempo, 0.6 for energy and 0.05 for duration. We would name it "slow and calm to fast and energetic", and would say that it tells us nothing about length.

**How to interpret it:** the name describes a mixture, so a song can move along an axis through any one of its features. Two distances on the map are only comparable if we keep in mind that the map shows most of the differences between *years* (`variance`), but far less of those between *songs*, because it was not built for them.

### 4. Follow the features and the centre of the charts

**What and why:** `average_features()` averages every standardized feature over the songs of each year. Single years are noisy, so `feature_trends` adds a centred 5-year average (`smooth()`): the value for 1990 is the average of 1988 to 1992. The ends use at least 3 years. `trace_path()` does the same first step for the map positions `x` and `y`, which the forecast needs.

**Example (invented numbers):** a feature averages 0.2, 0.6, 0.1, 0.5 and 0.6 in 1988 to 1992. The 5-year average for 1990 is 0.4.

**How to interpret it:** the line shows the direction, and the dots show how much single years differ from it.

### 5. The typical area of each decade

**What and why:** an average is one point and hides how spread out the songs are. The typical area adds this. `find_typical_areas()` does three things for each decade:

1. **Count.** The map is divided into small square cells, and the songs of the decade in each cell are counted.
2. **Smooth.** Each count is spread over the neighbouring cells with a Gaussian filter, a weighted average in which nearby cells count more. This gives the density: how crowded each spot is.
3. **Draw the border.** Cells are added from the most crowded to the least crowded, until together they hold half of the songs. The outline runs around these cells.

It then calculates which share of every decade's songs lies inside each area.

**Example (invented numbers):** a decade has 10 songs in five cells: 4, 3, 1, 1 and 1. The two fullest cells hold 4 and then 7 songs. Half of 10 is 5, so the area consists of these two cells.

**How to read it:** the area is where a decade's hits were most common, not where all of them were. By construction, about half of the songs lie outside. The share is slightly above 50% because smoothing moves a little of the density outwards, so the border is drawn a little wider.

### 6. The forecast

**What and why:** where would the centre of the charts be ten years after the data ends? Nobody can look that up, but we can pretend to stand in an earlier year, use only what was known then, and check the forecast against what happened. `forecast()` has three simple methods (`METHODS`):

- **Stays where it is:** the future looks like the last year.
- **Trend continues:** the movement of the last ten years goes on at the same speed.
- **Trend slows down:** it goes on, but keeps only 80% of its speed from each year to the next.

For the last two, a straight line is fitted to the last ten yearly averages (not smoothed, because a centred average would let past forecasts see the future). The forecast goes on from the end of that line:

$$
\hat{v}_{T+h} = a + b \sum_{i=1}^{h} \phi^{\,i}
$$

| Symbol | In the code | Meaning |
|---|---|---|
| $\hat{v}_{T+h}$ | returned by `forecast()` | Forecast of `x` or `y`, $h$ years after the last year $T$ |
| $a$ | `start + slope * (WINDOW - 1)` | Height of the fitted line in the last year |
| $b$ | `slope` | Speed per year |
| $\phi$ | `damping` | Share of the speed kept each year: 1 = trend continues, 0.8 = trend slows down |
| $h$ | 1 to `AHEAD` | Years ahead |

**Which method is best?** `test_forecasts()` makes all three forecasts from every year since 1972, using only the years up to then, and records the error: the distance to the real outcome. `find_best_forecast()` takes the method with the smallest average error ten years ahead, for each axis, and applies it to the last year. The **80% range** is the forecast plus and minus the error that 80% of past forecasts stayed within.

**Example (invented numbers):** the line ends at 1.0 and rises by 0.1 per year. "Trend continues" gives 1.1, 1.2 and so on, up to 2.0 after ten years. "Trend slows down" adds 0.08, then 0.064, then 0.051, and ends near 1.36. If past forecasts of this kind missed by at most 0.5 in 80% of cases, the range is 0.86 to 1.86.

**How to interpret it:** if the range includes today's position, we cannot say whether hits will move at all. Ten-year forecasts made in 1980 and 1981 share nine of their ten years, so the past holds only four or five separate decades. The range is probably somewhat too narrow, because the method was picked for its small errors on the same years.

### 7. Where does each feature head?

**What and why:** the map adds ten features up to two numbers. The centre of the charts can therefore move towards an older decade because of one feature, while the others stay different. `find_directions()` looks at each feature by itself:

1. Average the feature over the songs of each decade. Features whose highest and lowest decade differ by less than 0.5 are left out.
2. Forecast the feature for 2035 with "Trend slows down" (step 6), from its yearly averages. All features use this one method, so that they are treated alike.
3. Calculate the move from the average of the 2020s to the forecast:

$$
m_j = \hat{v}_{j,2035} - \bar{z}_{j,2020s}
$$

| Symbol | In the code | Meaning |
|---|---|---|
| $\hat{v}_{j,2035}$ | `forecast` | Forecast of feature $j$ |
| $\bar{z}_{j,2020s}$ | the column `2020` | Average of feature $j$ over the songs of 2020 to 2025, called "Now" in the figure |
| $m_j$ | `move` | Expected change |

4. Name the direction, in this order:
    - **Unchanged:** the move is at most 0.1.
    - **Towards a decade:** among the 1960s to 2010s, take the decades that lie on the side to which the feature moves, and name the one closest to the forecast.
    - **New:** there is no such decade, so the feature moves to a level that no earlier decade had.
5. Test the forecast on the past, as in step 6 but for each feature. This gives the `margin`.

**Example (invented numbers):** a feature averaged 0.9 in the 1970s, 0.3 in the 1990s and 0.6 in the 2020s. The forecast is 0.4. The move is -0.2, so it is not unchanged. Only the 1990s lie on the lower side, so the direction is "towards the 1990s". With a forecast of 0.8 it would be "towards the 1970s". If the 2020s were at 1.0 and the forecast at 1.3, no earlier decade would lie above, and the direction would be "new".

**How to interpret it:** "towards" describes a direction and not a full return. A forecast can lie between now and the named decade. Only one feature is compared, so songs of that decade can sound very different in all other ways.

## How this answers the question

| If this were true | We would see |
|---|---|
| Hits always sounded much the same | Decade averages close together, and flat lines in `feature_trends` |
| Hits changed steadily in one direction | Decade averages in a row, and a forecast further along it |
| Hits returned to an older sound | Recent averages or the forecast near those of an earlier decade |
| Hits moved to a new sound | Recent averages and the forecast in a place where no earlier decade was |
| Hits return to one older sound | In `feature_directions`, the same decade named in every row |
| Hits take up pieces of several decades | Different decades named in different rows |
| Hits stay as they are now | "Unchanged" in most rows |
| Single features reach new levels | "New" in some rows |
| One feature caused the change | One line in `feature_trends` that moves, and the others flat |

## How to read the figures

- **`summary`:** *What is the whole story on one page?* It redraws three of the figures below in a simpler form and adds no new calculation. All text needed to read it is on the figure.
    - **Cartoon (upper left):** invented points, not data. They show the idea of step 2: songs in a space of many features (three are drawn) are dropped onto the flat sheet spanned by the two axes that explain the most variance between years, and this sheet becomes the map. The percentages are real: the share of variance of each axis (`variance`).
    - **Small maps (left):** as in `feature_maps`, with slightly larger hexagons. Purple is more of the feature than the average of all hits, dark gray is less, and the colours stop at 1.5 standard deviations. The arrow is made of the feature's two loadings and points to where songs have more of it. Its reach to the left or right is the loading on axis 1, and its reach up or down the loading on axis 2, so a longer reach along an axis means a larger contribution. The exact shares are in `feature_maps`.
    - **Main map (right):** as in `era_outlines`, with the same axes. It shows only the part of the map where most songs are (`SUMMARY_LIMITS`). The songs outside the frame, about 2%, still count in the averages, outlines and forecast. It names one song per decade and one for the forecast, the first of each list in `EXAMPLES`.
    - **Trends (below):** as in `feature_trends`, but dots and lines have the colour of their year.
    - **Colours:** from blue to red always means early to late, as in `era_outlines`. The colour bar next to the title of the trends shows the years, and it holds for the main map and the trends. This is why more and less of a feature are purple and gray here, and not blue and red as in `feature_maps` and `feature_trends`.
    - **Not shown:** the uncertainty of the forecast and of the averages.
    - **One mark in words:** an arrow that points to the lower right means that songs with more of the feature lie further right and further down on the main map.
    - **Look for:** the path of the diamonds on the main map, then the small maps to see what that place sounds like, then the trends to see when it changed.
- **`feature_maps`:** *How does each feature shape the two axes?* The same map once for each feature with a share of at least 10% of an axis. All 26,576 songs are used. Right is less acoustic, longer and louder. Up is shorter, louder, wordier (more spoken words) and gloomier. Positions are in map units, and the middle (0) is the average of all hits.
    - **Hexagons:** one hexagon is a small area of the map, coloured by the average of the feature over the songs there, in standard deviations from the average of all songs of all years. Blue is above, red is below and pale gray is average. The colours stop at 1.5 in both directions. Areas with fewer than 5 songs are blank.
    - **Arrows:** the arrow below a map belongs to the left-right axis, and the arrow beside it to the up-down axis. Both start at the average of all hits (0). They point in the direction in which more of the feature moves a song (the sign of the loading), and their length is the feature's share of the axis (the squared loading, step 2). The number is that share.
    - **Black or gray:** black arrows are shares of 10% or more after rounding (`MAIN_SHARE`), what each feature would have if all ten counted equally. Smaller shares are gray, and shares below 1% are a dot.
    - **Rows:** features with a black arrow on the left-right axis only, on both axes, and on the up-down axis only.
    - **Not shown:** features with a share below 10% on both axes. They are named at the bottom of the figure, and the command prints their shares. The shares of all ten features add up to 100%, so the numbers in the figure add up to less.
    - **One mark in words:** a black arrow to the left with 20% means that the feature makes up a fifth of the left-right axis, and that songs with more of it lie further left.
    - **Look for:** the black arrows, which show what each axis is made of. The colours should change in the direction of the longest arrow, and diagonally if both arrows are long.
- **`feature_trends`:** *How did each main feature change over time?* One panel per feature with at least 10% of an axis (the same six as in `feature_maps`). The columns group them by the axis they shape. This figure does not use the map's weights, only the yearly averages of the standardized features.
    - **Axes:** the horizontal axis is the year. The vertical axis is the average of the feature over that year's hits, in standard deviations from the average of all songs of all years (0). Higher means more of the feature. All panels have the same scale, so the sizes of changes can be compared.
    - **Marks:** a dot is a single year, and the black line is the centred 5-year average (`smooth()`), with at least 3 years at the ends. Blue shading means that the line is above the average of all hits, red that it is below. Red does not mean bad.
    - **Not shown:** how certain the averages are, and the four features with a small share of both axes.
    - **One mark in words:** a line at 0.5 in 1990 means that the hits of 1988-92 had, on average, half a standard deviation more of the feature than the average of all hits.
    - **Look for:** peaks and valleys, and whether features change at the same time.
- **`era_outlines`:** *How did the usual sound of each decade move, and where may it go?* The same songs and axes as in `feature_maps`. Positions are compared with the average of all hits, and the axes have no numbers because map units have no everyday meaning.
    - **Dots:** one dot is one song of 1958 to 2025, coloured by the year in which it first charted, from blue (early) to red (late). Dots are drawn in random order, so no period hides another.
    - **Outlines:** the typical area of a decade, which holds about half of its songs (step 5). Outlines and diamonds have the colour of the middle of their decade.
    - **Diamonds:** the average of all songs of a decade. The black line joins them in order of time.
    - **Forecast:** the white diamond is the best forecast of the centre of the hits of 2035 (`find_best_forecast()`, step 6). The dotted line joins it to the average of the 2020s and is only a guide for the eye: the forecast itself uses yearly averages up to 2025. The figure does not show its uncertainty, which is large.
    - **Lists of songs:** three example hits per decade (`EXAMPLES`), in the order of their years. The line leads to the diamond of the decade, not to the single songs. We chose the songs by hand from a short list: hits that reached the top 5, are among the 10% of their decade with the highest Spotify popularity, and are among the 15 of these closest to the decade's average in all ten features. From the list we took well-known songs that also lie near the diamond on the map. The command prints their positions.
    - **Songs of the forecast:** no song of 2035 exists, so the list names three *existing* hits that already sound like the forecast. From the hits of 2021 to 2025 we took those that reached the top 5 and are among the most popular quarter on Spotify. Of the 16 that are closest to the forecast in all ten features, these three are the closest on the map. For this step each feature was forecast by itself with the method "Trend slows down" (step 6). Guest artists are left out of the list.
    - **Popularity** is only used to choose examples. It was measured around 2021 for songs up to May 2021, and in December 2026 for later ones.
    - **Not shown:** a few extreme songs fall outside the frame but count in the averages and areas. 1958-59 have dots but no outline or diamond. The 2020s run only to 2025, but have about as many songs as other decades.
    - **One mark in words:** an outline that lies further right than another belongs to a decade whose usual hits were less acoustic, longer or louder.
    - **Look for:** which sides of the outlines move, how much they overlap, and whether they get larger or smaller. A diamond need not be in the middle of its outline: a few songs far to one side pull the average towards them, but do not move the outline.

- **`feature_directions`:** *Will each feature stay as it is now, head back towards an earlier decade, or go somewhere new?* One row per feature whose decades differ by at least 0.5 standard deviations. Changing features come first, the largest move at the top.
    - **Axis:** the level of the feature in standard deviations from the average of all hits (0, the gray vertical line). Right means more of the feature, left less.
    - **Dots:** the average of each decade's hits. Inside a row, time runs from top to bottom: the highest dot is the 1960s, and the lowest is "Now", the average of 2020 to 2025. The height inside a row only shows the order in time.
    - **Diamond:** the forecast for 2035. The dotted line joins it to "Now".
    - **Coloured dot and words at the right:** the decade towards which the feature heads (step 7), in the decade colours of `era_outlines`. "Unchanged" means that the forecast is within 0.1 of now. "New" would mean that no earlier decade lies in that direction.
    - **Not shown:** the uncertainty of the forecasts (`margin`, printed by the command), and features that hardly changed.
    - **One mark in words:** a dot far to the right for the 1990s and a diamond near the middle mean that hits of the 1990s had much more of the feature than the average of all hits, and that the hits of 2035 are expected to be close to that average.
    - **Look for:** whether the words name one decade or several, and whether the path turns around.

## What this analysis cannot tell us

- **Everything the map leaves out.** Two axes keep only part of the differences, and much less between songs than between years. Two songs on the same spot can sound different.
- **Small recent changes in full.** The axes show what changed most over the whole period. A change that is new or small compared with it can fall partly outside the map.
- **Small differences between the two sources.** They agree closely where we could compare them, but only two of the compared songs reached number one after Spotify closed its data in November 2024. A small jump from then on cannot be ruled out.
- **Why music changed.** The figures name the features, not the reasons.
- **When the next turn comes.** The forecast only extends the recent direction, so it never predicts a turn, a new genre or a new platform.
- **Whether all music changed, or the mix of genres did.** Genres are not separated here, but in [genres.md](genres.md).
- **Anything about melody, harmony or lyrics,** which are not in the data.

## Code

Run `uv run sound_trends clean`, then `uv run sound_trends analyze sound_map`.

| File in `src/exp_music_props/` | Purpose |
|---|---|
| `general_utils/songs.py` | `MAP_FEATURES`: the ten features. `compare_with_all()`: step 1 |
| `general_utils/collect.py` | Collects the songs from June 2021 to December 2025. Only needed once |
| `general_utils/clean.py` | Joins both periods, one row per song |
| `cleaning/sound_trends/prepare.py` | `load_songs()`: sample |
| `analysis/sound_trends/sound_map.py` | `average_features()`, `build_map()` and `find_axes()` (step 2), `share_between_years()` (share between years), `smooth()` and `trace_path()` (step 4), `find_typical_areas()` (step 5), `forecast()`, `test_forecasts()` and `find_best_forecast()` (step 6), `find_directions()` (step 7) |
| `visualization/sound_trends/sound_map.py` | Figures |
| `commands/sound_trends/sound_map.py` | Runs the analysis, prints the numbers and saves the figures |
| `commands/sound_trends/figures.py` | Redraws and opens one figure |

PCA is calculated with `numpy.linalg.svd`. Exact package versions are in `uv.lock`.
