# Sound map: results

**Last updated:** 30 December 2026

How this was done: [methods/sound_trends/sound_map.md](../../../methods/sound_trends/sound_map.md)

## Question

If every hit is placed on one map of sound, where is the centre of each year's hits? Has it moved steadily, stood still, returned to an older place, or gone somewhere new? Which features of the music changed? And where may the centre of the charts be in 2035?

**What the map is.** Each song has ten sound features from Spotify, such as energy, loudness and mood. The map squeezes them into two numbers, called axes, chosen so that as much of the difference between the centres of the *years* as possible stays visible (principal component analysis). The point (0, 0) is the average of all hits. A **map unit** has no everyday meaning: it is a weighted sum of the ten features.

**What the centre is.** The *centre of the charts* is the average of all songs that first charted in a year (or decade). It describes these hits as a group, not a typical song. Songs vary widely in any year: only 16.2% of all differences between songs in the ten features are differences between years. The other 83.8% are variety within the same year. So the results say how the charts moved as a whole, and not how any one hit sounds.

**How much it shows.** The two axes keep 92% of all differences between years (66% and 25%, which add up to 92% before rounding), but only 30.5% of the differences between single songs. So the position of a *year* can be trusted, while two *songs* on the same spot can still sound different. An earlier version of the map was built from single songs. It put the hits of 2017-21 on the same spot as those of the 1990s, although they sound different, and was replaced for this reason.

## Results

**The centre of the charts moved to a place on the map where no earlier decade was, but stopped moving further around 2020. The best forecast keeps it in about the same place until 2035. Songs are getting short again, as in the 1960s, but the other features stay as they are or head towards other decades.** Based on 26,576 songs from 1958 to 2025.

### The whole story on one page

![Summary](summary.png)

**The question.** How has the sound of hit songs changed since 1958, and is it going back to an older sound? This figure brings the main figures of this part together, so that it can be read by itself. The figures below show the same results in more detail.

**What is shown.** 26,576 songs that entered the Billboard Hot 100 from August 1958 to December 2025. It has four parts:

- **Cartoon (upper left):** how ten sound features become a flat map. The two axes are those that explain the most *variance* between the years (how much the centres of the years differ): 66% and 25%, together 92% before rounding. The points are invented, the percentages are real.
- **Small maps (left):** the same songs and the same map as on the right, coloured by one feature at a time. One hexagon is the average of the songs at that spot. Purple means more of the feature than the average of all hits, and dark gray less. The arrow points to where songs have more of it. The further it reaches along an axis, the more the feature contributes to that axis.
- **Main map (right):** one dot is one song, coloured by the year in which it first charted, from blue (early) to red (late). Right means less acoustic, longer and louder. Up means shorter, louder, wordier and gloomier. The colour bar next to the title of the trends shows the years, for the map and the trends. The axes have no unit. An outline holds the most typical half of a decade's songs, and a diamond is the decade's average. The white diamond is the forecast for 2035. One typical hit is named per decade, and one recent hit that is close to the forecast. About 2% of the songs lie outside the frame.
- **Trends (below):** one dot is the average of all songs that first charted in that year, and the line is the 5-year average. Up means more of the feature, in *standard deviations* (the typical distance between a song and the average of all songs). 0 is the average of all hits.

For example, the red diamond is the centre of the hits of the 2020s. It lies above all other decades, so these hits are shorter, louder, wordier or gloomier than those before. The trends show that they are indeed short (-0.33 in 2025), fairly loud (0.51), wordy (0.35) and gloomy (-0.57).

**What we see.**

- **The centre of the charts went right and down until the 1980s, right and up until the 2000s, and then up and to the left.** This is the black line on the main map.
- **The 2020s are in a place of their own.** Only 14% of their songs lie inside the outline of the 1990s, and 9% inside that of the 1960s.
- **The features changed at different times.** Acousticness fell from 1.36 in 1960 to -0.46 in 1990, duration peaked in 1991 (0.86), loudness in 2008 (0.85) and speechiness in 2020 (0.84). Positive mood fell from 0.12 in 1990 to -0.57 in 2025.
- **The forecast for 2035 is close to the 2020s.** The figure does not show that its range is wide (see the next figure).

