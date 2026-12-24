# Books as objects, and genres without a limit

**Status: APPROVED by Daniel, 2026-12-24 ("Please go ahead design, build, test, and iterate on
this"); all three stages built. What is done is recorded in
[the build note](../implementation/2026-12-24-books-as-objects.md).**

It supersedes, in [ways of reading](2026-12-20-ways-of-reading-addendum.md) section 13:

- **"A niche takes three lasting works freely"** and the two places of a supercommentary;
- **"There is no catalogue to browse"** and "the Ledger tab does not list requirements": Daniel,
  2026-12-24, "it was good to show the requirements for these niches";
- **"The slot count is raised after measuring its boot cost"**: there are no slots any more.

It also replaces the authored slots of
[the sefer redesign](../implementation/2026-11-08-sefer-redesign-build.md), section 7. How a book
counts in a ruling stays as [Forty Bet Din cases](https://claude.ai/artifact/ThnG3EoEaZ25U8mrF5UGob)
has it: nothing here changes that.

## 1. What was wrong

Daniel: "Maybe we don't need a limit of 3 per niche. Some feel like they need to support more."

- **Three places fit no kind well.** Poetry was full in 1066. Eight codes of law had one place
  between them. Forty-one of the 69 kinds were never touched by any dated work.
- **Places were counted across all rites.** A Karaite commentary took a place from Ashkenaz.
- **Some books had no kind at all.** Rashi, Tosafot, Rabbenu Hananel and the Arukh, each on the
  whole Talmud, counted nowhere, and no player could write one.
- **"Go deeper" was impossible outside commentaries.** It compared the number of books read with a
  historical author's depth, so a poet had to read five of the five books of verse there are.
- **Thought was open to seven tenets of fifteen,** and two kinds waited for a date.
- **One hundred books at most** could be written in a game. After that a new book was "news only".

## 2. Two sorts of kind

**Books that compete.** A commentary on a text by one way of reading, a commentary on the whole
Talmud, a code of the whole law. Readers want the deepest one.

- Such a kind is **never closed**.
- A new one must go **deeper than the deepest book of that kind your own rite esteems** (standing
  Esteemed or higher). What another rite esteems does not matter.
- Where the esteemed book already reached the bottom of the text, reaching the bottom is enough.

**Books that accumulate.** Everything else: verse, responsa, law on a subject, custom, chronicles,
grammar, works of thought, glosses.

- Such a kind is **never full** and never asks its author to outdo another.
- Each has **its own subject** (section 5).

| Kind | Sort | What it asks |
|---|---|---|
| Commentary on a text by one reading | competes | the depth, as before |
| **Commentary on the whole Talmud** (new) | competes | steps of Iyyun counted across the six orders of the Bavli |
| Code of the whole law | competes | steps of Pesak counted across the six orders |
| **Book of the commandments, Rabbanite** (new) | accumulates | Pesak on two orders, Peshat depth 3 on the Torah |
| Law on a subject; responsa | accumulates | as before |
| Work of thought | accumulates | the tenet it argues for; the books of its kind |
| Verse, grammar, chronicle, prayer, custom, chain of the sages, translation, Scripture's commandments | accumulates | the books of its kind |
| Glosses | accumulates | the book glossed, read; depth in its reading |

**The whole Talmud and the code count steps, not orders.** A step is one depth in one order, so
there are thirty. Counting orders would leave no room above an author who knew all six.

**Thought is open to every tenet it can argue for.** Martyrdom, messianic hope, prophecy, the
liturgy, the Temple, study and community join the seven there were, each where it fits a form.

**No kind waits for a date.** A work of philosophy asks for works of philosophy read; before there
are any, that is wait enough. So with the duties of the heart.

**Any lasting book can be glossed:** every commentary, every code, and the books of thought that
drew commentators, historical or written in play.

## 3. A book is an object

Tested in the running game, 1.21.2, before this was written:

| Question | Answer |
|---|---|
| Can script make a book, with its own facts, while the game runs? | Yes; 300 in under a second |
| Can it carry one number for each rite? | Yes: a variable map keyed by rite |
| Does it survive saving and loading? | Yes |
| Can a window show it? | Yes: its variables, its name, and any script value asked about it |
| An **artifact**, when its owner dies without an heir? | **Destroyed** |
| A **title that nobody holds**? | Survives death, saving, loading and time |

So a book written in play is **a title of a type of its own, held by no one**
(`title_type_kehillah_sefer`). It is the *work*. Copies of it still stand on shelves, and the
author's manuscript is still an artifact that can be stolen or burned.

- **Its name** is composed when its author names it, and is the title's own name.
- **Its facts** are variables on it: author, year, place, form, kind, text, way of reading, size,
  tenets, language, topics.
- **Its standing in each rite** is a map on it, keyed by rite.
- **It goes in the same lists** the catalogue's works are in (a library's shelf, what a scholar
  has mastered). A list may hold both.
- **It is never deleted.** Section 13's "no book ever stops existing" is now true.

**The catalogue's JSON stays** as the place historical books are written. The generators still turn
it into script. Moving the 219 historical works onto the same objects is a later step this makes
possible; it would remove most of the 60 MB of text the game reads at start.

### The open book

The mod's script names each work in the names of its rules (`kehillah_lib_standing_work_rif`).
An object cannot do that. One key, **`work_book`** (built as `-`; see the build note), stands for whichever object is being asked
about, held in `scope:kehillah_bk`. The generators write one set of rules for that key, reading
the object's facts, where they used to write a hundred for the slots:

- **a rule asked about one work** saves it as `scope:kehillah_bk` and uses the `work_book` rule;
- **a rule that goes over all works** goes over the historical ones by name, then once over the
  objects in the list;
- **a window** passes the book the same way
  (`GuiScope.SetRoot(...).AddScope('kehillah_bk', ...).ScriptValue('kehillah_lib_standing_work_book')`).

## 4. The ledger

**Future Works** shows, for every kind, how much has been written instead of three places:

- a kind that competes names **the book to outdo** in your rite, and its depth;
- a kind that accumulates shows **how many** there are;
- the card lists the books, what a new one asks of you, and the historical work it could be.

## 5. Subjects from the world

Once books are objects, a subject can be anything in the game:

- **custom:** the customs of a county or a rite;
- **chronicle:** a county, a crusade, a persecution that happened in this game;
- **disputation:** against a faith or rite the author lives beside;
- **verse:** for a person, a place or a season;
- **responsa and law:** the topics the author judged.

The subject gives the book its name and its uses, and keeps two books of a kind apart: an author
does not write twice on one subject, and is drawn to subjects no book of his rite has treated.

## 6. Order of work

Each stage works on its own and is committed on its own.

1. **Genre rules** (section 2) and the Future Works page, on the slots as they are.
2. **Books as objects** (section 3): the slots go, with a migration for older saves.
3. **Subjects from the world** (section 5).
