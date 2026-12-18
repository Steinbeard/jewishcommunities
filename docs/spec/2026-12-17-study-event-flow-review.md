**Status:** Source audit and proposed revision plan, 2026-12-17. No gameplay or localization changes in this pass. Daniel approved the principles below; the specific implementation remains proposed.

# Study-event flow review

Builds on [the study rework](2026-12-14-study-rework.md),
[first Read](../implementation/2026-12-16-first-read.md),
[course presentation](../implementation/2026-12-17-study-course-presentation.md) and
[study agents](../implementation/2026-12-16-study-agents.md).
This is a read of the shared checkout, not a live-rendering test. It does not change
the Confucian-style repeating scheme or the existing mastery calculations.

## Accepted direction

- Completion prose is retrospective: what this course accomplished or left unresolved.
  Participants can be acknowledged in that account; they need not get separate paragraphs.
- Fundamentals, interpretation, lesser-book readings and failed attempts need distinct prose,
  in a consistent first-person voice. Completing fundamentals is not comprehensive mastery,
  and does not mean an observant character has never encountered the Torah before.
- If further depth is available, same-book continuation is the first choice. It does not
  auto-start a course. Below 40% projected success, warn and provide useful alternatives.
- Book suggestions should explain their relevance to this reader's studies.
- Narrative belongs in the scene and action text. Precision belongs in result displays,
  tooltips and glossary links. Bullet lists are appropriate for discrete numerical effects,
  not for headings and paragraphs of narrative.

## Findings in the reviewed source

### Completion and next choices: highest priority

`kehillah_study_torah.0001` currently offers direct same-book retry on failure. On success,
it chiefly offers unread books by genre; its generic reread appears only when the genre
offers are absent. This fails the intended continue-the-current-book loop.

Its participant paragraph uses a first-valid choice between chavruta, yeshiva, visit and
solitary study. These are not mutually exclusive experiences. A reader can have a partner
and a teacher in a visiting yeshiva. Completion should use the actual course participants,
recorded before next-course assignments change, rather than a lasting-partnership variable.

Current fundamentals prose mixes first-person narrative with explicit statements about Read
status and track advancement. Preserve the distinction but move the mechanical result into
a separate compact display. Example of retrospective fundamentals prose, only when the named
participants actually took part:

> I close the Torah with its laws and narratives more firmly in mind. Anshel's questions,
> and Rabbi [Name]'s explanations, have helped me bring its many passages into a clearer whole.

Interpretation success instead describes the understanding gained through the selected method;
failure acknowledges the work done and what remains uncertain, without erasing prior learning.

### The screenshot's tooltip mixes past rewards with a future action

`kehillah_study_torah_rewards_tt_effect` replays recorded rewards with `show_as_tooltip` on
each next-choice option. These rewards have already been granted. The selected book's
generated take-up paragraph follows as another effect-list bullet. That produces exactly
the mixture in the screenshot: an already-received heading, future-tense "You gain" lines,
and a long narrative bullet about the proposed next work.

Proposed presentation:

- Show **Completed course** once, in a shared result panel/widget. Use ordinary headings;
  numerical rewards may remain a compact list. Use past-tense or label/value presentation.
- Each option tooltip describes only that next action: work, standing in the player's rite,
  intended study goal, reason for the suggestion, projected chance and prospective effects.
- Remove narrative take-up paragraphs from effect lists. Use a short unbulleted explanation
  or a book hover. The native effect renderer supplies bullets, so changing punctuation or
  inserting newlines alone will not solve the layout; the result/tooltip composition needs
  a structured layout or a supported non-effect text container.

### Teacher-directed completion has a separate state problem

`kehillah_learn_torah_journey.0031` clears the current work ID, picks another work and syncs it
in `immediate`, before showing "The Next Book". It then describes a finished book without
preserving its identity for a retrospective result. It also does not branch on success/failure.

Snapshot the finished work, course kind, method, depth, result and participants before choosing
the next work. A teacher can recommend continuing, preparing or changing books, but should give
a reason. Preserve the approved teacher-directed curriculum during a yeshiva term; it should
not silently become the unrestricted home selector. A failed attempt should not be described
as a completed book, and the teacher's next assignment should follow the actual result.

## Proposed completion choices and difficult next steps

