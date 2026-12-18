**Status:** Implemented in the shared checkout, 2026-12-17; source checks pass, runtime and rendering checks pending. Git publication is blocked by read-only repository metadata.

# Study event rewrite

Implements the accepted direction in [the event-flow review](../spec/2026-12-17-study-event-flow-review.md), alongside [course presentation](2026-12-17-study-course-presentation.md). This addendum supersedes that review's assessment-only status for the changes described here.

## Narrative and terminology

The home result, teacher-directed result, opening, book switching, mid-course incidents, library visits, teacher offers, learned methods, approbation, objections, belief and depth-pioneer scenes use the reader's first-person voice. Completion prose is retrospective and distinguishes fundamentals, interpretation, ordinary reading, rereading and failure. Specific book detail remains in opening and closing passages. The initial Torah reading no longer assumes that the reader has already read the work or mastered an interpretive method.

Actual filled scheme-agent slots supply the opening and completion participants. A remembered partnership or personal teacher relationship does not by itself mean that character participated in this course. Teacher-directed completion retains the completed work while choosing a proposed next assignment; it changes the current work only if the player accepts that choice.

`common/game_concepts/kehillah_study_terms.txt` provides standard concept hovers for modeled roles, disciplines and works: Rabbi, Torah, Parshanut, Talmudics, Machshavah, Chavruta, Rebbe, Yeshiva, Sofer, Semikha and Beit Midrash. Glossary hovers explain cultural vocabulary, including machloket, minhag, Shabbat, she'elah, haskamah, hefker, korbanot, sugya and sefirot. Book titles and existing method concepts retain their existing references; glossary definitions do not substitute for track mechanics.

`kehillah_study_narrative.py` owns curated stable-key replacements and limited voice normalization of existing per-book passages. The catalog generator calls it after regenerating localization, so regeneration cannot restore the old prose. Definitions live in `kehillah_study_terms_l_english.yml`.

## Next actions and feedback

- An available deeper interpretation of the same work appears before book recommendations. The previous method is preferred while eligible; otherwise the eligible method with the highest projected chance is suggested. The normal method chooser still lets the player choose another approach.
- Below 40% projected success, the result advises preparation and the hover states the percentage and threshold explicitly. Exactly 40% does not receive this warning.
- A preparation option ends the current course and records the intended work. Its follow-up opens existing book/aids and teacher windows. Nothing is bought or assigned merely by opening these windows; the normal Study action resumes a course with its ordinary eligibility and costs.
- The result screen has at most three choices: continue/retry, consider alternatives, and stop/leave. The alternatives screen presents at most two books plus preparation and back; the other known books remain available through the library. Book descriptions and narrative reasons are visible in its main text, with exact standing and benefits in hovers.
- Recommendations prefer an unread, held commentary that actually supports the proposed method. Tooltips distinguish this reason from an ordinary unread book, an authoritative core work whose first reading opens later interpretation, or a first-read Learning reward and show the work's standing in the reader's own rite.
- Past rewards appear once in a shared completed-course widget, rather than being repeated under every prospective choice. These are recorded outcomes, not new rewards. The existing Sparks shortcut remains in the same widget when relevant.
- Method-specific incidents require interpretation tracks to be open; general reading incidents remain available during fundamentals.
- A delayed reply now matches both the requested book and requested method before helping the course. Old pending replies without a saved method retain their former work-only compatibility. Reply prose promises insight, not guaranteed mastery.

The Confucian-style repeating scheme, underlying success formula, depth penalty, reward amounts and course duration are retained. Actual agent synchronization precedes the resolution roll. The continuation preview temporarily selects eligible methods and samples native scheme success, then restores the selected interpretation; it does not roll or advance the course. Native recalculation after temporary selection is still a required runtime check.

Study faith scenes, including the result and opening, explicitly use vanilla `gdp_jewish_temple`, the synagogue interior. This avoids the generic `temple` fallback, whose art is a church-like hall. The teacher result and preparation/alternatives screens use the same background.

## Verification and limitations

Twenty-six study regression checks pass, including distinct result routing, actual participant snapshots, the 39/40 warning boundary, reply identity, balanced new tooltip expressions, and glossary resolution. Curated prose and generated flow assets are idempotent under regeneration. `git diff --check` passes. xTiger has no new errors or fatal reports compared with the session baseline; the baseline includes CK3 1.21/version-mismatch diagnostics.

The Terra live tester attempted to establish CK3 process ownership and was denied CIM access. No unknown game instance was controlled. New localization, concept, background and scripted-effect files require a fresh CK3 launch. Hot reload while the rewrite was being written showed raw keys in Daniel's screenshot; those keys are present and validate in source.

