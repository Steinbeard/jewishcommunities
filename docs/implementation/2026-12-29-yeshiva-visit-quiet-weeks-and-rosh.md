# The yeshiva visit: quiet weeks and the rosh's seat

**Status:** implemented 2026-12-29 at Daniel's request, xTiger-clean on the touched files, **not played**.
Builds on [the visit's stay and teachers](2026-12-22-yeshiva-visit-stay.md) and
[the study agents](2026-12-16-study-agents.md).

## The empty "None" banner

The game raises its pulse banner every week of an activity, also in a week when nothing happened; it is
then empty and titled "None". Our visit has many quiet weeks (`chance_of_no_event = 28`), so it was seen
often. `gui/shared/popups.gui` is now a copy of the game's file with one line added: the banner's content
is hidden while its title is the game's own "None" text (`ACTIVITY_PULSE_ACTION_NONE`). It holds for every
activity. After a game patch, copy the file again and add the line back.

## Why the rosh yeshiva did not teach

The rosh and a study partner were assigned only when a book was begun at the yeshiva
(`kehillah_yeshiva_begin_sefer_effect`). A student who arrived with a book already open kept his course
and got neither. This is probably also the empty seat noted in Worms in
[the let's play run](2026-12-26-lets-play-run.md).

- **On arrival** with a book open, away from home, the pairing scene (`kehillah_learn_torah_journey.0030`)
  now comes the day after The Yeshiva's first event. It does not open the book a second time
  (`var:kehillah_yeshiva_came_reading`, 10 days).
- **Each month of a term** (`kehillah_yeshiva_seat_rosh_effect`): if he reads from the yeshiva's library
  and no teacher there is in the seat, the rosh takes it, with the toast A Teacher for the Visit. This
  covers a rosh who was travelling, a new rosh, and stays already under way in a save.
- `.0032` and the monthly check share `kehillah_visit_seat_teacher_effect`.
- **The window** now also shows a rav who heads the yeshiva himself, having appointed no one.

Not covered: a book the yeshiva's library does not have. The course waits until he is home, and no
teacher is seated for it.

## To play

1. A week without news in a yeshiva visit or a feast: no banner. A week with news: the banner as before.
2. Go up for a term with a book open that the yeshiva also has: the day after arrival the rosh introduces
   a partner, and the course shows him in the Teacher seat.
3. A save already in a term: at the next monthly check a toast names the rosh.
4. At a yeshiva whose rav is its own rosh, he stands in the visit's window.
