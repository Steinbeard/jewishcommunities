# Learning window redesign: live-test checklist

**Status: Built in source 2026-12-14, not live-tested.** xTiger is clean on every touched file:
1,060 errors (the baseline) and 0 reports in these files. The catalog generator gives
byte-identical output on a second run (1,779 files). Daniel approved the mock-up
[Kehillah Learning window redesign mock-up](https://claude.ai/artifact/2RV5YU3VWqZZEZMjV5uvLk):
"Yes, build it". It shows mastery the 2026-12-12 way
([spec section 8](../spec/2026-12-12-mastery-depth-and-lineages.md)).

## What was built

**The window** (`gui/kehillah_learning_window.gui`) has four tabs and keeps the Ledger button.

- **Books** (replaces "Mastered"):
  - **Core texts** come first, each on a dark plate with one row per reading. A row shows the
    family mark, the name and five pips.
    - Cream: reached.
    - Gold: reached first in the rite.
    - Ring: known in the rite, not yet reached.
    - Dashed: reached only in another rite of the faith.
    - Dotted: reached by no one of the faith.
  - A small gold triangle sits under the pip of the rite's deepest. The depth word follows.
  - **Other books** follow on the parchment, with a seal for the reading each taught.
  - Both lists number the books in the order learned. A click opens the book in the Ledger.
- **Readings:** one block per reading held, grouped by family. Each shows the deepest depth
  reached, then every book it is held on. Readings not begun are listed at the foot.
- **Teachers:**
  - the current teacher and former teachers, each with the traditions received from him;
  - traditions whose teacher was not recorded;
  - students, current and former, and the steps students took under this teacher;
  - the school and its living members.
- **Sparks:** unchanged.

**How it works**
- One shared row type, `kehillah_learning_track`, draws every reading. Its item is a slot
  flag, `flag:<work>_<n>`, so it reads the library's per-slot values
  (`kehillah_lib_reading_view/slot/faith_<work>_<n>`) on the character shown.
- Opening the window or picking a tab runs `kehillah_learning_build_effect`. It fills lists and
  values on the player (`common/scripted_effects/kehillah_learning_effects.txt`). The GUI reads
  no variable that might be unset.
- `scripts/kehillah_learning_window.py` is called from `write_methods` and writes:
  - `kehillah_learning_generated_effects.txt`;
  - `kehillah_learning_generated_values.txt`;
  - `kehillah_learning_generated_l_english.yml`.
- The hover wording is neutral ("Depth", "The rite's deepest"), so another character's
  Learning reads correctly. It contains no numbers.

**New records**, in `kehillah_depth_step_effect` (`kehillah_reading_depth_effects.txt`):
- `kehillah_received_from_<w>_<m>` on the student: who taught the tradition.
- `kehillah_students_taught` (list) and `kehillah_steps_taught` on the teacher.
- `kehillah_depth_pioneer_<w>_<m>`: one decimal digit for each depth he was first in his rite to
  reach. This drives the gold pips. Older saves fall back on `kehillah_depth_first_<w>_<m>`.
- In the 1066 seed:
  - Rashi's Talmud traditions come from Isaac ben Judah, and the Torah's Midrash from Isaac
    ha-Levi.
  - This split is an assumption, approved with the mock-up.

**Departures from the mock-up**
- The mock-up showed a step count for each student. Nothing records steps per student, so the
  tab shows one total for the teacher: "Steps taken by students under this teacher".
- The mock-up also had a line "Before that: of the school of X". It was dropped: a scholar's
  old school is overwritten when he founds his own.

**Also new:**
- `scripts/kehillah_learning_ui_assets.py`, run by hand. It writes the triangle,
  `kehillah_learning_frontier_mark.dds`, because the game font may lack ▲.
- `localization/english/kehillah_learning_window_l_english.yml`.

## Before testing

- **Restart CK3.** The window adds new GUI types and a new texture.
- **Start a new game** from `bm_1066_kehillah_worms`. The seed that records who taught Rashi
  runs at game start. In an older save his traditions show under "Received from a teacher not
  recorded", which is also worth seeing once.
- Note the `kehillah`-tagged baseline in `error.log`.
- **Boot memory.** The new GUI file is about 80 KB and the generated files about 270 KB. Check
  that boot memory and boot time are not visibly higher than before.

## Checklist

1. **Books, Rashi in 1066.** Open his character (Troyes) and click the round Learning button.
   - The heading "Core texts" shows, with two plates: The Torah and Talmud Bavli: Nashim.
   - **Torah:**
     - Midrash shows two cream pips, a ring on pip 3, the triangle under pip 3, and "Versed".
     - Peshat shows one cream pip, the triangle under pip 1, and "Acquainted".
     - Homiletics shows empty pips and no word.
     - Sod shows as your rite has it: open with empty pips, or dimmed with "Closed".
   - **Nashim:** Iyyun shows two cream pips, a ring on 3 and the triangle under 3. Pesak and
     Aggadah are not begun.
   - There is no "Other books" heading (he has no non-core book). The counts read "Works
     mastered: 2", "Readings held: 3" and "Sparks: … / 3".
2. **Hovers on Books.**
   - **The Torah's Midrash row:**
     - the name, family and gist;
     - "Depth: Versed", "The rite's deepest: Learned" and "Received from a teacher: Learned";
     - "A teacher or commentary that reaches Learned would help".
   - **The Peshat row:** "No one in the rite has gone further…".
   - **Each pip** gives its depth name and one line. A dashed pip also names the other rite.
   - Nothing says "you", and no numbers appear in the prose.
3. **Click a row.** Click a plate's title, or any reading row. The Ledger of Sefarim opens on
   that book.
4. **Readings tab.**
   - **Analysis:** Peshat (The Torah, Acquainted) and Iyyun (Talmud Bavli: Nashim, Versed).
   - **Exposition:** Midrash (The Torah, Versed).
   - Each block shows "Deepest" with the right word.
   - Law, Preaching and Esoteric are hidden. "Not yet begun:" lists the other eight readings.
   - Clicking a book row opens the Ledger.
5. **Teachers tab, Rashi.**
   - **Isaac ha-Levi:** "Teacher", with his location and portrait. Under him: Midrash · The
     Torah · Learned.
   - **Isaac ben Judah:** "Former teacher". Under him: Iyyun on Moed, Nashim and Nezikin, each
     Learned. He may show as plain "Isaac", a known issue noted in the teachers doc.
   - Students: "No students yet."
   - School: whichever applies.
   - Clicking a name opens that character.
6. **Teachers tab, Isaac ha-Levi.** Open his Learning.
   - **Students:** Rashi, "Student", with the steps line at 0.
   - **School:** "Founder of a school…", with a member count of at least 1.
   - His own Books tab shows his Iyyun 3 and Midrash 3 at the rite's deepest. The triangle sits
     under pip 3, and no pip is gold, since his depths are seeds.
7. **Pioneer.** As a player who has Torah Peshat at the rite's deepest:
   - Fire `event kehillah_depth_debug.4` (one real step of Peshat on the Torah).
   - Accept "Beyond Your Teachers" if it fires, then reopen your Learning.
   - The new pip is gold, "first in the rite" shows beside the row, and the triangle moves under
     it.
   - In Readings, Peshat's "Deepest" shows the new word.
8. **Students' records.** As a teacher, have a student step deeper under you, or use the
   yeshiva. Reopen the window:
   - the student is listed;
   - the steps line counts the step;
   - the student's own Teachers tab shows the tradition under your name.
9. **Another character, then back.** Open Rashi's Learning, then your own, then his wife's.
   Every tab follows the character shown, with no names or counts left over from the last one.
   Characters with no learning show the empty Books text.
10. **Other books.** Open the Learning of a scholar who has mastered non-core books, such as
    Targum Onkelos.
    - Each book's line shows its seal: the family mark and the reading name.
    - "at <place>" shows when the book was learned away from home.
    - A two-reading book with both mastered shows two seals.
11. **Sparks and the Ledger.** The Sparks tab is as before. The Ledger button opens the Ledger.
12. **error.log.** After all the above, including hovering every kind of pip, there are no new
    lines mentioning `kehillah_learn`, `kehillah_learning`, `kehillah_received_from` or
    `kehillah_ffront_rite`. A dashed pip's hover reads the faith's rite variable, as the library
    card does.
13. **Speed.** Opening the window and switching tabs feels instant. Each opening scans every
    living character once to count school members.

## Not verified in source

- That `GetList` of a list never filled is quietly empty. The window relies on it before the
  first build and for works without readings. The library window relies on it the same way.
- `ObjectsEqual( ….Char.Self, Character.Self )` matching a teacher across two data contexts.
- How tall `portrait_head_small` makes each teacher row. It may need a smaller portrait.
