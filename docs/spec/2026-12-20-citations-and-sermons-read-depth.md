# Bet Din citations and sermons read depth

**Status: BUILT 2026-12-21, with departures listed in the [implementation note](../implementation/2026-12-21-ways-of-reading.md). The original status follows.**

**Status: PROPOSAL, not built, 2026-12-20 (Daniel's request: "write the spec"). Revised the same
day: topics are built first.** Daniel, on the first draft: topics are "a dependency for rebuilding
the citation system (bet din events should be connected to a topic, and judges can cite a source on
that topic)", and "maybe sermons can connect to topics", though "sources are less important for a
sermon than for a judgment". The first draft measured depth by the case's order; this one measures
it by the case's topic. Nothing here is in the code.

**Revised 2026-12-20 by [ways of reading](2026-12-20-ways-of-reading-addendum.md), section 5:** Homiletics folds into
Midrash, so sermon depth is Midrash depth on the subject's text (Peshat where Derash is forbidden,
Aggadah as the alternative), with no bonus level. Open question 3 below is withdrawn. Section 2's
sermon-depth rule is superseded; the rest stands.

This is the "citation rework" that the [study rework](2026-12-14-study-rework.md) defers to in C
(codes), E ("depth in Pesak and Iyyun on an order strengthens rulings on it") and its last line,
plus the same change for sermons. Marks: **[proposed]** is Claude's choice, open to change;
**[open]** needs Daniel's decision before building.

**Depends on:** [Bet Din topics](2026-12-14-bet-din-topics.md), built as written there. That
proposal decides which books cover a case. This one decides how strong the citation is. Two of its
follow-ups are settled here: section 5's "codes as stronger citations" (1.4 below) and "Law-family
depth strengthening a ruling" (1.1).

**Supersedes, once built:**
- [books as scholarly tools](2026-12-09-books-as-scholarly-tools.md), "Using mastery", first two
  bullets: the flat +12 reliability and the flat +4 sermon gain for a mastered commentary;
- [rulings, sermons and gates](2026-11-11-rulings-sermons-and-gates.md) section 3, where a sermon's
  base reward follows Parshanut experience, and its kinds-only table of which books fit a subject;
- [citation strength and risk](2026-11-23-bet-din-citation-strength-and-risk.md), the reliability
  formula only. Strength, the picks, the roll and the cherem risk stand.

**Does not touch:**
- Sefarim writing. It needs its own spec; section 3 records what that spec must answer.
- Officer aptitude, succession scoring, the Gaonate and Sanhedrin thresholds, haskamot, she'elot,
  the Kallah and the Synod. They read Rabbi trait experience, which every depth step pays, so they
  already follow the new study system indirectly.

## 0. Why

The study rework gives a scholar a depth in each reading of each core text. Neither system reads
it. As built today:

| System | What it reads |
|---|---|
| Citation, which books | the book is Read and covers the case's order |
| Citation, reliability | 15 + 8 × the book's standing + 2 × (Learning − 10), + 12 with any Read commentary on it |
| Uncited argument from the law | Learning, + 6 at Talmudics experience 30 |
| Sermon, base reward | Parshanut experience in four bands: 10, 15, 20, 25 |
| Sermon, texts | + 8 or + 4 per cited book, + 4 with any Read commentary on it |

So a judge who has taken Bavli Nezikin to its deepest step in Pesak cites it exactly as well as one
who has only Read it, and a preacher's years in Homiletics on the Prophets count for nothing.

## 1. Bet Din citations

### 1.1 The one new number: your depth in the law of the case's topic

With topics built, every case names a primary topic and often a secondary one, and each topic
lists the order or orders it lives in. The judge's **topic depth** in a reading is the highest of
the following, over every order the **primary** topic lives in:

- his depth in that reading on the Bavli volume of the order;
- the same on the Yerushalmi volume, where one exists (Zeraim, Moed, Nashim, Nezikin);
- his depth on the Mishnah, less one. The Mishnah is already cited one step below its standing. (Replaced 2026-12-22: broad books give fewer points a depth; see the addendum in 2026-12-22-bet-din-ruling-rework-plan.md.)

