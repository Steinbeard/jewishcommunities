# Sefer writing and study depth

**Status: BUILT 2026-12-21, with departures listed in the [implementation note](../implementation/2026-12-21-ways-of-reading.md). Section 13 of the [ways of reading addendum](2026-12-20-ways-of-reading-addendum.md) replaced most of it. The original status follows.**

**Status: PROPOSAL, not built, 2026-12-20 (Daniel's request: "start writing spec").** Nothing here
is in the code. **Revised 2026-12-20 by [ways of reading](2026-12-20-ways-of-reading-addendum.md):** the Homiletics row of
the spark-form table is dropped, and a commentary written in Remez or Sod is what carries that way
to readers in other rites. It answers the two questions Daniel set for it, recorded in section 3 of
[citations and sermons read depth](2026-12-20-citations-and-sermons-read-depth.md):

1. "We should reconsider our spark system, and how it meshes with reaching a new frontier in your
   rite."
2. "Consider if we can make the writing system totally dynamic so you can create custom books, or
   if the historical book unlocking system is best to stick with."

Marks: **[proposed]** is Claude's choice, open to change; **[open]** needs Daniel's decision.

**Would supersede, once built:**
- [writing sparks v2](2026-11-24-writing-sparks-v2.md): how a spark that comes from a core text
  rises in tier (its "Chiddush" and "Great Work" rules), for those sparks only. Slots, cards, the
  Upgrade button, deeds, the Rabbi gate, historical authors and "open until written" all stand.
- [mastery depth](2026-12-12-mastery-depth-and-lineages.md) section 6: the written guide's quality
  and reach, replaced by a size.
- The flat Piety cost of a writing project.

**Depends on:** the [study rework](2026-12-14-study-rework.md) as built. Section 4.4 also uses
[Bet Din topics](2026-12-14-bet-din-topics.md) if they are built first, and settles that
proposal's question 3.

## 0. What is built today

- **A spark** is an idea for a book in one of 20 forms. One is held per discipline (Parshanut,
  Talmudics, Machshavah). It comes from a first Read (always, into an empty slot), from a quarter
  of rereads and depth steps, and from deeds: a sermon, a ruling, a she'elah, a debate.
- **Its tier** rises by choice, on the Upgrade button. Insight to Chiddush takes two of four
  routes: aptitude +5, one more book Read, a deed, a study partner. Chiddush to Great Work takes a
  historical work's checklist, or the "original" path: Learning 16, aptitude 40, two more books.
- **The frontier** is the deepest anyone in the rite has gone on a track. It touches writing in
  one place: a scholar who passes it at depth 3 or more is handed a Great Work spark for a
  commentary in the reading he pioneered.
- **Only a Great Work becomes a book** others can read. It becomes a historical work if one of
  that form is unwritten, its checklist is met, quality is 60 or more and a roll passes. Otherwise
  it takes one of 100 **authored slots**. Lesser tiers leave a manuscript artifact.
- **The author chooses** the form (by choosing which spark to write) and the language. The target
  text, the reading, and the order a law book covers are chosen for him.

## 1. Custom books or historical unlocks

### 1.1 The finding

The mod already has a custom-book system. Each authored slot stores a genre, a kind, a reading, a
language, two tenets, an order, an author and a year, and the Ledger shows it under the author's
name. What makes these books feel second-class is not that they are missing, but that:

- only a Great Work reaches a slot;
- the author decides almost nothing about it;
- it gives its readers nothing. It has no catalog `form`, so no family bonus and no Read reward,
  and a commentary helps study only through the pre-rework "guide" line;
- it is named by its kind alone.

### 1.2 The three options

| | What it means | Cost |
|---|---|---|
| **A. As today** | Historical checklists stay the main road; custom books stay the fallback. Depth is wired in and nothing else changes. | Smallest. Custom books stay second-class. |
| **B. One model, two outcomes** (recommended) | Every book is designed by its author from the same parts. Some designs are recognised as the book history knows. | Medium. Sections 2 to 6. |
| **C. Fully dynamic** | Historical works exist only where a bookmark starts with them. Everything written in play is custom. | Largest, and it throws away finished work. |

**Against C:**
- About 70 catalog works are dated after 867. Each carries hand-set data that the study rework
  and the topics proposal depend on: its form, its bonus sizes by target and reading, its Read
  reward, its topics, its description. A custom book can only get generic versions of these.
- Sixteen historical authors write their own works when they live. That is how the 1066 world
  gets Rashi's commentary without the player.
- The later bookmarks need those works to exist as themselves.
- The checklists were made harder and more individual at Daniel's request on 2026-11-25. They are
  the mod's most flavourful long goals.
- Titles. As far as Claude knows, CK3 script cannot read text a player types, so a "custom" title
  would still be picked from generated ones. This must be confirmed before building either way.

**Recommendation: B.** Keep the historical works as destinations, and make the custom book a full
citizen built from the same parts. The rest of this spec is B.

## 2. Sparks and the frontier

### 2.1 A spark has a subject

Today a spark is a form and the book it came from. A spark born from study of a core text gains a
**subject**: the track it came from, which is one text read one way ("the Torah, through Peshat").
Sparks from a lesser book or from a deed have no subject and work as today.

| Where the spark comes from | Form | Subject |
|---|---|---|
| A depth step on a core track | by the reading (2.2) | that track |
| A first Read of a lesser book | the book's forms, as today | none |
| A deed (sermon, ruling, she'elah, debate) | as today | none |

A step on a track gives its spark **always** when the discipline's slot is empty, in place of
today's one-in-four roll **[proposed]**. A held spark is never replaced without the Competing Idea
choice, as today.

### 2.2 Which form a track gives

| Reading | Form |
|---|---|
| Peshat, Remez, Sod on the Tanakh | a commentary on that text |
| Midrash | a midrash on that text |
| Homiletics | a book of sermons on that text (the `devotion` form) |
| Iyyun on the Mishnah or a Talmud order | novellae on it |
| Pesak on the Mishnah or a Talmud order | a book of law |
| Aggadah | an ethical work (the `ethics` form) |

### 2.3 The tier follows the track

For a spark with a subject, the three tiers stop being a checklist of routes. They say where the
author stands on his subject, against his rite:

| Tier | The author's depth on the subject |
|---|---|
| **Insight** | he has begun the track |
| **Chiddush** | he has reached his rite's frontier on it, or stands one step from the track's deepest |
| **Great Work** | he has passed the frontier (the pioneer rule, as built), or finished the track |

- The Upgrade button stays, and upgrading is still chosen. Its tooltip becomes one line that names
  the step: "Reach Learned in Peshat on the Torah, the deepest your rite has gone."
- The Rabbi gate stays: beyond an Insight, a Rabbanite must be a rabbi.
- The pioneer's automatic Great Work spark is unchanged. It is now the top row of this table and
  not a separate rule.
- A young rite with a shallow frontier makes a Chiddush easy and a Great Work a real first. An old
  rite whose frontier is already at the deepest step leaves one road to a Great Work: finishing
  the track.

Worked examples. The frontiers are illustrative; the debug event in 7 logs the real ones.

| Subject | Insight | Chiddush | Great Work |
|---|---|---|---|
| A Talmud order, Iyyun (deepest 3, frontier 3) | 1 | 2 | 3 |
| The Torah, Peshat (deepest 5, frontier 2) | 1 | 2 | 3, as the pioneer |
| The Torah, Midrash (deepest 5, frontier 3) | 1 or 2 | 3 or 4 | 5 |

**Sparks without a subject** keep the routes and the original Great Work path as they are. Their
"aptitude" is recomputed in 5.2.

### 2.4 What this removes

- The one-in-four spark roll on a reread or step.
- For subject sparks, the routes "aptitude +5" and "one more book Read". The deeds no longer raise
  a subject spark's tier; they still produce sparks of their own.
- **The commentary craft bonus to the study chance** (+4% per commentary Read, up to 16%;
  `kehillah_spark_study_craft_chance_value`, still read by the study chance as of 2026-12-20).
  Since the rework each commentary gives its own sized bonus, so craft counts the same books
  twice. Its bonuses to study speed and to writing stay **[open, question 5]**.

## 3. What the author decides

When a project starts (`kehillah_spark.0001`), the author sets the book's parts. Each is one
choice, shown as options with a tooltip.

| Part | Choices | Applies to |
|---|---|---|
| **Subject** | already fixed for a subject spark. Otherwise: any core track he has begun that fits the form | commentaries, midrash, novellae, law |
| **Topics** | for a book of law or responsa: two, from the topics of cases he has ruled on and she'elot he has answered (the topics proposal's "recent topics" list) | law forms |
| **Language** | as today | all |
| **Title** | one of three generated from the form, the subject and his name | all |

This settles the topics proposal's question 3: the author picks **[proposed]**. A book of law
without topics built yet takes the order of its subject track.

**Writing law takes Pesak.** A book of law needs Pesak open to the author and a Pesak track at
depth 2 or more. Responsa still come only from answered she'elot. The "Code of Law" kind, which no
book is ever given today, is given to the `law`, `scriptural_law` and `minhag` forms.

## 4. What a written book gives

### 4.1 Form

Every written book gets a catalog form from its spark form, so the study rework's rules apply to
it as to any other book:

| Spark form | Catalog form | Study bonus to readers |
|---|---|---|
| torah, talmud, yerushalmi | commentary | sized, on its subject (4.2) |
| midrash | midrash | sized, on its subject (4.2) |
| law, scriptural_law | code | Law family |
| responsa | responsa | Law family |
| minhag | liturgy (custom) | none, as Sefer ha-Manhig |
| siddur | liturgy | Preaching family |
| ethics, devotion, poetry | ethics, ethics, poetry | Preaching family |
| mystical | mysticism | Esoteric family |
| grammar | grammar | Peshat |
| systematic_dialogue, translation | philosophy: allegorical if the author has Remez open, else rationalist | Remez, or Analysis |
| dialogue, disputation | polemic | none; a fervour book |
| chronicle, tradition_history | history | none |

A first Read of a written book pays its form's once-only reward (Learning experience, Piety,
stress, a trait), as the study rework's table C gives it.

