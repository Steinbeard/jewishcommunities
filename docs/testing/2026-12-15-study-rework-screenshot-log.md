**Status:** live screenshot session, 2026-12-15 (Sonnet test agent).

## Method

- Checked no `ck3.exe` was running, then launched with `ck3_run_start` (mod `jewishcommunities.mod`, bookmark `bm_1066_kehillah_worms`, play `d_kehillah_worms`, keep_open, no commands). Game PID 24664, started 2026-12-15 07:58:54. The boot sat at "Loading: 100%" until the window centre was clicked once.
- All setup went through `ck3_script`. Screenshots are full-resolution 2560x1440 PNGs taken with a PowerShell screen grab while the cursor rested on the element.
- Folder: `docs/testing/screenshots/2026-12-15-study-rework/`.- No mod file was edited. The only game-state change besides the requested scripts was one `end_scheme` on the running study scheme (to restart a course on the Torah for the kread.6 check).

## Screenshots

- 01-torah-card.png: Torah book card in the library. Peshat 1 of 5 "Acquainted", Remez locked, Midrash 3 pips "Learned", Sod locked; "What helps your study" block lists "Small bonus to Peshat", "Medium bonus to Midrash". Looks fine. The card runs to the bottom of the panel (block sits against the Study button).
- 02-torah-peshat-tooltip.png: Peshat row. Shows "Open: your rite holds Peshat...", "You: Acquainted (1 of 5). Chance of the next step: 15%", "Your rite's deepest: no one yet", "What helps you here: a small bonus", "Your rite holds this reading +3.0%". Problem: it says "You have mastered this reading." directly above "You: Acquainted (1 of 5)", which reads as a contradiction. A numeric "+3.0%" is shown (against the no-numbers preference). No "reached by <name>" since nobody holds it.
- 03-torah-other-tooltip.png: Sod row, locked. "Sod: Locked", "To open Sod: read a book that teaches it (Ramban on the Torah), study under a teacher who has it, or hold Esotericism, yourself or through your rite.", "You: not begun (0 of 5)", "Nothing helps you on this track yet. A commentary on this book, another book of its family, or a teacher who has gone further would." Looks fine; text fills the box to its bottom edge but is not cut off.
- 04-unread-commentary-card.png: Rashi and Ramban are not in the 1066 ledger (61 known works), so this is "Commentary of Yefet ben Eli" (Contested, Parshanut), the tooltip from the ledger row. "When read: Medium bonus to studying the Torah, Nevi'im and Ketuvim through Peshat". Looks fine. Not an actual card pane on the right; clicking a row was not tried.
- 05-ledger-tooltip.png: Ledger, Torah row, hovering the reading mark. Tooltip "Peshat - Analysis", "You have mastered this reading." (same contradiction as 02), "You: Acquainted (1 of 5). Chance of the next step: 15%", "Your rite's deepest: no one yet", "What helps you here: a small bonus". No list of sources under it (unlike 02). Ledger tooltip does not include the "Open:" line.
- 06-read-event.png: "A Way of Reading" for Ramban on the Torah. Problem: the second option reads "It has taken hold of me, and I will live by ." with the name blank (trailing space and full stop with nothing in between).
- 07-read-event-option-tooltip.png: first option tooltip: "You learn a new Reading, Esoteric reading, and can study the core texts through it." Looks fine.
- 08-torah-sod-after-read.png: Sod row after learning. "Open: you learned Sod from Ramban on the Torah." (named). "You: not begun (0 of 5). Chance of the next step: 22%", "Your rite's deepest: no one yet", "What helps you here: a small bonus", "Other books of the Esoteric Reading Family +2.0%". Looks fine. The Torah card now lists "Small bonus to Sod" too.
- 09-teacher-event.png: "A Method of Study" (fired with value 12). "Through the course under Chava, the discussion kept turning to Remez (allegory), the way of reading Chava has given the most years to." No "rebbe". Same blank-name defect as 06 in option 2 ("and live by .").
- 10-teacher-option-tooltip.png: first option: "You learn a new Reading, Remez (allegory)...". Looks fine.
- 10b-teacher-option2-tooltip.png: second option: learn Remez, adopt "Reasoned Theology" as Personal Tenet, gain 5 Spiritual Fulfillment, "With this Personal Tenet, Remez (allegory) is a favoured Reading for you." Looks fine (the blank name is only in the option label).
- 10c-study-button-tooltip.png: Study button tooltip. "Chance to master: 23%", You +20%, The book +13%, Where you stand -10%, "Hover a line to see what makes it up." Looks fine.
- 10d-text-before-you-event.png: the course-start event "The Text Before You". Problem: the raw key `kehillah_reading_partner_ready` is printed at the end of the paragraph ("...word by word. kehillah_reading_partner_ready"). Same raw key appears in 19 (Talmud) and on every course start on the Torah.
- 10e-method-option-tooltip.png: the Esoteric Reading option on a Torah course: "Chance to master: 30%; You +20%; The book +10%; Where you stand -10%; Help +7%; Study partner +3%; Depth: not yet studied -> Acquainted; Frontier penalty -10%, a new methodology for your rite at this depth; Best help: none, you read alone; Read this way with Binyamin." Looks fine. A Duke Gerhard character window opened at the left during this step (from my click path, not a mod element) and was closed.
- 11-moment-passage-will-not-open.png: kread.7 "A Passage That Will Not Open". Looks fine.
- 12-moment-check-tooltip.png: first option "Stay with it until it opens." Vanilla "Learning Challenge" layout: 91% "The Passage Opens" (insight, Studying Torah scheme gains 60 days of Progress), 8% "The Passage Stays Shut" (16 Stress, 30 days of Progress). Looks fine. (91% + 8% shown, probably rounding.)
- 13-moment-toast.png: toast "The Passage Opens - You gain an insight into this book for the rest of the course. Studying Torah Scheme gained 60 days of Progress". Looks fine. Course chance badge went 27% to 30%.
- 14-moment-fault-in-the-copy.png: kread.9 "A Fault in the Copy". Looks fine. Its first option carries a skill check ("The Line Restored", you gain an insight; "A Guess, and a Wrong One", 16 Stress) seen in the tooltip while the event animated.
- 15a-course-of-study-continues-event.png: not requested. After I picked the last option of kread.9, "A Course of Study Continues" appeared (the course ended: "You have read The Torah again, but still struggle to explain its argument. Further study may help. You did not read it alone. Yochanan sat across the table..."). Options are the next book per shelf plus "Choose the next book later, at the Beit Midrash." Looks fine.
- 15-moment-question-from-next-door.png: kread.10 "A Question from Next Door". Looks fine.
- 15b-next-door-option1-tooltip.png: first option: "Ashkenazim-Franconians Cultural Acceptance increases by 2%". Looks fine.
- 16-moment-dream.png: kread.11 "What the Night Showed", fired during an Esoteric Reading Torah course. Looks fine.
- 17-moment-across-the-table.png: kread.8 "Across the Table", with Rav Binyamin as partner. Looks fine.
- 17b-across-table-check-tooltip.png: "Learning Challenge against Rav Binyamin": 77% "Your Reading Stands" (insight, +75 of an unclear item shown by an icon), 23% "Binyamin Has the Better of It" (16 Stress). Looks fine.
- 18a-course-of-study-continues-2.png: the second "A Course of Study Continues" (ended the Esoteric course after option 3 of kread.8), partner now Binyamin; the next Talmudics book shown is The Mishnah.
- 18-moment-law.png: kread.12 "The Book and the Custom". Did NOT appear on the Torah course (the Torah is not a law course). It appeared on the Berakhot course with the Pesak (law) method. Looks fine.
- 19-talmud-text-before-you.png: course start on Berakhot. Same raw `kehillah_reading_partner_ready` printed after "...qualified community leader.". Methods listed: Iyyun, Pesak, Aggadah.

