# How long a course of study takes

**Status: built 2026-12-29 at Daniel's request. No xTiger reports but three on `modifier_value`, which the
game documents and xTiger does not know. Study tests as before. Daniel played the first curve and found it too
short; lengthened 2026-12-30, the new lengths not played.**
Replaces the lengths in [the course presentation note](2026-12-17-study-course-presentation.md) (240, later 160
base days, less one day per Learning point).

## The curve

Daniel first asked for about six months at 5 Learning, three at 10, one at 20 and three weeks at 30, never under 21
days. Played, that was too short (2026-12-30): "you need to choose a new book every half a minute". At 21 Learning
it had gone from about 139 days to 31. The curve now lies between the two, and the numbers are Claude's choice:

`45 + 135 * 0.6 ^ ((Learning - 5) / 5)` days, and no course under 42:

| Learning | 0 | 5 | 8 | 10 | 12 | 15 | 20 | 25 | 30+ |
|---|---|---|---|---|---|---|---|---|---|
| Days | 270 | 180 | 144 | 126 | 111 | 94 | 74 | 62 | 55 |

- **Depth:** five more days for each depth past the first, so 20 more at depth 5.
- **A first Read** still starts a quarter of the way in, but never takes under 42 days: 135 days at 5
  Learning, about 95 at 10, 56 at 20.

## How it works

A scheme type takes one base length and a straight line per skill point. So the line is off
(`speed_per_skill_point = 0`, base 180), and three modifiers on the scheme itself do the rest:
"Learning", "A deeper reading", and "No book is read in under six weeks", which gives back whatever perks,
focus, buildings, place and teacher take off below 42 days. The game's own minimum (10) is one number for every
scheme in the game, so it was left alone.

`scripts/kehillah_study_pace.py` holds the numbers and writes the modifiers. `kehillah_study_set_pace_effect`
puts the right ones on: when a course starts, then with the kept chance
([frame cost](2026-12-29-study-scheme-frame-cost.md)), so daily for a player and monthly for anyone else.

## What changed around it

- **Flat bonuses are half what they were:** the Scientific perk and a yeshiva visit take off 10 days, the
  benches of a term 20.
- **A teacher** takes off up to 30 days of a long course and a proportionate part of a short one.
- **Events, letters and visit moments** move a course by the same share as before (their old days out of 160),
  not by flat days. `var:kehillah_study_credit` on the scheme adds them up, so together they cannot finish a book
  in under 42 days. When nothing is left to give, the option says so.
- A course running in an old save takes the new length at its next daily or monthly check. A modifier that is
  missing is put back at the same check.
- **A game that is open when these files change needs a restart.** Seen 2026-12-29: it took the new base (180) but
  not the "Learning" line, so a reader with 21 Learning was told five months.

Writing a book is not changed. Computer readers follow the same curve, so they finish more books than before.

## To look at in the game (restart it first)

1. The scheme window at two Learning scores: the phase length, and the "Learning" line in its tooltip.
2. With 30 Learning, a teacher and the Scientific perk: 42 days, not 10.
3. A first Read's option: "for about N days" against when the course ends.
4. A study event's option in a short course: the progress it names.
5. After some years: whether scholars of the computer have read too much.
