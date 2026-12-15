**Status:** live screenshot session 2, 2026-12-15 (Sonnet test agent).

## Method

- No `ck3.exe` was running. Launched with `ck3_run_start` (mod `jewishcommunities.mod`, bookmark `bm_1066_kehillah_worms`, play `d_kehillah_worms`, keep_open, no commands). Game PID 4616, start time 2026-12-15 09:22:58. The boot sat at "Loading: 100%" until the window centre was clicked once.
- error.log baseline offset 910,111 bytes (after load). Setup and events went through `ck3_script`. Screenshots are full-resolution 2560x1440 PNGs from a PowerShell screen grab. Folder: `docs/testing/screenshots/2026-12-15-study-rework-2/` (full-resolution PNGs kept locally; 1600 px review copies committed in `review/`).
- The tooltip lock: middle-click on a hovered element (mouse button 3) kept the sentence hover open while the cursor moved onto a row, and the nested track tooltip showed. Moving the cursor without the middle-click closed the first tooltip. Alt was not tried.
- No mod file was edited. Game state changed: Rav Isaac's courses were run and finished (Amram, Berakhot twice, Yetzirah), he adopted Esotericism as a personal tenet, and the chavruta changed from Yissachar to Yitzhak.
- At the end PID 4616 was re-checked (same start time) and closed.

## Screenshots

