# Books as objects, and genres without a limit: what is built

**Status: Stage 1 BUILT 2026-12-24 and seen in the game. Stages 2 and 3 are not built yet.** The
design is [books as objects](../spec/2026-12-24-books-as-objects-and-open-genres.md).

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

- **Script errors at run time are still unchecked for stage 1.** The game stops writing `error.log` after
  about 109,000 lines, and the notes on unused names from repeated reloads had filled it before these
  checks. Three errors made on purpose left no line. It needs a look after the game is next restarted.
- An open Future Works page does not notice a book finished behind it. Clicking its tab refreshes it.
- The letter `kehillah_spark.0004` has not been seen arriving in ordinary play.
