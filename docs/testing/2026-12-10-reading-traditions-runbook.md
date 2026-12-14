# Runbook: reading traditions, live test

**Status: Ready to run, 2026-12-10. Not yet run.** This runbook covers the full prototype in [the reading traditions spec](../spec/2026-12-10-reading-traditions.md). Record the results in a dated playtest log, following the usual convention.

## Before you start

- Launch CK3 with `-debug_mode` and the mod. Start the **1066 Worms** bookmark and play `d_kehillah_worms`.
- Save at once as `reading-runbook` and reload it between sections. The debug helpers (`.6` to `.9`) change the save.
- Note where `error.log` ends, and search for `kehillah_reading` / `kehillah_mastery_methods` after each section.
- Read `debug.log` for the `debug_log` lines. Both logs are in `Documents\Paradox Interactive\Crusader Kings III\logs\`.
- Console: `` ` ``. Every `event …` below runs on your character.

## 1. Rite states at game start (2 min)

1. `event kehillah_mastery_methods_debug.2`
2. In `debug.log`, find the lines for the Ashkenaz rite and compare:
   - Midrashic Reading and Homiletical Reading are Recognized or Normative.
   - Iyyun and Pesak are Recognized or higher, because the Talmuds are Foundational.
   - **Peshat is Emerging** (Rashi's Torah commentary is dated 1100).
   - Esoteric Reading and Mysticism are no higher than Emerging, unless the rite has Esotericism.
3. If the log has Karaite rites, they show Midrash, Aggadah and Iyyun at Emerging or lower.
4. **Pass:** states match the above, and `error.log` stays clean. Copy the score lines into the log. They are the baseline for tuning.

## 2. Library display (5 min)

1. Open the Library and hover the **Torah** in the ark.
   - The "Readings" row shows **family icons**, not words: teal triangle (Midrash), gold circle (Homiletics), and the others your rite recognizes.
   - Outlined icons mean open, filled ones mastered. The row ends in a fraction such as `0/3`.
2. Hover each icon. Its tooltip has three lines: the reading and its status, the family's description, and a grey hint.
3. Click a book to open the wide detail panel. It shows the icons followed by the coloured names.
4. Hover the **new toolbar button** (a blue diamond) next to Studies and the Ledger.
   - It shows "Readings of your rite" and eleven lines, each with a state, matching section 1.
   - There are no rising or falling labels yet, because no year has passed.
5. **Pass:** icons render (no blank boxes), the tooltips have real text, and `error.log` stays clean. If the tooltips flood `error.log`, note which row did it.

## 3. Core texts: ceilings and the peer chavruta (10 min)

1. Open **Learn Torah** and pick **Bavli Nezikin** (or another tractate) at home, not on a Yeshiva Visit.
2. In "The Text Before You", hover each reading option. Check:
   - the chance;
   - the best help line: teacher, mastered guide, guide on the shelf, or none;
   - the background fit and "suggested" lines.
3. Choose **Iyyun**. Open the scheme's odds breakdown.
   - The preparation ceiling is 15, or 30 with Genius.
   - If Rashi on the Talmud is on your shelf, it is 40.
4. If you have a study partner, the event text names them. There is **no separate partner option**, and the ceiling does not change because of them.
5. The scheme title in the bottom bar ends in ` · Iyyun`.
6. **Pass:** the ceilings match these numbers, and the partner gives only the flat bonus.

## 4. The visiting sage (5 min)

1. With the Bavli course from section 3 still open (no teacher), run `event kehillah_mastery_methods_debug.5`.
2. Expected: "A Sage Passes Through" opens, with a scholar who has mastered that tractate. The Mainz and Worms masters are seeded from history at game start.
   - If it logs *"no living master of this reading on this work"*, nobody in 1066 holds Iyyun on that tractate. Try Moed or Nashim, then record which tractates had masters.
3. Accept. The odds breakdown now shows the **teacher ceiling** (68–85), and the help line reads teacher.
4. Hover the accept option first: its tooltip names the sage.
5. **Pass:** the event fires, the portraits and names render, and the ceiling rises.

## 5. The pioneer path (10 min)

1. Reload. Run `event kehillah_mastery_methods_debug.7`, which makes you know Peshat.
2. Learn Torah, then **the Torah**. "The Text Before You" now offers **Peshat**, even though Ashkenaz holds it only as Emerging. Choose it.
3. `event kehillah_mastery_methods_debug.6` records the course as mastered.
4. Wait about 3 days. **"The First of Its Kind"** opens and names Peshat. Hover the accept option: its tooltip names Peshat, not a blank.
5. Accept. A new writing spark toast appears (Torah commentary). Check the Learning window's spark card.
6. `event kehillah_mastery_methods_debug.9` writes a Torah commentary at once.
   - Hover the new book in the Library: its Readings row shows one **filled blue diamond (Peshat)**.
7. `event kehillah_mastery_methods_debug.3` forces the yearly update.
   - Ashkenaz's Peshat score has risen (`.2`).
   - The toolbar panel shows Peshat **rising**.
   - If Peshat crosses into Recognized, a toast says Peshat gains ground in your rite.
8. Reload and repeat step 6 without the pioneer. The commentary now carries Peshat if you know it, otherwise Midrash. Check its icon.
9. **Pass:** each event fires once, its text has no blanks, and the book carries the right reading.

## 6. Second readings (5 min)

1. Reload. Hover **Genesis Rabbah** or **the Mishnah**, whichever your library holds. It shows one icon.
2. `event kehillah_mastery_methods_debug.8` raises both to Esteemed.
3. Hover again. A second icon appears: gold circle (Homiletics) for Genesis Rabbah, or red square (Pesak) for the Mishnah. The fraction reads `0/2`.
4. Learn Torah on that book. "The Text Before You" now offers the choice of the two readings.
5. If you mastered the book earlier, the reread is offered only while the second reading is unmastered.
6. **Pass:** the second icon and the choice appear only after `.8`.

## 7. Shelf ribbons (2 min)

1. After section 5 (Torah mastered as Peshat), look at the ark and the shelf. The Torah's spine hangs a **blue ribbon**.
2. A book mastered before this build (a single green ribbon) shows a coloured ribbon if it has a reading, or keeps the green one if it has none.
3. **Pass:** ribbons sit on top of the spine, and narrow spines do not hide them.

## 8. A natural year (optional, 10 min at speed 5)

1. Reload, unpause, and run past 1 January.
2. Expect no `error.log` lines from `kehillah_reading_update_*`. Toasts appear only if a state changed.
3. The rite panel now shows rising and falling labels.

## What to report back

For each section, record pass or fail, a downscaled screenshot of anything that renders wrong, the `debug.log` lines from `.2` for sections 1 and 5, and any new `error.log` lines.

## Known prototype gaps (not bugs)

- No dim "?" for readings reachable through a known book.
- The icon tooltip's help line is a fixed hint, not the best help actually in reach.
- The option tooltips do not yet name the study path in use.

## 9. The debug window (added 2026-12-11)

`event kehillah_reading_debug.1` opens a window for your own rite. It lists every reading with:
- its state and trend;
- its score at the last 1 January reckoning;
- the score's parts now: classic books, books written in play, and your rite's scholars who mastered it.

Doctrine caps are marked. The window's options:
- one per family, which opens every extant book behind that family's readings, with its standing in your rite and the points it adds;
- **Reckon again now**, which runs the 1 January pass at once (with toasts);
- **Back** and **Close**.

The events are generated into `events/kehillah_reading_debug_generated_events.txt` by `scripts/kehillah_reading_traditions.py` (`write_debug_window`). A new event file loads only on a full restart.
