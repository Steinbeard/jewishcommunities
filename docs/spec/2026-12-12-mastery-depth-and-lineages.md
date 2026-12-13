# Mastery depth, the rite's frontier, and teaching lineages

**Status: Proposal, 2026-12-12. Not built. Direction agreed in discussion with Daniel (he likes
mastery depth and wants teacher–student relationships to matter for readings); the numbers and
the open questions at the end are not settled.** This is an addendum to
[Reading traditions](2026-12-10-reading-traditions.md) and its 2026-12-11 tenet revision. It
supersedes, in that document:

- the binary "mastered or not" record for **core texts** (sections 2, 6 and R0 step 5 keep it for
  every other book);
- the 12-10 pioneer trigger (section 5 and the Completion's "First of Its Kind"), which fired when
  the rite did not hold a reading at all;
- the teacher path of section 6, which counted any qualified instructor as a full teacher;
- in R1, Peshat's place: it becomes a Rabbanite base reading, and Literalism favours it instead of
  gating it. The R0 worked example (Rashi takes up Literalism) is replaced by the one below.

Everything else in the reading-traditions spec stands: readings and families, the tradition and
tenet layers, opposition and Defence of Tradition, core texts needing an open reading, books
pushing tenets at the Synod.

## Why

Daniel's goals for the sefer system:

1. **Study of the foundational works is a continuous process.** True mastery of the Torah or the
   Talmud is hard, and a scholar keeps coming back to it for more. Commentaries, grammars and law
   codes support that study. For Rashi or any scholarly character there should be a loop of
   discovery and "levelling up", and finding new readings is one path in it.
2. **Trends and controversies** in the Jewish world, tied to the tenet system.

The 12-11 model gives breadth, not depth. Each (work, reading) pair is mastered once. Coming back
to the Torah only adds another reading, and after four there is nothing to come back for.

It also made Rashi take up **Literalism** to read peshat. Literalism is the Karaite and Samaritan
stance of "Scripture alone". Rabbanite peshat never denied the Oral Torah ("a verse never leaves
its plain sense", Shabbat 63a), so this was a conversion where the history shows a deepening.

### The history this models

Rashi did not invent peshat:

- The phrase is talmudic, though there it may mean something nearer "context" than "plain sense"
  (Halivni).
- Plain-sense exegesis as a method came earlier and elsewhere:
  - Karaite exegetes (Yefet ben Ali);
  - Saadia's Arabic translation and commentary;
  - the Spanish Hebrew grammarians (Menahem, Dunash, Hayyuj, Ibn Janah);
  - in northern France just before Rashi, Menahem ben Helbo, whose glosses his nephew Joseph Kara
    passed on.

What Rashi did was make peshat a declared aim in the Ashkenazi world, beside derash. On Gen 3:8
he says he comes only for the plain sense and the aggadah that settles the words. He also founded
a school that took it further: Rashbam (his grandson and student), Joseph Kara, Bekhor Shor.
Rashbam records Rashi saying he would redo his commentaries for the new plain senses being found
every day.

His Talmud commentary did something else again. It wrote down what had been taught orally at the
Mainz and Worms academies. It **made a teacher portable**.

So the model is: in 1066 Peshat already exists in Ashkenaz as a thin practice. Rashi is the first
in his rite to take it deep and write it down. His students go further than he did.

## 1. Depth on core texts

On a **core text** (Foundational or above in the reader's rite, as in R8), each reading the reader
has learned has a **depth** from 1 to 5:

| Depth | Name (draft) |
| --- | --- |
| 1 | Acquainted |
| 2 | Versed |
| 3 | Learned |
| 4 | Expert |
| 5 | Master |

- A **course** on a core text, in a reading, tries for one step of depth. Success raises depth by
  one. The first success gives depth 1, which is what "mastered" means today.
- **Each step is harder.** The chance loses a fixed amount per depth already held
  (`kehillah_depth_step_difficulty`, draft 8 points per level above 1).
- **Every step pays.** The 12-11 XP ladder and the sacred-study Piety rule pay on each new step,
  not just the first mastery. Spiritual Fulfillment and Piety for sacred texts stay tied to
  standing, as now.
- **Rereads become depth courses.** The Foundational reread stays, and now has something to aim
  for.
- **Non-core books stay binary.** People master Rashi, the Kuzari or a grammar once. Those books
  are the tools of section 3, not ladders of their own.

Every existing use of "mastered" (Bet Din citations, sermons, she'elot, ordination, writing
sparks) reads depth 1 or more as mastered. Making them scale with depth is follow-up work.

## 2. The depth cap: what lets you go deeper

A course can only raise depth up to the reader's **cap** for that text and reading. The cap is the
highest of these sources:

| Source | Cap it gives |
| --- | --- |
| The reading is open to you (R0) | 1 |
| **Tools** you have mastered for this reading (section 3) | 1 + number of tools, at most 4 |
| **Your rebbe**, while you study under him (section 5) | his depth in this reading on this text |
| **A tradition received** from a rebbe in an earlier course | the depth recorded then |
| A teacher who is not your rebbe (Yeshiva Visit instructor, the Gaon of a Kallah, a visiting sage) | his depth − 1 |
| A commentary carrying the reading on this text | its depth − 1 on the shelf; its depth if mastered |
| Genius, or a rare insight event | +1 on top of the best source |

The cap explains why the loop has a shape:

- Teachers and books by others can carry you only as far as someone has already gone.
- Your own tools and gifts are what take you further (section 4).

The tooltip names the source of the cap: "Depth cap 4: your rebbe, Isaac ha-Levi".

The ceiling and odds model of section 6 still decides each course's chance. The cap decides
whether the course can raise depth at all. A course at your cap is offered only as a reread
(Piety, Fulfillment), and the card says what would lift the cap.

## 3. Tools: how other books support the core texts

A **tool** is a mastered non-core book that carries a reading and supports a core text. It does
this in either of two ways:

- **On the text:** a commentary or midrash on that text (Rashi on the Torah, Genesis Rabbah,
  Rabbenu Hananel on a tractate).
- **General to the reading:**
  - grammars and dictionaries support Peshat on all of Tanakh (Menahem's *Machberet*, Dunash's
    *Teshuvot*);
  - translations support Peshat on their book (Onkelos on the Torah);
  - codes support Pesak on the Talmud (the Rif, *Halakhot Gedolot*);
  - works of thought support Philosophy (*Emunot ve-De'ot*);
  - and so on through the families.

  The catalog gets a short `supports` table for this. Commentaries already have targets.

Tools do two things:

- they raise the cap (section 2);
- they keep their existing guide bonus to the chance.

A tool only on the shelf gives the guide bonus, not the cap. A scholar who wants to go deep has to
read the grammar, not just own it.

This is the loop: the Torah sends you to other books, and they send you back to the Torah one step
deeper. Book merchants and library journeys become the way a reading arrives from abroad. That is
how the Spanish grammars reached Rashi.

## 4. The rite's frontier

For each rite, core text and reading, the **frontier** is the deepest level reached by either:

- a living master of that rite; or
- a carrier book standing Esteemed or higher in that rite (a commentary carries its recorded depth,
  section 6).

The library's yearly pulse recomputes it. A frontier can fall: when its masters die and no book
holds it, the tradition is lost. This is rare, but it should be possible.

- **Below the frontier** you are learning what your rite already knows. Teachers are the fast road
  (section 5).
- **Past the frontier** no teacher or book of your rite can help, because none exists. Only your
  own tools (which can reach 4), genius and insight get you there. There is also a further penalty
  for unknown ground (`kehillah_frontier_penalty`, draft 10).
- **Crossing it** fires **"Beyond Your Teachers"**:
  - the frontier rises at once;
  - the rite's players get a toast ("In Ashkenaz, no one had read the plain sense of the Torah so
    deeply");
  - the scholar is offered a commentary writing spark on the text;
  - the scholar founds a **school** (section 5).

  This replaces the 12-10 pioneer event, which fired only when a rite did not hold a reading at
  all. Pioneering is now incremental: it can happen in a reading your rite has always held.

### Peshat for Rabbanites

Peshat joins the Rabbanite base readings in R1. It needs no special shallow cap: with no tools and
a frontier of 1, a Rabbanite simply stays at depth 1.

Literalism keeps two roles:

- the Karaite and Samaritan base;
- for anyone who holds it, the favoured bonus of R2.

It is no longer the door to Peshat.

### Worked example: Rashi, 1066

These are proposed seed values, to check against the historical roster.

1. **Where he starts.** In Ashkenaz the Torah's frontier is:
   - Midrash 3 (the Rhineland masters);
   - Peshat 1 (glosses in the manner of Menahem ben Helbo).

   Bavli Moed, Nashim and Nezikin stand at Iyyun 3, held by Isaac ben Judah and Isaac ha-Levi.
   Rashi starts at Torah Midrash 2, Torah Peshat 1 and Nashim Iyyun 2.
2. **His teachers.** Under Isaac ha-Levi (his rebbe), his Iyyun on Nezikin climbs to 3 at the
   speed of teacher-led study.
3. **His tools.** He masters Onkelos, then Menahem's *Machberet*, then Dunash. That gives three
   Peshat tools and a cap of 4. No one in Ashkenaz has gone past Peshat 1 on the Torah, so each
   step from 2 onward is past the frontier: slow and hard, but within reach.
4. **The crossing.** At Peshat 2 he crosses the frontier. "Beyond Your Teachers" fires, he founds
   the school, and he is offered the commentary.
5. **The commentary.** He writes it at Midrash 3 and Peshat 2 or 3 (section 6). It becomes the
   carrier that lifts every Ashkenazi reader's cap and moves the frontier.
6. **The next generation.** Rashbam, his talmid, studies under him to Peshat 3. Then, with his own
   tools, Rashbam goes to 4: past his grandfather (section 5, point 4).

## 5. Teachers and students

The relations already exist (`kehillah_rebbe`, `kehillah_talmid` and `kehillah_chavruta` in
`common/scripted_relations/kehillah_yeshiva_relations.txt`). The yeshiva assigns them and
ordination uses them. Reading study does not use them yet. Here is how it would:

1. **Your rebbe sets your cap.** A course counts as "under your rebbe" when all of these hold:
   - you hold `kehillah_rebbe` toward him;
   - he is alive;
   - you are at his court or yeshiva: enrolled, or on a Yeshiva Visit there.

   Your cap is then his depth (section 2). An instructor who is not your rebbe gives one less. This
   is the best road below the frontier.
2. **Traditions stay with you.** At the end of each course under him, the depth he could teach you
   is recorded as received (`kehillah_received_<work>_<reading>`, only for pairs that have one).
   After he dies or you leave, the record still holds your cap there.
3. **Becoming a talmid.** The yeshiva already makes students. A new character interaction, "Ask to
   Become His Talmid", reaches a scholar of your faith who holds a reading on a core text at least
   two steps deeper than you.
   - The AI's acceptance weighs opinion, the asker's Learning, and how many talmidim he already
     has (a soft cap).
   - A student may have several rebbes. Rashi had three.
4. **Teaching deepens the teacher.** Ta'anit 7a: much from my teachers, more from my colleagues,
   most from my students. Each depth step a talmid gains under you does two things:
   - it gives you `kehillah_teaching_insight`, a bonus to your next course in that reading on that
     text;
   - it gives you some Learning lifestyle XP.

   A scholar has a mechanical reason to take students.
5. **Schools.** A scholar who crosses a frontier, or writes a commentary at depth 4 or more, founds
   a school. His talmidim, and their talmidim, are "of the school of ..." by their primary rebbe.
   Schools:
   - show in the character tooltip;
   - give opinion between members;
   - form the sides of controversies (section 7).
6. **The student goes further.** When a talmid passes his rebbe's depth in a reading, "The Student
   Goes Further" fires for both.
   - The rebbe may bless it: opinion up, and he gains teaching insight.
   - Or he may object. AI weight comes from pride, his tenets, and whether he holds the rival
     reading on that text deeper. Objecting sours the relation and can seed a controversy.

   This is Rashbam and Rashi, inside one family.
7. **The chavruta stays a peer.** He adds progress and a small bonus, as on 12-10, and never raises
   the cap.

## 6. Commentaries carry depth

A commentary written in play records its target and its readings, as R9 describes. Each reading is
recorded at the **author's depth** in that reading on the target when the book is finished. The
catalog's historical commentaries get depths in the data. For example, Rashi on the Torah could
carry Midrash 3 and Peshat 3; the numbers are to be settled.

A commentary's depth then sets:

- the cap it gives readers (section 2);
- its guide bonus to the chance, scaled by depth;
- its weight in the frontier, if its standing is Esteemed or higher;
- its weight in Synod pressure for the reading's tenet (R3), scaled by depth and standing.

This answers "what makes Rashi's commentary matter?" It is a teacher in a book. It brings readers
without a master close to what a master would give them. The more the author gathered (depth,
tools, received traditions), the more it gives the whole rite.

## 7. Controversies

This is the direction only. It reuses the existing Machloket and cherem flows from
[Reviews and cherem](2026-11-11-reviews-and-cherem.md) and the Synod.

**When it starts.** A frontier in a rite rises past 3, and the rising reading is in tension with a
tenet the rite holds (a tension table, still to be written). Examples:

- Philosophy against Esotericism or against traditionalists: the Maimonidean controversy;
- deep Peshat against Oral Torah;
- Mysticism against Reasoned Theology.

The yearly pulse may then open a Machloket over the carrier book.

**The sides** are the masters of each reading, grouped by school, weighted by depth.

**How it ends.** The losing reading's carriers lose standing. That can lower the frontier, and in
the extreme close the reading on core texts in that rite. The winning side's tenet gains Synod
pressure.

**Karaite–Rabbanite polemic** keeps its own route, Defence of Tradition (R6). Depth in Defence of
Tradition could later weight disputations.

## 8. What the player sees

- **Depth pips** (1–5) under each reading icon on the ledger card, the tooltip and the shelf
  ribbons. The 12-10 icon strips stay; pips are an overlay.
- **The icon tooltip** shows:
  - depth and cap, with the cap's source;
  - the frontier in your rite;
  - the best way to raise the cap: a named tool, a named possible rebbe, or "No one in your rite
    has gone further".
- **The course card** in "The Text Before You" shows "Depth 2 → 3" and whether the step is past
  the frontier.
- **The character tooltip** shows "of the school of ...". Rebbes and talmidim already show through
  the relations.

## 9. Saves and data cost

- **Existing core-text masteries** become depth 1. The historical roster seeds real depths for
  named scholars at game start, and for an old save on its first pulse.
- **Storage:**
  - depth is a per-character variable for each (core text, reading) pair the character has
    learned;
  - received traditions likewise;
  - frontiers are rite variables, only for pairs someone has reached.

  There are about 14 core texts and 11 readings. That is many possible keys, but few that are set.
- **Watch the generated files.** The 12-10 generated values file is already 1.8 MB. Depth display
  should use computed values over generated per-work branches where it can (see the GUI
  text-volume lesson in memory, 2026-12).

## 10. Open questions

1. **Numbers:**
   - step difficulty;
   - frontier penalty;
   - tool cap of 4 (should depth 5 need a rebbe or a genius?);
   - the teaching-insight bonus.
2. **Distance teaching.** Should a rebbe teach by letter, in the manner of a she'elah, at a lower
   cap, or only in person?
3. **The tension table** for section 7, written against the live tenet definitions.
4. **Whether to scale existing uses with depth** (Bet Din reliability, sermon weight, she'elah
   Greatness), and in what order.
5. **Historical seeds** for 867, 1066 and 1178 (frontiers per rite and the named scholars' depths),
   checked against the roster and the catalog's dates. Rashi's Torah commentary is dated 1100 in
   the catalog.
6. **Depth 5.** Does it carry a trait, nickname or title ("Master of the Talmud")?

## Build order (when approved)

1. Depth records and the cap from openness, tools and commentaries, with old masteries converted
   to depth 1. Add a debug event logging a character's depths and caps.
2. The frontier: yearly recompute, "Beyond Your Teachers", and schools.
3. Rebbe rules: the under-your-rebbe check, received traditions, teaching insight, the talmid
   interaction and "The Student Goes Further".
4. Commentary depth, then its effects on guide bonus, frontier and Synod pressure.
5. UI: pips, tooltips and the course card.
6. Controversy trigger (needs the tension table).

Each step ships with its debug event and a clean xTiger run, and stays out of the succession and
government-law code.
