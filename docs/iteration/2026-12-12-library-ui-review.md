# Library window: UI problems (review notes)

**Status: Review notes, 2026-12-12. Not decisions.** Taken from Daniel's screenshots of the
Troyes library in the 1066 bookmark (playing Rashi), after the mastery-depth build
([2026-12-12-mastery-depth-and-lineages.md](../spec/2026-12-12-mastery-depth-and-lineages.md)).
Daniel flagged items 1, 2, 17 and 23 himself and said the readings-and-mastery presentation "looks
bad"; the rest are from going through the same screenshots. Nothing here is approved for
building until it goes into ROADMAP or a spec.

## Status by item (2026-12-12 and 2026-12-13, [the fix brief](2026-12-12-library-ui-fix-brief.md))

Phase 1 (bugs, 2026-12-12) and Phase 2 (the redesign, 2026-12-13) are both built in source.
Both are xTiger-clean: the total is back at the 4,540 reports, 1,060 errors, from before this
work. **Neither is live-tested.** The checklist is
[2026-12-12-library-ui-fix-test-checklist.md](../testing/2026-12-12-library-ui-fix-test-checklist.md).
Phase 2 follows the [Kehillah library redesign mock-up](https://claude.ai/artifact/5w118nNhNstMcTjdgVNNxD)
(private to Daniel), which Daniel approved on 2026-12-13 ("This looks awesome! Please build"). It
has three artboards: the one book card, the readings widget, and the Ledger. What Phase 2 left
out is listed under the table.

| Item | Status | What was done, or why not |
|---|---|---|
| 1 | **Fixed** | Acquire Books now uses the same frameless hover button as the links. It is 10 px in from the bar's edge. The missing count is a red badge on its coin icon, and the label no longer says "· 2 missing". |
| 2 | **Fixed** | The green frame was the *mastered* halo (Rashi has mastered the Torah), not a selection marker, which is why it never moved. Mastery is now shown by the ribbons alone. A soft warm glow (`kehillah_lib_selected_glow.dds`, from `scripts/kehillah_library_selection_glow.py`) marks the book open in the panel (`kehillah_lib_picked_work`) on every shelf, case and centrepiece. |
| 3–5 | Deferred | Shelf art (plaques, the "!", empty shelves). Not in the brief's two phases; raise them with Phase 2 or later. |
| 6 | **Fixed** | Families are muted colours (blue, rust, ochre, teal, violet; `scripts/kehillah_reading_ui_assets.py`), shown only as a small shape (Exposition a triangle, Analysis a diamond, and so on), never as text colour. The ribbons and family icons take the same muted colours. |
| 7 | **Fixed** | A mastered reading is bright: a filled mark and the name in high white. An open one has an outline mark and plain text. |
| 8 | **Fixed** | Each state has its own mark (`kehillah_reading_marks.dds`: filled for mastered, outline for open, a hollow mark in italic for another rite's, a lock and dimmed for closed). The card has a legend line for the pips and the ▲ mark. |
| 9 | **Fixed** | One name per reading on the card. The family appears once, after the name, in the tooltip's title. |
| 10 | **Fixed** | Phase 1 made the tags match; Phase 2 adds a five-pip depth track on core texts (`kehillah_reading_pips.dds`), with ▲ under your rite's deepest. Pips past it turn gold. One value per slot (`kehillah_lib_reading_view_<work>_<n>`) carries family, core, state, depth, the rite's deepest and the received depth. |
| 11 | **Fixed, then cut** | Phase 2 first made "Your study" name your deepest reading. After his first look Daniel judged the row unnecessary (2026-12-13), since the readings' pips and words already show it, so the card no longer has it. |
| 12 | **Fixed** | In the panel and All details, Readings has its own label line, with the readings on a full-width line beneath, so they no longer run under the right column. |
| 13 | **Fixed** | The reading tooltip is short: name and family, one line on what the reading is, then on a core text your depth, your rite's deepest, any depth received from your rebbe, and one "would help" line. A closed reading says what opens it. Odds stay in the course breakdown. |
| 14 | **Fixed** | Phase 1 capitalised it. After Daniel's first look (2026-12-13) the Aids row left the card: on a core text, each reading's hover ends with "Aids for a step deeper" and your living rebbes, each with his depth and whether he is here or where he is (`kehillah_lib_my_rebbes`, filled by `kehillah_lib_card_rebbes_effect`). |
| 15 | **Fixed** | Living masters is one row per master: name, where he is, his deepest reading and depth, and a tag for your rebbe, your school or you. Sorted deepest first (`ordered_in_global_list` by `kehillah_lib_best_depth_<work>`). The green badges were vanilla's opinion badges; they are removed. |
| 16 | **Partly fixed** | The unexplained "+37" was the same opinion badge and is removed. Ordering the libraries by distance or usefulness is deferred. |
| 17 | **Fixed** | Condition is one word (Sound, Worn, Fragile, Crumbling) with no icon. The years left are in its tooltip. Written and Place are separate rows on every card. |
| 18 | **Fixed** | One card type, `kehillah_book_card`, serves the hover cards, the panel, All details and the Ledger. Each host passes the work's global `kehillah_wk_<work>_card` (set once per save by `kehillah_lib_card_flags_effect`). After Daniel's first look it is two columns, 448 wide: the facts (Author, Written, Place, Language, Condition) beside the readings, with the standing at the right of the genre line. |
| 19 | **Fixed** | All details hides "Argues for" when the work argues for nothing. It compares the row's text with `KEHILLAH_SEFARIM_TENETS_NONE`, so no generator change was needed. |
| 21 | **Fixed** | v48 gave Ravina II (9000406) the Sura title from 475 to 499 ([v48 spec](../spec/v48-world-kehillot-founded-legacy-and-pillar-ui.md), section 5). Every dead rabbinic holder of Sura is flagged `kehillah_gaon_flag` and styled Gaon. Those two history entries are now commented out in `history/titles/kehillah_titles.txt`, so he is plain "Ravina". To restore his headship, give Sura's pre-Geonic heads (before about 589) a style of their own first. The v48 live check "Ravina as Gaon of Sura" no longer applies. |
| 22 | **Won't fix (correct already)** | These are vanilla's domicile debug buttons ("DEBUG: Click to reload domicile database changes"). Both vanilla's and the mod's `window_domicile.gui` gate them with `visible = "[InDebugMode]"`, so they show only in a `-debug_mode` game. |
| 23 | **Fixed** | Daniel's screenshot shows the Ledger button's faint outline under Acquire Books. The links' hbox in `kehillah_library_menu.gui` had no size, so it took the whole bar and spread its two buttons evenly: My Studies centred in the left half, the Ledger hidden under Acquire Books in the right half. The hbox now has a fixed width and ends in an expand. My Studies also gained a Ledger button at the end of its tab row. |
| 20 | **Fixed** | One short line: "May spark …" with a single form, and on a core text "A step deeper may spark …". After Daniel's first look ("the sparks are a lot") it left the card and is now in the hover of the panel's Study this book button, where the choice to study is made. |
| 24 | **Fixed** | One filter bar in three labelled parts: Group by (Standing, or Standing with sets), Show only (the three genres, copy, Watched, Disputed, Moved lately with its count, Studied) and Sort. The row of eight counted chips is gone; the band headers keep their counts and fold on a click. |
| 25 | **Fixed** | The bands are named by standing: Canon, Accepted, Obscure (newly written, from afar, neglected), Contested and Rejected. Holy and Important are gone. |
| 26 | **Fixed** | The standing colours rise with the rank: red for the rejected ranks, rust for Contested, grey for Obscure, cream and pale gold for the accepted ranks, deep gold for Foundational and Prophetic, and the brightest white for Divine. Bold marks the upper rank of each pair. Only the game's own text colours are used. |
| 27 | **Fixed** | The odd marks were the mastered-reading ribbons and the watch star. Both left the row. The Study column replaces the ribbons, and the star is a labelled Watch toggle on the card. |
| 28 | **Fixed** | Your copy is status text only: Held (or its wear), Sought or Missing. Seek is a small button at the row's end. |
| 29 | **Fixed** | A Study column: on a core text each reading begun with its depth (gold past your rite's deepest); on any other book, the mark of each reading mastered. |
| 30 | **Fixed** | The Ledger's card pane is the shared book card. Standing is shown as the chosen rite sees it, and the Standing, Why and Connections tabs follow below it as before. |
| 31 | **Fixed** | The Ledger row's hover card uses `tooltip_se`: it opens under the row, over the list, never over the card. |
| 32 | **Fixed** | The list-and-card row has a 12 px bottom margin, so the last row of either scrollbox clears the window's foot. |

**After Daniel's first look (2026-12-13).** The card "feels a little busy", and the library panel ran off the window's foot. Changes:

- The card is two columns, so the panel fits under the bookcase. The bookcase's minimum height fell from 270 to 240.
- The Your study row, the Aids row, the pips legend and the spark line are gone from the card.
- A core reading not yet begun shows no word, only its mark and pips. Another rite's depth drops ", another rite" and keeps grey italics.
- The session's `error.log` had about 48,000 lines from `var:kehillah_kallah_master ?=` in the teacher-ceiling values, which the card evaluates. Both generators now check `has_variable` first (`scripts/kehillah_mastery_methods.py`, `scripts/kehillah_reading_depth.py`).

**Pips by who has reached each level (2026-12-13, Daniel's request after the two-column card).**
Each pip is now its own icon (`kehillah_reading_pip.dds`, five frames) with its own hover:
- reached;
- reached past your rite's deepest;
- known in your rite;
- reached only in another rite of your faith, which the hover names;
- reached by no one of your faith.

The ▲ marker is gone. The yearly frontier reckoning now ends with
`kehillah_depth_faith_frontiers_effect`. It stores on each Jewish faith, per work and card
slot, the deepest any of its rites reached (`kehillah_ffront_<work>_<slot>`) and that rite
(`kehillah_ffront_rite_<work>_<slot>`). `kehillah_lib_reading_faith_<work>_<slot>` reads them
for the player. These are generated by `scripts/kehillah_reading_traditions.py`.

**Left out of Phase 2 (2026-12-13), each smaller than the mock-up showed:**

- The reading tooltip does not name **who holds** the rite's deepest. That needs a per-reading
  search of the world's masters on every hover.
- **Living masters** are sorted by depth, not by distance.
- **Held in Other Libraries** keeps its old order (item 16).
- **Received traditions** are shown in each reading's tooltip, not as a separate card line.
- On the Ledger card, the Tanakh's clickable author links became the plain byline that the
  other books use.
- **Shelf art** (items 3–5) is still deferred: it was in neither phase.

Not caused by this work: `scripts/test_kehillah_book_requests.py::test_library_menu_keeps_status_in_a_tooltip_and_requires_confirmation`
fails on the 12-11 menu file as well. Its parser finds the button's use rather than its type, and
it still expects the 12-09 labels ("All Known Books").

## A. Window and shelf

1. **Acquire Books button.** Styled unlike its neighbour: My Studies is a full-width tab, Acquire
   Books an inset box with a different border and height, pressed against the frame's right
   edge. The red "· 2 missing" is crammed into the label, so it reads as a status line rather
   than a button.
2. **The glow on the Torah ark.** A hard rectangular green frame, not a glow. It clips the top of
   the ark, and a green tab sits above it as a second marker. It also **stays on the ark when
   Ketuvim is the selected book** (the detail panel shows Ketuvim in two screenshots), so it
   either does not follow the selection or means something else. Either way, nothing explains it.
3. **Spine plaques.** The labels on the spines (Nevi'im, Ketuvim, the Talmud volumes) are too
   small to read.
4. **The "!" on the Talmudics shelf.** No meaning until it is hovered. The dashed empty slot next
   to it is clear; the "!" is not.
5. **Empty shelves.** With three books, Parshanut shows one occupied shelf and three empty ones.
   The bookcase does not shrink or fill.

## B. Readings and mastery (the main problem)

6. **Family colours clash with the game's own colours.** Green (Midrash) reads as good or known,
   red (Pesak, and "Law" in the reading tooltip) reads as bad or forbidden, and light blue reads
   as a link. The colour was meant to name a family, but players will read it as a verdict.
7. **What you have mastered looks disabled.** A mastered reading is a check plus grey italic.
   Grey italic is also how a reading closed to you looks. Your achievements are the dimmest text
   in the row, and an unstudied open reading is the brightest.
8. **Four states, no legend.** Open, mastered, closed and unknown are told apart by colour, a
   small check and italics. Without hovering each name you cannot tell "mastered" from "not open
   to you".
9. **Two names per reading.** The tooltip says "Law · Pesak" or "Preaching · Aggadah", so the
   player has to learn the family names and the reading names.
10. **Depth is barely visible and inconsistent.**
    - The hover card shows "✓ Iyyun 2": a faint digit with no scale, so "2" means nothing (2 of
      what?).
    - The **selected-book panel and the All details page show no depth at all.** They are
      separate templates (`kehillah_domicile_library.gui` around lines 2479 and 2904) that the
      depth build did not reach.
    - The Torah shows "✓ Midrash ✓ Peshat" with no sign of Rashi's seeded depths (Midrash 2,
      Peshat 1).
11. **"Your study: Mastered" is still binary.** On a core text that contradicts depth: the Torah
    is never simply "mastered".
12. **The readings row overflows.** In the two-column panel, the Torah's four readings run into
    the right column ("Homiletics Sod" sits under "Your study").
13. **The reading tooltip is a paragraph of rules.** "It opens once your rite holds the reading as
    Recognized, or you learn it by mastering a book that carries it, and the book has enough
    Standing…" explains mechanics in prose. That goes against the rule of showing mechanics
    through tooltips and breakdowns rather than in prose. "A master who knows this reading, or a
    commentary written in it, helps most" is out of date for core texts. The tooltip is also
    large enough to cover the rows it describes.
14. **The Aids row** ("No teacher · no commentary · no tools"):
    - three negatives in grey, with inconsistent capitals;
    - nothing about what would help;
    - Rashi's two rebbes and the traditions they taught him do not appear;
    - it is only on the hover card, not the panel.
15. **Recorded living masters.**
    - A list of who has mastered the book, with no depth, no reading and no rebbe or school
      marker, so you cannot tell who would be a good teacher.
    - The green badges (+7, +72) are unexplained.
16. **Held in Other Libraries.** For Troyes, the first entry is Samarkand, with an unexplained
    "+37". The order does not seem to follow distance or usefulness.

## C. Details and text

17. **The book's age and condition.** "Sound · about 301 years left", with an icon that looks
    like a goblet. A countdown to the year looks fussy and false-precise, and the icon does not
    say "condition". Suggest one word (Sound, Worn, Fragile, Crumbling), with the time left in
    its tooltip. Related: "Written" mixes "c. 600", "c. 825" and "Biblical" and, on the hover
    card, the place as well.
18. **The hover card and the panel show different fields.**
    - The card merges Written and Place ("c. 600, Babylonia"); the panel has a separate Place row.
    - The card has Aids; the panel does not.
    - The panel has Condition; the card does not.
19. **"Argues for: None".** An empty row shown anyway.
20. **The spark line is long.** "On first mastery, likely sparks an idea for a cycle of sacred
    poems or an exhortation on righteous conduct or a chronicle of our people" lists three
    options in one sentence. "On first mastery" is also moot on a core text that the reader
    deepens rather than masters once.
21. **Content error.** The Bavli volumes credit "Gaon Ravina". Ravina was an Amora, not a Gaon.
22. **Bottom-right of the Jewish Quarter** (Refresh Data, Jewish Quarter, Default). These look
    like debug-mode controls. Check that they do not show in a normal game.

## D. Finding the Ledger, and the Ledger itself

23. **The Ledger is hard to find.**
    - Its button is meant to sit between My Studies and Acquire Books in the library's top bar
      (`gui/kehillah_library_menu.gui`), but in game the bar shows only a wide "My Studies" and
      Acquire Books. The cause is not visible from the file; it needs a look in the running game.
    - The other way in is hidden: click a book you have mastered in My Studies.
    - The Scholarship Hub, which also opened it, was parked on 2026-11-25.
24. **Too many filter controls, with no grouping logic.** Three rows sit above the list:
    - Show (three genres), Copies, Watched / Disputed / Sets, and Sort;
    - then eight counted chips (Holy, Important, New, From afar, Neglected, Contested, Rejected,
      Moved lately).

    Which are toggles, which are groups and which are sorts is unclear. The list is grouped by
    Holy / Important even though Sort says Date.
25. **Two vocabularies for importance.** The groups say "Holy" and "Important"; the standing
    column says Divine, Prophetic, Foundational, Authoritative, Celebrated.
26. **The standing colours invert the ranks.** Every canonical rank is the same purple, so Divine,
    Prophetic and Foundational look alike. Authoritative is plain white while Celebrated, which
    ranks below it, is green.
27. **Unexplained marks.**
    - the faint star in every row (a watch toggle?);
    - a small mark on the Torah's "Divine";
    - a diamond after Nashim's "Held".
28. **"Your copy" mixes status and action.** "Held" is green text while "Seek" is a button, in the
    same column.
29. **No study, reading or depth anywhere in the list.** The ledger of the books you study does not
    say which you have mastered, in which readings, or how deep.
30. **A third card format.** The detail pane writes "Moses · Biblical / Sinai · Hebrew · you know
    it", unlike both the hover card and the library panel.
31. **The hover card covers the detail pane.** It hides the pane's tabs ("…nections") and its rite
    list, so you cannot compare the hovered book with the selected one.
32. **The rite list at the bottom of the detail pane is cut off** (Karaism) by the window's lower edge.

## Possible direction (for discussion)

- One row per reading, in plain text. State shown by an icon (check, lock, open) rather than by
  colour; the family colour only as a small swatch or the reading's icon.
- Mastered readings bright, closed ones dim with a lock.
- On a core text, a short pip track (five pips, with a marker at the rite's deepest), as
  [the depth spec, section 8](../spec/2026-12-12-mastery-depth-and-lineages.md) proposes, in place
  of the bare digit. The same widget in the hover card, the panel and All details.
- Short tooltips: what the reading is, your depth, and one line on what would help. Odds only in
  the course breakdown.
- Aids as three small icons with quality words, named ("Rebbe: Isaac ha-Levi, far away"), and the
  received traditions shown.