Result-widget layout, glossary hovers, teacher-directed continuation, preparation-window navigation, and native preview recalculation therefore remain unrun.

Console probe: `event kehillah_study_flow_debug.1` while a completed-course result is open logs outcome, actual participants, selected continuation and restored method. Repeat to check stable preview state; it changes only derived preview variables and awards no rewards. Compare the proposal with the subsequently chosen method and native scheme success in a safe test instance.

Publication remains blocked: `git fetch origin master` returns `cannot open '.git/FETCH_HEAD': Permission denied`. The shared checkout remains on master with unrelated uncommitted work preserved; no branch switch, commit, push or PR was attempted against inaccessible metadata.


## Historical links and Read tooltip follow-up, 2026-12-17

Moses in the opening, Torah completion passage and Torah concept now uses `GetScriptedCharacterByHistoryID('kehillah_sefer_author_moses').GetShortUIName`, the native link to the existing historical character. His visible name follows his character localization and title; the event no longer substitutes a concept-definition hover for the person. The old concept definition remains available for compatibility.

Vanilla `gui/preload/textformatting.gui` assigns light blue to explanation links (`E`) and purple italic to glossary links (`G`, with a darker variant for light backgrounds). The difference distinguishes modeled concepts from cultural vocabulary; it does not indicate proficiency or rarity.

The Read option uses native `custom_description_no_bullet`, documented in the installed effects log, for its chance heading, short outcome paragraph and timing note. This removes the automatic bullets without altering probabilities, agent benefits, head start or effects. The specific scheme-agent benefit remains an ordinary mechanical effect line.

Follow-up validation: all 26 study checks still pass and the touched files pass `git diff --check`. xTiger reports no new diagnostics in the touched study script/localization. Whole-checkout totals changed during this shared-worktree session (1061 to 1295 errors; 3261 to 3302 warnings), so this follow-up does not claim a clean overall baseline. Rendering of the bullet-free tooltip and historical link remains pending.


## Read action, refund and personal-name follow-up, 2026-12-17

Supersedes the earlier `GetShortUIName` choice: study prose and the Torah concept now use the native `GetFirstNameNicknamed` character link. This renders the personal name with its nickname and omits the saint/ruler title. Opening the study event ensures the existing historical Moses character has `nick_kehillah_rabbenu`, including in older saves; other history traits remain unchanged.

Canceling wraps the actual opening-cost repayment in a labeled refund description. It remains conditional on `kehillah_study_opening_paid = 1` and uses the existing cost value. No refund is introduced for subsequent courses that did not pay that opening fee, and the flag is still cleared after the option resolves.

Read now explicitly identifies the course (for example, Study: The Torah (Fundamentals)) and has a native option flavor section for non-bulleted details: the existing success preview, the Read-versus-depth outcome, potential experience, Learning lifestyle experience, Piety and Spiritual Fulfillment, and the first-read head start. Zero-valued optional reward lines are omitted. Study experience explains banking for lay readers and the additional Religious Scholar credit when applicable. These are prospective course amounts, not previously recorded rewards or a guarantee of success. Work-specific nonnumerical rewards retain their library descriptions and completion notices.

`kehillah_study_read_preview.py` generates reader-scope values from the same reward constants, standing thresholds, follower gate and first/repeat distinction as resolution. It also includes first-read Learning and liturgy bonuses from book-form definitions. It appends a marked section to the existing study-flow value and custom-localization files and is called by `kehillah_study_flow.generate`, including through catalog regeneration. It executes no reward effects. The existing scheme is confirmed; no second scheme is created merely to label the action as beginning a course.

All 31 study checks pass, including five new preview/refund checks covering the standing ladder, sacred threshold, first/repeat distinction, follower bonuses, once-only Learning reward and refund gate. The first xTiger comparison retained the baseline counts: 0 fatal, 1295 errors, 3302 warnings, 37 untidy and 156 tips. Regeneration is idempotent. Probe `event kehillah_study_presentation_debug.3` logs the personal name, course name and prospective reward amounts without awarding them.

The Terra tester again received a CIM access denial before process ownership could be established. Name, flavor-tooltip layout and refund rendering therefore remain unverified in game. The shared worktree's read-only Git metadata continues to block branching and publication.

Final validation after adding the console probe retained 0 fatal reports and 1295 errors. One new warning belongs to concurrently edited `kehillah_mutual_aid_l_english.yml` (the shadar scope); no new diagnostics belong to this Read/nickname/refund change. The preview generator remains idempotent and the touched files pass `git diff --check`.