**What it means.** Hits moved to a new combination of sounds and did not return to an old one. They are short again, as in the early 1960s, but those hits were quiet, acoustic and cheerful. The last step to the left can look like the start of a full circle, but it comes mostly from songs getting shorter, less loud and less energetic, and slightly more acoustic, while they also became gloomier.

Songs of the same decade vary widely, as the cloud of dots and the overlapping outlines show, so the path does not describe single songs. "New" is about the centre of the charts and the combination of features. Single songs in this place existed before. Of the six features, only positive mood is at a level that the centre of the charts never had before (its lowest, -0.57 in 2025). The climb is also not equally strong everywhere: it is strongest in hip hop (see [genres.md](../genres/genres.md)). The figure shows what changed, not why. The named songs were chosen by hand because they are typical, so they are illustrations and not evidence.

### Where the hits of each decade were, and where they may go

![Era outlines](era_outlines.png)

**The question.** How did the usual sound of hits move from decade to decade, and how much do the decades have in common? And where may the centre of the charts go next? This is the main figure of this part. It puts all decades on one map, with three well-known songs per decade and a forecast for 2035.

**What is shown.** All hits from 1958 to 2025 on one sound map. One dot is one song, coloured by the year in which it first charted, from blue (early) to red (late). Right means less acoustic, longer and louder. Up means shorter, louder, wordier and gloomier. The axes have no numbers, because their unit has no everyday meaning. Positions in the text are in *map units*, where 0 is the average of all hits.

- **Outline:** the smallest area that holds about half of a decade's songs. This is where its most typical hits are. The other half lies outside.
- **Diamond:** the average of all songs of a decade. The black line joins the diamonds in order of time.
- **White diamond and dotted line:** the best forecast of the centre of the hits of 2035. It extends the movement of the last ten years, but lets it lose 20% of its speed every year. The dotted line only connects it to the 2020s.
- **Lists of songs:** three typical hits per decade. The line leads to the diamond of the decade, because the songs lie close to it, and not to the single songs. They were picked by hand among popular top-5 hits that are close to the average of their decade in all ten features.
- **Songs of the forecast:** three *existing* hits of 2024 and 2025 that already sound like the forecast. They are not predictions of songs.
- **Not shown:** the uncertainty of the forecast. 1958-59 have dots but no outline or diamond. The 2020s run only to 2025, but have about as many songs as other decades. A few extreme songs lie outside the frame, but they count in the averages.

For example, the dark blue diamond on the left is the centre of the hits of the 1960s, at -1.63 on the left-right axis and 0.20 on the up-down axis. The songs listed for it, such as "My Girl", are close to this average.

**What we see.**

| Decade | Songs | Average, left-right | Average, up-down | Its songs inside the outline of the 1960s | of the 1990s | of the 2010s | of the 2020s |
|---|---|---|---|---|---|---|---|
| 1960s | 5,139 | -1.63 | 0.20 | 55% | 2% | 2% | 6% |
| 1970s | 4,157 | -0.49 | -0.63 | 23% | 22% | 8% | 9% |
| 1980s | 3,486 | 0.28 | -0.92 | 6% | 42% | 13% | 9% |
| 1990s | 2,769 | 0.74 | -0.54 | 5% | 56% | 24% | 18% |
| 2000s | 3,083 | 1.10 | 0.22 | 4% | 42% | 59% | 49% |
| 2010s | 4,077 | 0.89 | 0.59 | 6% | 27% | 57% | 58% |
| 2020s (to 2025) | 3,275 | 0.50 | 0.90 | 9% | 14% | 38% | 55% |

