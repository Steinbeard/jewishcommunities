# The author's modifier

**Status:** built 2026-12-30 at Daniel's request. Source tests pass; xTiger reports only `show_base_value`, which is false (it is built for 1.20). Not yet seen in the game. Needs a restart.

Daniel asked for more reward for writing books. His design: ordinary books stack into one modifier, which is replaced by
a wider one as the author takes up new genres, says how many books he has written, and grows with their number and
quality. It follows [merged modifiers](2026-12-30-merged-modifiers.md). Ten historical great works have
modifiers of their own. A dynasty legacy earned by writing waits.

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
- A historical work that is not one of the ten below, as an illustrious book.
- Books of living authors in an older save, once, at the next yearly update. Quality is read from the manuscript; a book
  without one counts as a masterwork.

## The ten great works

Whoever writes one gets its modifier for life, whatever Posek or Darshan he already is, and his house gets a smaller one
for good. They add up: a man who writes two has both.

| Work | The author's modifier | Gives | The house |
|---|---|---|---|
| Halakhot of the Rif | The Law Made Short | +4 Stewardship, +10 same-faith opinion | +1 Stewardship, +3 same-faith opinion |
| Duties of the Heart | Duties of the Heart | +1 Learning, +1.5 Piety a month, +30% stress loss | +0.2 Piety, +10% stress loss |
| Kuzari | Teacher of the Khazar King | +3 Diplomacy, +10 different-faith opinion, +1 Prestige a month | +1 Diplomacy, +0.2 Prestige |
| Mishneh Torah | One Code for All Israel | +3 Stewardship, +2 Learning, +1 Prestige a month | +1 Stewardship, +0.2 Prestige |
| Guide of the Perplexed | Guide of the Perplexed | +4 Learning, +10 different-faith opinion, -5 same-faith opinion | +1 Learning, +3 different-faith opinion |
| Book of the Pious | Teacher of the Pious | +2 Piety a month, +5 courtier and guest opinion, +15% stress loss | +0.3 Piety |
| Zohar | Keeper of the Zohar | +4 Intrigue, +1 Piety a month, +10% stress loss | +1 Intrigue, +0.2 Piety |
| Tosafot | Master of the Tosafot | +4 Learning, +15% Learning experience | +1 Learning, +5% Learning experience |
| Arba'ah Turim | Four Rows of the Law | +3 Stewardship, +1 Learning, +1 Prestige a month | +1 Stewardship, +3 same-faith opinion |
| Ramban on the Torah | Reader Beneath the Verse | +3 Learning, +1 Intrigue, +0.5 Piety a month | +1 Learning, +0.1 Piety |

- Rashi's two commentaries are left out: his story already rewards writing both, for him and his house. Each also counts
  as an illustrious book.
- The Rambam's *Great Eagle*, for finishing his story, comes on top of the Mishneh Torah's.
- The Zohar's text says that the author wrote it himself and claims he copied it.
- The choice of ten and all the numbers are first drafts: `GREAT` in `scripts/kehillah_author_rewards.py`.

## How

- `kehillah_author_count_book_effect` keeps `kehillah_author_books_<genre>` and `kehillah_author_points_<genre>` on the author.
- `kehillah_author_refresh_effect` takes the old modifier off and gives the right one. A scale is read only when the
  modifier is given.
- A great work is rewarded when `kehillah_wk_work_<key>_author` is this author and he lacks its modifier
  (`kehillah_author_great_work_due_trigger`).
- Once in each game (`kehillah_author_seed_great_effect`), living authors of historical works get what is due: those of an
  older save, and those who wrote before the start, such as Binyamin of Tudela in 1178.
- The count is made in the hidden finishing event, before the report opens, so that the option's tooltip shows the new size.

## What to look at

`event kehillah_writing_debug.14` on a character counts four books and logs FAILED if a modifier or level is wrong. It
forgets the books he had, so use a test save.

1. After it, hover *Posek, Darshan, and Philosopher*. **Does it list "2 books of Talmudics" and so on?** This is the same
   open question as for Communal Taxes. If only the totals show, the count needs another place.
2. Finish a book: the report says how many books you have written, and its option shows the modifier.
3. Finish a book in a second genre: the old modifier is gone and the wider one is there.
4. In an older save, after the new year, an author with finished books holds the modifier.
5. `event kehillah_writing_debug.15` on someone with a house gives all ten, and logs FAILED for any that is missing. Hover
   them on him and on the house. Use a test save.
6. Write a great work: the report's option shows both modifiers, and the house has its own.
