# Brief for an agent: fix the library and Ledger UI

**Status: Brief, 2026-12-12. Written for another agent; not started.** The problem list it works
from is [2026-12-12-library-ui-review.md](2026-12-12-library-ui-review.md) (items 1–32, from
Daniel's screenshots). Read that first; the item numbers below refer to it.

---

## Your task

Fix the Jewish Communities mod's library window, book cards and Ledger of Sefarim so that books,
reading styles and mastery depth are shown clearly and the same way everywhere.

Work in two phases:
- **Phase 1:** clear bugs. No design decision needed.
- **Phase 2:** the redesign. **It needs Daniel's approval of a mock-up before you build it.**

## Before you touch anything

1. **Read** `CLAUDE.md`, ROADMAP.md's top section, and these:
   - the review notes above;
   - [the mastery-depth spec](../spec/2026-12-12-mastery-depth-and-lineages.md), section 8 ("What
     the player sees") and its "Build record";
   - [the reading-method display spec](../spec/2026-12-10-reading-method-display.md).
2. **The working tree is full of uncommitted work from two other sessions.** That includes the
   whole 12-09/12-10 reading system, the library menu bar and the depth build.
   - Do not revert, reformat or "clean up" anything you did not change.
   - Before you edit a file that already shows as modified, back up its diff:
     `git diff -- <file> > <scratchpad>/<name>.diff`.
   - Compute new file contents fully before you truncate and rewrite a shared file.
   - Preserve each file's line endings (some are CRLF) and its UTF-8 BOM.
3. **Many files are generated. Edit the generator, never its output**, then run
   `python kehillah_library_catalog.py` from `scripts/`. It regenerates everything:
   - `scripts/kehillah_reading_traditions.py`: the reading-name codes and their loc
     (`kehillah_reading_name_<id*10+state>`), the depth tags and tooltips
     (`kehillah_lib_reading_dtag_/dtt_`), and the book-card aids code (`kehillah_lib_aids_code_`);
   - `scripts/kehillah_reading_depth.py`: the depth values, aid bands and the depth loc;
   - `scripts/kehillah_library_catalog.py`: the standings, odds, catalog loc and the generated
     GUI pieces;
   - catalog data: `scripts/kehillah_library_catalog.json`.
4. **Run xTiger** after every change:
   `D:\Documents_D\xTiger-1.6.10-portable\xTiger\ck3-tiger.exe "<mod>\descriptor.mod" --no-color --json`.
   - Treat errors and warnings on files you touched as blocking.
   - The run as a whole has about 1,060 errors that predate this work. Compare against that, and
     don't chase the old ones.

## Rules from this repo's memory

These are learned the hard way; follow them.

- **GUI text volume costs boot memory.** About 1 MB of generated .gui once meant a 26 GB boot.
  - Build one shared widget type driven by computed names (`Localize( Concatenate( ... ) )` over
    script values).
  - Never emit per-work copies of GUI markup.
- **No numbers, odds or effects in loc prose.**
  - Odds go in vanilla breakdowns (named `desc` lines in the script value).
  - Quality and size are words (minor/moderate/major; Poor/Fair/Good).
- **ROOT is blank in option tooltips.** In tooltips use `GetPlayer.MakeScope`, never ROOT.
- **Vanilla `expand` is a growing hbox** and pushes fixed rows off-centre. For a fixed-width box
  use a sized widget plus `parentanchor`, with no `expand`.
- **GUI rows need absolutely positioned, fixed-size text.** Pad the ends of scrollboxes.
- **A new top-level window exists only if it is listed in `gui/scripted_widgets`.** It needs a
  restart to load.
- **After any UI change, the live game must be checked for a tooltip-only `error.log` flood.**
  xTiger cannot see those.
- **Daniel runs the interactive live tests.** Don't launch CK3 unless he asks. Leave him a
  checklist instead (see "Done means" below).

## Where things are

| What | File |
|---|---|
| Library window: shelf, selected-book panel (~line 2371), All details page (~2904), the shared hover cards `kehillah_library_work_tooltip` (line 133) and `_hovered` (line 347) | `gui/kehillah_domicile_library.gui` |
| Top bar: My Studies / Ledger / Acquire Books (uncommitted, 2026-12-11) | `gui/kehillah_library_menu.gui`, used at `kehillah_domicile_library.gui` ~line 1063 |
| Ledger of Sefarim | `gui/kehillah_sefarim_ledger.gui` (+ `kehillah_ledger_view_l_english.yml`) |
| My Studies (the hidden Ledger entry: click a mastered book) | `gui/kehillah_learning_window.gui` ~line 216 |
| Standing names and colours | `KEHILLAH_STANDING_FMT_<0-11>` in `localization/english/kehillah_sefer_l_english.yml` |
| Condition / years left | `localization/english/kehillah_library_condition_l_english.yml` and its custom loc |
| "Argues for" row | `KEHILLAH_LIB_ROW_TENETS` (`kehillah_library_shelf_l_english.yml`) |
| Depth and aids loc | `localization/english/kehillah_reading_depth_l_english.yml` (hand-written) and the generated `kehillah_mastery_methods_generated_l_english.yml` |
| Ravina as author | character `9000406` in `history/characters/kehillah_library_authors.txt` (line ~60), linked via `kehillah_library_authors_effects.txt` |

## Phase 1: bugs (do these first, no approval needed)

1. **Find out why the Ledger button is missing (item 23).** The file says My Studies and Ledger
   are two 132-px links on the left, but the game shows one wide "My Studies".
   - Ask Daniel to hover the empty space, or (if he allows it) inspect his running game with the
     `xtiger` MCP tools.
   - Fix the cause.
   - Also give the Ledger a visible way in from My Studies, not only by clicking a book.
2. **The selection glow (item 2).**
   - It must follow the selected book: it stays on the Torah ark when Ketuvim is selected.
   - Make it a soft glow that fits the item, not a hard rectangle that clips the ark.
   - Keep one selection marker, not two (the frame and the green tab).
3. **Depth missing from the panel and All details (item 10).** The depth build only reached the
   two hover cards. Use the same readings widget in all four places (see Phase 2). Until then,
   apply the same `dtag`/`dtt` concatenation the hover cards use to the panel and All details
   readings rows.
4. **The readings row overflows into the right column (item 12).** Fix the fixed-width box.
5. **The hover card covers the detail pane in the Ledger (item 31)**, and the pane's rite list is
   cut off at the bottom (item 32). Anchor the tooltip away from the pane, and fit or scroll the
   list.
6. **Hide empty rows** such as "Argues for: None" (item 19).
7. **Aids row wording (item 14).** Fix the capitals ("No teacher · no commentary · no tools").
8. **Ravina shows as "Gaon Ravina" (item 21).** Ravina was an Amora. Find where the Gaon title
   attaches to character 9000406 (probably the historical Gaonate setup) and remove it for him.
9. **Debug controls (item 22).** Confirm that "Refresh Data / Jewish Quarter / Default" show only
   in debug mode. If they also show in a normal game, find their source.
10. **Acquire Books (item 1).** Make it match the bar: same height, not pressed against the frame.
    Move "· 2 missing" out of the label into a badge or a second line.

## Phase 2: redesign (mock-up first, then Daniel approves)

Make a mock-up: an HTML page published as an artifact, or a PNG. Show:
- the book card;
- the readings-and-depth widget;
- the Ledger's list and filters.

Bring it to Daniel with the choices below, and build only what he approves. The review's
"Possible direction" section is the starting point:

- **One book card, used everywhere** (items 17, 18, 30): the hover card, the library panel, All
  details and the Ledger's pane. Same fields in the same order:
  - title and genre;
  - standing;
  - author;
  - written (date and place, separately);
  - language;
  - condition as one word, with the years in its tooltip (item 17);
  - readings and depth;
  - aids;
  - spark line.
- **One readings widget** (items 6–11):
  - each reading's name in plain text;
  - state shown by an icon: mastered ✓ bright, open, closed 🔒 dim;
  - the family shown only as a small swatch or icon, never as the text colour (green and red
    read as good and bad);
  - on a core text, a five-pip depth track with a marker at the rite's deepest (spec section 8);
  - "Your study: Mastered" replaced on core texts by the deepest reading.
- **Reading tooltip** (item 13): what the reading is, your depth, the rite's deepest, and one line
  on what would help. No rules paragraphs; odds stay in the course breakdown.
- **Aids** (item 14): named, not three negatives. Name your rebbe and where he is, show received
  traditions, and say what would help next.
- **Living masters** (item 15): show each master's depth and reading on this book, and mark your
  rebbe and your school. Explain the green +N badges, or drop them.
- **The Ledger** (items 24–29):
  - fewer filter rows, with groups, filters and sort clearly separated;
  - one vocabulary for standing;
  - standing colours that rise with rank (not one purple for the top three, and Authoritative
    not plainer than Celebrated);
  - "Your copy" as status text only, with Seek as a row action;
  - a study column showing the readings widget in compact form;
  - explain or remove the star, the mark on Divine and the diamond.

Build the readings widget and the book card as **shared GUI types** fed by script values and
computed loc keys, so each exists once. The generators already produce per-work codes you can
reuse (`kehillah_lib_reading_slot_<w>_<n>`, `_dtag_`, `_dtt_`, `kehillah_lib_aids_code_<w>`).
Extend them rather than adding per-work GUI.

## Done means

- **Phase 1:** each item fixed, or explained in the review doc if it cannot be.
- **Phase 2:** built only as approved.
- xTiger is clean on touched files.
- The generator re-run reproduces the tree. Running it twice gives no diff.
- **A live-test checklist** in `docs/testing/` (dated, the format of
  `2026-12-12-mastery-depth-test-checklist.md`) covering:
  - each screen;
  - the tooltip-flood check;
  - boot memory, if generated output grew.
- The review doc is updated: each item marked fixed, deferred or won't-fix, with a reason.
- **Commits.** This repo commits straight to `master`, but the tree holds uncommitted work from
  other sessions. Do not commit or push without asking Daniel which files go in.