### 4.2 A commentary's size

A commentary or midrash written in play helps study of its subject track at a size set by its
tier **[proposed]**:

| Tier | Size |
|---|---|
| Chiddush | medium (+10) |
| Great Work | large (+15) |

- It stacks with every other commentary, as historical ones do.
- It replaces the "guide quality" value and the "A commentary written in your day" line, where
  only the best counted.
- It counts once Read. A shelf copy gives nothing **[proposed]**; see 7 for why.

### 4.3 Which tiers become books

| Tier | Today | Proposed |
|---|---|---|
| Insight | a manuscript artifact | the same |
| Chiddush | a manuscript artifact | **a Ledger book**, if it has a subject **[open, question 2]** |
| Great Work | a Ledger book | the same |

A Chiddush commentary is the ordinary scholarly book of the period: a set of glosses that a few
students use. Letting it into the Ledger is what makes ordinary writing matter. It costs slots:
there are 100, shared with the AI.

### 4.4 At the Bet Din and in a sermon

- A book of law or responsa is citable on its topics (3), with the code term of the citations spec.
- A commentary counts as a commentary on its subject at its size, in both the citation and the
  sermon bonus.
- A book fits sermon subjects by its form, as catalog books will.

### 4.5 The frontier remembers the book

As built, a written commentary sets its rite's frontier only once it stands Authoritative. That
stays. One addition **[proposed]**: the Ledger's entry for a Great Work written by a pioneer says
so, and names the depth it carries, so the book is visibly the reason the rite reads that deeply
after its author dies.