- **The diamonds draw a "U" that leans over at the end:** right and down until the 1980s, right and up until the 2000s, and since then up and to the left.
- **The 2020s lie higher than any other decade,** and their outline reaches further up than any other.
- **Hits fit the 1990s less and less.** 42% of the hits of the 2000s lie inside the outline of the 1990s, 27% of those of the 2010s, and only 14% of those of the 2020s.
- **The 2020s are more varied than the 2010s.** Their outline is larger, and only 38% of their songs lie inside the outline of the 2010s.
- **The 1960s stand apart.** Hardly any of their songs lie inside the outlines from the 1980s on (2% to 6%).
- **Within the 2020s the climb has stopped.** This cannot be seen in the figure, because each decade has only one diamond. The centre of the charts was at 1.06 on the up-down axis in 2020, at 0.92, 1.01, 0.82 and 0.89 in the next four years, and at 0.72 in 2025.
- **The forecast for 2035 lies at (0.18, 0.93),** close to the diamond of the 2020s and inside their outline. Its 80% range is -0.27 to 0.63 on the left-right axis and 0.29 to 1.56 on the up-down axis: 80% of past forecasts for ten years ahead missed by no more than this. In 2025 the centre of the charts was at (0.31, 0.72), which is inside both ranges.
- **This kind of forecast was the best of three in the past.** Ten years ahead it missed by 0.28 (left-right) and 0.39 (up-down) on average. Assuming no change missed by 0.43 and 0.48, and assuming that the trend continues at full speed by 0.36 and 0.59.

- **The three hits closest to the forecast sound much like it.** Their average, next to the forecast of each feature, in *standard deviations* (the typical distance between a song and the average of all songs, where 0 is the average of all hits). These numbers are not in the figure:

| | Acousticness | Energy | Duration | Loudness | Speechiness | Positive mood |
|---|---|---|---|---|---|---|
| Average of "Luther", "All The Way" and "Tit For Tat" | -0.11 | -0.04 | -0.71 | 0.60 | 0.07 | -0.34 |
| Forecast for 2035 | -0.09 | 0.06 | -0.62 | 0.43 | 0.28 | -0.55 |

The figure has no intervals, so it does not show how certain the averages are.

**What it means.** The usual hit changed almost completely between the 1960s and the 2020s, but step by step: each decade shares much of its outline with the next. The last two steps do not lead back towards the 1990s but away from them. The hits of the 2020s are in a place where the usual hit has not been before.

The movement seems to have paused there. The up-down position has not risen since 2020, and the forecast stays close to today's hits. Its range is wide: it includes no change, a further rise, and a step back to about the height of the 2010s (0.59). It does not include the average of the 1990s (0.74, -0.54) or that of the 1960s (-1.63, 0.20).

In sound, the forecast means: short, fairly loud and rather gloomy, with average energy. Such hits already exist, so the forecast does not describe an unknown sound. The three songs have about average speechiness, while the forecast expects a little more. The last figure of this file shows where each feature heads.

The example songs are illustrations and not evidence, because they were chosen for being typical. Two other things could be misread. The 1960s are at the opposite side of the map from the 2020s: both have short songs, but the 1960s were quiet and acoustic. And the outlines describe typical hits, not limits: about half of the songs of each decade lie outside.

### What the axes are made of

![Feature maps](feature_maps.png)

**The question.** Which features are the two axes made of, and in which direction does each one move a song? The positions in the figure above only mean something if we know this. It also shows what any place on the map sounds like.

**What is shown.** The same map of all 26,576 songs six times, once for each feature that contributes clearly to an axis. Left to right runs from more acoustic, shorter and quieter to less acoustic, longer and louder. Bottom to top runs from longer, quieter and more cheerful to shorter, louder, wordier and gloomier.

- **Colours:** each small hexagon is one area of the map, and its colour is the average of the feature over the songs that lie there. Blue is above the average of all songs of all years, red is below, and pale gray is close to it. The strongest colours stand for 1.5 *standard deviations* or more, where one standard deviation is the typical distance between a song and the average of all songs. Areas with fewer than five songs are blank.
- **Arrows:** the arrow below each map belongs to the left-right axis, and the arrow beside it to the up-down axis. It points in the direction in which *more* of the feature moves a song.
- **Numbers:** the feature's share of that axis, which is also the length of the arrow. For each axis, the ten shares add up to 100%. If all features counted equally, each would have 10%. Shares of 10% or more are black, smaller ones gray, and those below 1% are only a dot.
- **Rows:** the top row holds features that matter for the left-right axis only, the middle row those that matter for both, and the bottom row those that matter for the up-down axis only.
- **Not shown:** danceability, instrumentalness, liveness and tempo, because each has at most 7% of either axis. This is why the numbers in the figure do not add up to 100%.

