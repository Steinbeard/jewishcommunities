# A course of study halved the frame rate

**Status:** fixed and played, 2026-12-29. Asked for by Daniel ("the learning ledger in the Future works tab feels a little choppy").

## What was wrong

The ledger was not the cause. While the player has a scheme, the game asks for its chance of success
several times a frame, even with the interface hidden. For the study scheme that meant working out
`kehillah_study_course_base_chance` each time: one line for each book, then the book's readings, tongues,
teacher and library. One reading of it takes about 4.7 ms (3,000 readings in 14 s). The scheme's
other checks (library, eligible reader) cost next to nothing: 10,000 of each took under a second.

Measured on Daniel's save of 16 September 1066, Rav Shlomo reading Talmud Bavli: Nezikin, in debug mode, by
panning the map and counting frames. The meter stops at 60 frames a second (16.7 ms).

| | Paper map | Middle | Terrain | Terrain, interface hidden | Busiest thread |
|---|---|---|---|---|---|
| Before | 30.9 ms | 29.5 ms | 33.5 ms | 33.2 ms | about 85% |
| After | 16.6 ms | 16.7 ms | 16.7 ms | 16.7 ms | about 28% |

Ending the scheme by script gave the same 60 frames a second, so nothing else in that save was slow.

## What was built

- The scheme reads `kehillah_study_course_kept_chance`: the number in `var:kehillah_study_kept_chance` while
  `kehillah_study_chance_is_kept_trigger` holds, and the live chance otherwise.
- The kept number holds for one book, reading, teacher, library, visiting sage, yeshiva, insight and
  Learning score. A change in any of them makes it out of date at once. Every book written in play has the
  same id, so for those the book itself is compared.
- For the player an empty widget (`gui/kehillah_study_kept_chance.gui`) notices a missing or outdated number
  and has it worked out again, also while the game is paused. The number runs out after a day, which
  covers what is not compared: traits, languages, books mastered, modifiers.
- For anyone else it is worked out in the scheme's monthly pulse and lasts 35 days.
- **The roll is unchanged.** `on_phase_completed` removes the kept number first, so the result is always rolled
  on the live chance.

A new input to the chance that can change while the game is paused belongs in both the trigger and the effect
(`scripts/test_kehillah_study_kept_chance.py` checks that the two lists agree). Anything else
is picked up the next day.

The writing scheme's chance is a short sum and was left alone.

## Seen in the game

The kept number equalled the live one on loading, after a change of Learning while paused, after a month's
turn, and after finishing the book (57%, then 42% for the next step of depth). A false number put in by
script was replaced while paused. No errors from the new files in `error.log`.

## Not tested

Two players in one game; a book written in play as the course being read; a visiting sage arriving. The
chances of computer readers were not compared by hand.
