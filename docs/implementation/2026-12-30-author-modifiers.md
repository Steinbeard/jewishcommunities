# The author's modifier

**Status:** built 2026-12-30 at Daniel's request. Source tests pass; xTiger reports only `show_base_value`, which is false (it is built for 1.20). Not yet seen in the game. Needs a restart.

Daniel asked for more reward for writing books. His design: ordinary books stack into one modifier, which is replaced by
a wider one as the author takes up new genres, says how many books he has written, and grows with their number and
quality. It follows [merged modifiers](2026-12-30-merged-modifiers.md). Two pieces wait: named modifiers for historical
great works, and a dynasty legacy earned by writing.

## The modifier

An author holds one of seven, for life. The name lists what he has written in.

| Has written in | Called | Each level gives |
|---|---|---|
| Talmudics | Posek | +1 Stewardship, +2 same-faith opinion |
| Parshanut, with poetry, grammar and chronicles | Darshan | +1 Learning, +5% Learning experience |
| Machshavah | Philosopher | +1 Diplomacy, +3 different-faith opinion |

*Posek and Darshan* gives both lines, *Posek, Darshan, and Philosopher* all three. Every line uses the same level, because
a modifier has one scale. So the first book in a new genre brings that genre's bonus at the author's full level.

A masterwork is 1 point, a famed book 2, an illustrious one 3. All his books count together:

| Points | 1 | 2 | 3–4 | 5–6 | 7 or more |
|---|---|---|---|---|---|
| Level | 1 | 2 | 3 | 4 | 5 |

The numbers, the cap at 5 and the choice of skills are first drafts, and are at the top of
`scripts/kehillah_author_rewards.py`.

## What counts

- A book of the author's own, by anyone, AI included. The finished-book report shows the modifier in its option.
- A volume of responsa compiled by decision, as Talmudics.
- **Not a historical great work.** Until those have their own modifiers, writing one gives no lasting modifier, and an
  ordinary book does.
- Books of living authors in an older save, once, at the next yearly update. Quality is read from the manuscript; a book
  without one counts as a masterwork.

## How

- `kehillah_author_count_book_effect` keeps `kehillah_author_books_<genre>` and `kehillah_author_points_<genre>` on the author.
- `kehillah_author_refresh_effect` takes the old modifier off and gives the right one. A scale is read only when the
  modifier is given.
- The count is made in the hidden finishing event, before the report opens, so that the option's tooltip shows the new size.

## What to look at

`event kehillah_writing_debug.14` on a character counts four books and logs FAILED if a modifier or level is wrong. It
forgets the books he had, so use a test save.

1. After it, hover *Posek, Darshan, and Philosopher*. **Does it list "2 books of Talmudics" and so on?** This is the same
   open question as for Communal Taxes. If only the totals show, the count needs another place.
2. Finish a book: the report says how many books you have written, and its option shows the modifier.
3. Finish a book in a second genre: the old modifier is gone and the wider one is there.
4. In an older save, after the new year, an author with finished books holds the modifier.