For example, the arrow below the map for acousticness points left, with 28%. Acousticness makes up over a quarter of the left-right axis, and more acoustic songs lie further left. The colours show the same: blue on the left, red on the right.

**What we see.** The last four features in the table are not in the figure. Their shares are listed to complete the 100%.

| Feature | Share of the left-right axis | More of it moves a song | Share of the up-down axis | More of it moves a song |
|---|---|---|---|---|
| Acousticness | **28%** | Left | 2% | Up |
| Energy | **12%** | Right | Less than 1% |  |
| Duration | **23%** | Right | **38%** | Down |
| Loudness | **18%** | Right | **27%** | Up |
| Speechiness | 4% | Right | **18%** | Up |
| Positive mood | 4% | Left | **14%** | Down |
| Danceability | 7% | Right | Less than 1% |  |
| Instrumentalness | 2% | Left | Less than 1% |  |
| Liveness | Less than 1% |  | Less than 1% |  |
| Tempo | Less than 1% |  | Less than 1% |  |

- **Duration and loudness shape both axes.** Together they make up 42% of the left-right axis and 64% of the up-down axis. Their colours therefore change diagonally: the longest songs are at the lower right, and the quietest at the lower left.
- **Acousticness and energy shape only the left-right axis,** where they add 40%.
- **Speechiness and positive mood shape mainly the up-down axis,** where they add 32%. The upper right is solid blue for speechiness: this is where rap is.

The figure has no intervals, so it does not show how much the shares depend on the songs included.

**What it means.** The two axes can be read as two short recipes. Moving right means less acoustic, longer, louder or more energetic. Moving up means shorter, louder, wordier or gloomier. The "or" matters: a song, or the centre of a year's hits, can move up through any one of these, even while another one pulls it down. The shares describe the *axes*, not why hits moved. A feature with a small share can still have changed a lot, and the map would hardly show it. Danceability is the clearest case: it rose clearly in the 2010s, but has less than 1% of the up-down axis. The next figure follows the features themselves.

### How the main features changed over time

![Feature trends](feature_trends.png)

**The question.** The map combines several features into two axes. How did each of the features that shape these axes change by itself, and when? This shows what lies behind the path of the centre of the charts.

**What is shown.** One small chart for each of the six features that make up at least 10% of an axis, the same as in the figure of the feature maps above. The left column holds features that mainly shape the left-right axis, the middle column those that shape both axes, and the right column those that mainly shape the up-down axis.

- **Horizontal axis:** the year in which songs first charted, 1958 to 2025.
- **Vertical axis:** the average of the feature over that year's hits, in *standard deviations*, the typical distance between a song and the average of all songs. 0 is the average of all hits, and higher means more of the feature. All panels have the same scale.
- **Dots and line:** a gray dot is a single year. The black line is the 5-year average.
- **Colours:** blue where the line is above the average of all hits, red where it is below. Red does not mean bad.

For example, the line for duration reaches 0.86 in 1991: hits of that time were 0.86 standard deviations longer than the average of all hits.

**What we see.** The table follows the black lines.

| Feature | 1960 | 1990 | 2010 | 2020 | 2025 | Highest | Lowest |
|---|---|---|---|---|---|---|---|
| Acousticness | 1.36 | -0.46 | -0.48 | -0.24 | -0.18 | 1.39 (1958) | -0.51 (2007) |
| Energy | -0.74 | 0.32 | 0.55 | -0.01 | 0.08 | 0.55 (2008) | -0.76 (1958) |
| Duration | -1.23 | 0.85 | 0.28 | -0.31 | -0.33 | 0.86 (1991) | -1.28 (1958) |
| Loudness | -0.65 | -0.33 | 0.85 | 0.51 | 0.51 | 0.85 (2008) | -0.67 (1958) |
| Speechiness | -0.28 | -0.27 | 0.09 | 0.84 | 0.35 | 0.84 (2020) | -0.37 (1986) |
| Positive mood | 0.32 | 0.12 | -0.31 | -0.55 | -0.57 | 0.37 (1984) | -0.57 (2025) |