- 01-torah-card: Torah card, read book. Sentence "You have read this book. You are acquainted with Peshat and learned in Midrash." (the brief said "versed"; the game says "learned"). No reading rows. No Reward line at all on this card (the read core text shows nothing). Card fits the panel.
- 02-torah-sentence-hover: hover on the sentence lists Peshat/Remez/Midrash/Sod rows with pips. Looks fine.
- 03-nested-peshat-hover: nested track tooltip, reached with the middle-click lock. "Peshat - Analysis", description, "You have read this book this way." / "Open: your rite holds Peshat...", "You: Acquainted (1 of 5).", "Your rite's deepest: no one yet", "Chance of the next step: 17%", then three group lines You +23.6%, This book +12.0%, Going deeper -18.0%. Problems: "Your rite's deepest" and "Chance of the next step" are centred, not left-aligned. The groups are flat single lines with no indented terms beneath them. No Help group on this track.
- 04-study-button-tooltip: Study button tooltip. "Chance to master: 17%", "On your own, your preparation counts for at most 35%", You +23%, This book +12%, Going deeper -18%, "Hover a line to see what makes it up." Terms are not listed inline; they appear only in a nested hover per line.
- 05-study-button-you-breakdown: nested hover on "You" (middle-click lock on the Study button): Learning +18.7%, Rabbinic study tradition +2.8%, Your rite holds this reading +1.0%, Theologian +1.0%. Looks fine.
- 06-allDetails-peshat-tooltip: "All details" work page, Peshat row. Same content and the same centred lines as 03.
- 07-allDetails-sod-locked-tooltip: Sod before Esotericism. "Sod: Locked", "Rite: Minhag Ashkenaz", "Not open to you. Learn Sod from a teacher who knows it, from a commentary that teaches it, or by taking up Esotericism, yourself or through your rite." No book names. "You: not begun (0 of 5).", "Your rite's deepest: no one yet" (centred), and "You have gone as deep as this book goes." under a not-begun locked track, which reads wrongly.
- 08-unread-book-card: Seder Rav Amram, unread. "You have not studied this book." and "Reward:" with two icons. Card fits (shelf shrinks, scrollbar appears).
- 09-unread-sentence-hover: hover shows "Your mastery: Pesak Open". Looks fine.
- 10-reward-line-hover: "When you first read it: You gain [icon] 27. While you study, from now on: +5% (on your shelf unread: +2%) to each step of Homiletics, Aggadah and Devotion on every core text, with other books of its family, up to +15%." Looks fine.
- 11-study-partner-event: "A Study Partner" for Amram. Text names Yissachar, Yitzhak and Rav Shet; options Ask Yissachar / Yitzhak / Shet / Study alone. Looks fine.
- 12-study-partner-option-tooltip: first option tooltip: chance of mastering +10%, "Each course you finish together adds +1%, up to +5% more", Yissachar becomes your chavruta, 15 opinion both ways. Looks fine.
- 13-text-before-you-chavruta: "The Text Before You": "Yissachar, your chavruta, will read it with you." Looks fine.
- 14-pesak-method-option-tooltip: the option tooltip is a flat list (Chance to master 100%, You +75%, This book +32%, Study partner +10%, Held within the limits -17%, "Best help: none, you read alone", "Read this way with Yissachar."), not grouped. "Best help: none, you read alone" sits next to a Study partner line.
- 15-learning-window-chavruta: Learning window has "Chavruta: Yissachar (0 courses together)". The "Works mastered" and "Chavruta" lines sit flush against the left frame edge over the portrait, low contrast.
- 16-kread7-passage-will-not-open: kread.7. Names Yissachar; book name in italics; Yissachar has a portrait. Looks fine.
- 17-kread7-option1-tooltip: Learning Challenge 93% The Word Fits (insight, "Studying Torah Scheme gains 60 days of Progress"), 6% The Line Still Will Not Fit (12 Stress, 30 days). The scheme is called "Studying Torah" while the course was on Seder Rav Amram.
- 18-kread7-toast-and-way-of-reading: toast "The Word Fits" and the "A Way of Reading" event (the course finished). Looks fine.
- 19-kread13-peshat-word-found-nowhere-else: kread.13 on a Nevi'im Peshat course. Text looks fine. A tooltip captured at the bottom left reads "(BUG: missing localization 'not_is_target_in_variable_list_global' (or 'NOT_is_target_in_variable_list'))" over the second option "Follow the rendering of Targum Onkelos". Source: `events/kehillah_study_course_events.txt` line 520, option trigger of kehillah_study_course.0007 (`is_target_in_variable_list` with `show_as_unavailable`).
- 20-kread13-option1-check-tooltip: 93% The Word Is Clear (insight, 50 Learning Lifestyle Experience), 6% Three Meanings Still (12 Stress). Looks fine.
- 21-kread8-across-the-table: kread.8 with Yissachar (the chavruta then). Looks fine.
- 22-kread8-option1-check-tooltip: Learning Challenge against Yissachar, 83% / 17%. Looks fine.
- 23-kread9-fault-in-the-copy: kread.9. Looks fine.
- 24-kread9-option1-check-tooltip: 93% The Line Restored / 6% A Wrong Correction (12 Stress). Looks fine.
- 25-kread9-option2-borrow-tooltip: lose 10 gold, insight, 30 days of progress. Looks fine.
- 26-kread10-question-at-court: kread.10. "At Kaiser Heinrich's court, Princess Jutta saw you with Nevi'im and asked... whether it says anything about Catholics." Princess Jutta has a portrait (non-Jew, courtier of Kaiser Heinrich IV). Looks fine.
- 27-kread10-option1-tooltip: Jutta gains 10 opinion; Ashkenazim-Franconians cultural acceptance +2%. Looks fine.
- 29-kread19-partner-reoffer: kread.19 re-offers "A Study Partner" for Nevi'im with the three names. Looks fine.
- 30-kread15-sermon: kread.15 "A Sermon for Shabbat" on a Homiletic Nevi'im course; names Devorah (Market Steward) with portrait. Looks fine.
- 31-kread15-option1-tooltip: Diplomacy Challenge 48% / 52%. Looks fine.
- 32-berakhot-text-before-you: course start on Berakhot. "Yitzhak, your chavruta, will read it with you." Methods Iyyun, Pesak, Aggadah. Looks fine.
- 33-kread16-iyyun: kread.16 "Two Passages That Disagree" on an Iyyun course; Rav Shet (Dayyan and Shammash) with portrait; Berakhot name in italics. Looks fine.
- 34-kread16-option1-tooltip: 92% The Distinction Holds / 7% The Difficulty Stands (12 Stress, "Studying Torah Scheme gains 30 days"). Looks fine.
- 35-kread12-case-at-the-door: kread.12 on a Pesak Berakhot course; Yissachar with portrait. Looks fine.
- 36-kread12-option1-tooltip: 92% community accepts / 7% custom holds (spend, Yissachar loses 10 opinion). Looks fine.
- 37-berakhot-two-readings-sentence: Berakhot after two courses: "You have read this book. You are acquainted with Iyyun and acquainted with Pesak." The repeated "acquainted with" reads clumsily.
- 38-yetzirah-text-before-you: course start on Sefer Yetzirah; only Mysticism offered. Looks fine.
- 39-kread18-mysticism: kread.18 "The Fast before the Ascent". Looks fine.
- 40-kread18-option1-tooltip: "You gain [icon] 110", insight, "20% chance of: You gain the Trait Ill". Looks fine.
- 41-yetzirah-way-of-reading: "A Way of Reading": "...and I will live by Esotericism." The tenet name renders. Looks fine.
- 42-course-ends-friend-toast: "A Course of Study Continues" after Yetzirah, with the toast "Made a Friend - Studied together for years" (+100 opinion, Yitzhak). Looks fine.
- 43-yetzirah-read-card-with-reward: read card: "You have read it through Mysticism." with "Read [check] Reward:" icons. Looks fine.
- 44-yetzirah-reward-hover-after-read: reward hover after reading shows only "While you study: +5% (on your shelf unread: +2%) to each step of Sod on every core text, with other books of its family, up to +15%". The "on your shelf unread" wording is shown for a book that has been read.
- 45-torah-text-before-you-methods: Torah course start after Esotericism: methods Midrashic, Peshat, Esoteric Reading. Looks fine.
- 46-kread11-dream: kread.11 "A Dream over the Book" on a Torah Esoteric Reading course; two options. Looks fine.
- 47-kread11-option2-check-tooltip: gain 55 (icon), lose 10 stress. Looks fine.
- 48-ledger-sod-open-tooltip: Ledger work card, Sod row after Esotericism: "Open: you hold Esotericism, which favours Sod.", "You: not begun (0 of 5).", centred "Your rite's deepest" and "Chance of the next step: 36%", groups You +26.6%, This book +10.2%, Going deeper -10.0%, Help +10.0%. Same centring problem.
- 49-my-studies-chavruta-line: Learning window: "Chavruta: Yitzhak (3 courses together)". Same flush-left placement as 15.
- 50-partner-interaction-menu: Yitzhak's interaction menu, Personal "2 more..." expanded: "End Study Partnership", "Ask to Become His Student", "Seduce", "Send to the Yeshiva". Looks fine. "Ask to Study Together" on a non-partner was not looked at.
- 51-end-study-partnership-tooltip: "End Study Partnership - Stop studying with Yitzhak." Looks fine.

