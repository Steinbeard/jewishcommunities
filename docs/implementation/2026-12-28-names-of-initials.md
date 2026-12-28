# Names of initials (rashei tevot)

**Status: BUILT 2026-12-28, Daniel's request; seen in the game the same day.** It builds on
[books as objects](2026-12-24-books-as-objects.md#no-two-books-with-one-name-2026-12-28), which holds the rules for titles.

An author is called by his initials once a book of his is Celebrated: Rashbam, the Ran, Maharam. Some of his later
books are called by that name: *Hiddushei ha-Rashbam*.

| Question | Rule |
|---|---|
| Who earns it | a man of any Jewish faith, when a book he wrote in this game rises to Celebrated in any rite. Popular was too common: in a campaign that had run from 1066 to 1110, 48 of 66 authors had reached it, 26 were Celebrated and 6 Esteemed |
| An author who is dead | earns it too |
| A nickname he has | an everyday one (the Bearded) gives way. A name he has from history or from the mod stays: Rashi, the Rambam, ha-Nagid, the Gaon, Segan Leviyah |
| Two men with one name | another is drawn, up to three times. Then they share it: there were two Ris and three Ra'avads |
| Notice | he is told in a toast; of another man, the players of the rite that celebrates his book get a message |
| Older saves | authors whose books are Celebrated already are named once, without a notice |

## The rules for the name

| Rule | Weight | Needs | Examples from history it gives rightly |
|---|---|---|---|
| Rabbi *name* ben *father* | 70 | his father | Rambam, Ramban, Rashbam, Rashba, Ralbag, Radbaz, Ra'avad, Ra'avan, Riva, Rivash, Rivam, Rivan, Rashbash |
| The same without *ben* | 10 | his father | Rashi (Shlomo Yitzhaki), Radak (David Kimhi), Rif (al-Fasi), Rid |
| Rabbenu *name* | 10 | | the Ran, the Ri, the Rosh |
| Morenu ha-Rav Rabbi *name* | 10 | | Maharam, Maharash, Maharal |
| Rabbi *name* ha-Levi | 20 | the Levite trait | the Razah, the Ramah, the Ra'ah, the Rihal |

- 579 names. Nobody is given "Rashi" or "Rambam", nor a name that is a word already: *Rasha* (wicked), *Rabbi*,
  *Rabban*, *Rabbah*.
- Names are read by their first Hebrew letter as it is heard, from a table of 321 names in `LETTERS`. **A new name in a
  name list needs a line there;** a test finds a missing one.

## Fathers

In that campaign only 5 of the 26 celebrated authors had a father on record. An earlier draft made one up when a man
earned his name; Daniel found that odd in the middle of a game (2026-12-28). So now:

- **A man without a father is named by the rules that need none.** Those cover every letter.
- **The history files have the fathers.** Every man of ours who is alive in 867, 1066 or 1178 has one, or is on a list
  of the 56 who do not, with the reason: mostly real people whose father nobody knows, such as Rashi's father Yitzhak
  and the men Benjamin of Tudela names.

| Fathers added | Number | Where the name is from |
|---|---|---|
| Attested | 32 | the son's own name: Yitzhak ben Yaakov Alfasi, Avraham ben David of Posquieres, Eldad ben Mahli. Dates estimated |
| In our files already | 3 | Hai ben Nachshon, Hilai ben Natronai, Yehuda ben Yitzhak ben Malkitzedek of Salerno |
| Made up | 159 | their sons are made up too: representative leaders of real communities. The note in `kehillah_world_bookmark_leaders.txt` that no kinship be inferred from them still holds |

- All the new ones are dead before the start, so they are only names in the family tree; and their sons now show as
  "ben ..." where the game shows a man's father.
- They are in one table, `scripts/kehillah_fathers.py`. It writes `history/characters/kehillah_fathers.txt` and the
  line in each son's entry. **Run it after any script that regenerates leaders.** A test finds a new man without one.
- Nachshon and Hai of Sura were 14 years apart, by estimated births; now 26 (815 and 841).
- **Left out:** the base game's own men, chiefly some 70 to 90 travelling merchants at each start. Fathers for them would
  mean replacing the base game's file. Those of them who become scholars get the other names.

## Titles

Once he has the name, half the openings he is offered go before it: 12 that stand only there (*Tosafot*, *Perush*,
*She'elot u-Teshuvot*, *Sefer*), those that name a kind of book (*Hiddushei*, *Teshuvot*, *Derashot*), *Kitvei* and
*Likutei*. Such a title counts as taken when a book has the same opening and the same name of initials, whichever of
the two men wrote it. Computer scholars draw from the same offers. Rashi and the Rambam use their own.

## How it is built

- `scripts/kehillah_acronyms.py` writes the nicknames, their texts, the letter triggers and the choice by letter.
  A nickname is a fixed definition: the engine drops a dead man's variables, and has no text function that takes the
  first letter of a name.
- `common/scripted_effects/kehillah_acronym_effects.txt`: earning, the draw, the notice, older saves.
- The hook is `kehillah_standing_announce_effect`, which runs when a book moves a tier; the generator makes the twin for
  books written in play. A historical work counts if somebody wrote it in this game.
- `global list kehillah_acronym_men`: who has one. `var:kehillah_rt` on a living man is a flag of his name, for titles.
- A title keeps the name in `kehillah_bk_tk_of`, as a phrase of two words keeps its second word.

## Checked

| Check | Result |
|---|---|
| Unit tests | `test_kehillah_acronyms.py` and `test_kehillah_fathers.py` are new; the suite has the same 34 failures as before this work |
| xTiger | eight new reports, all false: it does not know the variable maps of CK3 1.21 |
| In the game, two new games at Worms | every living author without a name from history got one: 51 in the first game, 53 in the second. Rashi and Moshe ha-Darshan keep theirs. A dead author earns one too. The player is told: "Known as Rihal" (Rabbi Yitzhak ha-Levi); for this his own name, Segan Leviyah, was taken away first, so in a normal game at Worms he keeps that. The letters are read rightly for the living and the dead. No script errors |
| Titles | 47 of 356 books were called by such names: *Perush ha-Rihal*, *Sefer ha-Rashbam*, *Perushei Maharam* |
| Fathers | five men looked up in the game: four have the father the table gives, the fifth is one of the 56 without. Of 1,840 Jewish men alive in 1066, most of them made by the game itself, 292 have a father |
| Not seen | how often names are earned in a long game; the notice about another man; an older save |

`event kehillah_writing_debug.11` gives every author of a written book his name and logs them; `.12` makes the player's
latest book Celebrated.
