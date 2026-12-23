**Status:** Source implemented 2026-12-17; runtime and visual checks pending.

# Fundamentals, interpretation and course pacing

Daniel requested compact Read/Unread status beside Mastery tracks, distinct course names,
first-reading opening and completion text, outcome-specific completion titles and slower
fundamentals. He also asked how vanilla Confucian study uses scheme phases.

The shared card now puts `Read` with a checkmark, or `Unread`, on the existing reading header
line. Its hover explains the distinction. The standalone status row is removed, including
the visible raw `KEHILLAH_LEDGER_UNREAD` key shown in the review screenshot. The new compact
status keys live in the existing book-card localization file.

Scheme panel titles use the current work's status in the reader's rite:

| Course | Display |
| --- | --- |
| First reading of a core work | Study: The Torah (Fundamentals) |
| Later interpretation | Study: The Torah (Midrash I), or (Peshat IV) |
| Work below Authoritative | Study: Iggeret Sherira Gaon |

The suffix checks core standing first, then first-Read status, before consulting a method.
Consequently the automatic method used internally for preparation does not label an initial
course as interpretation. Later courses show their next target depth in Roman numerals,
capped at the book's current maximum. Generator and generated suffixes change together.

The Text Before You explicitly introduces fundamentals on a first core reading. The home
completion event distinguishes a successful or failed first Read from a gained or failed
interpretation depth. The first Read does not claim mastery or grant track depth. Titles
include Fundamentals Understood, Fundamentals Still Unclear, Interpretation Deepened and
Interpretation Unfinished; lesser books and rereads have their own success/failure titles.
First-Read completion branches precede the old book-specific mastery prose. Existing
result codes distinguish first success/failure from repeat success/failure, so no additional
saved result state is introduced.

## Duration correction

This supersedes the half-course head start documented in
[the first-Read implementation](2026-12-16-first-read.md). The former settings combined
240 base days, minus five days per Learning point, a teacher contribution up to 100 days,
and a 50% progress credit. Those combined bonuses could reduce a course to a few days.

Learning now removes one day per point, teacher speed is capped at 30 days, and a first
Read receives a 25% progress credit. The credit resets progress first, preventing repeated
openings from stacking it. For Learning 10–60 with the maximum teacher speed contribution,
the base calculation leaves roughly 113–150 days after the credit. Other scheme modifiers,
monthly craft progress and course events can still change the actual time. Existing elapsed
progress is not reset merely by loading these changes; test pacing on a fresh course.

## Phases

The installed 1.21.2 vanilla source at
`E:/Program Files (x86)/Steam/steamapps/common/Crusader Kings III/game/common/schemes/scheme_types/tgp_study_scheme.txt`
uses `on_phase_completed` to roll a result and `reset_scheme_progress = yes` to begin another
cycle in the same scheme. This mod already uses that pattern. Daniel's follow-up direction
retains one current course and progress cycle, followed by its result and the next course
choice; no additional stages inside a course or automatic climb through tracks are added.

## Verification

Four presentation regression scenarios pass: unread core/default Midrash, lesser work,
selected Peshat on a read core, and first-Read success/failure titles after the Read has been
recorded. The existing forecast regression also passes; edited Python generators compile.
xTiger before/after: 0 fatal, 1061 errors, 3261 warnings, 37 untidy, 156 tips, unchanged.
The shared checkout has substantial existing work; these counts are a baseline comparison.

Console `event kehillah_study_presentation_debug.1` logs the current suffix, target depth
and result title without changing state. Pending live checks: first Torah course and failure,
successful fundamentals with no track pip, Midrash I and Peshat IV courses, a lesser work,
compact tooltip height and a newly started course's displayed time. Live controls remain
unavailable under the previously recorded process-ownership restriction. Yeshiva teacher
assignment events retain their distinct next-book presentation.

## Reading-option tooltip details, 2026-12-17

**Status:** Source implemented and validated; live rendering pending.

Daniel requested the method's access source, actual study aids and personal aptitude
factors in the opening event's choice tooltip. Option labels are now plain actions; the
Low/Medium/High odds labels and duplicated method prefix are removed. Completed tracks
retain their completion marker. Chance and depth gained remain at the top of the hover.

The tooltip then gives:

- How you know the method: the rite and tenet, a personal tenet, or recorded teacher/book.
  Recorded teacher and book sources are also shown when the primary route is the rite.
  Older knowledge without a recorded source uses the existing generic learned-method line.
- Your aptitude: Learning, traits, tenets, language, experience and method familiarity,
  with descriptions from the actual fixed-method chance graph.
- The work and this depth: base difficulty, standing, repeat/depth/frontier effects.
- Your aids: teaching, commentaries already read, shelf copies, other books, written guides
  and received instruction where they actually contribute. Assigned teacher and study partner
  names are shown separately; an assignment alone does not claim that the teacher knows the method.
- Partner contribution and the existing limit adjustment, after the other factors.