## kread.20 output

`KREAD .20 partner=ONCLICK:CHARACTER,48661 TOOLTIP:CHARACTER,48661 L Yissachar!!! courses=1 together=1 course_partner_bonus=11`

(read with ck3_logs from debug.log, fired after the Amram course with Yissachar finished, plus one more Nevi'im course.)

## Moments reached

kread.7, 8, 9, 10, 11, 12, 13, 15, 16, 18, 19, 20 fired and were screenshotted.

## Not reached

- kread.14 (Remez): fired on a Nevi'im Peshat course, nothing appeared. No course I could start offered Remez (Remez shows as closed on the Torah).
- kread.17 (Devotion): fired on several courses (Nevi'im Homiletic, Yetzirah, Torah Esoteric), nothing appeared. Devotion is a reading of Amram's family, but Amram is already mastered and its Study button then says "This work is new to you, foundational to your rite, or has another approach you can master", and the first Amram course only offered Pesak.
- kread.11 fired only on the Esoteric Torah course (after Esotericism was adopted); kread.12 fired only on the Pesak Berakhot course.

## error.log (since offset 910,111; about 30,900 new lines, mostly startup noise)

- 1x `Trigger Localization (dynamic): missing localization 'not_is_target_in_variable_list_global'` at `events/kehillah_study_course_events.txt` line 520 (kehillah_study_course.0007:option:trigger), with one `Script system error!` line. Logged when kread.13 was shown.
- 11x `gui/kehillah_learning_window.gui:577 - A (flow)container can't have an hbox/vbox as a direct child.`
- 5x `Unlocalized text` for `[GetPlayer.MakeScope.ScriptValue( Concatenate( 'kehillah_lib_chance_g1_' ... )|=+0]%` (g1, g2, g3, g4 and the "Subtract" mastery-chance expression) at `gui/kehillah_domicile_library.gui` lines 1472, 1509, 1546, 1583, 1621.
- Startup noise: "Variable ... is used but is never set" and "set but is never used", 18x per variable (3,600 lines for kehillah_study/kehillah_lib/kehillah_chavruta/kehillah_course/kehillah_book_reward names alone, e.g. `kehillah_study_choose_later`, `kehillah_lib_open_request`, `kehillah_lib_row_work_*`).
- 0 lines for `kehillah_chavruta` (other than that variable noise), `kehillah_lib_sum`, `kehillah_lib_step_bd`, `kehillah_book_reward`, `KehillahChavrutaLine`, `kehillah_course_guest`, `kread`, `kehillah_reading_why`, `kehillah_track`, "loc string" or "not found at".

## Problems, in short

1. Option 2 of kehillah_study_course.0007 shows a "(BUG: missing localization ...)" tooltip (events line 520).
2. Track tooltip: "Your rite's deepest" and "Chance of the next step" are centred; breakdown groups are single lines, with terms only in a nested hover. The same holds for the Study button tooltip.
3. Course-start option tooltips are a flat list, not the grouped breakdown.
4. "You have gone as deep as this book goes." on a locked, not-begun Sod track.
5. Read Torah card has no Reward line at all; "(on your shelf unread: ...)" wording shown for a read book.
6. Learning window "Chavruta:" and "Works mastered" lines sit flush against the left frame.
7. Sentence "acquainted with Iyyun and acquainted with Pesak" repeats; brief said "versed".
8. The scheme is named "Studying Torah" in tooltips on non-Torah courses.
9. A stale Study button tooltip right after a course starts reads "You cannot study this book now: You are not already reading this book".
10. 11x GUI container error at kehillah_learning_window.gui:577 and 5x unlocalized chance expressions in kehillah_domicile_library.gui.
