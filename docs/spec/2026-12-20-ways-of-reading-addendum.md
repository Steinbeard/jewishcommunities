# Ways of reading: addendum to the study rework

**Status: BUILT 2026-12-21, with departures listed in the [implementation note](../implementation/2026-12-21-ways-of-reading.md). The original status follows.**

**Status: PROPOSAL, not built, 2026-12-20 (Daniel: "Write the addendum").** Nothing here is in the
code. It records a design conversation of that day, with Daniel's words where they set a decision.
**Decisions recorded 2026-12-21 in section 12, which wins over the sections before it.** The build
order is in [the overnight build brief](../iteration/2026-12-21-overnight-build-brief.md).

It is a dated addendum to [the study rework](2026-12-14-study-rework.md) (approved, mostly built)
and to [reading traditions](2026-12-10-reading-traditions.md). In content it supersedes:

- the study rework's track sets for Nevi'im and Ketuvim, and its Homiletics reading;
- study rework D5: the allegorical philosophy books no longer teach Remez on the Torah;
- the "Rabbinic only" revision of [the Canon doctrine](2026-12-13-canon-doctrine.md), which removed
  the Scripture Alone, Samaritan and Orit canons;
- the sermon rules of [citations and sermons](2026-12-20-citations-and-sermons-read-depth.md),
  section 2, and its open question 3;
- one row of the spark table in [sefer writing](2026-12-20-sefer-writing-and-study-depth.md).

Those documents are not edited beyond a dated pointer to this one.

## 1. Why

Daniel: "I feel like we could make this system easier to understand."

The build has twelve readings. Three of them open almost nothing:

| Reading | Tracks on core texts | Its tenet |
|---|---|---|
| Devotion | the Orit only | Sacred Liturgy, Asceticism |
| Philosophy | none | Reasoned Theology (shared with Remez) |
| Mysticism | none | Esotericism (shared with Sod) |

Homiletics has tracks on Nevi'im and Ketuvim only, no tradition holds it as a base reading, and it
does nothing outside study. The catalog already strains against it: Pesikta de-Rav Kahana, Tanhuma
and Leviticus Rabbah are filed as midrash and had to be given Homiletics bonuses.

## 2. The model: six ways, named by where they are read

A **way of reading** has one name on each kind of text. The player sees one grid in place of twelve
names.

| Way | On Scripture | On the Talmud | On books of thought |
|---|---|---|---|
| Plain sense | Peshat | Iyyun | |
| Derash | Midrash | Aggadah | |
| Philosophy | Remez | | Philosophy |
| Hidden | Sod | | Mysticism |
| Law | | Pesak (Tradition, for a branch with no Talmud) | |
| Devotion | Devotion (Ketuvim; see question 1) | | Devotion |

Each cell is still its own thing to open. The row tells the player that Iyyun is the plain-sense
method applied to the Talmud; it does not make opening one open the other.

**In the code this is smaller than it looks.** Today's reading ids map one to one onto the cells:
`pshat`, `iyyun`, `midrash`, `aggadah`, `remez`, `philosophy`, `esoteric`, `mysticism`, `pesak`,
`tradition`, `devotion`. No ids are merged. What changes:

- `homiletics` is removed (section 4);
- the six rows replace the five families as the grouping, name and colour shown;
- Devotion gains a cell on Scripture if question 1 is answered yes.

Merging ids was considered and rejected. A merged Philosophy/Remez id would open the Torah's Remez
track to every Karaite, whose base reading for books of thought is Philosophy. Daniel: "Karaite
could have Remez on philosophy but not on Parshanut".

## 3. One rule for what is open

A cell is open to a character when any of these holds:

1. **The rite gives it.** A tradition's base readings are unchanged: one per genre, and each is
   already a single cell.
2. **A tenet favours it,** the rite's or the character's own. A tenet favours the cells it favours
   today, which is usually a whole row:
   - Reasoned Theology: Remez and Philosophy.
   - Esotericism: Sod and Mysticism.
   - Scholarly Study: Midrash, Aggadah and Iyyun.
   - Religious Law: Pesak and Tradition.
   - Literalism: Peshat.
   - Sacred Liturgy and Asceticism: Devotion.
