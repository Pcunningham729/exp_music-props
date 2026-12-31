# Genres on the sound map: results

**Last updated:** 30 December 2026

How this was done: [methods/sound_trends/genres.md](../../../methods/sound_trends/genres.md)

## Question

The sound map follows the centre of the charts, which is the average of all hits. Genres could sound very different, or could even have moved in opposite directions, and the average would hide it. How different do the genres sound, and did each of them change in the same way?

**Terms used in the figure.** The *sound map* places songs by ten sound features from Spotify on two axes. Right means less acoustic, longer and louder. Up means shorter, louder, wordier (more spoken words) and gloomier. Each axis is a mixture, so a move can come from any of its features. The *centre* of a group of songs is their average position. It describes the group, not a typical song.

## Results

**Genres sound different, but moved in much the same direction. Pop, R&B and soul, and Rock followed almost the same path as all other hits, and Country a similar one. Hip hop also moved in the same direction, but sits apart from the others and climbed the furthest. It accounts for a large part of the recent move to a new sound.** Based on 23,869 songs from August 1958 to May 2021, of which 83% belong to the five genres.

### Five genres on one map

![Genre paths](genre_paths.png)

**The question.** Is it fair to describe the charts with one path for all genres? It is if the genres changed in a similar way, even if they sound different.

**What is shown.** One column per genre: Pop (3,633 songs), R&B and soul (4,225), Rock (6,962), Country (2,248) and Hip hop (2,789).

- **Upper row:** the sound map. A diamond is the centre of the genre's songs in one decade, from blue (1960s) to red (2020s), joined in order of time. Decades with fewer than 50 songs of the genre are missing, and the 2020s are only 2020 to May 2021. The gray band is the same path for all *other* hits, from the 1960s to the 2020s. The axes have no numbers, because their unit has no everyday meaning. Positions in the text are in *map units*, where 0 is the average of all hits.
- **Lower row:** the ten sound features. A bar is the average of the genre's songs, compared with all hits of the same year (0, the black line). Purple means more of the feature, gray less. The unit is the *standard deviation*, a typical difference between songs: 0.2 is small, 0.5 clear and 0.8 large.

For example, the longest bar is speechiness in Hip hop: its hits were 0.96 standard deviations wordier than all hits of the same year.

**What we see.** Upper row:

- **Pop, R&B and soul, and Rock stay close to the gray band:** right and down until the 1980s, then right and up until the 2000s.
- **Country has a similar shape, but further left and with a shallower turn.** In the 1980s it was at -0.90 on the left-right axis, and the other hits at 0.32.
- **Hip hop lies right of and above the band in almost every decade,** and starts only in the 1980s. Its path has the same shape as the band from then on.
- **The recent climb differs in size.** From the 2000s to 2020-21, Hip hop went up from 0.56 to 1.48, Pop from 0.21 to 0.55 and Country from 0.08 to 0.41. Rock did not climb from the 2000s to the 2010s (0.17 and 0.13), and has too few hits after that.

Lower row:

| Genre | What sets it apart from hits of the same year |
|---|---|
| Pop | Little: slightly fewer spoken words (-0.21) |
| R&B and soul | Slightly more danceable (0.26) and longer (0.21) |
| Rock | Slightly less danceable (-0.25) and more energetic (0.17) |
| Country | Fewer spoken words (-0.51), less danceable (-0.32), more acoustic (0.25), shorter (-0.21) |
| Hip hop | Many more spoken words (0.96), more danceable (0.51) |

Numbers that are not in the figure:

| Genre (years with at least 20 songs) | Moved in step with other hits, left-right and up-down (correlation, 1 = perfectly) | Change between years that the shared map keeps | The best map for this genre alone |
|---|---|---|---|
| Pop (1961-2021) | 0.98 and 0.91 | 82% | 85% |
| R&B and soul (1958-2008) | 0.97 and 0.97 | 83% | 89% |
| Rock (1958-2015) | 0.99 and 0.95 | 75% | 91% |
| Country (1959-2021) | 0.96 and 0.87 | 72% | 92% |
| Hip hop (1991-2021) | 0.80 and 0.93 | 37% | 71% |

**What it means.** The second possible answer fits best: genres differ in sound, but one map describes the direction of change for most of them. The path of all hits is therefore not an accident of averaging opposite trends. Two things need care:

- **The map suits hip hop least.** It keeps only 37% of the change within hip hop. Part of the reason is the period: for all other hits of the same years it keeps 66%, less than over the whole period.
- **The recent move to a new sound is partly a hip hop story.** From the 2000s to 2020-21 the centre of the charts went up by 0.81. Without hip hop it would have been 0.46. So hip hop accounts for a bit less than half, both because it became more common and because its own sound went up the most. The other hits also climbed, but less.

The figure does not show that songs of one genre are alike. Only 7.9% of all differences between songs of the five genres are differences between genres. The rest is variety within them. It also does not show influence: if pop borrowed from hip hop, this appears as a change in pop.

## Decision

- Use one map for all genres, and show this figure next to the summary to justify it.
- Say that genres "moved in much the same direction", not that they sound the same or changed equally.
- When describing the recent move to a new sound, say that it is strongest in hip hop.

## Limitations

- **Genres end in May 2021.** The later songs have no tags, so the 2020s here are not those of the summary figure.
- **Tags belong to artists, not songs,** and Spotify gave them many years after most of the hits.
- **The groups are ours.** Narrow genres were sorted by their words, and artists between two genres count for only one.
- **17% of the songs are in none of the five genres.** They are part of the "other hits".
- **No intervals.** Small bars and small differences between paths should not be read. Country in the 1980s (97 songs), Country in 2020-21 (84), R&B in the 2010s (83) and Hip hop in the 1980s (55) are the least certain points.

## Figures

| Command | Figure |
|---|---|
| `uv run sound_trends figures genre_paths` | `results/sound_trends/genres/genre_paths.png` |

`uv run sound_trends analyze genres` redraws the figure and prints the numbers behind these findings.
