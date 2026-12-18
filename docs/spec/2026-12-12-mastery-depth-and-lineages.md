# Mastery depth, the rite's frontier, and teaching lineages

> **2026-12-14: the [study rework](2026-12-14-study-rework.md) supersedes parts of this spec.**
> Commentaries give a bonus to their target with no reach, stacking in full; depth is capped by the
> text's tier (Divine 5, Prophetic 4, Foundational 3, Authoritative 2); and a rebbe teaches his
> readings, not only aids your chance. Section 5's teacher aid and the frontier stand.

**Status: Steps 0–5 built 2026-12-12 (Daniel: "Please implement"), source-checked and xTiger-clean,
not yet live-tested; see "Build record" at the end for what was built, what departs from the
text above, and what is deferred (controversies, canonization at the Synod). Proposal text
first written 2026-12-12; revised the same day: depth has no hard cap; teachers, commentaries
and tools are aids that raise the chance, and can be bad (section 2); core texts follow
standing, not a fixed list, and a book can be received into a rite's canon (section 1); a full
UI section (section 8).** This is an addendum to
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

### Which books are core: a tier in your rite, not a fixed list

**Today (checked 2026-12-12).** The build hard-codes core texts by catalog key:
`is_core()` in `scripts/kehillah_mastery_methods.py` matches the Tanakh, Bavli and Yerushalmi
keys. The 12-10 build record lists this as a departure from the spec. Two problems follow:

- the Mishnah is not core, though R8 names it;
- the core set is the same in every rite.

**Proposed.** A text is core for a reader when its **standing in the reader's rite is Foundational
or higher** (9–11 on the [one scale](2026-11-11-standing-one-scale.md)). Depth, the frontier and
the reading gate then follow standing, not the key. So:

- the Talmud is core for a Rabbanite and not for a Karaite (it stands at Rejected there);
- once canon is set per rite (an open item of the one-scale spec), the Yerushalmi can be core in
  Minhag Yerushalmi alone, and Anan's works core for Karaites.

### Raising a book into the canon

The one-scale spec makes Foundational "doctrine only", and notes that a climb into it (the Zohar's
path) is proposed, not built. This system gives that climb a payoff, so it belongs here:

- **How a book climbs.** A book at Authoritative in a rite can be proposed at the Synod for
  reception into the canon, as an agenda item like a tenet reform. Possible requirements: a
  frontier of 3 or more on it, enough masters, and no live Machloket over it. The Synod already
  weights topics, so pressure comes from its standing, its masters and the tenets its readings
  favour.