It runs from 0 to 3. If the primary topic has no order, the secondary topic's orders are used.

**Topics with no order** (taxes, offices, the law of the kingdom; eight cases today). No Talmud
volume covers them, so no Talmud depth counts. The topic depth is the judge's depth in the cited
book's own track, which only a book Authoritative or higher in his rite has, two levels deep. In
most rites that is zero, and the citation rests on the book and on the code term (1.4). This is
intended: on communal law the later literature carries the ruling, not the judge's Talmud.

**Traditions without the Talmud [proposed].** A judge whose rite rejects Iyyun on the Talmud
(Karaite, Samaritan) is measured the same way as a no-order topic: by his depth in the cited
book's own track.

Two readings are used, one for each kind of citation **[open, question 1]**:

| Citation | Reading | Why |
|---|---|---|
| Grounded: the most established book | **Pesak** | resting a ruling on settled law is reading for the ruling |
| Innovative: a newer book | **Iyyun** | defending a new view takes analysis of the passage |

This makes the rites judge differently. Since the one-base-reading decision (2026-12-18), Iyyun on
the Talmud is open to every Rabbanite, but Pesak is open only through Religious Law, a book or a
teacher. An Ashkenazi judge is at home with the innovative citation. To strengthen his grounded
one he reads a code (every code teaches Pesak), is persuaded, and then deepens Pesak on the orders
his court's cases live in. That is a real reason to read codes.

### 1.2 Reliability, rebalanced

Reliability is the chance the argument holds; a fifth of it is added to the argument's chance.
Today a Bavli volume (standing 9) cited by a judge of Learning 15 gives 15 + 72 + 10 = 97, over the
ceiling of 95. Depth added on top would change nothing. The standing term comes down to make room
**[open, question 2]**:

| Term | Today | Proposed |
|---|---|---|
| Base | 15 | 15 |
| Per step of the book's standing | 8 | **5** |
| Per point of Learning over 10 | 2 | 2 |
| Per level of topic depth (1.1) | none | **10** |
| A Read commentary on the book (1.3) | 12 | **4, 8 or 12** by its size |
| A code on the case's primary topic (1.4) | none | **8** |
| Floor and ceiling | 10 to 95 | 10 to 95 |

Worked examples, Learning 15, on a loans case (Nezikin):

| Citation | Today | Depth 0 | Depth 3 |
|---|---|---|---|
| Bavli Nezikin, grounded (standing 9) | 95 | 70 | 95 |
| The same, with Tosafot Read (large) | 95 | 82 | 95 |
| Halakhot Gedolot, grounded (standing 8, a code) | 89 | 73 | 95 |
| A Popular new book, innovative (standing 5) | 65 | 50 | 80 |

In chance, a learned judge who has only Read the Bavli loses 5 points against today, and gets them
back at depth 3. An innovative citation by a deep analyst gains 3.

New tunables in `kehillah_bet_din_sources_values.txt`: `kehillah_din_cite_reliability_per_depth`
(10), `kehillah_din_cite_code_reliability` (8), and the three commentary sizes.

### 1.3 Commentaries by size

`kehillah_has_mastered_commentary_trigger` lists eight commentaries by hand and pays a flat 12. It
is replaced by a value generated from the study rework's own table (`COMMENTARY` in
`scripts/kehillah_book_forms.py`, 31 books): the judge's strongest Read commentary on the cited
book, at **12 for large, 8 for medium, 4 for small**. A commentary's size is its largest on that
book in any reading, so Rashi on the Talmud helps a grounded citation as well as an innovative one.

- Only the strongest counts, and the tooltip names it, as today.
- A commentary Banned or Anathema in the judge's rite still gives nothing.
- The Maggid Mishneh on the Mishneh Torah, which is not a core text, stays in as medium.
- A commentary written in play counts as medium until the writing spec gives such books a size.

