**Status:** test record, 2026-12-24. The balance pass of [three pillars, three behaviours](../spec/2026-12-24-three-pillars-three-behaviours.md),
section 4.7: every community measured before the change, after it, and through a long run without a player.

# Pillar census, before and after step 1

**How:** `event kehillah_pillar_census_debug.1` walks every registered community and logs its three pillars, each input,
and Danger. Worms, 1066, observer mode, speed 5. Levels are listed from the lowest to the highest
(below 150, 150, 400, 700, 950).

## How many communities at each level

| Build | Date | Communities | Affluence | Stability | Greatness | Danger |
|---|---|---|---|---|---|---|
| Before | 15 Sep 1066 | 61 | 0 · 29 · 32 · 0 · 0 | 0 · 0 · 51 · 10 · 0 | 0 · 42 · 16 · 3 · 0 | 0 / 0 / 20 |
| Before | 1071 | 60 | 0 · 5 · 47 · 8 · 0 | 0 · 1 · 12 · 43 · 4 | 0 · 2 · 51 · 5 · 2 | 0 / 18 / 74 |
| Before | 1082 | 49 | 0 · 2 · 26 · 14 · 7 | 0 · 1 · 13 · 29 · 6 | 0 · 0 · 42 · 4 · 3 | 0 / 50 / 158 |
| Before | 1087 | 49 | 1 · 2 · 19 · 15 · 12 | 0 · 2 · 8 · 24 · 15 | 0 · 0 · 40 · 5 · 4 | 0 / 40 / 118 |
| After | 15 Sep 1066 | 61 | 0 · 14 · 47 · 0 · 0 | 0 · 4 · 57 · 0 · 0 | 0 · 47 · 13 · 1 · 0 | 0 / 0 / 19 |
| After | Jan 1074 | 60 | 0 · 3 · 36 · 21 · 0 | 0 · 5 · 43 · 12 · 0 | 0 · 8 · 45 · 5 · 2 | 0 / 17 / 65 |
| After | Oct 1077 | 59 | 0 · 5 · 28 · 23 · 3 | 0 · 5 · 30 · 23 · 1 | 0 · 2 · 49 · 6 · 2 | 0 / 36 / 102 |
| After | Sep 1081 | 57 | 0 · 3 · 21 · 29 · 4 | 0 · 4 · 22 · 26 · 5 | 0 · 2 · 45 · 5 · 5 | 0 / 21 / 72 |

Danger is lowest / middle / highest.

## Lowest / middle / highest

| Build | Date | Affluence | Stability | Greatness |
|---|---|---|---|---|
| Before | 15 Sep 1066 | 237 / 404 / 568 | 412 / 461 / 801 | 199 / 334 / 869 |
| Before | 1071 | 329 / 573 / 898 | 373 / 742 / 1118 | 332 / 558 / 1167 |
| Before | 1082 | 179 / 674 / 1041 | 218 / 743 / 1301 | 445 / 625 / 1714 |
| Before | 1087 | 90 / 709 / 1036 | 208 / 842 / 1396 | 454 / 645 / 1717 |
| After | 15 Sep 1066 | 284 / 436 / 570 | 383 / 456 / 664 | 199 / 318 / 781 |
| After | Jan 1074 | 214 / 657 / 838 | 269 / 630 / 908 | 237 / 514 / 1000 |
| After | Oct 1077 | 214 / 697 / 1000 | 273 / 667 / 1010 | 299 / 551 / 1000 |
| After | Sep 1081 | 198 / 726 / 1000 | 298 / 712 / 1010 | 311 / 610 / 1000 |

## What it showed, and what changed because of it

- **Before,** Affluence ended with a quarter of all communities at the top, Stability with more than two thirds in the top two
  levels, and nearly every start was Settled.
- **First version of step 1:** Stability hardly moved. After four years 57 of 60 communities shared one level, whatever
  their courts did. Three causes: every community opened with the same 15 cases and a court standing of 50; an
  input counted for too little; and the footing carried too much.
- **So:** a court's opening cases follow its families and its standing follows its leader's Learning; a point of standing is
  worth 3 and counts from 40, a point of cases costs 4; what the community builds and who sits on its council count
  1.4 times; the footing went from 200 to 170.
- **Trade beyond 250 counts for 0.6.** Without that, 10 of 54 communities were Wealthy after fifteen years.
- **Communities nobody plays had no court at all.** Theirs never sat, so their cases only grew. They now hold a sitting
  off the map about once a year and a half (`kehillah_bet_din_ai.0010`).

## Against the targets

| Target (4.7) | Result |
|---|---|
| Most start Modest, none Destitute | Yes: 47 Modest, 14 Struggling. None starts Comfortable |
| Most start Settled, a few United | 57 Settled and 4 Divided. None starts United |
| At most one starts above Far-Famed | Yes: one Far-Famed (Jerusalem), none higher |
| None starts at the top in two pillars | Yes |
| Levels move both ways | Yes for Affluence and Stability: over fifteen years 22 and 28 of 57 communities fell a level at least once. **Greatness only climbs:** 3 fell |
| No pillar at the top throughout | No community starts at the top. Worms' Greatness gets there within fifteen years, with four others. Step 3 rebuilds Greatness, so nothing was changed for it here |
| Danger within 5 points | The middle rose with the terms that left Stability, as 4.1 intends; see the table |
| AI still builds to II and III | Yes: by 1081, 41 of 57 Synagogues are at III or higher and 39 Kahal Houses at III. Only 7 study houses pass II, since a yeshiva needs a qualified head |

**Not measured:** the 867 start, and a game someone is playing.