## Not reached or deviations

- Rashi on the Torah and Ramban on the Torah are not in the 1066 ledger, so item 4 used Yefet ben Eli. Item 5's tooltip was reached on the compact reading mark of the Torah row.
- The "Sefarim Ledger" has no separate book card for an unread work in the lists I tried; only tooltips were captured.
- Item 9: the Study button needed a second click the first time (the first click only showed its tooltip).

## kread.6

The shipped probe (`events/kehillah_reading_notice_debug_events.txt`, kread.6) does not work in the game: every line fails with `Data error in loc string 'KREAD .6 ... [ROOT.Char.MakeScope.ScriptValue(...)]'` and logs blank values ("course method= chance="), both with the Torah course running and with a Berakhot course. The `ROOT.Char.MakeScope` form is the problem, not the course state. I re-read the same values with an ad hoc `ck3_script` using `[GetPlayer.MakeScope.ScriptValue('...')]` while a Torah course with the Peshat method was running:

- `KP1 method=2 chance=23.1`
- `KP2 t2=23.1 t12=31.5 t1=17.9 t4=30.3`
- `KP3 slot1 you=15 next=24 help=3`

Course method 2 (Peshat) has chance 23.1, which equals t2 (23.1). The method-to-clone match holds for method 2. The other methods (12, 1, 4) were not run as courses, so only t2 was checked against a course. For reference, the UI showed 23% on the Peshat course start and 26% before a method was chosen, then 27% and 30% after later moments.

