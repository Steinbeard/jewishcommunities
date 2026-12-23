# The Yeshiva Visit: cost, small moments, teachers and the length of the stay

**Status:** implemented 2026-12-22, source-verified, xTiger-clean, **not live-tested**. Builds on
[the study agents](2026-12-16-study-agents.md) and the merged visit
(`activity_kehillah_learn_torah_journey`). Supersedes that note on two points: a book visit's fixed
365-day stay, and the chavruta seat being left alone on a book visit.

## What changed

| Area | Now | Where |
|---|---|---|
| Cost | 30 for a semicha term, 15 for a book visit, "Travel and board". From the chest for a Kehillah's leader, else gold. Free in his own community; staying another term is free | the activity's `cost`; `kehillah_yeshiva_values.txt` |
| Pulse actions | Seven, about one week in five, each at most once in 120 days. Everyone shown is really there (or, for the letter, a spouse who is not) | `common/activities/pulse_actions/kehillah_yeshiva_pulse_actions.txt` |
| Chavruta | One who did not travel leaves the seat for the visit, and has it again at home | `.0032`, `kehillah_visit_leave_effect` |
| Teacher | A book begun by hand on a visit seats the house's teacher too. The seat's own list offers only the reader's court and guests | `kehillah_study_open_course_effect`, `kehillah_visit_teacher_unseated_trigger` |
| Stay | A first book must be opened within 60 days. Then the visit ends 35 days after the open book should be done, renewed by each new book and each month | `kehillah_visit_set_stay_effect` |
| Backing out | "Never mind" on a book visit returns to the shelves instead of ending the study | `kehillah_study_torah.0002` |
| A finished book | On a visit: study on, choose another book, or go home. "Close the book" is gone there, as it left the visitor idle | `kehillah_study_torah.0001`, `kehillah_study_guidance.0001` |
| Two courses | After `kehillah_visit_courses_before_home` (2) finished courses, going home is offered first and staying on costs minor stress. A nudge, not a limit. Fundamentals and then a reading of one book are two courses | `kehillah_visit_long_away_trigger` |
| Pins | Yeshiva (with rank) or house of study; the teacher, his Learning, the disciplines he knows, and each reading he knows that the player does not | `kehillah_yeshiva_visit_preview_gui.txt`, `kehillah_visit_teacher_expertise_tt_effect` |
| Temple yeshivot | A landed yeshiva's own rosh teaches visitors, if he lives in the temple's county | `kehillah_landed_rosh_teaches_trigger` |

A home book whose course ended on the visit now has its course started again on the return, at the
place it was left; before, that place was lost.

## Learn from a Master (added the same evening, Daniel: "Build it")

A third purpose, the special option `kehillah_visit_master`, beside Study for Semicha and Study Books
(renamed from Seek Knowledge). It is an option and not an intent because the planner's
`is_location_valid` can read the option but not the intent, so only an option can choose the pins.

- **Destinations:** a community or temple house with a book and a teacher who has mastered some book
  by a reading the visitor does not know (`kehillah_visit_master_trigger`). A yeshiva is not needed.
  Pins rank by his Learning and the readings he could open, less distance.
- **Arrival** (`.0040`, `.0041`): he takes the visitor on, within the usual three teachers, and sets a
  book: one he mastered by that reading if the library has it, else one new to the visitor.
- **The lesson:** the first course finished well there brings `kehillah_reading_read.0003` with his
  deepest reading the visitor lacks, whatever the three-year wait between lessons. Once a visit. A
  failed course can be tried again.
- **Shared with Study Books:** the cost, the one-year wait, the length of the stay and the two-course
  nudge. With no such teacher left on arrival, it goes on as a book visit.
- **Also fixed:** a book begun by hand seated the local teacher only when the visit had been planned
  from the Library. Any visit now records its house.

Customs are left out: a character has no way yet to learn them from a person.

## Not done

- **A term** begun while reading a book the yeshiva lacks still drops that book within a month. Book
  visits keep it.
- **Studying a home book while away** is not paused.
- **The book visit's destination score** is still only the count of unmastered works.
- **Semicha terms at temple yeshivot**: see ROADMAP, Track B.

## Live-test checklist

1. **Load the save made on a visit.** The visit carries on, and `error.log` has no new `kehillah` lines.
2. **Plan a visit.** The cost shows as "Travel and board". Hover pins: a yeshiva, a house of study and
   a place with no teacher each read correctly. The term option's pins show the same lines.
3. **Set out with a chavruta at home and choose a book.** Neither the opening text nor the seat has
   him; the local teacher is seated; the visit's time left is about the course's.
4. **At the opening, choose "Return this to the shelf".** The arrival choices come back.
5. **Start a book from the Library while there.** The local rav is seated a day later.
6. **Finish two courses.** On the second, going home is first and staying on shows the stress.
7. **Go home.** The chavruta sits down again, and any book left at home resumes at its place.
8. **Plan "Learn from a Master".** Only places whose rabbi can teach a new reading are pinned, and
   each pin names it. On arrival he sets a book and is seated; finishing it well brings his lesson.
9. **Watch a few months** for pulse actions in the activity window, with the right people in them.
