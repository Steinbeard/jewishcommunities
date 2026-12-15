# Library UI fixes (Phases 1 and 2): live-test checklist

**Status: Checklist, 2026-12-12; Phase 2 sections 11–19 added 2026-12-13. Not yet run.** For Phase 1 of
[the library UI fix brief](../iteration/2026-12-12-library-ui-fix-brief.md). Item numbers refer to
[the review notes](../iteration/2026-12-12-library-ui-review.md). All changes are source-checked
and xTiger-clean (0 new reports against the 1,060-error baseline). Only the live game can show
these. Bookmark `bm_1066_kehillah_worms`; play Rashi (character 9000201) in Troyes, as in the
review's screenshots. Phase 2 follows the approved
[redesign mock-up](https://claude.ai/artifact/5w118nNhNstMcTjdgVNNxD): compare each screen with
its artboard.

**The GUI files changed, so restart the game; a hot reload is not enough.** Phase 2 adds
generated output: 1,170 script values (about 390 KB, in
`kehillah_mastery_methods_generated_values.txt`) and about 90 KB of generated loc. The GUI files
are smaller overall, since the library file lost 28 KB and the Ledger gained 8 KB. See section 11
for the boot-memory check.

## 0. Boot and baseline

- [ ] Note the `kehillah`-tagged line count in `error.log` after the bookmark loads, before
  opening anything. Every later check compares against it.

## 1. The library's top bar (items 1, 23)

- [ ] Open the Library tab of the Jewish Quarter. The bar shows **My Studies** and **Ledger**
  side by side at the left, and **Acquire Books** at the right. All three are frameless and light
  up on hover.
- [ ] Acquire Books sits clear of the bar's right edge, and the bar's gold border shows past it.
- [ ] With foundational works missing (Troyes: 2), a small red badge with the number sits on the
  top right of Acquire Books' coin icon. The label no longer says "· 2 missing". The hover still
  lists the missing works.
- [ ] Ledger opens the Ledger of Sefarim. My Studies opens My Studies.
- [ ] With a book contract pending, the right-hand button reads Book Contract and opens the
  contract review.

## 2. My Studies (item 23)

- [ ] A **Ledger** button sits at the right end of the Mastered Works / Sparks tab row. It opens
  the Ledger with no work selected.

## 3. The selection glow (item 2)

- [ ] On first opening, no book on the Parshanut shelf glows. The Torah ark has its green
  ribbon on top (mastered) and **no green frame**.
- [ ] Click Ketuvim: a soft warm glow appears around Ketuvim's spine only, and its panel opens
  below. Click the Torah: the glow moves to the ark and leaves Ketuvim.
- [ ] The glow has no hard edge and nothing clips it visibly at the top of the ark. If it does,
  note it; the glow is 10 px out from the art.
- [ ] Same on the Talmudics case (a Bavli volume, a Yerushalmi volume) and an ordinary shelf
  spine.
- [ ] Mastered books still show their ribbons (one per reading) with no halo.

## 4. The selected-book panel (items 10, 12, 14, 18)

- [ ] Select the Torah. **Readings** has its own line under the two columns, with the readings on
  the next line: "✓ Midrash 2 ✓ Peshat 1 Homiletics Sod". The digits match the hover card. Nothing
  runs into the right column.
- [ ] Hover each reading: the tooltip ends with your depth, as on the hover card.
- [ ] An **Aids** row follows on a core text (Torah, a Bavli volume), and not on a non-core book.
- [ ] The panel's buttons (Study this book, Donate a copy) still fit, and Recorded living masters
  and Held in Other Libraries still appear below. The panel is two lines taller.

## 5. All details (items 10, 12, 19)

- [ ] Click **All details** on the Torah: same Readings (two lines) and Aids rows as the panel.
- [ ] **Argues for** is gone on the Torah and on Bavli Nashim, which argue for nothing. It still
  shows on a work that argues for something, such as a Karaite work or a philosophy book.

## 6. Aids wording (items 7, 14)

- [ ] The Aids row reads "No teacher · No commentary · No tools": each part is capitalised. With a
  teacher it reads, for example, "Good teacher · Fair commentary · Some tools".

## 7. Ravina (item 21)

- [ ] Hover a Bavli volume: the author reads **Ravina**, not "Gaon Ravina". Click the name: his
  character window shows no title.
- [ ] Startup `error.log` has no new lines for `d_kehillah_sura` or 9000406.
- [ ] Note: the v48 live test expected "Ravina as Gaon of Sura". That expectation is withdrawn
  (see the review doc, item 21).

## 8. Debug controls (item 22)

- [ ] In a game launched **without** `-debug_mode`, the domicile map has no Refresh Data / Jewish
  Quarter / Default controls. They are vanilla's debug controls, `visible = "[InDebugMode]"`.
  Nothing was changed.

## 9. The Ledger (items 31, 32)

- [ ] Select the Torah in the Ledger, then hover Nevi'im in the list. The hover card opens below
  the row, over the list, and the card on the right stays visible.
- [ ] Hover a row near the bottom of the list: the card flips or shifts to stay on screen, and
  still does not cover the right-hand card. If it does, note where it went.
- [ ] Standing tab: scroll the "Other rites" list to its end. The last rite (Karaism) is fully
  visible above the window's foot.

## 10. Tooltip flood check (after all of the above)

- [ ] `error.log` has no new lines beyond the baseline from step 0, especially none naming
  `kehillah_lib_reading_dtag_`, `_dtt_`, `kehillah_lib_aids_code_`, `kehillah_lib_picked_work`,
  `KEHILLAH_LIB_BTN_MISSING` or `kehillah_library_menu.gui`. These rows are evaluated each frame
  while hovered, so an error here repeats hundreds of times.

## 11. Boot memory (Phase 2)

- [ ] Note CK3's peak memory while loading to the bookmark (Task Manager, Memory column).
  Compare it with the last boot before this work. A rise of more than about 1 GB means the new
  script values cost more than expected. Note the figure either way.

## 12. The one book card, in two columns (items 9, 17, 18, 20)

The card was redone after Daniel's first look on 2026-12-13.

- [ ] Hover the Torah on the shelf. The card is two columns, about 448 wide:
  - the title;
  - the genre with "· core text", and the standing at the right of that line in its colour;
  - on the left, Author, Written, Place and Language;
  - on the right, "Readings" and one row per reading.
  - There is no Your study row, no Aids row, no pips legend and no spark line.
- [ ] Select the Torah. The panel under the shelf shows the same two columns, with All details and
  the close button in the title row and Condition at the foot of the left column. The whole
  panel, including Study this book, ends above the window's foot. Check with a Bavli volume too.
  If it still runs off, note by how much.
- [ ] Hover Condition: the years left are in its tooltip.
- [ ] Hover **Study this book**: the spark line ("May spark …", or on a core text "A step deeper
  may spark …") is under the intro, above the odds.
- [ ] All details shows the same card, with its Back buttons, and nothing overlaps.
- [ ] The hover cards in the Beit Midrash scheme widget, the Learning window and the scholarship
  hub (six hovers) still render, each with its own standing and owner line.
- [ ] Ledger: the right pane's card fits its pane, with Watch and close in the title row. The row
  hover card is the same card, with the shown rite's standing.

## 13. Readings (items 6–8, 10, 13)

- [ ] On the Torah, each reading row has:
  - a small shape in its family colour;
  - the name;
  - a five-pip track;
  - a depth word, only once begun (Acquainted, Versed …).
- [ ] A reading not yet begun has no word. A closed one has a lock and is dimmed. Another rite's
  depth is a grey italic word, with no ", another rite".
- [ ] **Pips by who has reached each level** (2026-12-13, replacing the ▲ marker). In a game
  already running, first run `effect = { kehillah_depth_update_frontiers_effect = yes }` in the
  console. It builds the faith-wide deepest points that a new game builds at its start and then
  each year. Each pip is one of:
  - cream, filled: you have reached it;
  - gold, filled: you reached it past your rite's deepest;
  - plain ring: known in your rite;
  - dashed blue ring: reached only in another rite of your faith;
  - faint dotted gold ring: reached by no one of your faith.
  A closed reading's pips are dimmed.
- [ ] Hover each pip. Its hover names the level and says which of the five it is. A dashed pip
  names the rite that reached it ("Reached in another rite of your faith: …"). No `error.log`
  lines for `kehillah_ffront_rite_` or `Rite` on hover.
- [ ] On a non-core book, the readings show marks, names and state words (Open, Mastered,
  Closed) with no pips.

## 14. A reading's hover: aids and rebbes (items 13, 14)

- [ ] Hover a reading on the Torah. Top to bottom:
  - name · family;
  - one line on the reading;
  - "You", "Your rite's deepest", and "Received from your rebbe" when you have it;
  - one "Would help" line;
  - "Aids for a step deeper: No teacher · No commentary · …";
  - one row per living rebbe, with his name, his depth (in the panel, All details and the
    Ledger) and "· here" or "· at [place], not here".
- [ ] This hover works inside the shelf's hover card, which is itself a tooltip. Nested tooltip
  widgets are not verified. If it does not open there, note it. It must open in the panel and
  All details.
- [ ] On a non-core book, the reading hover has no Aids line and no rebbes.

## 15. Living masters and other libraries (items 15, 16)

- [ ] Recorded living masters on the Torah: one row each, with name, location, deepest reading
  and depth, deepest first. Your rebbe, your school and you are tagged. A click opens the
  character.
- [ ] No green +N badges in Living masters or in Held in Other Libraries.

## 16. The Ledger's filter bar (item 24)

- [ ] One bar: "Group by:" with Standing (click: "Standing, sets"), "Show only:" with the three
  genres, the copy filter (Any copy / Held / Missing / Sought), Watched, Disputed, Moved lately
  (with its count) and Studied, and "Sort:" at the right. No chip row underneath.
- [ ] Each toggle still filters as before. Studied shows only works you have mastered or begun in
  depth.
- [ ] The bar fits the window's width at 1920 and 2560. Note any clipping.

## 17. Bands and colours (items 25, 26)

- [ ] The bands read Canon, Accepted, Obscure · newly written, Obscure · from afar, Obscure ·
  neglected, Contested and Rejected. Each still shows its count and folds on a click.
- [ ] Standing colours rise: red for Anathema through Rejected, rust for Contested, grey for
  Obscure, cream to pale gold for the accepted ranks, deep gold for Foundational and Prophetic,
  and white for Divine. The same colours appear on the cards and the shelf panel.

## 18. Ledger rows and card (items 27–30)

- [ ] Columns: Title, Written, Standing (with + or − when it moved), Your study, Your copy. No
  star and no ribbon icons in the row.
- [ ] Your study: the Torah shows its reading marks with depth digits, gold past the rite's
  deepest. A mastered non-core book shows its marks.
- [ ] Your copy: Held (or Worn, Fragile), Sought or Missing as text. Seek appears only when
  missing and not sought; it opens the acquire flow, and its hover says why when disabled.
- [ ] Select a work: the right pane is the shared card with Watch (or Watching) and close in its
  header, then the Standing / Why / Connections tabs. Watch toggles and the Watched filter
  follows it.

## 19. Tooltip flood check (Phase 2, after all of the above)

- [ ] **The kallah-master flood is gone.** The 2026-12-13 session logged about 48,000 lines of
  "Failed to fetch variable for 'kehillah_kallah_master'", from the `_teacher_ceiling` and
  `_teacher_other` values. Expect none now.
- [ ] `error.log` has no new lines beyond the baseline from step 0. Look especially for:
  - `GetGlobalVariable` or `kehillah_wk_` (the card's datacontext);
  - `kehillah_lib_reading_view_`, `kehillah_lib_best_code_`, `kehillah_reading_tip`,
    `kehillah_reading_word_` or `kehillah_study_deepest_`;
  - `kehillah_lib_my_rebbes`, `kehillah_lib_is_my_rebbe` or `kehillah_lib_rebbe_is_here`;
  - `kehillah_card_spark`;
  - `Title` in the hovered card's owner line.
- [ ] If the card is blank anywhere, the global variable was not set: check that
  `kehillah_lib_card_flags_1` is set (console: `effect = { kehillah_lib_card_flags_effect = yes }`
  sets it). It is set when the library is first laid out and when the Ledger opens.

## 20. After Daniel's look at the pips (2026-12-13, evening)

Restart, since a new texture and a new type shape were added. In a running game, first run
`effect = { kehillah_depth_update_frontiers_effect = yes }` once.

- [ ] **Shelf fits.** With a book picked, the Torah and Talmud Bavli: Nashim panels leave both
  shelves of their tab whole, with no scrollbar. If one is still cut, note by how many pixels.
- [ ] **No Readings label.** The card has no "Readings" label. Hovering the genre line (for
  example "Talmudics · core text") shows your rite's readings.
- [ ] **Condition icon.** On a copy that wears, a small book icon sits right after the title:
  green for Sound, amber for Worn, red for Fragile. Its hover gives the word, the meaning and the
  years left. There is no Condition row.
- [ ] **Language colour.** The language is green when you know it and red when you don't. There
  is no "· you know it" text. Its hover says one of:
  - your mother tongue;
  - you learned it;
  - a liturgical tongue you aren't fluent in (as Rashi, Hebrew should read red with this hover);
  - you don't know it.
- [ ] **Frontier floor.** Rashi's Nashim Iyyun 1 shows cream, not gold, and its hover says
  "You have reached it", not "deeper than anyone of your rite". A held reading's first pip, and a
  central reading's first two, show a plain ring or better.
- [ ] `error.log` has no new lines for `kehillah_lib_tongue_`, `kehillah_book_condition` or
  `KEHILLAH_CARD_CONDITION_HEAD`.

## 21. The Study tooltip in four groups, and the standing hover (2026-12-13, late)

Restart.

**The Study button's hover** (on the shelf panel and in All details):
- [ ] At most one intro line, the spark line, then "Chance to master". The rules on where you may
  study show only when the button is disabled.
- [ ] Up to four rows with subtotals: You, The book, Where you stand, Help. A group that comes to
  zero is hidden.
- [ ] Hovering a row lists its terms, for example Learning and Theologian under You, and Depth
  already held and Beyond the deepest of your rite under Where you stand. **First thing to check:
  does a hover open from inside this tooltip?** If it doesn't, tell me; the fallback is to list
  each group's terms under its row.
- [ ] The subtotals add up to the chance. A "Held within the limits" row shows the difference only
  when the chance hits its cap or its floor (a guided study, for example).
- [ ] The rolled chance hasn't changed: the four groups are the old terms, moved and not altered
  (a check in `scripts/kehillah_chance_groups.py` proves every term comes out exactly once).
  Compare one book against your earlier screenshot: Nashim was 19% before.
- [ ] The preparation-ceiling line reads "On your own, your preparation counts for at most N%"
  (or "with a commentary", or "with a teacher").
- [ ] Elsewhere (the Learn Torah decision, the study scheme, the scholarship hub) the chance
  breakdown now lists the four group lines instead of every term. Check that this reads well.

**The standing hover on the card** (for example, "Foundational"):
- [ ] The title is the tier, with what it means.
- [ ] For canon, "Fixed by doctrine".
- [ ] For an earned tier:
  - libraries holding it and scholars who mastered it;
  - one line saying whether it is rising, holding, falling, ready but held back (the gate is
    named), or at its tenet ceiling;
  - whether it was read or cited lately, or neglected.
- [ ] "Next up" and "Next down" name the neighbouring tiers and what moves a book there.
- [ ] "Hover here for the whole scale" opens the old full ladder.
- [ ] No `error.log` lines for `kehillah_lib_canon_state_` or `kehillah_lib_chance_g`, or for
  missing `KEHILLAH_CANON_` or `KEHILLAH_CHANCE_` loc.

## 22. Teacher and Student (2026-12-13)

- [ ] No player-facing text says "rebbe" or "talmid". Check:
  - the character window's relations;
  - "Ask to Become His Student" and "Leave Your Teacher";
  - the Study tooltip's Help lines;
  - reading and pip hovers ("A teacher of your rite who reached it can teach it").

  "Talmid Hakham" and the yeshiva event "One of the Talmidim" stay.
- [ ] Rashi's card shows "Isaac ha-Levi". Isaac ben Judah still shows as "Isaac", because he has
  no father in history; see `docs/iteration/2026-12-13-teachers-and-students.md`. Each row says
  where he is.

## 23. One teacher at a time, in person (2026-12-13)

Saves from before this change: run the console line below once, or wait for the next step of
depth. The line keeps one teacher for every character who has two.
```
effect = { every_living_character = { limit = { any_relation = { type = kehillah_rebbe count >= 2 } } kehillah_depth_keep_one_teacher_effect = yes } }
```
- [ ] Rashi has one teacher, Isaac ha-Levi. His reading hovers still show "Received from a
  teacher" in Iyyun.
- [ ] "Ask to Become His Student":
  - [ ] It is disabled for a scholar far away. The reason reads "You must be with …".
  - [ ] It is enabled at his court, at his yeshiva, or on a Yeshiva Visit to him.
- [ ] With a teacher already, the interaction's effects show:
  - "Your current teacher becomes a former teacher";
  - the old teacher's opinion penalty.

  After accepting, the character window lists only the new teacher.
- [ ] Enrolling at a yeshiva makes its head your teacher and replaces the old one.
- [ ] Leave Your Teacher still works.
- [ ] `error.log` has no new lines about `kehillah_depth_bind_teacher_effect`,
  `ordered_relation` or `kehillah_depth_talmid_in_person_trigger`.

## 24. Your mastery heading, Canon doctrine, tier hovers (2026-12-13)

Restart the game; a new game is needed for the doctrine to appear in the faith window.
- [ ] The card shows **Your mastery** over the readings. Its hover says these are your progress,
  not the book's qualities.
- [ ] The Torah's panel still fits under the shelf. A book with four readings grows by one line.
- [ ] Faith window, Minhag Ashkenaz (new game): the **Canon** group shows **Babylonian Canon**.
  - [ ] Minhag Yerushalmi shows **Canon of the Land of Israel**.
  - [ ] Karaites show **Scripture Alone**, Samaritans **Samaritan Canon**, Beta Israel **Orit Canon**.
  - [ ] The faith editor offers the Canon group when reforming a Jewish faith.
- [ ] Merkabah (play or view a Merkabah character, new game):
  - [ ] The faith window shows **Hekhalot Canon**.
  - [ ] Sefer Yetzirah and Hekhalot Rabbati read **Foundational**. The hover says "Merkabah's Hekhalot Canon doctrine holds this book as canon".
  - [ ] Both books show depth pips.
  - [ ] For an Ashkenazi viewer, both are still earned books.
- [ ] Hover the Torah's "Divine": "**Minhag Ashkenaz**'s **Babylonian Canon** doctrine holds
  this book as canon…". No "Fixed by doctrine" line.
- [ ] A Yerushalmi tractate, viewed as Ashkenazi: the line says the doctrine does not count it in
  the canon, and the hover then shows its earned-tier reckoning.
- [ ] An earned book (e.g. a commentary):
  - [ ] "Next up: Esteemed (hover)" and "Next down: …" show only the tier names.
  - [ ] Hovering each one shows that tier's name, its meaning and "A book rises here…" or
    "A book falls here…".
  - [ ] The "whole scale" line is gone.
- [ ] `error.log`: nothing new about `GetRite`, `kehillah_lib_canon_doctrine`, `kehillah_canon`
  or `KEHILLAH_CANON_BY`.
- [ ] (2026-12-14) The faith window shows the Canon group and its doctrine with a **book** icon, not the chalice.
- [ ] Each doctrine's tooltip lists its books by tier.
  - [ ] Hovering "The Torah" opens the Torah's book hover. Hovering "Divine" opens the Divine tier hover.
  - [ ] Hovering "Babylonian Talmud" lists its six orders, each linked.
  - [ ] These nested hovers open (lock the tooltip first if needed).
- [ ] (2026-12-14) Each Canon doctrine's tooltip shows one line per tier ("Divine: The Torah", and so on), listing only canon books.
- [ ] In a new game, the faith window's group is "Rabbinic Canon".
  - [ ] It offers only Canon of the Chariot, Babylonian Canon and Canon of the Land of Israel.
  - [ ] Karaism, Samaritan and Haymanot faiths show no Canon group.
  - [ ] A Karaite's book standing hover names "Toraic Halakha Authority".