3. **A book taught it.** A book teaches the cell for the kind of text it is about.
4. **A teacher taught it,** as built.

A branch may forbid a cell, and a rite may discourage one (section 6).

### Remez on the Torah

Daniel: "Maybe holding philosophical reasoning as a tenet making it accessible makes sense as the
bridge. That way it can't emerge too early for someone like Rashi, but would come out of the
Sephardic context like it did historically."

- **The tenet is the bridge.** Reasoned Theology, held by the rite or taken personally, opens Remez
  on the Torah. The Read event already offers a book's tenet to a reader it persuades.
- **The philosophy books teach Philosophy, not Remez.** This reverses study rework D5 for six
  books: the Guide, Ibn Tibbon's translation, Mekor Hayyim, the Theology of Aristotle, Philo's
  Allegorical Treatises and Milhamot ha-Shem. Their study bonuses to the Torah's Remez track stay.
- **A commentary on Scripture written in Remez teaches it.** None is in the catalog. Under the
  [writing proposal](2026-12-20-sefer-writing-and-study-depth.md), a Sephardi scholar deep in Remez
  writes one, and that book carries the way to readers elsewhere. Sod already travels this way
  through Ramban's commentary.
- **Sod follows the same pattern** with Esotericism and the mysticism books.

Daniel also raised a chance of crossing over from wide philosophy reading: "reading Aristotle and
Plato give you a chance of having the idea for Parshanut". A version was drafted (from the second
philosophy book read, about 10% per book). It is **not** in this proposal, because it adds a fifth
door with its own roll and the tenet already carries the story. It is question 2.

### Will everyone learn everything?

Opening is cheap by design; depth is the constraint. The study rework calls one Torah track taken
to the top "a lifetime's work". A cell that is merely open gets no bonus, against +3 where the rite
holds it and +10 where a tenet favours it. No soak has measured how many steps a lifetime allows.

## 4. Homiletics folds into Midrash

Daniel: "maybe we should make Midrash take the place of homiletics for all of tanakh... If Neviim
and Ketuvim only support 3 we can make Sod the hardest to get on those".

| Text | Tracks today | Proposed |
|---|---|---|
| Torah | Peshat, Remez, Midrash, Sod | unchanged |
| Nevi'im | Peshat, Midrash, Homiletics, Sod | Peshat, Midrash, Sod |
| Ketuvim | Peshat, Midrash, Homiletics | Peshat, Midrash, Sod (and Devotion, question 1) |

What follows from it, with a recommendation for each:

| Matter | Today | Recommended |
|---|---|---|
| Sod on Nevi'im and Ketuvim | Nevi'im only | both, with -5 to the step chance (starting value) |
| Covenant Community | favours Homiletics | strengthens sermons directly, one level of sermon depth (question 3) |
| Pesikta de-Rav Kahana, Tanhuma | teach Homiletics | teach Midrash |
| The Kuzari | teaches Homiletics | teaches Devotion (question 4) |
| Homiletics bonuses in the commentary table | small, on Nevi'im and Ketuvim | become Midrash bonuses on the same text, keeping the larger where a book has both |
| Preaching books (liturgy, ethics, poetry) | small bonus to Homiletics, Aggadah, Devotion | Aggadah and Devotion |
| Lasting reward of the track | Diplomacy | Midrash keeps monthly Piety; Diplomacy comes from Aggadah and Devotion |
| Depth already earned | Homiletics depth per text | becomes Midrash depth on that text, keeping the higher |
| Breakthrough passages | written for Homiletics | dropped; Ketuvim needs new Sod passages |
| Mid-course study moments | one for Homiletics | folded into Midrash's |

One cost: a preacher stops being a distinct build among Rabbanites, since every Rabbanite studies
Midrash. Aggadah remains the specialist route.

## 5. Sermons, revised

This replaces the "sermon depth" rule and the "+1 level for Homiletics" rule of the sermon
proposal. The subject-to-text table and the 10 + 4 per level base are unchanged.

- **Sermon depth is the preacher's Midrash depth on the subject's text.** Where his branch forbids
  Derash, it is his Peshat depth.
- **Aggadah depth may be used in its place** for every subject except the weekly portion.
- **Sod, Remez and Pesak never count.**
- **No bonus level.** Open question 3 of the sermon proposal is withdrawn.

