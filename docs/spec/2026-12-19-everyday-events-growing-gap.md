# Everyday events: a gap that grows, a successor who is not starved, eleven more

**Status: BUILT 2026-12-19 (pass 18) in an unattended session, source-checked (brace balance,
loc keys, ids, BOMs), NOT run through xTiger and NOT live-tested.** Depends on and amends
[2026-12-19-everyday-events-memory-and-pool.md](2026-12-19-everyday-events-memory-and-pool.md):
it **supersedes that doc's "Repeat spacing" rule** (a flat five years, marks per leader) and adds
to its event list. Everything else there stands.

## The problem

A 25-year soak at Worms (1066-1091) showed that a flat five-year gap is not enough. From 1072 each
event came back every four to five years, word for word: by 1091 Due at the Gate, Cord Across the
Street, Mark in the Pool, Stranger Before the Sabbath and Wagon for the Fair had each been shown
five times. After the 1085 succession there were silences of 6.5 and 4 months. "A Student Stands
Out" came every 4-12 months and "A Letter from Your Student" every year.

## Spacing (supersedes the flat rule)

`kehillah_days_mark_effect` now counts showings on the community's title, and
`kehillah_days_due_trigger = { ID = NNNN }` (new, `common/scripted_triggers/kehillah_days_triggers.txt`)
is the one gate every event uses.

| After | A leader who has seen it | A leader who has not (a successor) |
|---|---|---|
| the first showing here | waits `kehillah_days_repeat_years` (5) | waits `kehillah_days_successor_gap_years` (2) |
| the second | waits twice that (10) | 2 |
| the third and later (`kehillah_days_fresh_showings`) | only from the fallback draw, and not within 10 years | 2 |

- The one number to tune is still `kehillah_days_repeat_years`; the doubled gap is derived from it.
- **Fallback draw.** When the leader is at home and nothing is eligible, `kehillah_days_retry`
  rolls `kehillah_days_old_chance` (35 in 100, at most once in 80 days) and, on a hit, runs the
  draw again with `kehillah_days_old_ok` set, which lets used-up events through. Otherwise the
  quarter stays empty, as before.
- **Why the successor was quiet.** The `_recent` marks sit on the title (pass 11) and survive the
  succession, and by 1085 nearly all 22 events were inside their five years at any moment, so the
  new leader's draw was usually empty; his own "not seen" weight could not help an event that was
  not eligible. He is now held back only by the two-year gap, so most of the pool is open to him
  from his first quarter. Each event he then sees counts against the title as usual.
- A save made before this change has `_recent` marks and no counts: counts start at 0, nothing breaks.

**Pace to expect (not measured):** with 33 events, about four a year for the first eight years, two
to three a year after, and a returning event is at least five and then ten years old. Within one
25-year reign an event is shown at most three times in the normal draw.

## Second texts

`.0004` A Due at the Gate, `.0011` The Cord Across the Street and `.0013` The Mark in the Pool show
a second text (`desc_again`) from their second showing here (`kehillah_days_<id>_again` on the
title). `.0010` A Wagon for the Fair names linen and dyed leather, and a caravan and market, under
a Muslim lord or in a Muslim county (`desc_dry`), where it had offered cloth and wine.

## New events

| Id | Title | Premise | Keys on |
|---|---|---|---|
| .0023 | A Loan on a Handshake | two householders dispute an unwitnessed loan | two householders of different houses |
| .0024 | A Stranger Asks to Join Us | a man of the town asks to be taught and taken in | Dayyan; three years of the draw; county and lord not of our religion |
| .0025 | The Nurse from the Town | the lord's officer forbids a town woman to nurse in our houses | an infant with a parent at court; lord not of our religion; Shtadlan optional |
| .0026 | Sparks in the Lane | a kitchen fire; the Gabbai wants a night watch | Gabbai, a householder; no watch house |
| .0027 | A Book on Loan | another community's leader asks for a book to copy | a book room or Sofer's workshop; another registered community |
| .0028 | The Orphan's Trade | a fatherless boy: apprenticeship or the bench | a boy of 8-13 with no living father; a householder; once per boy |
| .0029 | The Reader's Desk | an old Chazzan's voice fails; a younger man is wanted | Chazzan of 55+; a man of 40 or under |
| .0030 | The Physician Is Sent For | the lord's hall sends for our Rofe | a Rofe; an AI lord |
| .0031 | Light Weights | a householder's weight is found short | market stalls; Inspector of Weights or Gabbai |
| .0032 | A Child Lost on Market Day | a child has not come home; always found | a child of 4-9 with a parent at court |
| .0033 | A Stranger's Grave | a nameless traveller has died in the hostel | a hostel or hekdesh; its keeper or the Gabbai |

