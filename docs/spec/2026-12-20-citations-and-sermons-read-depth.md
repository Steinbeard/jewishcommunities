# Bet Din citations and sermons read depth

**Status: PROPOSAL, not built, 2026-12-20 (Daniel's request: "write the spec").** Nothing here is
in the code. It is the "citation rework" that the [study rework](2026-12-14-study-rework.md) defers
to in C (codes), E ("depth in Pesak and Iyyun on an order strengthens rulings on it") and its last
line, plus the same change for sermons. Marks: **[proposed]** is Claude's choice, open to change;
**[open]** needs Daniel's decision before building.

**Supersedes, once built:**
- [books as scholarly tools](2026-12-09-books-as-scholarly-tools.md), "Using mastery", first two
  bullets: the flat +12 reliability and the flat +4 sermon gain for a mastered commentary;
- [rulings, sermons and gates](2026-11-11-rulings-sermons-and-gates.md) section 3, where a sermon's
  base reward follows Parshanut experience, and its kinds-only table of which books fit a topic;
- [citation strength and risk](2026-11-23-bet-din-citation-strength-and-risk.md), the reliability
  formula only. Strength, the picks, the roll and the cherem risk stand.

**Does not touch:**
- [Bet Din topics](2026-12-14-bet-din-topics.md). That proposal changes which books cover a case.
  This one changes how strong a citation is. Either can be built first; section 1.6 says what
  changes here if topics land.
- Sefarim writing. It needs its own spec: the author chooses almost nothing, and books written in
  play sit outside the form and bonus tables.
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

### 1.1 The one new number: your depth in the law of the case's order

Every case names an order (`kehillah_din_case_N_pick_effect`). The judge's **order depth** in a
reading is the highest of:

- his depth in that reading on the Bavli volume of the order;
- the same on the Yerushalmi volume, where one exists (Zeraim, Moed, Nashim, Nezikin);
- his depth on the Mishnah, less one. The Mishnah is already cited one step below its standing.

It runs from 0 to 3. Two readings are used, one for each kind of citation **[open, question 1]**:

| Citation | Reading | Why |
|---|---|---|
| Grounded: the most established book | **Pesak** | resting a ruling on settled law is reading for the ruling |
| Innovative: a newer book | **Iyyun** | defending a new view takes analysis of the passage |

This makes the rites judge differently. Since the one-base-reading decision (2026-12-18), Iyyun on
the Talmud is open to every Rabbanite, but Pesak is open only through Religious Law, a book or a
teacher. An Ashkenazi judge is at home with the innovative citation. To strengthen his grounded
one he reads a code (every code teaches Pesak), is persuaded, and then deepens Pesak on the orders
his court hears most. That is a real reason to read codes.

**Traditions without the Talmud [proposed].** Where the cited book is not a Talmud volume and the
judge's rite rejects Iyyun on the Talmud (Karaite, Samaritan), the order depth is his depth in the
cited book's own track. Only a book Authoritative or higher in his rite has one, two levels deep.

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
| Per level of order depth (1.1) | none | **10** |
| A Read commentary on the book (1.3) | 12 | **4, 8 or 12** by its size |
| A code (1.4) | none | **8** |
| Floor and ceiling | 10 to 95 | 10 to 95 |

Worked examples, Learning 15:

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

### 1.4 Codes

A code states the ruling. Citing a book whose catalog `form` is `code` adds **8** to reliability
**[proposed]**. It does not change which book the court picks as its grounded authority: giving
codes a step of standing instead would make a code outrank the Talmud on nearly every case.

The hand-kept `CITE_WEAKER_WORKS` list becomes a rule on `form`: the Mishnah and every `responsa`
book count one step lower. Today's contents are the same three books, so nothing changes in play,
but a responsa collection added to the catalog later is weaker without anyone remembering the list.

### 1.5 The argument from the law

The second argument (`kehillah_din_argument_b_chance_value`) drops "+6 at Talmudics experience 30"
for **+3 per level of Iyyun order depth**, up to +9 **[proposed]**. The first and third arguments
(Diplomacy, Stewardship) are unchanged. The bench bonus is unchanged.

### 1.6 What the player sees

The citation screen already lists its factors. The book's line is split so that each cause has its
own line, in the existing format:

> Your argument: 52% chance
> **Bavli Nezikin** cited: +14%, from its standing in your rite and your Learning
> Your **Pesak** in Nezikin (Learned): +6%
> **Tosafot**, which you have read: +2%

- The reading, the book, the commentary and the depth word (Acquainted, Versed, Learned) are links
  to their tooltips.
- At depth 0 where the reading is open: "You have not studied Nezikin through Pesak."
- Where the reading is closed to the judge, the line names the routes in, as the track tooltip
  does: a tenet, a book that teaches it, or a teacher.
- `kehillah_din_no_source_tt` says "read", not "mastered".

If topics are built, "Nezikin" in these lines is the order the case's primary topic lives in. A
topic with no order (taxes, offices, the law of the kingdom) has no order depth, so only the cited
book's own track (1.1) can count there.

### 1.7 Build notes

- The activity must know the case's order outside the pick. The pick effect sets
  `kehillah_din_case_order` (a flag) on the activity; the order-depth values read it.
- Values: `kehillah_din_order_depth_pesak_value` and `_iyyun_value` on the judge, switching on the
  order over the existing `kehillah_reading_work_<volume>_<reading>_depth` values. They are read
  from tooltips, so every variable read is guarded with `has_variable`.
- The depth is added inside `kehillah_din_cite_measure_effect`, by slot.
- **AI benches.** AI scholars are seeded with depth at the bookmark and study in play
  ([historical study knowledge](../implementation/2026-12-18-historical-study-knowledge.md)). The
  debug event below must show that a typical 1066 Dayyan's citations are not weaker than today by
  more than the 5 points above; if they are, raise the base rather than the standing term.

## 2. Sermons

### 2.1 Which study a sermon draws on

Each topic draws on one core text:

| Topic | Text |
|---|---|
| The weekly portion; a maggid's guest sermon | the Torah |
| Seek the peace of the city; a time of trouble | Nevi'im |
| Neighbours; tzedakah; a maggid's appeal | Ketuvim |

The preacher's **sermon depth** is his deepest level on that text in any reading open to him, with
two rules **[open, question 3]**:

- **Homiletics counts one level higher.** It is the reading for preaching, and since 2026-12-18 no
  tradition holds it as a base reading. It opens through Covenant Community, a book (Pesikta de-Rav
  Kahana, the Kuzari) or a teacher.
- **Aggadah counts as Homiletics** on every topic but the portion: his deepest Aggadah on any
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

- **Which books fit.** The kinds table stands. The catalog `form` adds the books that the study
  rework already calls Preaching books but that no sermon can cite today **[proposed]**:

  | Form | Fits |
  |---|---|
  | Ethics | neighbours, tzedakah, appeal |
  | Liturgy | peace, trouble |
  | Apologetic (the Kuzari) | trouble, guest sermon |
  | Poetry | trouble (today), and the guest sermon |

- **The commentary bonus** becomes the strongest Read commentary on the cited book by size: **6
  large, 4 medium, 2 small**, in place of a flat 4. It shares 1.3's generated value.
- The gains for the cited books themselves (8 grounded, 4 newer) are unchanged.

### 2.4 What the player sees

- The topic screen's options each carry one line naming what the sermon will draw on: "Your
  **Homiletics** on Nevi'im: Versed". With nothing studied: "You have not studied Nevi'im beyond a
  first reading."
- The pillar change is shown as a size (minor, moderate, major), never a number.
- When the Dayyan preaches, the line reads his depth and names him.

### 2.5 Not in this spec

The Shabbat sermon inside a course of study (`kehillah_study_course.0009`) keeps its own roll. A
later link is possible: a sermon won there makes the next yearly sermon stronger.

## 3. Open questions for Daniel

1. **Pesak for grounded, Iyyun for innovative** (1.1). The alternative is the better of the two for
   both. The split is recommended because it makes rites and judges differ and gives codes a job,
   at the cost that an Ashkenazi judge without Pesak gets no depth on his grounded citation.
2. **Lowering the standing term from 8 to 5** (1.2). Without it, depth does nothing for the books
   judges cite most. With it, a judge who has only Read the Talmud is a little weaker than today.
3. **Homiletics one level higher** (2.1). The alternative is to count only Homiletics and Aggadah,
   which would leave most Rabbanite preachers at the base reward until they open one of them.

## 4. Build order

Each stage is checked with xTiger, committed on its own and given the checklist below.

1. **Shared:** the commentary-size value generated from `COMMENTARY` (1.3), replacing
   `kehillah_has_mastered_commentary_trigger` in both systems.
2. **Sermons:** the sermon-depth value, the base reward, the form fits in `SERMON_TOPICS`, and the
   topic line. Smallest and self-contained.
3. **Citations:** the case order on the activity, the order-depth values, the reliability terms,
   the code term, `CITE_WEAKER_WORKS` from `form`, the second argument, and the factor lines.
4. **Debug events** in `events/kehillah_debug_events.txt`'s pattern: one logs a character's sermon
   depth per topic and the base reward; one logs, for a named order, both order depths and the
   reliability of his grounded and innovative citations.

## 5. Checklist (after building)

Sermons, Worms 1066:
1. As a rabbi with the Torah at Midrash 2 and nothing else: the portion sermon's line reads
   "Midrash on the Torah: Versed"; the debug event logs base 18.
2. Open Homiletics (the Kuzari), take it to 1 on Nevi'im: the peace sermon's base is 18, from
   Homiletics counting one level higher.
3. With Hovot ha-Levavot Read, it is offered as a text for a tzedakah sermon.
4. Cite the Torah with Rashi on the Torah Read: the commentary line names Rashi, at the large size.
5. Let the Dayyan preach: the line and the reward follow his depth.

Citations:
6. A judge with Bavli Nezikin Read and no depth, on a Nezikin case: the factor lines show the book
   line and "You have not studied Nezikin through Pesak."
7. Set his Pesak on Bavli Nezikin to 2 (debug): a "Pesak in Nezikin (Versed)" line, and the debug
   event's reliability rises by 20.
8. An Ashkenazi judge without Pesak: the grounded line names the routes in; his innovative citation
   shows an Iyyun line.
9. Cite a code: the code term shows. Cite a responsum: it ranks one step lower, as before.
10. The second argument's chance rises 3 for each level of Iyyun on the case's order.
11. An AI bench at Worms and at Sura: the debug event's reliabilities against today's formula.
12. `error.log` stays clean after hovering every factor line and the sermon topic options.