Every Rabbanite can therefore preach from a track he holds from the start.

## 6. Forbidden and discouraged

Daniel: "Maybe characters should be able to accept a rejected rite but it gives them a ton of
spiritual unfulfilment and maybe piety or counts as a sin and has cherem risk?" And: "Maybe
rejected and discouraged readings should be separate."

Each cell has one position per rite, on one ladder: **Favoured, Held, Not held, Discouraged,
Forbidden.**

| Level | Comes from | Studying it anyway | Changes? |
|---|---|---|---|
| Forbidden | the branch: no Oral Torah means no Derash (Midrash, Aggadah) | a severe loss of Spiritual Fulfillment and a major loss of Piety on accepting; every step costs Piety where it would pay it; every step gives the cherem experience a Banned book gives; the Heterodox Reader mark | only by leaving the branch |
| Discouraged | a doctrine of the rite (below) | steps pay no Piety; -10 to the step chance (starting value); scholars of the rite think less of him | by reform, or a Synod motion |

- **Today a forbidden cell is a hard wall.** The Read event hides the "persuaded" option. Under
  this proposal the option shows, with its costs in the tooltip through the game's own effect
  lines.
- **A forbidden cell shows as foreign on the card,** a state the build already has for converts.
- **Follow-up, not in this proposal:** deep study of a forbidden way offers conversion to a rite
  that holds it.

### The doctrine for discouraged study

A new rite doctrine group, working name **Guarded Study**, with three doctrines:

- **No Restriction** (the default);
- **Wary of Philosophy:** discourages Philosophy and Remez;
- **Wary of the Hidden:** discourages Mysticism and Sod.

A rite cannot hold a tenet that favours a way together with the doctrine against it. The
rationalist side needs no doctrine; it is the tenets.

The history this carries: the bans of 1232 and 1305 on philosophy. The second was limited to those
under twenty-five and was contested at once, which is a discouragement and not a wall.

**Changing it in play.** The Synod already has a motion that changes a rite doctrine
(`flag:rite_doctrine` in `kehillah_synod_effects.txt`, used for the marriage ruling). A Guarded
Study motion would reuse it.

The stance stays out of the Canon. If the Canon carried it, three Rabbinic canons would become
nine.

## 7. The branch doctrine, renamed

Daniel: "We should probably reflavor the halakha authority/kohenimic authority etc right? It
doesn't really capture the core of the divides".

The game's group is "Halakha Authority", described as schools of thought "on how to properly
interpret the Halakha". Its entries have these problems:

| Doctrine | The game's text | Problem |
|---|---|---|
| Rabbinic | "All Rabbinic belief is codified in the Babylonian Talmud" | contradicts the Canon of the Land of Israel |
| Toraic | rabbis "interpret the Torah's literal meaning" | Karaites have sages, not rabbis |
| Samaritan | they "reject the authority of the Torah altogether" | wrong: they hold the Torah in their own text |
| Kohenimic | the Kohanim rule, "patrilineally descended from Aaron" | does not describe the Beta Israel |

Proposed: the group becomes **Torah Tradition**, about what a branch accepts as Torah and who
hands it down.

| Today | Proposed name | Idea |
|---|---|---|
| Rabbinic | Rabbinic (Written and Oral Torah) | the Written Torah with the Oral Torah of the sages |
| Toraic | Karaite (Scripture Alone) | all of Scripture, read without the Oral Torah |
| Samaritan | Samaritan (Torah of Gerizim) | the Samaritan Torah only, kept by its priests |
| Kohenimic | Temple Priesthood | the hereditary Kohanim (see below) |
| new | Orit Tradition | the Orit and its books, taught by ordained priests and monks |

The rename is localization only. The doctrine ids, their effects and the files that read them are
unchanged. The Malabar rite also holds the Toraic doctrine, so "Scripturalist" is the neutral
alternative to "Karaite" (question 5).

### The Beta Israel get their own doctrine

Daniel: "What's weird is the Beta Israel don't actually have kohanim right?" and "We should just
rename kohenimic no? Unless it's also tied to temple service stuff?"

It is tied to Temple service, so a rename alone would mislabel others:

