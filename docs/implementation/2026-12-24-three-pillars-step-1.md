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
