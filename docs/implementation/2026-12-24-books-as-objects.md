# Books as objects, and genres without a limit: what is built

**Status: all three stages BUILT 2026-12-24 and seen in the game. [Thought for any tenet](#thought-argues-for-any-tenet-2026-12-25) BUILT 2026-12-25, played 2026-12-26. [No two books with one name](#no-two-books-with-one-name-2026-12-28) BUILT and seen in the game 2026-12-28. [Who else has an inspiration](#who-else-has-an-inspiration-2026-12-29) BUILT and seen in the game 2026-12-29.** The design is [books as objects](../spec/2026-12-24-books-as-objects-and-open-genres.md).

## Stage 1: the rules for kinds of book

No kind of book is ever full. There were 91 kinds after this stage, where there had been 69; the kinds of thought
have since become one to a form ([below](#thought-argues-for-any-tenet-2026-12-25)).

- **39 kinds compete:** a commentary on a text by one reading, a commentary on the whole Talmud, a
  code of the whole law. A new one must go deeper than the deepest one the author's own rite esteems.
  `kehillah_niche_rival_<kind>` holds that mark. It counts books written in play as well as dated ones.
- **The other 52 accumulate** and never ask an author to outdo anyone.
- **The whole Talmud and the code count steps:** one depth in one order, thirty in all
  (`kehillah_steps_iyyun_value`, `kehillah_steps_pesak_value`). They ask for 12 and 10.
- **A commentary on the whole Talmud** serves as a commentary on each order of the Bavli, for study
  and in a ruling. Rashi, the Tosafot, Rabbenu Hananel and the Arukh belong to it.
- **No kind waits for a date.**
- **When a scholar of your rite passes a mark you hold an inspiration for,** a letter says so
  (`kehillah_spark.0004`). The inspiration stays and asks for more.

`scripts/kehillah_writing_niches.py` is the one place where kinds are listed. Its `COMPETES`, `STEPS`
and `REPEATS` tables say how each behaves.

### Future Works

A cell holds a book and the number written, or an empty outline. Works of thought are one table, tenets
down the side and forms across the top: first the tenets the reader or his rite holds, in bold, then any
other that a lasting book argues for. A card counts progress
in brackets.

### Checked in the game (Rashi, Troyes, a throwaway save)

| Check | Result |
|---|---|
| Rashi, with 16 steps, takes the inspiration for the whole Talmud | asks for 12, met |
| He writes it | named "The Commentary of Shlomo of Troyes on the Talmud"; two of the kind written |
| His rite comes to esteem it | the mark rises from 0 to 16; the next author there needs 17 |
| It counts for each order of the Bavli | mark 3 of 5 in Iyyun on Zeraim and on Tahorot |
| `error.log` | **not checked:** the game had stopped writing it (see the limits) |

xTiger shows no new reports. `test_kehillah_writing_flow` fails one test of 18,
`test_authored_future_work_is_visible_before_historical_date`: it looks for
`KehillahFutureComposer_<work>` in the ledger's text, which stage 3 of ways of reading had already
taken out.

### Known limits

- **Stage 1 went out with a fault in the Ledger, mended in stage 2.** In 34 places the question "is this
  filter on" had been replaced by a count of books. Groups could not be folded, the "Showing / Show all"
  strip never went away, and opening the Ledger wrote about 77,000 lines to `error.log`. The check that
  would have caught it was skipped because the log had already stopped recording. A test now guards it.
- An open Future Works page does not notice a book finished behind it. Clicking its tab refreshes it.
- The letter `kehillah_spark.0004` has not been seen arriving in ordinary play.

## Stage 2: a written book is an object

A book written in play is now a landed title that nobody holds (`title_type_kehillah_sefer`,
`common/title_types/`). It keeps its own name and facts, and there is no limit on how many a game may
have. The 100 `work_authored_NN` slots are gone, with the news-only books that came after the hundredth.

### How it is held

| What | Where |
|---|---|
| The books | the global list `kehillah_books` |
| A book's facts | variables on it, `kehillah_bk_<fact>`: author, year, place, genre, kind, form, style, reading, depth, size, topics, the text it is on |
| Its standing, reception and ceiling in a rite | maps on the rite, keyed by the book (`kehillah_standing`, `kehillah_reception`, `kehillah_ceiling`) |
| Its wear in a library, its ribbon on a shelf | maps on the library or reader, keyed by the book |
| Who has mastered it, which shelf it is on | the same lists as the historical works; the book itself is the entry |

**A rule that asks about one written book reads `scope:kehillah_bk`.** All written books share one set of
rules, and their names end in `-`: `kehillah_lib_standing_-` is the standing of the book saved as
`kehillah_bk`, where `kehillah_lib_standing_work_rif` is that of the Rif. (The spec called this shared key
`work_book`. It is `-` because that is what the game prints when it is asked for the flag name of
something that isn't a flag, so a window can ask for either sort of book in the same way.)

**A rule given a book asks first which sort it is:** `kehillah_is_book_trigger = { BOOK = … }`. Comparing a
written book with a flag writes an error each time.

### The generators

The slot rules are still generated, then turned into the shared ones. After any change to the catalogue,
run these two last:

- `scripts/kehillah_open_book.py`: script. It folds the slots' rules into the `-` rules.
- `scripts/kehillah_open_book_gui.py`: windows and text.

Both take `--check`, which `test_kehillah_open_book.py` runs. `scripts/kehillah_work_ids.py` gives every work
its number; the written books share 44.

### Older saves

`kehillah_books_carry_over`, a small widget that nobody sees, runs once when a save is opened. It turns
every used slot into a book with its name, standing, readers, copies, wear, ribbons, approbations and
bans. The monthly pulse does the same in a game that nobody plays.

### Forgetting

Once a year a book leaves the lists when no library has it, no manuscript of it is left, nobody holds it to
ransom and nobody living has mastered it. The title stays, so an old letter or record can still name it.

### Checked in the game

| Check | Result |
|---|---|
| Five books written on one day, Worms 1066 | each with its own name, facts and card |
| A save from the old rules opened | books carried over with every mark |
| The Ledger, its card, its marks, Watch, Future Works | written books listed among the historical |
| The library: shelf, ribbon, hover, full page | right |
| Study: chosen, begun, its reading event | right |
| A copy bought from another community | paid, delivered, on the shelf |
| A book given away | left our shelf for Damascus |
| A book lost with its last copy | left the lists; its name is still known |
| Written the ordinary way, from an inspiration to its title | *Petah Einayim*, a midrash on the Torah, in the Ledger |
| June 1070 to December 1072 at speed | AI authors wrote; no script errors from books |

Fourteen test files fail, by the same tests as before this work; none was added.

### Also mended on the way

- **"Write a Sefer"** opened its question behind the Learning window. The button now closes the windows in
  front of it.
- **The gift event** says which book is being given when it is one written in play.
- **The study scheme** described every library each frame while a window showed it, 36,000 lines of
  `error.log` in under two minutes. It now has one line of text.

### Known limits

- **Thirty-four options that cost communal gold show "(BUG: missing localization …)"** when the chest can't
  pay: `kehillah_library.0005` and events of crises, the mob, mutual aid, the Exilarch and the sofer. It is
  older than this work. The game has no text for comparing a named value, so each needs a line of its own.
- **`error.log` stops at 100,000 entries.** In a debug game, each saved script file and each first `run`
  adds thousands. A clean log proves something only if it is still being written.

## Stage 3: a book is about something

A chronicle, a book of customs, a disputation, a book of verse, a collection of responsa and a book of law
now each have a subject, and the subject is a thing in the game. It is chosen when the inspiration comes, so
the card already says "A memorial of the lost community of Speyer".

| Kind | What it can be about |
|---|---|
| Chronicle | a community in reach; one attacked in the last 40 years; one lost in the last 60; a crusade called in the last 50 |
| Customs | a community in reach; the author's whole rite |
| Disputation | a faith of the towns or lord near him, or of other Jews near him (Rabbanites and Karaites write against each other) |
| Verse | a season of the year; a lost community; one of his own who died in the last 20 years; his spouse, lover or friend |
| Responsa, law | the first of its topics; what he judged lately comes to mind first |

A code of the whole law, a book of the commandments, and every other kind have no subject.

### How it is chosen

- **An author never treats a subject twice.** With nothing left to write of, no inspiration comes.
- **Subjects no book of his rite treats come up more often**, three times as often at least for each kind.
- **Events come before places:** a recent attack, loss or crusade weighs more than a town. His own town weighs
  more than another's.
- When the last book of a rite on a subject is forgotten, the subject is new again for that rite.

### What it is for

- **The name.** A fourth offer stands beside the author, the pattern and the phrase: *The Chronicle of
  Paris*, *The Answer to the Catholics*. Only one book can have each. A book of rulings called by its author
  names its topic: *The Responsa of Isaac of Mainz on Sacred Scrolls*.
- **A book about a community** (its chronicle, its customs, the attack on it) is copied into its library, and
  its head thinks better of the author.
- **Songs for someone** raise their opinion of the author.
- **Laments, elegies and memorials** take away some of the author's stress.
- **A book against a faith** helps whoever has mastered it when a lord of that faith summons him to a
  disputation (`kehillah_disputation_book_odds_modifier`).

### How it is built

- `scripts/kehillah_book_subjects.py` holds the table (`ABOUT`) and writes the names and texts. The rest of
  what is generated comes from `kehillah_writing_sparks.py`, which calls it.
- `common/scripted_effects/kehillah_book_subject_effects.txt` finds the candidates. **To add a subject:** a row
  in `ABOUT` and an effect `kehillah_subject_find_<id>_effect` that calls `kehillah_subject_found_effect`.
- An inspiration, a project and a book each carry two facts, `about` (the row's id) and `subject` (the thing):
  `kehillah_spark_<slot>_about`, `kehillah_writing_about`, `kehillah_bk_about`.
- Authors and rites remember in the lists `kehillah_treated_<about>`.
- The world is remembered in `kehillah_attacked_towns` (from `kehillah_pogrom_effect`) and
  `kehillah_crusades_seen` (yearly). Both start empty, also in an older save. Lost communities were already
  recorded.
- A place is its town, a barony, so that a book is about Paris and not Isle de France.

An inspiration from an older save gets its subject the next time it is measured. A book written before has
none, and is called by its kind.

### Checked in the game

| Check | Result |
|---|---|
| Rashi, 12 or more inspirations of each kind | towns from Troyes to Mainz, nine seasons, his wife and his friend, the Catholics |
| An attack on Mainz, the loss of Speyer and a crusade for Jerusalem set by hand | most chronicles are about them |
| Heads of all communities, two disputations each | Sunnis, Catholics, Karaites, Orthodox, Rabbanites, Shi'ites and others, by where they live |
| *The Customs of Troyes*, *The Memorial of Speyer*, *The Chronicle of Paris*, *The Answer to the Catholics* written from an inspiration | named, on the shelf, right on card, report, manuscript and page |
| The chronicle of Paris | in the library of Paris; its head gains 20 opinion |
| Summoned to a disputation by King Philippe | the answer to the Catholics counts; it does not count before an Orthodox lord |
| Every community head writes at once | about 180 books with names and subjects of their own |
| All chronicles of the crusade forgotten except in Minhag Ashkenaz | only that rite still counts it as treated |
| Songs for his wife, elegies for his father | *The Songs for Chava*, and she thinks better of him; the elegies take 12 Stress |
| June 1070 to September 1073, nobody playing | the game recorded five attacks and the loss of Sijilmasa by itself; one scholar holds an idea for a chronicle of the persecution in Nihawand; Yosef of Tripoli wrote *The Rulings of Yosef of Tripoli on Food*; no script errors from books or subjects |

Unit tests fail by the same 33 names as before this work. xTiger gives nine new reports, all false: it knows
only vanilla's words for a faith, and the text it doubts (`KehillahFaithPeople`) prints right in the game.

`scripts/test_kehillah_book_subjects.py` guards the table and each fault met on the way.

### Also mended on the way

- **A written book's kind** came from an old list of eight, so a chronicle was "Commentary on the Torah" and a
  book of customs "Commentary on the Talmud". It now follows the book's form.
- **A book of verse called by its author** showed `kehillah_title_a_Poetry`. `GetFlagName` translates a flag
  whenever the game has a text of the same name, and vanilla has one called `poetry`. The Ledger got round it
  by comparing with the English word; every use now compares with the text itself, so it holds in any language
  (`shown` in `kehillah_writing_niches.py`). Of the mod's 1,480 flags, poetry is the only one shown this way
  that shares a name with a text.

### Known limits

- The lists of attacks and crusades fill as they happen. A game under way when this arrives knows only what
  comes after.
- Verse needs an author who can hold an idea for it, so most scholars write none.
- Future Works still counts kinds of book, not subjects.

## Thought argues for any tenet (2026-12-25)

Design: [section 7 of the spec](../spec/2026-12-24-books-as-objects-and-open-genres.md). A book of thought could
argue for fifteen tenets, 34 pairs of form and tenet. It can now argue for any tenet its author or his rite holds,
in any of the six forms.

| Rule | What it does now |
|---|---|
| Which tenet an idea takes | one that he or his rite holds and he has not yet argued for in that form. The old pairs are three times as likely as the others |
| Writing twice for one tenet | once in each form; a disputation may take the same tenet again |
| No tenet left | no idea of that form comes |
| Reading the book | teaches its tenet, may change the reader's mind, and moves the tenet's popularity |
| Standing, reviews, reform, citing it for a motion | read the book's own tenet, whichever it is |
| Future Works | a row for each tenet the reader or his rite holds, then for any other a lasting book argues for |
| Its plain name (2026-12-27, Daniel's request) | "The Ethics of Isaac of Worms". When he already has a book by that name, the new one adds its tenet: "The Ethics of Isaac of Worms on Pacifism", as his rite calls the tenet. The first keeps its name |

### How it is built

- **A book carries its tenet twice:** `kehillah_bk_argues` is the tenet, for rules, and `kehillah_bk_tenet` is a flag
  of its name, for windows, which can't read a tenet. Both are absent when it argues for none. An idea
  (`kehillah_spark_<slot>_tenet_is`, `_tenet`) and a project (`kehillah_writing_tenet_is`, `_tenet`) do the same.
- `scripts/kehillah_tenets.py` lists the 106 tenets, the game's 92 and our 14, and writes the rules that name one.
  **Run it with `--check` after each patch of the game.** A tenet it doesn't know can't be argued for.
- `THESES` in `scripts/kehillah_writing_niches.py` is only the leaning now. A kind of thought is its form, so there are
  63 kinds of book where there were 91.
- An author's own tenets are in the lists `kehillah_argued_<form>`.
- The rows of Future Works are the player's list `kehillah_fw_tenets`. The counts are maps, `kehillah_fw_n_<form>`,
  keyed by the tenet's flag.
- **Older saves:** `kehillah_tenets_carry_over_effect` runs once, with the carry-over of the slots.
- **The plain name:** `kehillah_book_name_taken_trigger` finds another book with the same kind and town, by him or a man
  of his name, that also goes by its plain name ([below](#no-two-books-with-one-name-2026-12-28)). `kehillah_book_name_effect` then takes `KEHILLAH_BOOK_TITLE_1A` (`_1AB`
  without a town), and the naming event shows the same through `kehillah_title_tenet`. Names are written down once,
  so books in older saves keep theirs.

### Checked

| Check | Result |
|---|---|
| Unit tests | the same 31 failures as before this work; 10 new tests, `test_kehillah_open_tenets.py`, pass |
| xTiger | new reports only for script of CK3 1.21 that it doesn't know (variable maps), and for tenets passed to `can_pick_personal_tenet`, which the game's own files do too |
| In the game, new game at Worms, 2026-12-26 | six forms written, each with the right tenet; a second book of ethics took another tenet, and a fourth found none left. Pacifism, which the author held and his rite did not, was argued for in five forms. A courtier read one and leaned towards its tenet; a computer ruler read one and took its tenet up. Future Works counts the books rightly, and a click on a cell logs no error |
| In the game, older save, 2026-12-26 | a campaign of 1108 with 99 written books and 108 ideas in hand: every idea for a tenet kept it. None of its books or drafts was one of thought, so one book was put back into its old form by hand and carried over: tenet, form, the author's list and the world's count all right |
| The plain name, 2026-12-27 | seen in the game 2026-12-28: "The Ethics of Yitzhak of Worms", then "The Ethics of Yitzhak of Worms on Covenant Community"; the naming event, the report and the manuscript show the same. Right too without a town, and the plain name stays when the first book is from another town or is called by a phrase. No new errors. The first run crashed while paused (`0xc0000409`, the address of a crash of 24 December, before this change); the same steps again ran without it. One game leaves about 2 GB of this computer's memory limit free, the likely cause |
| Not seen | a book for a tenet of another mod (it can't be argued for, by design); ten years of the computer's scholars choosing their own tenets |

`event kehillah_writing_debug.6`, `.7` and `.8` write the books, open the table and have one read.

Playing it showed what the tests had not:

- **`save_scope_value_as` with a flag read from a variable fails** ("Value of wrong type"); only a flag written out
  works. Every book was counted under one broken key until the scope was saved with
  `var:x = { save_temporary_scope_as = y }`. A test looks for it now.
- Saving a temporary scope under the name of a permanent one logs an error. `kehillah_tenet_asked` is temporary
  everywhere now.
- Only a ruler can know a tenet. `add_known_tenet` does nothing for a courtier, who can only lean towards it or hold it.
- A disputation answers each rival faith once, the older rule of subjects. Where one rival faith is near, there is
  one disputation to write, whatever tenets are left.

## No two books with one name (2026-12-28)

Daniel's request. In a campaign that had run to 1110, 104 books had been written in 44 years and all had different
names, but the Hebrew ones had run out: each opening ("Divrei ...") and each phrase ("Lev Tov") was crossed off for the
whole game as soon as it was *offered*. The twenty openings were gone by 1079, after nine books had taken one, and
from then on nearly every book was "The Novellae of X of Y on Z". A game from 1066 to 1453 would write about 900.

| Name | How many there are | When it counts as taken |
|---|---|---|
| By its author: *The Ethics of Isaac of Worms* | every first name, town and kind | another book of that kind and town by anyone of his first name. A book of thought then adds its tenet; otherwise the name is not offered |
| An opening on his name: *Divrei Isaac*, *Iggerot Isaac* | 70 openings: 47 for any book, 23 that say what the book is and go on such books only (*Hiddushei*: Talmud, *Shirei*: verse). With the 210 men's names of our lists, about 14,700 | a book with that opening by anyone of his first name |
| An opening on his initials: *Hiddushei ha-Rashbam* | for authors [known by their initials](2026-12-28-names-of-initials.md) | a book with that opening on the same initials |
| A phrase: *Lev Tov*, *Sha'arei Binah* | 63 picked by hand and 3,589 put together from two words: 30 beginnings ("Gates of") and 12 endings for each of ten groups of kinds ("Understanding") | any book has it, whoever wrote it. The historical books' titles are never given |
| By its subject: *The Chronicle of Paris* | one for each thing it can be about | a book on that subject has it. *The Elegies for Meir* is taken by any Meir |
| *Glosses on X* | one for each book | later glosses are *The Glosses of Isaac on X*. If a man of his name has glosses on X too, he is offered the other names |

- **An offer that nobody takes stays free,** and a forgotten book's name is not given again.
- **There is no limit in the engine.** A name is text, composed once when the book is named. More openings and
  endings are one line each in the tables.
- **What a computer scholar picks** is as before: his own name, an opening or a phrase, one in three each; the subject,
  where there is one, as often as those three together.

### How it is built

- `PATTERNS`, `PATTERNS_OF_KIND` and `PHRASES` in `scripts/kehillah_writing_niches.py`; the two halves of the composed
  phrases, `HEADS` and `TAILS`, in `scripts/kehillah_book_names.py`, which writes the drawing and the checks. A phrase of
  two words keeps the second in `kehillah_bk_tk_of`.
- **Drawing:** `kehillah_title_offers_effect` draws, asks whether the title is taken, and draws again, up to twenty
  times. It also notes whether his own name (`kehillah_title_own`) and the subject (`kehillah_title_told`) are free. The
  naming event only reads those: a shown option reads its whole rule on every frame.
- **The checks** are in `kehillah_book_object_triggers.txt` and read `kehillah_books` and the new list
  `kehillah_books_past`, the forgotten books. First names are compared with `has_first_name`, which also takes Isaac and
  Yitzhak for one name.
- `kehillah_same_work_trigger` now knows a forgotten book for a book. Before, it compared one with a historical
  book's flag, which the engine writes as an error.
- **Known limits:** books in older saves keep the names they have. While the naming event is open, a computer
  scholar could take the very name it offers; nothing guards against that.

### Checked

| Check | Result |
|---|---|
| Unit tests | `test_kehillah_book_names.py` is new; the suite has the same 34 failures as before this work |
| Names against each other | no two composed phrases are the same, and no opening on a man's name makes a phrase |
| xTiger | no new reports |
| In the game, two new games at Worms, 2026-12-28 | 356 and 378 books written by some 55 authors: every name different, none blank or a raw key. `has_first_name` works with a dead author and a forgotten book. The naming event offers a name of each kind, and the report and the manuscript show the one picked |
| The rules, by script, third game | glosses on one work by a second man are free, by the same man they are not; an opening counts as used only for authors of the same first name; 263 more books, no name twice |

`event kehillah_writing_debug.9` has every community head write up to three books at once; `.10` logs the name of every
book there is or was, one a line.

## Who else has an inspiration (2026-12-29)

Daniel asked whether Future Works could show who holds an inspiration, and chose every living scholar, not
only those the player knows.

- **The grid:** a grey quill at the top left of a cell means another scholar has an inspiration for that kind.
  The player's own is at the top right, so both can show. The cell's tooltip says it too, and the legend names it.
- **The card:** "Who else has an inspiration" stands between "Who has written one" and "What it asks of you". Each
  row has a portrait, a name, a place and how near the scholar is: writing it now, ready, or how many things are missing.
  The nearest come first.
- **Works of thought** go by form and tenet. A tenet only another scholar has in mind gets a row of its own, last.
- **Glosses** have no cell in the grid, so an inspiration for one does not show.

How it works:

- The global list `kehillah_inspired_writers` holds everyone with an inspiration. `kehillah_spark_store_effect` adds
  to it and `kehillah_spark_clear_slot_effect` takes out a scholar with none left. Opening the Ledger drops the dead.
- A game from before this has no list, so the first opening of the Ledger asks every living character, once
  (`kehillah_inspired_writers_found`).
- Choosing a kind measures those scholars again, because the yearly measure reaches rulers and community leaders only.
  Another player's places are not measured, since that can send him a message.
- "Writing it now" is a writing project under way on that inspiration, or a patron paying for it.
- `scripts/kehillah_generate_future_works.py` (`others_effects`) and `scripts/kehillah_writing_sparks.py` write the
  script. The window is edited by hand. Running those generators alone undoes what `kehillah_open_book.py` does after
  them, so only their changed lines were merged into the live files.

xTiger shows no new reports, and the five test files that read these generators give the same results as before.

Seen in the game (Worms 1066, 15 scholars given ideas by the console, 2026-12-29):

- The grid's quills and the cards I compared name the same scholars as `event kehillah_writing_debug.13`, which logs the
  whole list. The kind with the most, a midrash on the Torah, listed 12.
- The legend, the tooltip, an empty list ("No one yet."), a row for a tenet only another scholar argues for, and a click
  on a name all work. `error.log` had nothing from this page.
- Afterwards the quills moved from the corners of a cell to beside its book, since in the wide cells of the Talmud they
  seemed to belong to no column, and "A book of the commandments", which was cut off, lost its article. **Neither change
  has been seen in the game.**
- Not seen: "Writing it now", a save from before the list, and two players.
- A long list pushes "What it asks of you" far down the card.