- the Israelite faith holds the doctrine, and it is the Temple priesthood;
- restoring the Kohen Gadol switches the restorer's rite to it (`kehillah_kohen_gadol_effects.txt`);
- a faith that holds it elects its head only from men with the Kohen trait
  (`kehillah_high_priesthood_faith_trigger`).

Haymanot holds the doctrine and has a head of faith title, so the third rule applies to it today.
That is probably wrong for the Beta Israel; it has not been checked in play.

So the doctrine is split:

| Doctrine | Held by | Carries |
|---|---|---|
| Temple Priesthood (the existing id, renamed) | the Israelite faith; a rite that restores the Kohen Gadol | the Kohen-only headship |
| Orit Tradition (new id) | Haymanot | no Kohen rule |

Script changes: one new doctrine in the group; Haymanot's faith and rite moved to it; the new id
added to the game's `passive_rite_learning_doctrine_is_learnable_trigger`, which lists every
doctrine of this group as not learnable. The Priestly tradition check in the reading tables tests
for the Haymanot faith, not the doctrine, so study is not affected.

## 8. One Canon slot for every branch

Daniel: "it would be simpler to have one canon doctrine slot shared for everyone... Would we be
able to put them in the same slot but make which doctrines are available differ based on the
branch?"

Yes. Each Rabbinic canon already has a `can_pick` rule tied to the Rabbinic branch. The same rule
per branch gives one slot with no contradictions:

| Torah Tradition | Canons shown |
|---|---|
| Rabbinic | Chariot, Babylonian, Land of Israel |
| Karaite | Scripture Alone |
| Samaritan | Samaritan Canon |
| Orit Tradition | Orit Canon |
| Temple Priesthood | none for now (question 6) |

- **This restores three doctrines removed on 2026-12-14.** That revision answered Daniel's "it's
  confusing that we have this in addition to the Rabbinic/Samaritan/Karaite things". The answer
  now is to tie the options to the branch, and to hide the ones that do not apply (`is_shown`,
  which the game supports), so a Rabbinic reformer still never sees the Samaritan or Orit canon.
- **The branch still decides whether there is an Oral Torah.** The rite triggers keep reading it.
  The Canon slot names the books, and the standing hover names the Canon for every branch.
- **A slot with one option is a label.** A second Karaite canon holding Anan's works would make it
  a choice; that is listed as not done in the Canon spec and stays a follow-up.
- **Divergence** inside the slot is set so that nothing new crosses the heretical threshold. The
  branches already differ by 100.

## 9. Open questions

1. **Devotion on Ketuvim.** A fourth Ketuvim track, for Psalms. It would give the Rabbanite base
   reading for books of thought a track to open, through an ethics book or a tenet. Recommended.
2. **The chance crossover to Remez and Sod** from wide reading. Recommended: leave it out.
3. **Covenant Community.** It favoured Homiletics. Recommended: it counts as one level of sermon
   depth. The alternative is that it favours Aggadah.
4. **The Kuzari's way.** Devotion is a guess; Philosophy is the other candidate.
5. **"Karaite" or "Scripturalist"** for the renamed Toraic doctrine.
6. **A Canon for the Israelite faith,** or none.
7. **The starting values:** -5 for Sod on Nevi'im and Ketuvim, -10 for a discouraged way.

## 10. To verify before or while building

- **Hiding a doctrine** with `is_shown` works for a rite doctrine in the reform screen. The key is
  in the game's own doctrine documentation; it has not been tried in this mod.
- **Changing branch during a reform** with a canon already picked. The Rabbinic `can_pick` rule has
  this case today and it has never been run.
- **Another mod in the playset** may also rewrite the Halakha Authority text.
- **The Kohen-only headship for Haymanot** as it behaves today.
- **The Beta Israel priesthood** as described in section 7 is from memory and needs a source before
  it becomes description text.
- **Every reader of the Homiletics id** outside the generators (scheme, events, GUI, localization).

## 11. Build order

Each stage ends xTiger-clean, with a debug event and a live-test checklist.

