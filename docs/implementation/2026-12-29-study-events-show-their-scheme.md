# Study events show the scheme they belong to

**Status:** built 2026-12-29 at Daniel's request. No new xTiger reports; the study tests give the same results
as before. The result window was seen in the game by Daniel; the strip, the new pose, the new tooltip and the
milestone windows were not yet. New windows load only after a restart.

Daniel, on "Interpretation Unfinished": "I feel like we should make it clearer that this is connected to a
study scheme". It opened in the synagogue in an ordinary window, and nothing in it said a scheme had ended.

## The end of a course (`kehillah_study_torah.0001`)

- It uses the large window the game gives to the end of its own schemes, with the green or red banner:
  "Study Scheme Successful" or "Study Scheme Failed". A stretch with no book, and a forbidden book, have no banner.
- The window is ours (`gui/event_windows/kehillah_study_result_event.gui`), built on the game's
  `scheme_conclusion_window`. The game fixes the banner per window; one event tells of both outcomes here, so
  the banner reads `kehillah_study_finished_result`.
- The book stands above the choices: picture, name, kind and canonicity, its card on hover, and a click to the Ledger.
- The study partner and the teacher who read with me stand in the window. The partner is glad after a success and
  still arguing after a failure (Daniel: the first pose was too like the reader's own).
- The choices' tooltip shows what the course gave in the game's own effect lines ("Gain Piety +110"), as vanilla does
  for rewards already given (Daniel: "this tooltip doesn't feel like vanilla"). It was four sentences of ours,
  "Already earned". The 2026-12-17 review removed these lines because they shared a tooltip with the next book's
  pitch; the choices no longer carry one. Every reader who is not a rabbi is told their experience is kept for
  ordination, and any Religious Scholar sees theirs, as the reward really works.

## Scenes in the middle of a course

`kehillah_study_torah.0003` to `.0007`, `kehillah_study_course.0001` to `.0012` and `kehillah_minds.0001` keep the
standard window and carry a strip above the choices: the study scheme and its book, progress, chance, and a button
to the schemes view (`event_window_widget_kehillah_study_scheme`). The game does the same for its own schemes; its
strip cannot name a book.

## Place

`kehillah_study_torah.0001` to `.0009` are in a study with the learning icon, not in the synagogue. The two scenes
about prayer and fasting (`kehillah_study_course.0011`, `.0012`) stay where they were.

## Milestones in the large window

Daniel, 2026-12-29: a finished book (`kehillah_writing.0302`, also when the writing fails), a siyum
(`kehillah_sefer.0010`), semicha (`kehillah_yeshiva.0302`) and the yeshiva examination (`kehillah_yeshiva.0305`,
also a Kallah's strict examination) use `big_event_window`. Every other learning event stays standard: scenes in
the middle of a course, routine news, and the choice of a way to read, which can have 14 options.

## What to look at

Restart first. With a course under way:

1. `event kehillah_study_flow_debug.5` adds a whole phase of progress. The result window should follow, with the banner that fits
   the outcome, the book, and whoever read with you.
2. `event kread.7` to `event kread.12` open six of the scenes. Look at the strip: does the longest book name fit, does the
   bar fill, does the hover show the book's card.
3. A long passage with a new depth and a first in the rite: the text scrolls if it is longer than the window.
4. The four milestones: the figures at full height, and for a finished book the manuscript at the right edge.

## One window at a time (2026-12-29, Daniel; not played)

A finished book that teaches a way of reading used to open "A Way of Reading" in the same moment as the result
window, and the choice of the next book then opened on top of it. Now the result window asks it: the text gains a
paragraph, and its options are the answers (take the reading, take it with a tenet that favours it, or decline).
Each answer leads to what to read next, where going home, another book and stopping are offered as before.

"A Scholar's Life" and a teacher's lesson wait for the result window and open one after the other, before the next
book. All of this is `kehillah_study_result_follow_effect`. A book read outside a course (one sitting on a visit) has
no result window and keeps the separate events.

To look at: a first reading of a book such as *Hovot ha-Levavot* by someone who does not know Devotion; the same
with a teacher; and on a yeshiva visit, that the window after the answer still offers going home.

Each of the eleven ways of reading has its own passage in the result window (`KehillahReadOfferPassage`), with the
name linked to its glossary entry. The separate event uses the same passages.

The events that follow the result window ("What Shall I Study Next?", a teacher's next book, a teacher's lesson and "A
Scholar's Life") use `big_event_window`, so the size does not change between them. "What Shall I Study Next?" now says
why going back to the book is worth it, and what the suggested book is.

2026-12-30, Daniel; not played: "What Shall I Study Next?" shows its books above the choices, as the result window does:
the one just studied and, under it, the one suggested, or the one a merchant could be asked for
(`event_window_widget_kehillah_study_next`). It is also in the study now, like the result window before it.
