# Mastery depth: live-test checklist

**Status: Checklist, 2026-12-12. Not yet run.** For the build recorded in
[2026-12-12-mastery-depth-and-lineages.md](../spec/2026-12-12-mastery-depth-and-lineages.md)
("Build record"). Source-checked and xTiger-clean, so these are the things only the live game
can show. Bookmark `bm_1066_kehillah_worms`; Rashi is character 9000201.

## 0. Boot

- [ ] The game boots to the bookmark and starts. The generated values file roughly doubled
  (1.9 → 3.7 MB): note boot time and peak memory against the last boot.
- [ ] `error.log` has no new `kehillah_depth`, `kehillah_reading_*_depth`, `_teacher_`,
  `_guide_` or `_frontier` lines after start and after the first month.

## 1. Seeds and the frontier (console)

- [ ] `event kehillah_depth_debug.2`: Rashi shows Torah Midrash 2, Peshat 1, Nashim Iyyun 2;
  received Moed Iyyun 3 and Torah Midrash 3; both Isaacs listed as his rebbes with Moed Iyyun 3.
- [ ] The same line shows the Ashkenazi frontier: Torah Midrash 3, Peshat 1, Nashim Iyyun 3.
- [ ] `event kehillah_depth_debug.3` recomputes without errors and gives the same frontier.

## 2. The odds (play as Rashi, or any Rabbanite scholar)

- [ ] Open a course on the Torah. In "The Text Before You", each reading's tooltip shows
  "Depth: Acquainted → Versed" (Peshat) / "Versed → Learned" (Midrash), and Peshat also shows the
  past-the-frontier line.
- [ ] The chance breakdown shows the new named lines (Depth already held; Beyond the deepest of
  your rite; teacher or rebbe; a commentary by name; tools; What a former rebbe taught you) and
  no 12-09 "teacher versed in this work" bonus on a core text.
- [ ] `event kehillah_depth_debug.1` with the course open logs each aid line and the chance; the
  numbers match the breakdown.
- [ ] A non-core book (a commentary or code) still shows the old 12-09 lines and no depth.

## 3. A step, and Beyond Your Teachers

- [ ] `event kehillah_depth_debug.4` on Rashi: Peshat 1 → 2, the frontier moves to 2, pioneered = 2,
  and **Beyond Your Teachers** appears in a few days. Its text names the Torah and Peshat. Taking
  "set it down in writing" gives the commentary spark.
- [ ] Finish a real course that succeeds on a text already mastered: the result says the text
  opened further and names the new depth and reading; XP, Piety and Fulfillment are first-mastery
  sized, not reread sized.

## 4. Rebbe and talmid

- [ ] **Ask to Become His Talmid** shows on a learned Jew, with the acceptance reasons; after
  accepting he is your rebbe (character window relations).
- [ ] At his court (or his yeshiva), the course breakdown shows "Your rebbe" in place of the best
  teacher. A lazy or arrogant rebbe of low Learning gives a negative line.
- [ ] After a successful step under him: he gains teaching insight (`debug.1` on him) and the
  talmid gets a received tradition.
- [ ] Push a talmid past his rebbe's depth (`debug.4` on a talmid whose rebbe holds Torah Peshat
  1): **The Student Goes Further** fires on the rebbe; both options work, and a player talmid
  gets the toast.
- [ ] **Leave Your Rebbe** ends the relation; the rebbe's opinion drops; the received tradition
  stays (`debug.1`).

## 5. Library UI

- [ ] Library rows: Torah readings carry a depth digit (grey; green where you pioneered). Hover
  text adds your depth, your rite's deepest, and the pioneer line.
- [ ] A non-core book's reading names are unchanged (no digit, no extra tooltip).
- [ ] Book card and hover card: the **Aids** row appears on core texts only, reads as quality
  words, and does not push other rows out of line.
- [ ] After hovering cards and rows for a minute, `error.log` has no tooltip-only flood.

## 6. Authored commentaries

- [ ] A Rabbanite who is deeper in Midrash than Peshat on the Torah writes a Torah commentary: it
  carries Midrash (unless he pioneered Peshat). A reader who masters it then shows a
  "commentary written in your day" line on a Torah course.