| Stage | What | Waits on |
|---|---|---|
| 1 | Homiletics removed: tracks, books, bonuses, rewards, save migration | questions 3, 4 (defaults above if unanswered) |
| 2 | The grid: six rows as the grouping, names and colours in the library and study views | nothing |
| 3 | Torah Tradition rename; Orit Tradition doctrine for Haymanot | question 5 |
| 4 | Sermon depth from Midrash (section 5) | nothing; does not need topics |
| 5 | Remez and Sod bridge: the philosophy books teach Philosophy; tenet opens the Scripture cell | question 2 |
| 6 | Shared Canon slot | question 6, and the two checks on hiding and branch change |
| 7 | Forbidden as a costly choice | nothing |
| 8 | Guarded Study doctrine and its Synod motion | question 7 |

Stages 1 to 4 need no further decision. Topics, citations and writing keep their own build orders
in their own proposals.

## 12. Decisions, 2026-12-21 (Daniel's review)

These settle the open questions above and several in the
[citations and sermons](2026-12-20-citations-and-sermons-read-depth.md) and
[sefer writing](2026-12-20-sefer-writing-and-study-depth.md) proposals. Where they differ from
those documents, this section wins. Items marked *assumed* are recommendations Daniel did not
object to; the rest he approved in words.

### Ways of reading

- **Ketuvim:** Peshat, Midrash, Devotion, Sod. Nothing is dropped beyond Homiletics.
- **Nevi'im:** Peshat, Remez, Midrash, Sod. *Assumed*; Daniel asked whether it should get a fourth.
- **Remez and Sod on Scripture** open by tenet, by a teacher, or by a commentary written in that
  way. No chance crossover ("I think that works").
- **Covenant Community favours Aggadah** ("keeps it consistent with other tenets").
- **The Kuzari** teaches Devotion, argues for Sacred Homeland (`tenet_kehillah_avelei_tziyon`) and
  Covenant Community, and argues against Reasoned Theology.
- **"Scripturalist (Scripture Alone)"** is the name of the renamed Toraic doctrine.
- **The craft bonus is removed entirely,** chance and speed. Commentaries count through their own
  sized bonuses, which stack.

### What each genre is for

| Genre | Texts | Arena |
|---|---|---|
| Talmudics | the Mishnah and Talmud | the court: rulings |
| Parshanut | Scripture | the pulpit: sermons |
| Machshavah | books of thought | argument: disputations and tenets |

Daniel: "the division of what each genre is useful for is smart." So **a sermon draws on Scripture
only**: Aggadah no longer counts toward sermon depth. The Machshavah row is a direction, not a
build item; the disputation code has not been traced. Parshanut keeps its existing track rewards.

### Citations and rulings

- **The formula.** Does the citation hold: 15 + 3 x standing + 2 x (Learning - 10) + 12 x depth
  (0 to 3) + commentaries by size, kept between 10 and 95. Standing was 8 per step, then 5 in the
  proposal. Daniel: "maybe standing should be less (3 per level?) and depth should be more."
- **Knowing the topic lets a judge rule on it directly, through Iyyun or through Pesak.** Daniel:
  "knowing the topic should always let you rule on it directly instead of needing an analogy even
  with iyyun." The way decides the ruling's style, not whether he may rule.
- **Three styles,** shown beside the ruling's strength:

  | Style | From | Pays |
  |---|---|---|
  | Traditional | Pesak | Stability; +10 to hold (starting value) |
  | Innovative | Iyyun, an analogy, or an obscure book | Greatness; can give a spark |
  | Conciliatory | Aggadah | the goodwill of both parties |

  The reading keeps the name Aggadah; "Pesharah" is not used.
- **Analogy.** A Talmud order cited outside its own topics counts through Iyyun only, one depth
  level lower, and the ruling is Innovative. The depth used is the average of the judge's best
  four orders in Iyyun, so breadth is what generalises. Tax, office and kingdom cases are ruled
  this way until a code covers them; they get no token home.
- **Codes.** Having read a code counts as Pesak depth 1 on every topic it covers, and 2 for a code
  that stands Authoritative or higher in the rite. The Talmud's ceiling stays 3. A code rules
  directly, in the Traditional style, on topics no order covers.
- **The obscure-book edge** (50 - 3 per living reader) counts only when the book is of the judge's
  own branch, stands at least neutral in his rite, and covers the topic directly.