## 5. Costs and quality

### 5.1 Piety

The study rework pays a great deal of Piety and lists writing as a sink. In place of a flat 75:

| Tier | Piety to begin |
|---|---|
| Insight | 50 |
| Chiddush | 100 |
| Great Work | 200 |

### 5.2 Aptitude and starting quality

Aptitude counts books Read by genre and adds 5, 8 and 8 at three bands of Rabbi experience. The
experience bands are replaced by **3 per level of depth across the discipline's tracks, up to 21**
(the bands' total). Books Read still count.

A subject spark's starting quality adds **5 per level of depth on its subject**.

## 6. Historical works as recognition

A historical work is still written by meeting its checklist, at quality 60 with the roll. Two
changes tie it to the author's design:

- **The subject must match.** A historical commentary on a core text can only be claimed by a book
  on the same text in the same reading. The pioneer path already checks this
  (`kehillah_pioneer_named_work_matches_trigger`); it becomes the rule for all. Today a Great
  Work can claim any open work of its form whose checklist its author meets, whatever text or
  reading the book is about.
- **Depth joins the checklist** for those works, by the size the catalog gives them: a large
  commentary needs depth 3 on its subject, a medium one 2, a small one 1. The books, languages and
  deeds each checklist asks for are unchanged.

The Upgrade tooltip lists only the historical works that match the spark's subject, then the
custom outcome: "Otherwise it enters the Ledger under your name."

Historical authors are unchanged: each still takes up his own work and fills it without the roll.

## 7. Build notes

- **Script weight.** The track chance is already cloned once per track (123 tracks, about 0.9 MB
  of values). A term per authored slot per track would add about 12,000 terms. Written
  commentaries are therefore summed on the reader: a first Read of one adds its size to
  `kehillah_written_help_<work>_<reading>`, and each track's chance reads that one variable. This
  is why a shelf copy gives nothing: a shelf has no reader to hold the sum.
- The family bonus from written books is summed the same way, per family, under the existing cap
  of 15.
- The slot stores two new globals, `kehillah_wk_<slot>_form` and `_size`, and for law forms
  `_topic_1` and `_topic_2`, as the topics proposal already plans.
- The tier rule reads the frontier values the study code already keeps (established, living and
  record depth).
- **Saves.** A held spark keeps its tier and gains no subject; it follows the old routes. A book
  already in a slot gets its form from its kind and, if a commentary, the medium size.
- **AI.** AI scholars are seeded with depth and study in play, so their subject sparks follow the
  same rule. The yearly 15% idea for an empty slot stays for sparks without a subject.
- Debug: extend `kehillah_writing_debug.2` to log each spark's subject, the author's depth, the
  frontier and the tier the rule gives; add one that logs a slot's form, size and topics.

## 8. Open questions for Daniel

1. **A, B or C** (1.2). B is recommended.
2. **Chiddush books in the Ledger** (4.3). The alternative keeps the Ledger for Great Works and
   leaves ordinary writing as an artifact. If yes, whether 100 slots is enough needs a soak.
3. **A step always sparks** (2.1). The alternative keeps a roll. Always is recommended because the
   slot limit and the Piety cost already pace writing, and a step is rare.
4. **The tier table** (2.3), especially "one step from the deepest" for a Chiddush, which makes
   depth 2 on a Talmud order enough.
5. **Dropping the craft bonus to the study chance** (2.4). It is still there and double-counts
   commentaries.

## 9. Build order

Each stage is checked with xTiger, committed on its own and given a live checklist.

1. **Form and what a book gives** (4.1, 4.2, 4.4, the migration). No change to how books are
   written; existing and new authored books start to matter to readers.
2. **The author's choices** (3): subject, title, and Pesak for law.
3. **Subject sparks and the tier rule** (2), with the Upgrade tooltip.
4. **Recognition** (6): subject match and depth on the historical checklists.
5. **Costs and aptitude** (5), and Chiddush books if question 2 is yes.

## 10. Checklist (after building)

1. Take a Torah Peshat step with an empty Parshanut slot: a spark for a Torah commentary, subject
   "the Torah, through Peshat".
2. At the rite's frontier the Upgrade tooltip offers Chiddush; one step past it at depth 3, Great
   Work. The debug event's tier matches.
3. Start the project: the subject is fixed, three titles are offered, the Piety cost follows the
   tier.
4. Finish a Great Work commentary on the Torah in Peshat. Another character Reads it: his Torah
   Peshat chance shows it as a large line. A second written commentary adds to it.
5. A lay scholar without Pesak cannot begin a book of law; the tooltip says why.
6. Write a book of law with two topics: a judge who has Read it can cite it on a case with either.
7. A Great Work on the Torah in Midrash does not claim Rashi's Peshat-led commentary; one that
   matches a historical work's text and reading, with its checklist met, does.
8. An old-save authored commentary shows the medium size after loading.
9. `error.log` stays clean after hovering the spark cards, the Upgrade tooltip and the Ledger entry.