### 1.4 Codes and responsa

**Codes.** A code states the ruling. A book whose catalog `form` is `code`, cited on a case whose
**primary** topic it covers, adds **8** to reliability **[proposed]**. A code that reaches the case
only through its secondary topic gets nothing extra. This is the route the topics proposal names
in its section 5, and it does not change which book the court picks as its grounded authority.

**Responsa** follow the topics proposal's question 2. Its recommendation is that once topics make
them narrow, they are no longer cited a step below their standing. If Daniel decides otherwise
there, nothing here changes.

### 1.5 The argument from the law

The second argument (`kehillah_din_argument_b_chance_value`) drops "+6 at Talmudics experience 30"
for **+3 per level of Iyyun topic depth**, up to +9 **[proposed]**. The first and third arguments
(Diplomacy, Stewardship) are unchanged. The bench bonus is unchanged.

### 1.6 What the player sees

The citation screen already lists its factors. The book's line is split so that each cause has its
own line, in the existing format:

> Your argument: 52% chance
> **Bavli Nezikin** cited: +14%, from its standing in your rite and your Learning
> Your **Pesak** on loans and debts (Learned): +6%
> **Tosafot**, which you have read: +2%

- The reading, the topic, the book, the commentary and the depth word (Acquainted, Versed,
  Learned) are links to their tooltips. The topic's tooltip names the orders it lives in, which is
  where to study for it.
- At depth 0 where the reading is open: "You have not studied this law through Pesak."
- Where the reading is closed to the judge, the line names the routes in, as the track tooltip
  does: a tenet, a book that teaches it, or a teacher.
- On a topic with no order: "No part of the Talmud treats communal taxes at length."

### 1.7 Build notes

- The topics build already has each case pass its two topics to the picker. The same call records
  them on the activity (`kehillah_din_case_topic_1`, `_2`), so values read from tooltips can find
  them.
- Values: `kehillah_din_topic_depth_pesak_value` and `_iyyun_value` on the judge. The generator
  writes them from `TOPICS`: a switch on the topic, then the best of the existing
  `kehillah_reading_work_<volume>_<reading>_depth` values over the topic's orders. Every variable
  read is guarded with `has_variable`, since tooltips read them.
- The depth is added inside `kehillah_din_cite_measure_effect`, by slot.
- **AI benches.** AI scholars are seeded with depth at the bookmark and study in play
  ([historical study knowledge](../implementation/2026-12-18-historical-study-knowledge.md)). The
  debug event below must show that a typical 1066 Dayyan's citations are not weaker than today by
  more than the 5 points above; if they are, raise the base rather than the standing term.

## 2. Sermons

A sermon draws mostly on the preacher's own study. The books he cites add less than they do in a
judgment, and that stays so: the depth term below is the large one.

### 2.1 Which study a sermon draws on

Each subject draws on one core text:

| Subject | Text |
|---|---|
| The weekly portion; a maggid's guest sermon | the Torah |
| Seek the peace of the city; a time of trouble | Nevi'im |
| Neighbours; tzedakah; a maggid's appeal | Ketuvim |

The preacher's **sermon depth** is his deepest level on that text in any reading open to him, with
these rules **[open, question 3]**:

- **Homiletics counts one level higher.** It is the reading for preaching, and since 2026-12-18 no
  tradition holds it as a base reading. It opens through Covenant Community, a book (Pesikta de-Rav
  Kahana, the Kuzari) or a teacher.
- **Aggadah counts as Homiletics** on every subject but the portion: his deepest Aggadah on any
  Talmud order, one level higher. A preacher steeped in the Talmud's stories can preach from them.
- Sod never counts. It is not preached from the bimah.

Sermon depth runs from 0 to 5. The Torah reaches 5 through its own depth; Nevi'im and Ketuvim reach
5 only through Homiletics at their deepest step.

### 2.2 The base reward

