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