| Completed course | First choice | Useful alternatives |
| --- | --- | --- |
| Successful fundamentals on a core work | Choose an available interpretation of this work | A relevant commentary; a justified new book; stop for now |
| Successful interpretation with another depth available | Continue the same interpretation at the next depth | Another available method; improve preparation; a new book |
| Failed fundamentals | Retry the fundamentals | Improve preparation; a more accessible work; stop |
| Failed interpretation | Retry the attempted depth | Another method; improve preparation; a new book |
| Method at its cap | Another unfinished method on this work, if any | A relevant new work; reread as devotion where supported; stop |
| Lesser work read | A relevant next work | Further preparation or an allowed reread, without inventing a depth track |

For a first Read there is no previously selected interpretation to "continue". Open the
method chooser for this book. A capped method is not presented as another advancement.

The warning threshold is strictly **below 40%**. Evaluate the proposed next course after the
completed course's changes, using the correct book, method, next depth, actual participant
bonuses and limits. Do not reuse the chance from the course that just ended, a default method,
or the Learning-only estimate. A failed attempt still targets the same depth.

Keep continuation available and first. Its tooltip can say "Difficult next step — 32%" and
show exactly why, while its action remains an in-character decision. A short contextual sentence
may say that the next questions will require guidance the reader lacks; percentages stay out
of narrative. Show the depth and frontier components even when their net subtotal is zero.

Offer concrete preparation routes:

- Relevant commentaries: separate copies already available, unread owned works and missing
  works. Explain which target/method each supports. Repeated reading must not promise another
  one-time bonus that has already been earned.
- Teachers: distinguish learning an unknown method from receiving help with a known method at
  greater depth. A teacher must actually know the relevant work/method sufficiently to help.
  A nominal teacher slot alone is not evidence of useful instruction.
- Another method: show an easier *eligible* interpretation when one exists. Do not imply a
  closed method is selectable or that changing it consumes progress already earned elsewhere.
- Another book: choose an accessible, useful work with a clear reason and realistic estimate.

Preparation should defer the next course while retaining completed knowledge and the intended
book/method. Do not start a fresh course, spend money, send a letter, initiate travel, or
commission a book merely because a preparation option was selected. Existing library/Learning
windows and agent selectors should be reused where their entry points support this; a one-click
teacher or acquisition route needs implementation verification before it is promised.

## Recommendation reasons

Use one strongest, factual reason per suggestion, with further details in the hover:

| Reason | Evidence required |
| --- | --- |
| Supports the current interpretation | Commentary target/method matches; an additional read bonus remains available |
| Introduces another method | Reader does not know it, the work teaches it and the rite permits learning it |
| Broadens foundational study | Accessible unread foundational work, with the correct first-Read goal |
| Strengthens a useful family of readings | Actual positive marginal family contribution after its cap/falloff |
| Offers a personal benefit | Relevant unearned reward or trait; not a reward already paid |
| Provides an easier course | A genuinely higher projected chance for the proposed course |

Standing must be the player's current rite's standing, not the host's or author's. The book
hover should identify read status and whether this is fundamentals, a method depth or a lesser
book. A first-Read benefit should not be described as interpretive mastery.

## Other events needing the same review