| Sermon depth | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Base reward | 10 | 14 | 18 | 22 | 26 | 30 |

This replaces `kehillah_sermon_parshanut_gain_value`'s four bands (10 to 25). A Karaite's Religious
Scholar experience is no longer read; his Peshat on the text is. The top is 5 above today's, and
takes a track at its deepest step. Tunables: `kehillah_sermon_depth_base` (10) and
`kehillah_sermon_depth_per_level` (4).

Who may preach is unchanged: a rabbi who has Read the Torah, or outside Rabbinism a scholar of
Learning 12 who has. The delivery roll, its traits, the cooldown, the follow-up scenes and the
preacher's own rewards are unchanged.

### 2.3 The texts he cites

Three things decide whether a Read book can be cited in a sermon. A book that passes any one fits.

- **Its kind**, as today (`SERMON_TOPICS`): scripture, commentary, targum, midrash, poetry.
- **Its form [proposed].** The study rework already calls these Preaching books, but no sermon can
  cite them today:

  | Form | Fits |
  |---|---|
  | Ethics | neighbours, tzedakah, appeal |
  | Liturgy | peace, trouble |
  | Apologetic (the Kuzari) | trouble, guest sermon |
  | Poetry | trouble (today), and the guest sermon |

- **Its topics [proposed, light].** Some sermon subjects are also matters of law. A book that
  covers the matching Bet Din topic fits, so a preacher on tzedakah can quote the Mishneh Torah's
  laws of gifts to the poor. The topics proposal's section 7 foresaw this; it reuses its tables
  with no new data.

  | Subject | Topic |
  |---|---|
  | Tzedakah; a maggid's appeal | charity |
  | Neighbours | neighbours |
  | Seek the peace of the city | the law of the kingdom |
  | A time of trouble | fast days; captives and ransom |
  | The weekly portion, in a festival month | that festival's topic |

  A book that fits only through a topic is quoted for its ruling, not preached from. It gains the
  newer-text amount (4) wherever it ranks, and no commentary bonus.

The gains for books that fit by kind or form are unchanged (8 grounded, 4 newer). **The commentary
bonus** becomes the strongest Read commentary on the cited book by size: **6 large, 4 medium, 2
small**, in place of a flat 4. It shares 1.3's generated value.

### 2.4 What the player sees

- The subject screen's options each carry one line naming what the sermon will draw on: "Your
  **Homiletics** on Nevi'im: Versed". With nothing studied: "You have not studied Nevi'im beyond a
  first reading."
- The pillar change is shown as a size (minor, moderate, major), never a number.
- When the Dayyan preaches, the line reads his depth and names him.

### 2.5 Not in this spec

The Shabbat sermon inside a course of study (`kehillah_study_course.0009`) keeps its own roll. A
later link is possible: a sermon won there makes the next yearly sermon stronger.

## 3. For the writing spec (not designed here)

Daniel, 2026-12-20, set two questions for it. Neither is answered here; they are recorded so the
writing spec starts from them.

