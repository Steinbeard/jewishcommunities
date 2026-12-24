**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what step 3 of [three pillars, three behaviours](../spec/2026-12-24-three-pillars-three-behaviours.md)
(its section 6) and stage 3 of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md) really do, and where they
depart from the spec. Seen in game: the
three cards, all nine lines of a full record, the three guests, and what the Dayyan's teaching brings. Soaked for nine
years without a player: the middle community rose from 328 to 450, five of 59 were Far-Famed and none higher, and Danger
stayed low (middle value 23). Lucena (904) and Worms (890) had come to lead their rites and to be followed. Not seen: the
letter from Jerusalem.

# Three pillars, step 3: Greatness as a record

## What it reads

**Greatness is what the community is known for.** It keeps no points from events and never fades. It has two parts.

**The living, 330 at most.** They count while they are here.

| What the card says | What it is |
|---|---|
| "We have learned Rabbis" | The learning of the leader and his Dayyan |
| "Scholars work among us" | Scholars in their posts, and families whose calling is study |
| "Our shelves are well stocked" | The library. A charter that asks for a licence cuts it by a third, and one that forbids the Talmud ends it |

**The record.** Each further achievement of a kind counts for less.

| What the card says | What joins it |
|---|---|
| A book, by name: "Sefer ha-Yashar was written here" | A book finished here, by its standing |
| "Our students lead other communities" | Students of our yeshiva who lead or judge elsewhere |
| "Others follow our rulings" | Followers. They can leave |
| "Other courts cite our rulings" | A ruling of a great sitting of the court |
| "Scholars have gathered here" | A synod's ordinance, a kallah |
| "We stood firm, and it is remembered" | An accusation answered, a trial won, a town that would not convert |
| "Rulers send for our scholars" | A translation or lessons done for a lord (contracts, stage 3) |
| "We founded other communities" | Settlers we sent, and refugees who settled |
| "We have a Yeshiva" | While we do |
| "The Exilarch sits here", "A Gaon sits here", "The head of the rite sits here" | While he does. See [The offices](#the-offices) |
| Great teachers: "Yaakov ben Yakar taught here" | See [Great teachers](#great-teachers) |
| What else the town was known for at the start: "Princes sent here for physicians" | Written once, by name for the towns in `LEGACY` in `scripts/kehillah_record_build.py`, and by size for the rest |

**At the start of 1066** Worms, Fustat, Jerusalem, Mainz and Lucena stand highest (540 to 575, Well Known). The middle
town has 330. Nobody starts Far-Famed. One achievement of each kind took Worms from 640 to 790 in a test, and five of each
to 970.

## The offices

Daniel, 2026-12-24: "Instead of making baghdad always have the exilarch bonus as a static bonus, let's make it dynamic based
on the ruler ACTUALLY holding the exilarchate. Likewise for a gaonate (replacing the head of rite bonus with a slightly
stronger bonus)."

| Who sits here | Greatness | |
|---|---|---|
| The Exilarch | 200 | From the day he takes the title, confirmed or not. This is what Baghdad had for nothing |
| A Gaon | 100 | The learned leader of a geonic academy. It stands in for the head of the rite's line, never beside it |
| The head of a rite who is no Gaon | 80 | As before: Rabbenu in Ashkenaz, for one |

The line goes when the office is lost or stands empty, and appears where the next holder sits. Baghdad itself is now
known for its scholars or, from 1000, for the academies that moved there (130).

## Great teachers

Daniel's idea: one line for all of them, and each named on hover.

- **Who:** the teacher the town was known for at the start, and every leader or Dayyan who dies here with Learning 20 or more
  and is ordained, or a Karaite. The community hears of it, and he joins at once.
- **How much:** the town's old teacher as before; the others up to 160 together, the first one 40.
- **The card** names him while there is only one, then says "Great teachers taught here".

## The names on hover

In the player's own community the lines for great teachers, rulings, gatherings, stands, rulers we served and
communities we founded each open a list on hover: the last four, with the year, and "And others before". For other
communities the line stands alone, because the game cannot tell a hover which community it was opened from. The words are in
`NAMED` in `scripts/kehillah_record_build.py`. The game forgets some of the dead in time; the line then says "A teacher who
died in 1102".

## What it does

- **Guests come,** from Well Known up, about once in five, three or two years. A trader with news, a pilgrim on
  the way to the Land of Israel, and a scholar with a book our shelf lacks. Each is a real person from another community,
  most often one nearby. They leave trade, questions of law, a letter from Jerusalem, or the book.
- **Students:** more come to our yeshiva, and it has one place more for every 50 points (it was every 5).
- **Synods and the Sanhedrin:** undecided delegates lean toward a famous host, and his chance to be chosen Nasi grows.
- **Contracts:** Greatness sets how great a lord's work for scholars is.
- **Danger,** as before: a great name draws attention.

## Who sends questions of law

Fame no longer matters. Another leader writes to his own or his Dayyan's teacher, to the head of his rite, to the
community whose rulings his follows, or to a greater yeshiva not far away.

## What events do now

- **Nothing writes to Greatness except the record.** Events that did now give Prestige, Piety or Learning experience.
- **The Dayyan's teaching task** brings a student, a community that begins to follow our rulings, a sermon repeated in
  another town, or the last page of a tractate. Each no more than once in five years.
- **Buildings, families, age and friends at court** no longer count. Five buildings got a use instead:

| Building | Now |
|---|---|
| Bet Din Chamber | Losers refuse the court's rulings less often |
| Book Room | Books last twice as long |
| Responsa Office | Communities that follow our rulings don't drift away |
| Genizah, Students' Hall, Copyists | As before; their texts now say it |

- **A community at the ruler's own seat** is offered work more often, instead of getting points from the court.

## Where it departs from the spec

| Spec | Built | Why |
|---|---|---|
| Teachers, rite heads and followed communities get letters | A greater yeshiva nearby gets them too | A leader who never studied anywhere had nobody to ask |
| The number of families stops counting | Families of scholars still count a little | Their texts promise it, and scholars are what a town is known for |
| A ruling can be overturned | It can't | No court in the game overturns another's landmark ruling |

## Mended on the way

- **Someone who comes to live with us** (this step's guests, and the appeals) is moved by a hidden event. In an option, the
  move ran in every frame of the tooltip and wrote tens of thousands of errors.
- Two small old errors: a student sent to the court he already lives in, and Petahiah's event without its icon.

## For whoever tests

| Event | What it does |
|---|---|
| `kehillah_pillar_debug.1` | Logs what Greatness reads |
| `kehillah_pillar_debug.3` | A gathering joins the record |
| `kehillah_record.0010`, `.0020`, `.0030` | The three guests. Each waits four years; remove `kehillah_guest_trader_recent`, `_pilgrim_recent` or `_scholar_recent` from the title to see it again |
