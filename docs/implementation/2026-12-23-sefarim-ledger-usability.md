# Sefarim ledger: usability pass

**Status:** Built 2026-12-23 and seen in game the same day (Rashi, Troyes, 1066). Supersedes the layout parts of
[the 2026-12-06 redesign](2026-12-06-sefarim-ledger-redesign.md) (filter line, card tabs, Room to
Write). The data, the bands and the standing rules there are unchanged.

Daniel, 2026-12-23: "It should feel like the place to get all the info you need, but I feel like
it has room to be improved and definitely some corners that are hard to reach or interpret."

## What the live tour found

| Problem | Change |
|---|---|
| Your study marks were drawn under Your copy | The marks' box was an hbox, which fills the row and centres. Now a flowcontainer. |
| About 160 units of the window were empty; dates and titles were cut short | The list is 744 wide and names each author. |
| Sort, Copies and Group by were buttons that cycled through hidden choices | Work, Written and Canonicity heads sort. Held, Missing and Being sought are three toggles. Gather sets is a checkbox. |
| The three kinds were all lit when nothing was filtered | One kind at a time, lit only while it narrows the list. |
| No way back from a mix of filters | Show all, seen only while a filter is on. |
| Band counts ignored the filters | The count hides while a filter is on. |
| Room to Write vanished once a book was chosen | It is a page beside Books, and a core text's own places stand on its Connections tab. |
| The hover card covered the list with what the open card already said | No hover on the row whose card is open. |
| "Score 75" and a bar from 0 to 100 did not say what they meant | A ladder of nine pips: where it stands, where it can still climb, where its tenets stop it. The bar now runs from this tier to the next. |
| The record and what each deed adds were lists on two tabs | One table. |
| "Why this standing" was a page of rules around one or two facts | The facts are on the Standing tab; the rules are the heading's hover. |
| Other rites' views were at the foot of a long scroll | A tab. |
| Seek a copy and Open in the Beit Midrash scrolled out of sight | A footer that stays. |
| Gathered sets ignored the filters | While a filter is on a set steps aside and its volumes stand as ordinary rows. |
| Only seven rows and half a card fitted | The window is 1340 by 900. |
| Nothing chosen showed an unrelated list | What moved lately, what you watch, and the ladder explained. |

## Files

- `gui/kehillah_sefarim_ledger.gui`
- `scripts/kehillah_generate_ledger_view.py`: `kehillah_ledger_card_niches`, a core text's places
  for new commentaries, from `TRACKS` in `scripts/kehillah_writing_niches.py`.
- `scripts/kehillah_generate_ledger_assessment.py`: a book's assessment holds only its own facts.
- `common/scripted_guis/kehillah_library_catalog_page_gui.txt`: `kehillah_ledger_clear_disputed`.
- `localization/english/kehillah_ledger_view_l_english.yml`

## What the live check found

- **An hbox or vbox inside a flowcontainer crashes the game** (stack overflow, no log line, the moment
  the window shows). An hbox takes its size from its parent and a flowcontainer from its children. The
  study marks were nested that way in the first build. The base game never does it, and xTiger does not
  report it. Use a flowcontainer inside a flowcontainer.
- Hidden text is still worked out. The range line looked up `kehillah_lib_floor_<work>` for works fixed
  by doctrine, which have none, and filled `error.log`. It now asks for another work's instead.
- `flag:poetry` comes back from `GetFlagName` as `Poetry`, so its Room to Write row found no value.
  The row turns it back.
- Seen working: both pages, the three card tabs, sorting by canonicity, the kind filters, Show all,
  Gather sets, the rite menu and Karaism's view, with no new `error.log` lines after these fixes.
- Not tried in play: the Seek buttons (Rashi has not unlocked seeking), Watch, and the Disputed and
  Moved lately filters, which had nothing to show in 1066.

## Limits

- A band with nothing left after filtering still shows its heading.

- No search box: CK3's GUI has no function that looks for text inside text.
- Author, Your study and Your copy do not sort. Each would need its own order built in script.

## Addendum, 2026-12-24: the catalogue layout, the standing scale and Future Works

**Status:** Built and seen in game (Rashi, Troyes, 1066). Supersedes the column heads, the card tabs, the
nine-pip ladder and the Room to Write page above.

Daniel found the first pass cluttered, liked the catalogue mock-up, and asked for standings whose look
says what they mean, and for a better page and name than Room to Write.