1. **Sparks and the frontier.** "We should reconsider our spark system, and how it meshes with
   reaching a new frontier in your rite." As built, the two barely meet:
   - a spark comes from a first Read (always, if the reader can write), from a quarter of rereads
     and depth steps, and from deeds (a sermon, a ruling, a she'elah, a debate);
   - it grows from Insight to Chiddush to Great Work by Learning, more books Read and more deeds,
     none of which is depth;
   - only passing the rite's frontier connects them: the pioneer is handed a Great Work spark in
     the reading he pioneered.
2. **Custom books or historical unlocks.** "Consider if we can make the writing system totally
   dynamic so you can create custom books, or if the historical book unlocking system is best to
   stick with." As built, only a Great Work becomes a real book: a historical landmark if its
   conditions and a roll pass, otherwise one of the authored slots. The spec must compare the two
   after reading what the landmark and slot code depend on, and recommend one.

Gaps found in the 2026-12-20 assessment, which the same spec should close:
- the author chooses only the form; the target text and the reading are assigned;
- a commentary written in play uses the pre-rework guide model: no size, no shelf half, and only
  the best one counts;
- books written in play have no catalog `form`, so they give no family bonus and no Read rewards;
- writing law needs no Pesak depth, and the Code of Law kind is never assigned;
- writing aptitude counts books Read and experience bands, never depth;
- the Piety cost is a flat 75; the study rework lists a cost scaled by form as a Piety sink;
- the topics proposal's question 3: whether the author of a code picks its topics.

## 4. Open questions for Daniel

1. **Pesak for grounded, Iyyun for innovative** (1.1). The alternative is the better of the two for
   both. The split is recommended because it makes rites and judges differ and gives codes a job,
   at the cost that an Ashkenazi judge without Pesak gets no depth on his grounded citation.
2. **Lowering the standing term from 8 to 5** (1.2). Without it, depth does nothing for the books
   judges cite most. With it, a judge who has only Read the Talmud is a little weaker than today.
3. **Homiletics one level higher** (2.1). The alternative is to count only Homiletics and Aggadah,
   which would leave most Rabbanite preachers at the base reward until they open one of them.

The topics proposal has seven open questions of its own. Its questions 1 (the no-order cases) and
2 (responsa) bear on 1.1 and 1.4 here, and need answers before stage 1 below.

## 5. Build order

Each stage is checked with xTiger, committed on its own and given the checklist below.

1. **Topics**, as [the topics proposal](2026-12-14-bet-din-topics.md) specifies, with its own
   coverage report and debug event. Cases and sources stop being tied to an order or to each other.
2. **Shared:** the commentary-size value generated from `COMMENTARY` (1.3), replacing
   `kehillah_has_mastered_commentary_trigger` in both systems.
3. **Citation strength:** the topic-depth values, the reliability terms, the code term, the second
   argument, and the factor lines.
4. **Sermons:** the sermon-depth value, the base reward, the form and topic fits, and the subject
   line. Sermon depth (2.1, 2.2) does not need topics and can be built at any point; only the
   topic fits in 2.3 wait for stage 1.
5. **Debug events** in `events/kehillah_debug_events.txt`'s pattern: one logs a character's sermon
   depth per subject and the base reward; one logs, for a named topic, both topic depths and the
   reliability of his grounded and innovative citations.

## 6. Checklist (after building)

Citations:
1. A judge with Bavli Nezikin Read and no depth, on a loans case: the factor lines show the book
   line and "You have not studied this law through Pesak."
2. Set his Pesak on Bavli Nezikin to 2 (debug): a "Pesak on loans and debts (Versed)" line, and the
   debug event's reliability rises by 20.
3. A charity case (Zeraim and Nezikin): the depth is the better of his two orders.
4. A tax case: the no-order line shows, and a Talmud volume is not offered.
5. An Ashkenazi judge without Pesak: the grounded line names the routes in; his innovative citation
   shows an Iyyun line.
6. Cite a code on the case's primary topic: the code term shows. On its secondary topic only: it
   does not.
7. The second argument's chance rises 3 for each level of Iyyun on the case's topic.
8. An AI bench at Worms and at Sura: the debug event's reliabilities against today's formula.

Sermons, Worms 1066:
9. As a rabbi with the Torah at Midrash 2 and nothing else: the portion sermon's line reads
   "Midrash on the Torah: Versed"; the debug event logs base 18.
10. Open Homiletics (the Kuzari), take it to 1 on Nevi'im: the peace sermon's base is 18, from
    Homiletics counting one level higher.
11. With Hovot ha-Levavot Read, it is offered as a text for a tzedakah sermon. With the Mishneh
    Torah Read, it is offered there too, at the smaller gain.
12. Cite the Torah with Rashi on the Torah Read: the commentary line names Rashi, at the large size.
13. Let the Dayyan preach: the line and the reward follow his depth.
14. `error.log` stays clean after hovering every factor line and the sermon subject options.