- **Responsa books lose their penalty.** She'elot are untouched. A responsa stage of the Bet Din
  (one chance to send the question at the end of a weak ruling) is a follow-up, not built now.

### Writing

- **One model:** historical works and custom books together.
- **Only a finished idea is a book.** A lasting work is a fulfilled three-star idea. Earlier stages
  are progress on it, not lesser books. The proposal's "a Chiddush enters the Ledger" is withdrawn.
- **The niche comes from the idea:** its text and way. Writing adds the title, the language, and
  the topics of a book of law.
- **A niche** (text, way, kind of work) takes three lasting works freely. After three, only a work
  whose author is deeper than every earlier one. A supercommentary is its own niche on a lasting
  commentary and takes two. No book ever stops existing.
- **Slots.** The 100 authored slots are a technical ceiling, and reuse is not relied on. The count
  is raised (300 if the measured boot cost allows), with a debug counter of slots used.
- **Signposting.** Daniel: showing every possible book in the library "would be WAY too much info".
  So:
  - a **tab of the Ledger** lists open niches and what each needs;
  - the player may pin one work as his aim, and only that one shows in the library, as a checklist;
  - a toast tells him when a step of study brings him within one requirement of a work.
- **The idea arrives when the checklist completes.** It is no longer a roll.
- **Thresholds (starting values).** A lasting commentary: depth 4 on the Torah, one below the top
  on other texts, and deeper than the rite has gone. The Guide: Reasoned Theology, Remez at depth
  3, three works of philosophy read. A book of law: Pesak depth 2.

### How it is built

Daniel: "I want to build everything we scope tonight tonight and THEN do some testing." xTiger
after each stage; no live runs between stages; one automated live pass for bugs at the end; his
own guided testing after that. A prototype of contracts for the three leaders of the
[paper playthroughs](../iteration/2026-12-20-paper-playthroughs.md) (Scholar, Courtier, Merchant)
is permitted for his later evaluation.

## 13. Writing, settled

> **2026-12-24:** the limit of three works to a niche, the hidden catalogue and the count of slots are
> superseded by [books as objects](2026-12-24-books-as-objects-and-open-genres.md).

**Approved by Daniel, 2026-12-21 ("This sounds good though!").** This section wins over the
"Writing" part of section 12 and over the
[sefer writing proposal](2026-12-20-sefer-writing-and-study-depth.md) wherever they differ. Daniel
called writing "our weakest spec" and asked for a simpler system that balances signposting and
discovery: "get rid of the lower level writings but turn it into a two tier system. You get sparks
which are inspirations for real niches with clear criteria to fulfill and if you fulfill them you
can start the write sefer scheme for it."

### The two steps

1. **An inspiration** is an idea for one work. It names a **niche** (a text, a way of reading and a
   kind of work, for example "a commentary on the Torah through Peshat") and shows its criteria as
   a short checklist.
2. **When the checklist is complete, Write a Sefer can be started for it.** The finished book is a
   lasting work in the Ledger.

There are no Insights, no Chiddushim and no lesser personal books. Fewer books are written, and
each one matters. Daniel: "That means fewer books will be written overall, but I think that could
be okay."

### Getting and holding inspirations

- **From study.** A step on a track gives an inspiration for that track's niche, when the niche is
  open to the character and he has a free place. It is not a roll.
- **Up to two per discipline,** six in all, so a distant goal can sit beside one within reach.
- **Works of thought and of law** have no track of their own. Their inspirations come from
  finishing a book of that kind, as sparks do today, with criteria of the kinds below.
- **Discovery:** which inspirations a character receives depends on what he studies. There is no
  catalogue to browse.
- **Signposting:** an inspiration he holds always shows its criteria, and what it could become.

### Criteria (starting values)

| Kind of work | Criteria |
|---|---|
| Commentary on a core text | depth 4 on the Torah, one below the top on other texts; deeper than his rite has gone; the niche has room, or he is deeper than every author in it |
| Midrash, novellae | the same, on its text and way |
| Book of law | Pesak depth 2; the two topics it will cover |
| Work of thought | the tenet it argues for; three works of that kind read; for a philosophical work, Remez depth 3 |
| Supercommentary | the commentary read; depth on its track at least the commentary's size |

### Niches