- **The features changed at different times.** Acousticness fell mostly before the mid-1980s, loudness rose mostly between about 1990 and 2002, and speechiness jumped after about 2014.
- **Speechiness is falling again.** It is the only one of the six that changed much after 2020: the line fell from 0.84 to 0.35.
- **The other five have been nearly flat since about 2020.** Songs stopped getting shorter, loudness and energy stopped falling, and mood stayed at its lowest level.
- **Duration, energy, loudness and acousticness have moved back from their peak or low point,** but none of them has returned to the level of the 1960s.

The figure has no intervals. The dots lie close to the lines, so single years are rarely unusual. Speechiness since 2015 is the exception, with larger jumps from year to year.

**What it means.** The path on the map is the sum of several separate trends, not one change that affected everything at once. It also shows why the end of the path is new: hits of the 2020s are short *and* fairly loud *and* wordier than before the 1990s *and* gloomy. The early 1960s had short hits, but these were quiet, cheerful and had few spoken words. The 2000s had loud hits, but these were longer.

It also explains why the move upwards stopped. Shorter songs and more speech had pushed hits up on the map. Songs have stopped getting shorter, and speech is declining, which pulls hits down again. Three cautions: the figure shows when features changed, not why. Danceability is missing because it hardly counts on the map, although it rose from -0.09 in 2010 to 0.47 in 2020 and fell back to 0.23 in 2025 (5-year averages). And songs since June 2021 come from another source for the same features. The fall in speechiness is unlikely to come from this, because the two sources agreed closely on this feature.

### Where does each feature head?

![Feature directions](feature_directions.png)

**The question.** On the map, the centre of the charts has been moving back to the left since the 2000s, the side of the 1960s. This can look like a full circle. But the map adds up several features, which can move for different reasons. This figure asks for each feature by itself: will it stay as it is now, head back towards an earlier decade, or go somewhere new?

**What is shown.** One row for each of the seven features that changed clearly since the 1960s (the highest and lowest decade differ by at least 0.5 *standard deviations*, where one is the typical distance between a song and the average of all songs). It is based on the songs from 1960 to 2025. Danceability is included although it hardly counts on the map.

- **Left to right:** the level of the feature. The gray vertical line (0) is the average of all hits. Right means more of the feature, left less.
- **Dots:** the average of each decade's hits. Inside each row, time runs from top to bottom, from the 1960s to "Now" (2020 to 2025). The height inside a row has no other meaning.
- **Diamond:** the forecast for 2035. The dotted line joins it to "Now".
- **Words at the right:** "Towards" names the closest earlier decade that lies in the direction of the forecast, which is also the large coloured dot. "Unchanged" means that the forecast is almost the same as now (at most 0.1 away). A feature would be called "new" if it moved to a level that no earlier decade had.
- **Not shown:** how uncertain the forecasts are. The table below adds this.

For example, the lowest dot for duration is at -0.34 and its diamond at -0.62: hits are expected to become shorter still. The only earlier decade with even shorter hits than now is the 1960s (-0.95), so the row says "Towards the 1960s".

**What we see.** The last two columns are not in the figure. The usual error is the distance that 80% of past ten-year forecasts of the feature stayed within.

| Feature | Now | Forecast for 2035 | Direction | Level of that decade | Move | Usual error |
|---|---|---|---|---|---|---|
| Speechiness | 0.58 | 0.28 | **Towards the 2000s** | 0.23 | -0.30 | 0.54 |
| Duration | -0.34 | -0.62 | **Towards the 1960s** | -0.95 | -0.28 | 0.47 |
| Danceability | 0.32 | 0.17 | **Towards the 1980s** | 0.14 | -0.15 | 0.54 |
| Acousticness | -0.20 | -0.09 | **Towards the 1970s** | 0.18 | 0.11 | 0.26 |
| Loudness | 0.48 | 0.43 | Unchanged | | -0.05 | 0.56 |
| Energy | 0.02 | 0.06 | Unchanged | | 0.04 | 0.57 |
| Positive mood | -0.56 | -0.55 | Unchanged | | 0.01 | 0.34 |

