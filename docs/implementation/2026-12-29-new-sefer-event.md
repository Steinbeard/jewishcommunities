# A New Sefer: the copy we ordered

**Status:** built 2026-12-29 at Daniel's request. No new xTiger reports. Not yet seen in the game.

The event is `kehillah_library.0004`, sent when a copy we ordered is finished. It was three lines of text in
the synagogue with one button.

## What changed

- **The place.** A study, with the learning theme's icon.
- **The Sofer.** When our own scribe wrote the copy, the holder of the post brings it and stands in the
  window. With the post empty, the text says "our scribes" and nobody stands there.
- **How it came.** The delivery event (`.0003`) now passes on how the copy was made and whose book it came
  from, so each way of getting a book has its own text: copied here from a borrowed book, bought, copied by the
  other community's scribes, or found far away by agents.
- **How well it was done.** A flawed copy has its own lines and its own answer, and the Sofer looks ashamed.
- **What the book is.** One line from the catalog, or the subject and author of a book written in this
  campaign. Then whether I have read it.
- **The book itself.** The same button as in the news of a newly written book: its picture, kind and
  canonicity, the Library's card on hover, and a click opens it in the Sefarim Ledger.

The button is now one shared type, `kehillah_event_book_button` in `gui/kehillah_event_book_button.gui`. The
news event (`kehillah_ledger_news.0001`) uses it too. Another event can show a book with a `visible` and a
`datacontext` line.

Costs, times and the chance of a flaw are unchanged. The choice still has no effect of its own.

## What to look at

Restart the game first: it has a new `.gui` type.

1. Order a copy from the Sofer, then `event kehillah_sefer_debug.5` finishes it at once.
2. `event kehillah_sofer_commission_debug.2` orders a flawed copy for the next day.
3. Does the text fit above the button, and does the button stay clear of my portrait?
4. Hover the button and click it. Do the same in the news of a newly written book, which shares it.
5. A bought copy, and a copy with no Sofer in the post: no empty space where he would stand?