- **A niche takes three lasting works freely.** After three, only a work whose author is deeper
  than every earlier author in it. A supercommentary is its own niche on a lasting commentary and
  takes two.
- **No book ever stops existing.**
- **Being beaten to a place is not a dead end.** A held inspiration survives a full niche; its
  checklist gains the line about going deeper. The character is told who wrote the work and where
  it is, and reading it helps his own study like any commentary.
- **The Ledger tab** shows which niches have room. It does not list requirements; those show only
  on an inspiration the character holds.

### Courtiers and other authors

- **A courtier's inspiration is the same object.** The scholar who arrives seeking a patron holds
  an inspiration for a niche with room that he qualifies for, or nearly does.
- **Patronage funds the writing.** Where he lacks a criterion that depends on books, access to the
  patron's library can complete it.
- **His book takes a place in the niche,** so it can fill the last free place in one the player was
  working toward.
- **AI authors follow the same rules.**

### Names

Historical works are of two kinds. The catalog's one `named` flag does not separate them; a second
flag is added for works known by their author.

- **A work with a title of its own keeps it:** the Guide for the Perplexed, the Kuzari, the Mishneh
  Torah, the Zohar, Tosafot. Whoever fulfils it in play has written that book. Its inspiration says
  so from the start: "This could become the Guide for the Perplexed."
- **A work known by its author is a role, not a title:** Rashi's, Ibn Ezra's, Ramban's and Radak's
  commentaries, the Rif's Halakhot, the responsa of the Maharam and the Rashba. Daniel: "Rashi's
  commentary should probably be named after whoever wrote it." The book is "The Commentary of
  [author] on the Torah". Its inspiration describes the work: "the great plain-sense commentary on
  the Torah, which history knows as Rashi's."

Every other book, including one that goes beyond a historical work, is titled at writing from
three offers:

1. **By the author:** "The Commentary of Meir of Worms on the Torah". Always offered.
2. **In the traditional pattern, on the author's given name:** Minhat Meir, Beit Meir, Yad Meir,
   Divrei Meir, Torat Meir, Magen Meir, Ohel Meir, and so on, with an English gloss beside it.
3. **A phrase title** from a pool sorted by kind of work. The pool leaves out every phrase that is
   already a book in the catalog.

A supercommentary is named for what it comments on: "Glosses on Minhat Meir". A title is not
offered twice in one game. Acronym names in the style of "Rashi" are not built.

### Carried over unchanged

Custom books get a form, a size and topics and count for study, citations and sermons exactly as
historical ones do. The slot count is raised after measuring its boot cost. The craft bonus is
gone. A book of law needs Pesak depth 2.

### Decoupling

Daniel: build this before the systems that consume books, "since when we change the writeable
books it'll change how they're consumed in other systems. Except maybe not if we've decoupled
properly." The rule for the build: citations, sermons and study read a book only through its
generic fields (form, size, text, way, topics, standing, readers). Nothing may test whether a book
is historical or custom, or name an authored slot directly.

## 14. One Talmud track per tenet (Daniel, 2026-12-29)

**Status:** Built 2026-12-29. Replaces the Scholarly Study line in section 3.

Daniel: "Take Aggadah off. One Talmud track per tenet; Scholarly Study keeps Iyyun and Midrash."

- Scholarly Study: Iyyun (and Midrash on Scripture).
- Religious Law: Pesak.
- Covenant Community: Aggadah.

Minhag Ashkenaz and Minhag Bavli hold both Scholarly Study and Covenant Community, so their members
keep Aggadah. It closes for someone who holds Scholarly Study without Covenant Community, by rite or
personally, and has not learned it from a book or a teacher. Depth already reached is kept. A book or
teacher that teaches Aggadah now offers Covenant Community only.

## Verification

Read from source on 2026-12-20: `scripts/kehillah_reading_traditions.py` (families, base readings,
tenets, taught readings), `common/religion/doctrine_types/kehillah_canon_doctrines.txt`, the game's
`20_doctrines_judaism.txt` and its English text, `kehillah_high_priesthood_triggers.txt`,
`kehillah_kohen_gadol_effects.txt`, `kehillah_synod_effects.txt`. Nothing was run; no script,
localization or interface file was changed.
