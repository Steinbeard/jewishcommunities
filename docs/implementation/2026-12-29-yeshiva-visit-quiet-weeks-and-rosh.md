# The yeshiva visit: quiet weeks, the rosh's seat, and semicha by courses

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

## Semicha by courses

[The rule](../spec/2026-12-29-semicha-by-courses.md): 30 points; 10 for a successful course at the
yeshiva, 1 for a month there, and what the events give, as before.

- **A course** counts from the study scheme itself (`kehillah_yeshiva_course_done_effect` in
  `on_phase_completed`), whether the book was new to him or read again. A forbidden book gives nothing.
- **A month** counts in the visit's monthly pulse (`kehillah_yeshiva_term_month_effect`), which then
  ordains him if he is ready. A student at his own community's yeshiva, between terms, gets three
  months at each season's tick, and is ordained there, or a month after the course that completed his
  points (`kehillah_yeshiva.0333`, hidden).
- **Ordained in mid-term**, he still has the good term's chance of a better education.
- **Gone:** the count of terms, the estimated date, and the player's "pace of study". The pace still sets
  how many years an AI student needs.
- **A save under way:** the points stay. Those from before are listed as "events and earlier study". The
  line under the bar fills in at the next monthly check.
- **Known edge:** who arrives in the last weeks of a term can hardly finish a course in it, and may get
  the warning for a weak term. Only two in a row send him home.

## The window tidied, 2026-12-30

Daniel's screenshot of the visit's last page: the bar was squeezed between his intent and the buttons,
and red though nothing had failed.

- **During the stay** the bar has room on both sides, is dark where empty, says "0 of 30 points" in its
  middle and keeps the two marks. The line under it is shorter, to fit beside the intent button.
- **On the last page** the bottom row is clear, and the panel on the left says what is left to semicha
  (`kehillah_yeshiva_semicha_conclusion.gui`, in vanilla's slot for rewards). One who was ordained, or
  only read a book, sees just "Your visit is over."
- Both use one bar, in `kehillah_yeshiva_semicha_widget_types.gui`.

## A term in one's own community, 2026-12-30

Daniel: "if I try to study for semicha in my own kehilla, the activity immediately ends". It did so on
purpose ([2026-11-16](2026-11-16-yeshiva-study-planner.md): he is present at home anyway), which this
replaces. It also took the benches' bonus from him, and no second term was offered to a student already
at his yeshiva.

- **The term holds him** at home as anywhere: the monthly point, the bar, the rosh in an empty Teacher
  seat, the bonus on the benches, the question at the end of the term. It costs nothing.
- **Between terms** Plan a Yeshiva Visit offers him another. Time at home still counts as before, three
  months each season, without the bonus.
- **When it ends**, his community's library stays open to his course, and whoever sits with him stays.
- **The price:** as on any visit, he can host nothing else until the term ends.

## To play

1. A week without news in a yeshiva visit or a feast: no banner. A week with news: the banner as before.
2. Go up for a term with a book open that the yeshiva also has: the day after arrival the rosh introduces
   a partner, and the course shows him in the Teacher seat.
3. A save already in a term: at the next monthly check a toast names the rosh.
4. The visit's window: the bar has two marks and the points in its middle, and the line and the hover agree
   with it. On the last page the same is in the panel on the left, not in the bottom row. `event kehillah_yeshiva_debug.14` finishes a course at once.
5. After a third success, ordination comes within a month, in mid-term too.
6. At a yeshiva whose rav is its own rosh, he stands in the visit's window.
