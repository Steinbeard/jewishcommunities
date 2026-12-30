# The court topics of a book, where you look at your books

**Status:** built and linted 2026-12-29 at Daniel's request ("we should show covered topics in the reading and details UIs"). Not played. On branch `court-topics-ui`, not in master.

A judge's study of a book counts for an answer only if the book covers the answer's topic ([answers rest on topics](2026-12-29-bet-din-answer-topics-and-sway.md)). Until now only the hover on a book's reward icons said which topics those are, and for a book written in play nothing did.

## What the player sees

- **Learning window, Books tab.** Under a book's kind and author, one line: "Cited at court on Prayer, Tithes and Communal Funds". Each topic keeps its tooltip. A longer list is cut at the edge, and its hover has all of it.
- **Ledger of Sefarim, a book's card, "Your study".** The same sentence in full, under the readings. A book studied through Iyyun, Pesak or Aggadah adds "Hover a reading for what it carries at court", with links to those readings. The rule itself is only in their descriptions.
- A book no court cites shows neither line.

A book written in play is cited on its own one or two topics, on an order of the Mishnah, or on both: "Cited at court on Loans and Trade, and on all of Nezikin". The order's hover lists its topics.

## How it is made

`scripts/kehillah_book_court_topics.py` writes one text and two script values for every book. The topics and words are those of `kehillah_din_topics.court_line`, which the library card already uses. "-" stands for a book written in play; its text is `KehillahBookCourt`, custom localization on the book's title, and reads what `kehillah_din_authored_covers_book_trigger` reads. The lines hide on `kehillah_book_court_topics_<work>` and `kehillah_book_court_readings_<work>`. Run the script after a change to the catalog's books, their reading tracks or the topics; `scripts/test_kehillah_book_court_topics.py` fails if it was forgotten.

## Found on the way, not changed

A new book of law or responsa gets its own topics **and** an order (`kehillah_sefer_author_seder_book_effect` runs for every Talmudics book, and `kehillah_sefer_record_fields_book_effect` adds the topics without removing the order). So a court cites a book of law on Loans on all of Nezikin too. [The topics spec](../spec/2026-12-14-bet-din-topics.md), section 6.4, gives such books their topics only. The line shows what the court really counts. If the order is dropped later, the line follows by itself.

## Live test

1. Open the Learning window, Books tab, as a character who knows Talmud Bavli: Nezikin. Under "Talmudics · Rav Ashi" is a line that begins "Cited at court on Education, Wine, Communal Funds" and is cut at the edge. Hover the line for the whole list, and a topic for its own tooltip. The Torah has no such line and no gap.
2. In "Other books", the dark plate behind a cited book reaches under its third line, and a book without the line is as tall as before.
3. Click Nezikin. In the Ledger's card, under "Your study", the whole list wraps over two or three lines, and the line under it links Iyyun, Pesak and Aggadah. Select a book written in this campaign and check its topics; then look at `error.log` for lines that name `kehillah_book_court`.