## error.log

Baseline offset taken after the game loaded was 909,840 bytes, but the startup noise kept writing after that, so a plain diff is dominated by the known noise ("Flag/Variable ... is used but is never set / is set but is never used", ~22,000 lines in total). Filtered for the study rework tokens (kehillah_lib_help, kehillah_track, kehillah_lib_step_chance, kehillah_frontier_holder, kehillah_study_course, kehillah_reading_why, kehillah_book, "Script system error", "loc string", "not found at Database"), the new lines are:

- 6x `Data error in loc string 'KREAD .6 ...'` (3 distinct strings x 2 runs): the broken kread.6 probe syntax, test-only.
- 1x `Key tenet_esotericism not found at Database: common/religion/doctrine_types` (logged when the Ramban "A Way of Reading" event fired).
- 1x `Key tenet_kehillah_hokhmah not found at Database: common/religion/doctrine_types` (logged when the teacher event fired).
- 1x `Variable 'kehillah_book_tenet_b' is used but is never set` and 1x `Variable 'kehillah_book_dealer_travelling' is set but is never used` (13x each, startup noise).
- 0 "Script system error" lines, and no lines mentioning kehillah_lib_help, kehillah_track, kehillah_lib_step_chance, kehillah_frontier_holder, kehillah_study_course or kehillah_reading_why. All the card and tooltip hovers (library card, ledger, option tooltips) produced no tooltip error flood.

## Problems to fix, in short

1. Raw key `kehillah_reading_partner_ready` shown in the "The Text Before You" course-start event (Torah and Talmud).
2. Blank name in "...I will live by ." on the options of "A Way of Reading" and "A Method of Study".
3. Reading tooltips say "You have mastered this reading." next to "Acquainted (1 of 5)".
4. kread.6 probe syntax (`ROOT.Char.MakeScope.ScriptValue`) logs blanks; use `GetPlayer.MakeScope.ScriptValue`.
5. Missing doctrine keys `tenet_esotericism` and `tenet_kehillah_hokhmah`.
6. Tooltips show a number ("+3.0%", "+2.0%") for what helps; the ledger version of the tooltip lacks the sources list that the card version has.

## Fixed after this run (2026-12-15, Opus session)

- **Blank tenet names** in the Read and teacher events' tenet options ("…and live by ."), and the
  two "Key tenet_… not found at Database: doctrine_types" errors.
  - In 1.21 tenets are tenet types, so the generators now write
    `GetTenetType('tenet_x').GetName( GetPlayer.GetRite )`.
  - The Open lines ("your rite holds X, which favours Y") had the same fault and are fixed too.
- **"You have mastered this reading."** above "You: Acquainted (1 of 5)": state 2 of a reading now
  says "You have read this book this way.", which is true on a core text as well.
- **The raw key `kehillah_reading_partner_ready`** in the course-opening event: its loc line lacked
  the space after `:0`. This predates the study rework.
- **The kread.6 probe** used `ROOT.Char.MakeScope`; it now uses `GetPlayer.MakeScope`. The agent's
  ad hoc check confirmed the clone for the course's own reading equals the course's chance
  (method 2: 23.1 and 23.1).

Not changed:
- The ledger's compact tooltip has no list of sources, by design: it is plain text.
- The track breakdown shows percentages, as the course-chance breakdown already does.

The full-resolution PNGs (about 218 MB) stay local, untracked. `review/` holds 1600-pixel JPG
copies, which are committed.