- **List:** one parchment catalogue under a heading for each standing, two lines to a work. Filters sit
  behind one button. The card is one page of folding sections; it has no tabs.
- **Standing scale:** twelve steps in four groups. Red is censured, grey is obscure, bronze to gold is
  earned by its readers, tekhelet is canon. The work's own step is framed; steps it cannot reach are dim.
  The same colours edge every list row, the headings, the other rites and the linked works. The two lower
  canon standings are now teal wherever a standing is named, not only here.
- **Why it stands here** holds both the assessment and what raises it. They answered one question.
- **Future Works** (was Room to Write): texts down the side and readings across, for Scripture and for the
  Talmud, then law, thought, and verse, history and custom. Three little books show the places taken. A quill
  marks the player's inspiration, a gold line a work they know enough to write. The card names who has
  written one, what it asks (met or not), and the great work it could become.
- Classical midrashim do not take a place, so Midrash on the Torah reads as unwritten. That is the older
  rule, unchanged.

Files: `scripts/kehillah_generate_future_works.py` (new, run by `kehillah_generate_ledger_view.py`) writes the
effects and the `kehillah_future_pick_*` scripted GUIs. `kehillah_lib_ledger_open` measures the page.
`kehillah_niche_rows_effect` had no other caller and is gone. The `kehillah_fw_gate_*` lines restate
`BASE_GATE` in `scripts/kehillah_writing_sparks.py`: change them together.

Checks: xTiger 4,968 reports, none new; ledger forecast, workplace and resident work tests pass; writing flow
fails 1 of 15 (`test_authored_future_work_is_visible_before_historical_date`), as it did before this work. The
employment test was not run, because it rewrites files the open game was reading. Not tried: the card of a
censured work, a rite other than Ashkenaz, and Seek and Watch in play.

## Addendum, 2026-12-29: the library's full work page moves here

**Status:** Built at Daniel's suggestion, and played the same day in Daniel's Troyes game (below).

Daniel, on the page behind All details in the library: "really chaotic. What if we move some of this info to the
details page in the Sefarim ledger, and clicking more details opens the sefarim ledger?" Most of that page was
already on the card here, so the page is gone.

- **All details** on the shelf's small card opens the Ledger on that book. The library stays open underneath, so
  closing the Ledger returns to the shelf.
- **Two folding sections** after Your study: Recorded living masters, and Held in Other Libraries with Travel to
  study. Each list is made when its section is open, by an empty widget that shows while the list belongs to
  another book. Choosing a book on the shelf used to list its holders every time; it no longer does.
- **A row over the foot**: Donate a copy (only when your own library holds the book), and a reviewer's Haskamah and
  Cherem. The row hides when it is empty. These and Travel to study close the Ledger, which would cover the event
  or planner they open.
- **Open in the Beit Midrash**, and Review the book and its aids after a course is put off, open the shelf at the
  book's genre with its small card showing. Study, Mend and Seek a copy are on that card.
- The one-line "Argues for" is not copied: Why it stands here lists each argued tenet.
- Removed as unreachable: the page for a whole Tanakh, Bavli or Yerushalmi, three list-row types, their text, and
  the GUI variables `kehillah_lib_selected_work` and `kehillah_lib_parent_corpus`. What opens the library on its
  shelves must now clear `kehillah_lib_picked_work`. The debug-only `kehillah_scholarship_hub.gui` still clears
  the old name, harmlessly.

**Played 2026-12-29** (Troyes, September 1066). Worked at once: All details; both sections, and their lists following
the book when another is chosen; Travel to study and Donate closing the Ledger. Three faults were found and fixed:

- **Open in the Beit Midrash** opened the library's own window behind the Quarter, sometimes as a second copy of the
  library already on screen. The Quarter now records whose it is (`kehillah_quarter_whose`), and with your own Quarter
  open the button opens the library inside it. Otherwise the library's window opens, and comes to the front.
- **A section left open** when the page closed never loaded its list again, for any book: the loader was already
  visible, so its `_show` did not fire. The page now always opens with its sections folded.
- **The masters' names** were cut off ("Rav Yitzhak of Kehillah of ..."). They are now title and first name, with the
  place beside them.

The Quarter's library panel no longer clears `kehillah_lib_picked_work` when it shows; its tab does.
Not tried: the button while another community's Quarter is open, Haskamah and Cherem, and a book written in play.
