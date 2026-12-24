**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what step 1 of [three pillars, three behaviours](../spec/2026-12-24-three-pillars-three-behaviours.md)
(its section 4) really does, and where it departs from the spec. Seen in game in a test copy: the cards, the refused
ruling and its four choices, a new leader's welcome, the realm view, and a fifteen-year run without a player
([the census](../testing/2026-12-24-pillar-census.md)).

# Three pillars, step 1: what is built

## As the spec has it

- **Limits and locks are gone.** Every building counts in full. A tier asks for a filled post, families or masters, never
  for a pillar's level; only founding a yeshiva still needs a settled community.
- **Threats from outside count in Danger,** not Stability.
- **Each pillar has its own five names.** The thresholds are unchanged.
- **Each Domain card** shows a level, up to three reasons and one consequence. The reasons are chosen by
  `kehillah_pillar_reasons_effect`. **`scripts/kehillah_pillar_reasons.py` writes** its effects, custom localization and
  texts, so edit the script, not those files.
- **The twelve percentage modifiers are gone.** Stability now moves how losers take a ruling, who leaves, and how
  a new leader is received.
- **A refused ruling** comes to the leader after the sitting (`kehillah_court.0002`): reason with him, settle for less,
  the ban, or let it go.

## Where it departs

| Spec | Built | Why |
|---|---|---|
| Court standing worth 2 a point, cases −2 | 3 and −4, and standing counts from 40 | Four years in, 57 of 60 communities shared one Stability level |
| Every court opens with standing 50 and 15 cases | Standing 38 + the leader's Learning; 4 cases + 2 for each family | The same |
| Care, gathering and council at their old size | × 1.4 | What the community does should outweigh the footing |
| Footings: 250 for Stability | Stability 170, Affluence 290, Greatness 110 | Set from the census |
| – | Trade beyond 250 counts for 0.6 | A fifth of all communities were Wealthy after fifteen years |
| AI courts "settle it without an event, as today" | They hold a sitting off the map (`kehillah_bet_din_ai.0010`) | They never sat at all, so their cases only grew |

## After twenty years

The spec asks for a 20-year run in which "no pillar sits at the top throughout". The first runs stopped at nine years.
Run to 1086, Stability failed: it only climbed, and some communities passed 1000. Four causes, all mended the same day:

| Cause | Now |
|---|---|
| Every tier of the Synagogue and Hekdesh added about as much as the first, and in twenty years every community builds them | Synagogue III, IV and V add 30, 25 and 20 (were 40, 40 and 50); Hekdesh II and III add 30 and 20 (were 40 and 35) |
| The cushion took in every dip and gave nothing back when the post was filled again, so it never emptied | A rise uses the cushion up. Affluence's too |
| Each new court case was cushioned, though cases already pile up one by one | Waiting cases aren't cushioned (`kehillah_stability_steady_value`) |
| Bonuses between two quarters could pass the top of the scale | Every change stops at 1000 |

January 1086, the world running by itself:

| | Lowest | Middle | Highest | Communities at each level, lowest to highest |
|---|---|---|---|---|
| Stability before | 84 | 817 | 1000 | not counted |
| **Stability now** | 210 | 667 | 1000 | 0 / 11 / 24 / 24 / 5 |
| Affluence now | 229 | 673 | 974 | 0 / 3 / 34 / 26 / 1 |
| Greatness now | 175 | 500 | 1000 | 0 / 13 / 44 / 4 / 3 |

Three years later Stability stood at 1 / 8 / 28 / 21 / 6, so it has levelled off. The opening in 1066 hardly moved:
the middle community has 481 (was 463).

## Mended on the way

- The check on who may arrest a leader (`kehillah_host_arrest_triggers.txt`) wrote errors whenever the game asked it
  about a character with no title.
- The chavruta's help with a book, and the end of a spared crisis, wrote errors to the log when a seat was empty or no
  danger had been counted.

## For whoever tests

| Event | What it does |
|---|---|
| `kehillah_pillar_census_debug.1` | Logs every community's pillars, inputs and Danger |
| `kehillah_court_debug.7` | A loser refuses a ruling, now |
| `kehillah_court_debug.8` | Your own court settles its cases as an unplayed one does, and logs the result |
| `kehillah_court_debug.9` | Your leader dies in a Steadfast community, to see how the heir is received |

**Known, and left alone:** Greatness almost never falls until step 3 makes it a record of achievements.