The UI uses `MakeScope.GetScriptValueDesc`, verified in installed vanilla tournament
aptitude and dynastic-cycle movement-power localization. The new derived presentation
values select the method-specific `_t<id>` chance graph, so hovering Peshat does not
accidentally describe the automatically selected Midrash method. The method-affinity term
moves from the presentation's book group into personal aptitude with its original preparation
scalar intact. The roll and preview values are unchanged. Handwritten affinity values gain
source descriptions only; an AST audit confirms identical arithmetic and conditions in all
12 readings. The inherited base-reading source line now names the rite rather than the faith.

`scripts/kehillah_study_option_tooltips.py` generates the derived values and tooltip keys;
the catalog generator calls it after writing track chances. Two regression tests cover the
subtotal transfer and retention of unrelated factors. All seven presentation/forecast tests
pass and xTiger remains at the same 1061 errors/3261 warnings with no new reports.
Console `event kehillah_study_presentation_debug.2` logs the Midrash and Peshat access code,
aptitude and aid source descriptions for the current book without modifying it. Live checks
remain pending under the previously recorded process-ownership restriction. Verify nested
breakdown expansion, long lists of commentaries, rite/personal-tenet access, named recorded
sources, a zero-aid track, and different methods with different sources in the opening event.

## The plain Read option and the opening title, 2026-12-22

**Status:** Source implemented, xTiger and study tests clean; live rendering pending.

Daniel asked for the Read option's tooltip to be reworked and the opening event to be named for
the book and the course of study. This supersedes the option's former text (a success chance with
no factors, rule sentences about tracks and mastery depth, and "First readings start 25% complete").

The tooltip now says what begins and roughly how long it takes, then the chance with the same four
groups as the reading options (You, This book, Going deeper, Help), then what success and failure
bring. Failure on a first reading still pays `kehillah_learn_torah_xp_fail`, which was never shown.

- **Factors:** `kehillah_study_option_g<1-4>_read`. A book with reading tracks reuses the copy for
  the method its course rolls with; the 105 books without tracks have copies of their own.
- **Duration:** `kehillah_study_read_days`, the scheme's phase duration less the first-Read
  head start, to the nearest five days. Monthly progress and course events can still shorten it.
- **Certain courses:** where an insight guarantees the result, the factors and failure are omitted.
- **Links:** the book, its discipline, ways of reading, Learning, Piety, Spiritual Fulfillment.

| Course | Event title |
| --- | --- |
| First reading of a core work | Fundamentals of Talmud Bavli: Nezikin |
| Later course on a core work | Interpreting Talmud Bavli: Nezikin |
| First reading of another work | Reading Iggeret Sherira Gaon |
| Rereading another work | Rereading Iggeret Sherira Gaon |

A later course on a core work has no reading until the player picks an option, so its title names
none. The scheme panel keeps its own form, such as "(Iyyun II)", once one is chosen.

Follow-up the same day, after Daniel's first look (the tooltip was too tall): the factors moved
into a tooltip on the chance itself (`KEHILLAH_STUDY_READ_FACTORS_TT`). The duration read "0 days",
most likely because the event opens in the moment the scheme starts, so it is now read live and left
out while it is 0. The limits line needs at least half a percent, so rounding no longer shows it.

The reading options (Midrash, Peshat and the rest) use the same hover, from
`kehillah_reading_option_factors_<n>`; `scripts/kehillah_reading_option_groups.py` writes them. Their
chance, why the reading is open, the depth step and who taught it stay in the option's own tooltip.

Live checks: the nested factors tooltip, the longest titles, and the number of days against the
scheme panel. With the event open, `event kehillah_study_presentation_debug.3` logs the title, the
days, and the chance beside the parts that should add up to it.

## What a book is about and what it does, 2026-12-23

Daniel, opening Emunot ve-Deot for the first time: "it felt like it was missing one line about what
the book is about and one line about what it can do mechanically in game (e.g. teach a tenet, teach a
reading style on another book)." On a first reading, `kehillah_study_torah.0002` now shows both
(`scripts/kehillah_study_book_intro.py`, run with the read preview):

- **What it is about**, under the title: the library's own one-line description. Emunot ve-Deot has a
  line of its own there, since the library's names the book but not its subjects.
- **What it does**, after the opening text: the way of reading and the tenets it teaches, then the
  texts it helps with. The amounts are in the hover on "helps me study", which is the library card's
  own text. A way or tenet the reader already has is marked "(known)".
- **A core text** teaches no way of its own, so it lists the ways it can be studied by after the
  fundamentals, marking those not open to the reader yet.
- Books with a single special effect (Josephus, Toldot Yeshu, the Cochin plates and a few more) say
  it in words. Two books with no effect (the 1096 chronicle, Benjamin of Tudela) show no second line.
- A book written during the campaign names the way it teaches, not its tenets.

`test_kehillah_study_book_intro.py` checks the lines against the effects and bonuses. Not yet seen in
game.
