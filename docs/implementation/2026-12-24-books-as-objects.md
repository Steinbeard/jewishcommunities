# Books as objects, and genres without a limit: what is built

**Status: all three stages BUILT 2026-12-24 and seen in the game.** The design is [books as objects](../spec/2026-12-24-books-as-objects-and-open-genres.md).

## Stage 1: the rules for kinds of book

No kind of book is ever full. There are 91 kinds where there were 69.

- **39 kinds compete:** a commentary on a text by one reading, a commentary on the whole Talmud, a
  code of the whole law. A new one must go deeper than the deepest one the author's own rite esteems.
  `kehillah_niche_rival_<kind>` holds that mark. It counts books written in play as well as dated ones.
- **The other 52 accumulate** and never ask an author to outdo anyone.
- **The whole Talmud and the code count steps:** one depth in one order, thirty in all
  (`kehillah_steps_iyyun_value`, `kehillah_steps_pesak_value`). They ask for 12 and 10.
- **A commentary on the whole Talmud** serves as a commentary on each order of the Bavli, for study
  and in a ruling. Rashi, the Tosafot, Rabbenu Hananel and the Arukh belong to it.
- **Thought** is open to fifteen tenets, 32 kinds. No kind waits for a date.
- **When a scholar of your rite passes a mark you hold an inspiration for,** a letter says so
  (`kehillah_spark.0004`). The inspiration stays and asks for more.

`scripts/kehillah_writing_niches.py` is the one place where kinds are listed. Its `COMPETES`, `STEPS`
and `REPEATS` tables say how each behaves.

### Future Works

A cell holds a book and the number written, or an empty outline. Works of thought are one table, tenets
down the side and forms across the top, with the tenets the reader holds in bold. A card counts progress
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