- **What it gains.** In that rite it becomes a core text:
  - it has depth, a frontier and the reading gate;
  - every reading it affords is offered (the slot rule's top tier);
  - it pays the sacred-study rewards (Piety, Fulfillment), as now for Authoritative and above.
- **Its readings grow with commentary.** A canonized book should afford more than its authors put
  in it. The readings it affords become its own readings plus the readings of every commentary
  written on it that stands Esteemed or higher in the rite. The Mishneh Torah canonized in a rite
  would gain Iyyun from the commentaries on it. A book in the canon is a book people keep writing
  on.
- **Losing canon.** A rite reform or a lost Machloket can drop it back to Authoritative.
  Masteries and depths stay. As on 12-10, nothing is deleted; the book just stops being core.

This is the controversy hook of section 7 on a larger scale. Canonizing a book of one school's
reading is the biggest move a rite can make.

### How many readings a lower book offers

This is unchanged from the 12-10 slot rule:

| Standing in your rite | Readings offered |
| --- | --- |
| Foundational and above | every reading it affords (and it is core: depth applies) |
| Authoritative, Esteemed | two: its primary, then the one the rite holds most strongly |
| Celebrated and below | its primary only |

A lower book is studied once in each reading it offers: mastered or not, with no depth. Most books
in the catalog afford only one reading anyway. 23 have a second, which opens at Esteemed. A book
that rises from Celebrated to Esteemed opens its second reading. A book that falls closes readings
not yet studied, and keeps those already mastered.

**Data cost.** A dynamic core set means any work could carry depth. Depth and frontier storage must
therefore be generic: a variable per (work, reading) pair, created only when set. Display has to
come from shared widgets with computed values, not new generated branches per work (section 8).

## 2. Aids: what makes the next step likely

**Revision (Daniel, 2026-12-12, same day): there is no hard cap on depth.** An earlier draft of this
section capped depth by the best source of help. Daniel preferred a chance, for two reasons:

- gathering commentaries and teachers to raise your odds of a deeper step is more fun than
  unlocking a limit;
- a chance allows **bad teachers and bad commentaries**, which a cap cannot.

Any course can succeed at any depth. The help you have gathered decides how likely that is.

**The chance for the step from depth d to d + 1** is:

- the existing base and preparation;
- minus the step difficulty for d (section 1);
- minus the frontier penalty, if d + 1 is past your rite's frontier (section 4);
- plus the **aids**.

Each aid is shown as its own named line in the breakdown, as the guide bonuses are today. The
existing mastery cap on the total chance still applies, so no pile of aids makes a step certain.

**Each aid has a quality and a reach.**

- **Quality** is how good the help is, from below zero to high. It can be negative: a bad aid makes
  you worse than studying alone.
- **Reach** is how deep the aid itself goes in this reading on this text: a teacher's own depth, or
  a commentary's recorded depth (section 6). An aid gives its full quality when its reach is at
  least the depth you are trying for. It gives half if its reach is one step short and a quarter if
  two short. Beyond that it gives nothing. Negative quality always counts in full: a confused guide
  confuses you whatever you are studying for.

**The aids, one line each:**

| Aid | Counts | Quality comes from (draft) |
| --- | --- | --- |
| **Teacher.** Your rebbe if you study under him (section 5), otherwise the best instructor in reach: a Yeshiva Visit, the Gaon of a Kallah, a visiting sage | one | his Learning, Diplomacy and opinion of you, as in the 12-09 teacher ceiling; teaching traits (patient, humble and diligent help; impatient, arrogant and lazy hurt); a bonus for the rebbe bond |
| **Commentary** on this text, carrying this reading | the best one, mastered or on the shelf | its recorded depth, its author's skill when writing it, and its standing in your rite. Mastered counts more than shelved. |
| **Tools**: grammars, translations, codes and works of thought for this reading (section 3) | each, with diminishing returns: the second counts half, the third a quarter | a flat amount per tool, more if mastered than shelved |
| **Received tradition** from a rebbe in earlier courses (section 5) | one | the depth recorded; behaves like a weaker teacher with that reach |
| **Chavruta** | one | the flat 12-10 bonus; a partner who knows the reading counts more |
| **Genius**, or an insight event | one | flat |

**Why this keeps the loop's shape without a cap.** Teachers and commentaries help fully only up to
their own depth. So past what anyone in your rite has reached, every aid of your rite is at least a
step short and gives half or less. The frontier stays hard to cross. Only tools, which have no
reach limit, and your own gifts carry full weight there.

### Bad teachers and bad commentaries

- **A bad teacher** is shallow (low reach), or has low Learning or poor teaching traits, or dislikes
  you. His line can be near zero or negative. Your rebbe always counts when you study under him: you
  cannot quietly ignore your own teacher. So a poor rebbe is a real problem, and leaving him has a
  cost (section 5).
- **A bad commentary** is shallow, or was written by an author of low skill, or has fallen to
  Contested or below in your rite. A low-quality commentary is often still the only one you have,
  so it is what you use. A commentary with negative quality is taken only if no better one is
  available, and the card warns about it.
- **Discovery (optional, see open questions).** A teacher's or commentary's quality could start
  hidden, shown as a range ("a respected teacher, it is said"), and be revealed by studying with it
  once. You would find out your rav is mediocre the way a student does.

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

Each tool is an aid line in the chance (section 2), with diminishing returns after the first.
Tools have no reach limit, so they keep their full weight past the frontier. A tool on the shelf
counts for less than a mastered one: a scholar who wants to go deep has to read the grammar, not
just own it.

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
- **Past the frontier** no teacher or commentary of your rite reaches that deep, because none
  exists. They still help, but at half weight or less (section 2). Tools, genius and insight keep
  their full weight. There is also a further penalty for unknown ground
  (`kehillah_frontier_penalty`, draft 10). A step past the frontier is unlikely, not impossible.
- **Crossing it** fires **"Beyond Your Teachers"**:
  - the frontier rises at once;
  - the rite's players get a toast ("In Ashkenaz, no one had read the plain sense of the Torah so
    deeply");
  - the scholar is offered a commentary writing spark on the text;
  - the scholar founds a **school** (section 5).

  This replaces the 12-10 pioneer event, which fired only when a rite did not hold a reading at
  all. Pioneering is now incremental: it can happen in a reading your rite has always held.

**Addendum 2026-12-13: a floor from the rite's own tradition.** Daniel, seeing Rashi's first
Iyyun step on Nashim marked as deeper than anyone in his rite had gone: "you expect me to believe
Rashi is the first Ashkenazi person to become acquainted with Iyyun on the Talmud?" Generations
studied a held reading without leaving a recorded master. So a third source joins the two above:

- a reading the rite holds (state 2) has a frontier of at least 1 (Acquainted);
- a reading central to the rite (state 3) has a frontier of at least 2 (Versed).

Masters and carrier commentaries still raise it from there. It is built in
`kehillah_depth_frontier_base_<work>_<reading>` by `scripts/kehillah_reading_depth.py`.

### Peshat for Rabbanites

> **2026-12-18:** superseded. Peshat is no longer a Rabbanite base reading; see
> [One base reading per genre](2026-12-14-study-rework.md#one-base-reading-per-genre-2026-12-18-decided).

Peshat joins the Rabbanite base readings in R1. It needs no special rule to stay shallow: with no
tools and a frontier of 1, a Rabbanite's chance of a second step is very low.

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
2. **His teachers.** Isaac ha-Levi is his rebbe, a strong teacher who reaches Iyyun 3. Under him,
   Rashi's chance of Iyyun 3 on Nezikin is good. A weaker local rav would have made it a long climb.
3. **His tools.** He masters Onkelos, then Menahem's *Machberet*, then Dunash: three Peshat tool
   lines in his chance. No one in Ashkenaz has gone past Peshat 1 on the Torah, so every step from
   2 onward is past the frontier. His teachers barely help there; his tools carry him. Slow and
   hard, but within reach.
4. **The crossing.** At Peshat 2 he crosses the frontier. "Beyond Your Teachers" fires, he founds
   the school, and he is offered the commentary.
5. **The commentary.** He writes it at Midrash 3 and Peshat 2 or 3 (section 6). It becomes a
   high-quality aid for every Ashkenazi reader of the Torah, and it moves the frontier.
6. **The next generation.** Rashbam, his talmid, reaches Peshat 3 under him with good odds. Then,
   with his own tools, he goes to 4: past his grandfather (section 5, point 6).

## 5. Teachers and students

The relations already exist (`kehillah_rebbe`, `kehillah_talmid` and `kehillah_chavruta` in
`common/scripted_relations/kehillah_yeshiva_relations.txt`). The yeshiva assigns them and
ordination uses them. Reading study does not use them yet. Here is how it would:

1. **Your rebbe is your teacher aid.** A course counts as "under your rebbe" when all of these
   hold:
   - you hold `kehillah_rebbe` toward him;
   - he is alive;
   - you are at his court or yeshiva: enrolled, or on a Yeshiva Visit there.

   He is then the teacher line of your chance (section 2), with a bonus for the bond. Another
   instructor has no such bonus. A good rebbe is the best road below the frontier. A poor one
   always counts while you study under him, so choosing a rebbe matters.
2. **Traditions stay with you.** At the end of each course under him, his depth in that reading is
   recorded as received (`kehillah_received_<work>_<reading>`, only for pairs that have one). After
   he dies or you leave, it remains as a weaker aid line with that reach.
3. **Leaving a rebbe.** You can end the relation, so a talmid of a poor teacher is not stuck. It
   costs opinion with him and with his school, and you keep only what you received.
4. **Becoming a talmid.** The yeshiva already makes students. A new character interaction, "Ask to
   Become His Talmid", reaches a scholar of your faith who holds a reading on a core text at least
   two steps deeper than you.
   - The AI's acceptance weighs opinion, the asker's Learning, and how many talmidim he already
     has (a soft cap).
   - A student may have several rebbes. Rashi had three. Only the one you study under in a given
     course is that course's teacher line.
   - The interaction preview shows what you know of his quality as a teacher (section 2).
5. **Teaching deepens the teacher.** Ta'anit 7a: much from my teachers, more from my colleagues,
   most from my students. Each depth step a talmid gains under you does two things:
   - it gives you `kehillah_teaching_insight`, a bonus to your next course in that reading on that
     text;
   - it gives you some Learning lifestyle XP.

   A scholar has a mechanical reason to take students.
6. **Schools.** A scholar who crosses a frontier, or writes a commentary at depth 4 or more, founds
   a school. His talmidim, and their talmidim, are "of the school of ..." by their primary rebbe.
   Schools:
   - show in the character tooltip;
   - give opinion between members;
   - form the sides of controversies (section 7).
7. **The student goes further.** When a talmid passes his rebbe's depth in a reading, "The Student
   Goes Further" fires for both.
   - The rebbe may bless it: opinion up, and he gains teaching insight.
   - Or he may object. AI weight comes from pride, his tenets, and whether he holds the rival
     reading on that text deeper. Objecting sours the relation and can seed a controversy.

   This is Rashbam and Rashi, inside one family.
8. **The chavruta stays a peer.** He adds progress and a small aid line, as on 12-10, and is never
   the teacher line.

## 6. Commentaries carry depth

A commentary written in play records its target and its readings, as R9 describes. Each reading is
recorded at the **author's depth** in that reading on the target when the book is finished. The
catalog's historical commentaries get depths in the data. For example, Rashi on the Torah could
carry Midrash 3 and Peshat 3; the numbers are to be settled.

It also records its **quality as a guide**, from the author's skill when writing it (Learning and
the writing scheme's existing quality result). A deep reading set down by a careless author is
still a poor guide.

A commentary's depth and quality then set:

- its aid line for readers (section 2): depth is its reach, quality its weight;
- its weight in the frontier, if its standing is Esteemed or higher;
- its weight in Synod pressure for the reading's tenet (R3), scaled by depth and standing.

This answers "what makes Rashi's commentary matter?" It is a teacher in a book. It brings readers
without a master close to what a master would give them. The more the author gathered (depth,
tools, received traditions), the more it gives the whole rite. A shallow or careless commentary
spreads too, and readers who have nothing better are stuck with it.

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

## 8. What the player sees: rethinking how mastery is shown

**Why it needs rethinking.** Today mastery shows as a ribbon or a green "Mastered", plus 12-10's
family icons in three states and a "2/4" fraction. That suits collecting readings. It cannot show
the things this system is about:

- how deep you are;
- how far your rite has gone;
- what help you have gathered;
- what would make the next step likelier.

Mastery should read as **progress on a few great texts**, with ordinary books as the tools for it.

### Principles

1. **Two kinds of book, two looks.**
   - A core text shows a **track** for each reading: depth pips and the rite's frontier.
   - Any other book shows a single **seal**: the reading it taught you, filled when mastered.

   The player should see at a glance which books are ladders and which are tools.
2. **Depth and quality as words and pips, never numbers in prose.** Teacher and commentary
   quality is a word: *Excellent, Good, Fair, Poor, Misleading*. Chances and every factor appear
   only in vanilla breakdowns (`compare_modifier` style lines), as elsewhere in the mod.
3. **Always say what would help.** Every depth view ends with the next step: a named teacher, book
   or tool, or "No one in your rite has gone further".
4. **The frontier is always visible** beside your own depth. Being past it should feel like an
   achievement.

### The reading track (the core of the design)

One row per reading on a core text:

`[family icon] Peshat   ● ● ○ ○ ○   ▲1`

- **Pips** show your depth, in the family colour. Pips past the rite's frontier get a gold edge:
  "you went where no one in your rite had gone".
- **▲** marks the rite's frontier. Its tooltip names who holds it (a living master, or the
  carrier book).
- **State:**
  - open but not begun: outline pips;
  - foreign (learned in another rite): grey pips, italic name;
  - opposed by your rite: the row is struck through, and its tooltip offers Defence of Tradition.
- **Row tooltip:** depth name ("Versed"), the frontier, your best aid on this text and reading
  with its quality word, and the best aid you lack.

The track replaces the 12-10 three-state icon row and the fraction on core texts. It is one shared
widget type driven by computed values (work, reading, depth, frontier, state), not text generated
per work. The 2026-12 memory lesson on GUI text volume (1 MB of generated GUI cost a 26 GB boot)
applies directly.

### Where it appears

| Surface | Core text | Other book |
| --- | --- | --- |
| **Ledger row** | the family icons, each with a small depth digit (Peshat 2, Midrash 3); a gold digit past the frontier | one seal icon, filled when mastered |
| **Book card / detail panel** | the full reading tracks, then an **Aids** block (below) | its seal, and "Supports: Peshat on the Tanakh" for a tool, or "Guide to: Bavli Nashim (Iyyun 3, Good)" for a commentary |
| **Shelf spine** | one ribbon per reading begun; the ribbon lengthens at depth 3 and gets a gold tassel at 5 | one ribbon when mastered, as now |
| **Hover card** | the tracks only | the seal only |

### The Aids block: your study circle for this text

This is a new block on a core text's card. It lists what will count on your next course here, by
reading:

- **Teacher:** your rebbe's portrait and name, his quality word, and his reach ("reaches Iyyun 3").
  A dimmed line shows the best teacher you could reach elsewhere ("At Mainz: Isaac ben Judah,
  Excellent"), so a Yeshiva Visit or a talmid request has a reason.
- **Commentaries:** each one on the text you own or have mastered, with its depth and quality
  word. The one that will count is marked. A Misleading one carries a warning.
- **Tools:** for each reading, the tools you have mastered or shelved, and one you lack, if a
  merchant or a known library holds it.
- **Received traditions,** and **chavruta**, as one line each.

If hidden quality is adopted (open question 3), unknown aids show a reputation ("Reputed: Good")
until you have studied with them.

### Choosing a course ("The Text Before You")

Each option is one reading: `Peshat · Versed → Learned`. A marker shows when the step is past the
frontier. The tooltip is the vanilla breakdown:

- base and preparation;
- step difficulty;
- frontier penalty;
- each aid as its own named line, with its reach ("Isaac ha-Levi: full help", "Rashi on the Torah:
  half, reaches only Peshat 2");
- the total.

A bad aid shows as a negative line ("Your rav's confused teaching").

A reading at depth 5 is offered only as a reread, for Piety and Fulfillment. The scheme widget title
becomes "Study Torah · Peshat, toward Learned".

### Moments

- **A depth step** gets a toast in the vanilla result style, with the depth name and pips.
- **Crossing the frontier** ("Beyond Your Teachers") is a full event, plus a toast to the rite's
  other players.
- **"The Student Goes Further"** is an event for both characters.
- **A book received into the canon** is a Synod outcome, plus a toast to the rite's players.

### The rite and the scholar

- **The Frontier of your rite.** This replaces the rite readings panel of the 12-10 library
  toolbar button. It is a tooltip or small window listing each core text with its deepest reading
  and who holds it, and readings rising within the last ten years. If it is a window, it needs a
  `gui/scripted_widgets` entry, and a restart to load.
- **The character tooltip** adds "of the school of ..." and the scholar's two or three deepest
  readings ("Torah: Midrash 3, Peshat 2"). Rebbes and talmidim already show through the relations.
- **Talmid request preview:** the teacher's quality word and reach in the readings you share.

### Removed or replaced

- The 12-10 three-state icon row and the "mastered/open" fraction on core texts. They stay on
  two-reading lower books, where binary is still right.
- The single green "Mastered" line on core texts.
- The rite readings toolbar tooltip (replaced by the Frontier view above).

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
   - aid quality ranges, the rebbe bond bonus, the reach falloff (full, half, quarter) and the tool
     diminishing returns;
   - how negative a bad aid can go;
   - the teaching-insight bonus.
2. **Distance teaching.** Should a rebbe teach by letter, in the manner of a she'elah, as a weaker
   aid, or only in person?
3. **Hidden quality.** Should a teacher's or commentary's quality start hidden, shown as a range
   until you have studied with it once? It adds discovery, but also UI and save work.
4. **The tension table** for section 7, written against the live tenet definitions.
5. **Whether to scale existing uses with depth** (Bet Din reliability, sermon weight, she'elah
   Greatness), and in what order.
6. **Historical seeds** for 867, 1066 and 1178 (frontiers per rite, the named scholars' depths and
   teaching quality, and the catalog commentaries' depth and quality), checked against the roster
   and the catalog's dates. Rashi's Torah commentary is dated 1100 in the catalog.
7. **Depth 5.** Does it carry a trait, nickname or title ("Master of the Talmud")?
8. **Canonization requirements.** What a book needs before the Synod can propose it for the canon
   (frontier, masters, standing held for some years), and whether a Synod-less rite can canonize
   by rite reform alone.
9. **The Frontier view.** A tooltip, or its own small window?

## Build order (when approved)

0. Core by standing: replace the key-prefix `is_core()` with Foundational-or-higher in the
   reader's rite, and make depth and frontier storage generic per (work, reading).
1. Depth records and the aid lines (teacher, commentary, tools, chavruta), with reach falloff and
   quality, and old masteries converted to depth 1. Add a debug event logging a character's depths
   and each aid line for the open course.
2. The frontier: yearly recompute, "Beyond Your Teachers", and schools.
3. Rebbe rules: the under-your-rebbe check, received traditions, teaching insight, the talmid
   interaction and "The Student Goes Further".
4. Commentary depth, then its effects on guide bonus, frontier and Synod pressure.
5. UI (section 8):
   - the shared reading-track widget and the seal;
   - the ledger digits and the book card tracks;
   - the Aids block;
   - the course options and breakdown;
   - the toasts, then the Frontier view and the character tooltip lines.

   Live-check boot memory and `error.log` after each surface.
6. Controversy trigger (needs the tension table).
7. Reception into the canon at the Synod, with readings from commentaries.

Each step ships with its debug event and a clean xTiger run, and stays out of the succession and
government-law code.

## Build record (2026-12-12)

Built in one pass, steps 0–5 of the build order, on top of the uncommitted 12-09/12-10 reading
system. Source-checked, xTiger-clean on every touched file, **not live-tested**: the checklist is
[docs/testing/2026-12-12-mastery-depth-test-checklist.md](../testing/2026-12-12-mastery-depth-test-checklist.md).

**Where it lives:**
- Generator: `scripts/kehillah_reading_depth.py`, called from `write_methods`
  (`kehillah_mastery_methods.py`) and from the three chance generators in
  `kehillah_library_catalog.py` (`core_lines`). Output goes into the existing
  `kehillah_mastery_methods_generated_*` files.
- Hand-written: `kehillah_reading_depth_values.txt` (all the numbers), `_triggers.txt`,
  `_effects.txt`, `_interactions.txt`, `_opinions.txt`, `events/kehillah_reading_depth_events.txt`,
  `events/kehillah_reading_depth_debug_events.txt`, `kehillah_reading_depth_l_english.yml`.

**What was built:**
1. **Core by standing.** `kehillah_reading_<w>_core_trigger` = standing ≥ 9 in the reader's
   rite, for every work with a reading profile (44 works, not only the 14 the old
   `is_core()` listed). A Synod can raise one by setting the rite variable `kehillah_canon_<w>`,
   which the standing values read as Foundational; nothing sets it yet (step 7).
2. **Depth and the odds.** Depth 0–5 per (work, reading), legacy masteries count 1. On a core
   text the preparation is capped at `kehillah_depth_prep_ceiling` (35, genius 45), the 12-09 aid
   ceilings and aid bonuses switch off, and the chance gets named breakdown lines: depth held,
   past the frontier, rebbe or best teacher, best commentary (by name), tools, received
   tradition, teaching insight, genius, chavruta. Reach falloff is full / half / quarter / none;
   negative quality counts in full.
3. **Commentaries.** Quality is set by the commentary's standing in the reader's rite
   (Authoritative +12 … Banned −8) plus a per-work bonus (Rashi, Tosafot, Ibn Ezra, Rabbenu
   Hananel); a shelved, unmastered one counts 0.6. Reach comes from `GUIDE_DEPTH`. Translations
   (Onkelos, Targum Jonathan, the Samaritan Targum) moved from guides to tools.
4. **Commentaries written in play.** The book stores its author's depth on the target and a
   quality from his Learning and traits; a reader who masters it keeps the best such guide's
   quality and depth (`kehillah_wguide_q/d_<w>_<m>`). The deepest written commentary also sets a
   floor under every rite's frontier. *Simplification:* that floor ignores the book's standing in
   each rite.
5. **The frontier.** A rite variable per (work, reading), recomputed yearly: reset to the deepest
   carrier commentary at Esteemed or higher, then raised by every living master. Crossing it
   moves it at once, founds a school (`kehillah_school` = self) and, for a player, fires
   **Beyond Your Teachers** (`kehillah_depth.0001`), which carries the 12-10 pioneer's
   commentary offer. The old pioneer event (`kehillah_reading.0001`, on a rite reading state of
   Unknown or Emerging) is no longer fired.
6. **Rebbe and talmid.** Uses the existing yeshiva relations. A rebbe is "here" when he shares
   the talmid's court or heads or sits at his yeshiva or the library he is visiting. Then his
   line replaces the best-teacher line, good or bad. Each step taught records a received
   tradition, gives the rebbe teaching insight (spent on his next step) and Learning lifestyle
   experience, and passes on his school. A talmid going past his rebbe's own depth fires **The
   Student Goes Further** (`kehillah_depth.0003`) on the rebbe: proud or "strayed". New
   interactions: **Ask to Become His Talmid** and **Leave Your Rebbe**.
7. **Rewards.** A step of depth on a text already mastered pays the first-mastery XP ladder,
   Piety and Fulfillment instead of the reread's token amounts, with its own result line.
8. **Peshat is Rabbanite.** `kehillah_reading_known_pshat_trigger` is true in any Rabbanite rite.
   *Knock-on fix:* a Rabbanite's Torah commentary used to be Peshat whenever he knew Peshat; it is
   now Peshat only when his Peshat on the Torah is deeper than his Midrash (or he pioneered it).
9. **Seeds (1066).** Isaac ha-Levi (Worms) and Isaac ben Judah (Mainz): Iyyun 3 on Moed, Nashim
   and Nezikin and Midrash 3 on the Torah, each heading a school. Rashi: Torah Midrash 2 and
   Peshat 1, Nashim Iyyun 2, talmid of both, with their Iyyun and Midrash as received
   traditions. So Ashkenaz's Torah Peshat frontier starts at Rashi's own 1, and his second step
   in Peshat crosses it.
10. **UI.** Library rows: each reading name carries its depth digit (green when you pioneered
    it); its tooltip adds your depth, your rite's deepest and whether you went further. Book
    cards: an **Aids** row (teacher, commentary and tools as quality words). Course options:
    "Depth: Versed → Learned", and a line when the step goes past the frontier.

**Deferred, and why:**
- **Controversy trigger (step 6):** needs the tension table (open question 4).
- **Canonization at the Synod (step 7):** the standing hook exists (`kehillah_canon_<w>`); the
  motion, its requirements (open question 8) and canonized books gaining commentary readings
  are not built.
- **UI still to do:** the pip track and ▲ frontier widget, seals for tool books, shelf ribbons,
  the Frontier view, toasts to other players of the rite when a frontier moves, and the
  character tooltip's "of the school of …". The data for each is in place (values above).
- **Seeds for 867 and 1178**, and for old saves' named scholars (open question 6).
- **Opinion between members of one school**, distance teaching (open question 2), hidden quality
  (open question 3).

**Watch:** the generated values file grew from about 1.9 MB to about 3.7 MB. Boot memory and time
should be checked in the first live test.