| Priority | Events | Assessment and recommended revision |
| --- | --- | --- |
| High | `kehillah_study_torah.0002`, The Text Before You | Integrate actual participants, keep first Read distinct, and show the intended depth plus warning/help routes. Some generated option text currently retains old odds-band labels even though its generator has plain labels; reconcile generated output and source when implementing. |
| High | `kehillah_study_torah.0008`, Another Book Calls | "Half read" assumes progress not checked by the scene. Explain exactly which unfinished course is abandoned; preserve completed Read/depth knowledge. Preview the replacement's goal and reason. |
| High | `kehillah_learn_torah_journey.0031`, The Next Book | Outcome-aware retrospective text and finished-course snapshot, as above; reason for the teacher's next assignment. |
| High | `kehillah_learn_torah_journey.0033`, A Teacher Offers | The caller checks for a teacher but not for course success. "When you finish the book" can therefore misdescribe a failed course. Distinguish completing the allotted course from mastering its goal; explain the lasting teacher relationship versus this visit's agent assignment. |
| High | `kehillah_sheelah.0011–0012`, Student's Question / Reply | A full reply claims mastery when the phase ends, but the profiled-book scheme consumes the flag as an insight bonus rather than guaranteed success. State the actual aid. If the reader changed work/method, explain applicability. The moved-on branch clears reply state, so do not imply a reusable mechanical aid unless it is retained. |
| High | Monthly dispatcher and `kehillah_study_course.0005–0012` | Method-specific scenes are gated on the internally chosen method, not explicitly on an interpretation course. Fundamentals can therefore be narrated as an interpretation the player never chose. Separate general first-Read scenes from deliberately chosen method scenes. |
| Medium | `kehillah_learn_torah_journey.0001–0006`, `.0010` | Recommendations lack reader-specific reasons. Explain study versus copying, accessible versus owned books, current standing and benefits. "Mastered every work" must not imply all interpretation tracks are complete when the gate only checks Read status. |
| Medium | `kehillah_reading_read.0001` and `.0003`, A Way / Method of Study | Keep learning a method, adopting a personal tenet and gaining depth distinct. Make their independent consequences legible in tooltips and provide a route back to a suitable core work. Preserve the reader's ability to learn without conversion of belief where allowed. |
| Medium | `kehillah_reading_read.0002`, A Scholar's Life | Tie recognition to the qualifying course rather than suggesting the character understands the entire work comprehensively. Keep Religious Scholar, rabbinic ordination and banked experience distinct. |
| Medium | `kehillah_depth.0001`, Beyond Your Teachers | Already more restrained than the older school-founding concept. However, "No one led me here" can disregard actual teachers or commentaries, including foreign traditions. Acknowledge prior help while describing the particular step beyond the rite's frontier; writing is an opportunity, not an accomplished school. |
| Medium | `kehillah_depth.0003`, The Student Goes Further | A good concrete relational scene. Check that it does not invent today's joint lesson merely from a recorded teacher relationship. Retain its generosity/pride choices; factual context belongs in linked method/work tooltips. |
| Medium | `kehillah_review.0001`, A Haskamah | "You have mastered" can mean only that the work is Read. Use proportionate prose; distinguish an approbation's effect on the book's standing from the reader's own depth. |
| Medium | `kehillah_minds.0001` and `kehillah_review.0010` | Belief change and objection are real decisions and can keep their own scenes. Avoid declaring the book's argument persuasive before the player agrees. Tooltips should distinguish learning, endorsement, personal tenet adoption, continuing and banning. |
| Light | General course moments: study-torah `.0003`, `.0005–0007`; study-course `.0001–0004` | Much of the prose is already concrete and appropriately mid-course. Prefer targeted corrections: actual available people/aids, current library rather than invariably "your court", book-appropriate scenes and clear local stakes. Do not replace all of these with abstract mechanics explanations. |
| Light | Method scenes `.0007`, `.0009–0012` | Check textual applicability: Onkelos fits Torah, not every scriptural work; a sermon or legal ruling should match the book, reader role and occasion. Name a different suitable source or gate the scene. |
| Defer | `kehillah_study_torah.0004`, A Companion in Study; `kehillah_study_course.0050`, A Study Partner | The former was explicitly removed from the live monthly list; the latter currently has a debug caller only. Do not revive these as parallel partner selectors while agent slots are authoritative. |
| Defer | `kehillah_reading.0001`, The First of Its Kind | Only a debug caller was found in the reviewed source; the active frontier scene is `kehillah_depth.0001`. Verify reachability before rewriting both as though the player normally sees both. |

## Implementation order and verification

1. Record completed-course state; give home and teacher-directed completion distinct outcome-aware
   scenes. Add same-book continuation and the below-40% preparation path.
2. Separate shared past rewards from prospective option tooltips. Replace mechanical paragraphs
   with a compact result display and meaningful book/method/standing hovers.
3. Give suggestions truthful reasons; polish opening and switching events around that decision.
4. Correct misleading reply outcomes and gate method-specific incidents by course kind.
5. Apply targeted prose/glossary corrections to learning, scholarship, frontier and approbation
   events. Retain already effective mid-course scenes and retire inactive duplicate selectors.

Test successful/failed fundamentals, successful/failed depth, no next depth, no other method,
39% versus 40%, no useful teacher/commentary, no accessible alternative, different agents,
changed rites and saved-game continuation. Check the yeshiva branch against the completed work,
not the next assignment; confirm rewards are neither replayed nor silently lost. Check that
defer/stop paths do not automatically start another course or erase finished knowledge.

This document is an assessment, not an implementation or a claimed runtime pass. No scripts,
GUI or localization were edited for it. Git metadata remains read-only in this environment,
so the research result cannot yet be committed/published from this checkout.


## Implementation addendum, 2026-12-17

Daniel subsequently authorized rewriting the flow. The [implementation addendum](../implementation/2026-12-17-study-event-rewrite.md) records the completed source changes, maintenance entry points and remaining runtime checks. The assessment above is preserved as the rationale, rather than a description of the final code.