`.0024` makes its man with `create_character` (as `.0014` does); if he is taught he takes the
leader's faith and joins the court.

## Students (yeshiva and she'elot files)

- **A Student Stands Out** (`kehillah_yeshiva.0340`): a player teacher is asked at most once in
  `kehillah_disciple_ask_gap_years` (3) and never twice about one student
  (`kehillah_disciple_asked_about`). Cause: `kehillah_yeshiva_name_disciple_effect` ran every tick
  while the teacher had fewer than three disciples, and a student passed over came back after two years.
- **A Letter from Your Student** (`kehillah_sheelah.0031`): one student writes at most once in
  `kehillah_student_letter_rest_years` (3), and the teacher gets a letter from anyone at most once
  in `kehillah_student_letter_gap_years` (2).

## Bugs fixed in the same pass

- **Ask Families to Leave** flooded the log (69,300 lines in five seconds) because the option's
  `hidden_effect` ran `kehillah_leave_go_effect`, which the game walks every frame for the tooltip.
  The option now sets a flag and fires hidden `kehillah_leave.0002`; the decision fires hidden
  `kehillah_leave.0003` for the choosing. Positions 1 and 2 of the list are read only when present.
- **Study guidance**: the generated comparisons of `kehillah_study_guidance_*_chance` are behind
  `trigger_if`; four tooltip strings use `GetPlayer` where `ROOT.Char` printed blank. The generator
  is patched to match and was not re-run.
- A student who already holds or lives in his home court is not added to it again; the writing
  scheme's monthly bonus checks that the scheme has an owner.

## Console

- `event kehillah_days.0023` ... `event kehillah_days.0033` fire the new events (the console skips triggers).
- `event kehillah_days_debug.6` marks .0004, .0010, .0011, .0013 as shown twice, so firing them shows the second text.
- `event kehillah_days_debug.7` runs the fallback draw with old events allowed.
- `event kehillah_days_debug.1` forgets everything, counts included.

## To check first in a live test

1. Open Ask Families to Leave with `error.log` open: no flood; choosing "Give them their fares" sends them once.
2. `kehillah_days_debug.6`, then `event kehillah_days.0004`: the second text shows.
3. The study-choice screen after a finished course: no "Data error in loc string".
4. Tooltips and toasts of `.0024.a`, `.0026.c`, `.0031.b` (plain `random_list` rolls) and `.0030.a`.
5. A succession: the new leader gets events in his first two quarters.

## Open for Daniel

- The prose of the eleven events and four variant texts is unreviewed.
- A successor sees events his predecessor saw two or more years ago. The alternative (hold him to
  the title's full gaps) is what left the 1085 successor with an empty pool.
- `.0024`: conversion to Judaism was unlawful under Christian and Muslim rule alike; the event says
  only "the law of this land forbids it". It does not fire where the county or lord is Jewish.

## Addendum, pass 19 (2026-12-19): fixes after the first live firing

All eleven events fired live and passed on cast, pronouns, rolls and toasts. Source-only fixes since:

- New casts exclude the leader's spouse, close and extended family, his heir, and anyone who arrived
  within the year (`kehillah_days_outsider_trigger`): .0023, .0026, .0028 (the master), .0029, .0031.
- .0027: the book is one from the community's shelf, named in the text; a community within reach is
  asked first; the Sofer's offer needs his workshop; the book's return is told half a year later by
  hidden `kehillah_days.0127`.
- .0028 names the boy's teacher when there is a Study-house Tutor. .0011's first option follows the
  second text. .0013's second text needs its attendant.
- Wording: .0023.b no longer says the debtor owes the community (nothing tracked it); .0026 pays
  the watch "for the year" and its roll speaks of a second fire, not a year; .0031.a and .0033.c shortened.
- `kehillah_days_mark_effect` reads its count behind `trigger_if` (three log lines from a tooltip walk).