- **Four features are expected to change, and each heads towards a different decade.** Hits become less wordy, shorter, slightly less danceable and slightly more acoustic.
- **Three stay as they are now:** loud, gloomy and of average energy.
- **No feature goes somewhere new.** Every forecast lies between levels that hits have already had.
- **Only duration heads for the 1960s,** and it makes a real U-turn: up until the 1990s, then most of the way back.
- **Some labels are close calls.** Acousticness moves by 0.11, just over the limit of 0.1. With a limit of 0.15, both acousticness and danceability would be unchanged. For danceability, the 2000s (0.12) and 2010s (0.22) fit almost as well as the 1980s.
- **All moves are smaller than the usual error,** so even the direction of each move is only a best guess.

**What it means.** The figure does not support a full circle. The part of the sound that heads back to the 1960s is the length of songs. The other changing features head elsewhere, and hits stay much louder, gloomier and more energetic than those of the 1960s. What is new about the hits of 2035 is the combination, not any single feature.

"Towards the 1960s" could be mistaken for "sounding like the 1960s". It is only about length, and the forecast does not reach the level of that decade. "Unchanged" is not a promise either: the forecast assumes that trends slow down, so it leans towards small changes, and it cannot foresee a turn.

## Decision

- Use this map, built from yearly averages.
- Do not describe the recent movement as a return to the 1990s or any other decade. Describe it as a move to a new combination of sounds.
- Say that songs are getting short again, as in the 1960s, but not that hits return to the sound of the 1960s. Describe the forecast as a new mix of old levels, and as a best guess.
- Always say which features changed, because both axes mix several.
- Report the forecast as "hits stay in about the same new place", and give its range in the text.
- Say that the move to new territory stopped around 2020, and do not describe it as still going on.

## Limitations

- **The map is for years, not for songs.** It keeps 92% of the differences between years and 30.5% of those between songs.
- **It shows the recent change only in part.** Danceability rose clearly in the 2010s and has fallen since, but hardly counts on the two axes.
- **The forecast is uncertain.** The tests on the past overlap and amount to only four or five separate decades, so the lead of the best method may be partly chance. The range is probably somewhat too narrow, because the method was chosen on the same years. It cannot foresee a turn.
- **"New" means new for the centre of the charts.** Single songs in this part of the map existed before.
- **Averages hide different scenes.** A shift can mean that all songs changed, or that one genre grew. This part does not separate the two. [genres.md](../genres/genres.md) does: most genres moved in a similar direction, but hip hop accounts for a bit less than half of the climb from the 2000s to 2020-21.
- **The recent end is less certain.** The last 5-year averages use fewer years, and 2020 and 2021 were pandemic years.
- **Songs since June 2021 come from another source** for the same Spotify features. The two agree closely where they could be compared (see the methods), but this could hardly be tested for songs after November 2024. Of these later songs, 4% have no features, almost half of them from 2025.
- **The change may not be purely musical.** Electronic sales and airplay tracking (1991) and streaming changed which songs chart, not only which songs were made.
- **Loudness may be overstated or understated for old songs,** because Spotify often has remastered versions.
- **Duration may reflect album versions** instead of the shorter singles that charted.
- **About a sixth of the songs up to 2021 have no audio features,** and more are missing from the 1950s and 1960s.
- **These are Spotify's automatic estimates,** not listeners' judgements.

## Figures

To redraw and open one figure:

| Command | Figure |
|---|---|
| `uv run sound_trends figures era_outlines` | `results/sound_trends/sound_map/era_outlines.png` |
| `uv run sound_trends figures summary` | `results/sound_trends/sound_map/summary.png` |
| `uv run sound_trends figures feature_maps` | `results/sound_trends/sound_map/feature_maps.png` |
| `uv run sound_trends figures feature_trends` | `results/sound_trends/sound_map/feature_trends.png` |
| `uv run sound_trends figures feature_directions` | `results/sound_trends/sound_map/feature_directions.png` |

`uv run sound_trends analyze sound_map` redraws every figure and prints the numbers behind these findings.
