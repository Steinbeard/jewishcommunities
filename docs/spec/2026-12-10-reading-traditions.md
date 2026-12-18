# Reading traditions: how readings exist, spread and are learned

> **2026-12-14: the [study rework](2026-12-14-study-rework.md) supersedes parts of this spec.** It builds
> the 2026-12-11 revision, and changes it: a reading learned from a book or a teacher opens its track
> on core texts whether or not you take its tenet (replacing R6's "a tenet-linked reading needs its
> tenet"), and a conversion freezes only readings the new rite opposes. The slot rule (section 3)
> and R8's per-reading study of lesser books give way to one Read per book. See its section H.

**Status: Revised 2026-12-11. Tenets replace the rite reading score (see "Revision 2026-12-11" below; approved in direction by Daniel, not yet built). Until it is built, the source still runs the score of section 4. Earlier status: full prototype (build steps 1–5) in source, 2026-12-10. xTiger reports nothing new. Not live-tested. Polish is deferred to the UI pass; see "Build record" and "Completion" at the end.** Daniel asked for a full prototype before UI polish. This revises [Reading methods and access to Talmud study](2026-12-09-reading-methods-and-talmud-study.md) in these areas: which methods a book offers, how odds and teachers work, and the commentary aids. Its record of methods on each work stays as it is. The UI section of [Showing reading methods](2026-12-10-reading-method-display.md) still applies. Its colours and ribbons now follow this document's families.

## Why

Study should express a community's culture. Layered readings exist because a text is canonical in some tradition. Karaites do not read midrashically, and Peshat entered Ashkenaz with Rashi. Readings should therefore come from books and traditions, not from a fixed per-book list. The test for each layer is whether the player makes a different choice or sees a story because of it. History should arrive as events the player notices, not as numbers that move unseen.

## Revision 2026-12-11: tenets replace the rite reading score

**Status: direction approved by Daniel on 2026-12-11. Not built.** This supersedes:
- section 4 (rite states, the trend score, thresholds, hysteresis, masters in the score);
- the rite half of sections 5 and 8;
- the rite readings panel of section 7;
- the debug window of the 12-11 runbook section.

Everything else stands: readings and families (section 1), what a book affords (section 2), personal knowledge, how a core work is mastered (section 6), and the reward ladder of the 12-11 addendum.

**Why.** The yearly score was invisible. Daniel needed a debug window to see why Peshat was Emerging in Ashkenaz. Tenets are already visible, already distinguish rites, and already change through rite reform and the Synod. Making tenets the readings themselves was rejected, for three reasons:
- many tenets are not ways of reading (Kiddush Hashem, Messianic Hope, Communal Identity);
- a rite holds only a few tenets;
- the core Rabbanite readings have no tenet.

### R0. The whole rule in one place (2026-12-11)

The tenet gate applies only to **core texts**. Every other book is the way past it. Sections R1 to R9 detail each step.

Can character C study book B through reading R?

1. **B must afford R.** A book offers only its own readings.
2. **R must not be opposed by C's rite** (R6). If all of B's readings are opposed, B offers Defence of Tradition instead.
3. **If B is not a core text** (below Foundational in C's rite), C may study it through any of its readings. Nothing else is checked.
4. **If B is a core text** (Tanakh, Talmud or Mishnah at Foundational or above), R must be open to C. One of these must hold:
   - (a) C's rite holds R: a base reading of its tradition, or a rite tenet favours it (R1);
   - (b) C holds R's tenet personally, or has it as a leaning where personal tenets are unavailable (R2);
   - (c) R has no tenet and C already knows it (R6).

   (Daniel, 2026-12-11: commentaries work through these gates, not around them. An earlier (d), in which a mastered commentary opened its reading on its target, was dropped. It let a reader who declined a tenet use that tenet's reading anyway.)
5. **Mastering any book through R teaches R.** If R is tied to a tenet, C is offered that tenet personally, which then satisfies (b) everywhere.

Worked example: Rashi in 1066 Ashkenaz.
- The Torah offers him Midrash and Homiletics through (a).
- He masters Onkelos, which is not core, so step 3 applies. Onkelos teaches Peshat, and Rashi takes up Literalism.
- Peshat is then open to him on every core text through (b).
- A student who masters Rashi's commentary through Peshat but declines Literalism keeps Peshat closed on core texts. They were offered the method and turned it down.

### R1. A rite's readings: baseline plus tenets

A rite **holds** a reading (the old Recognized) when its **tradition** gives it as a base reading, or when it holds a tenet that favours that reading.

> **2026-12-18:** the table below is superseded. Each tradition now has one base reading per genre; see
> [One base reading per genre](2026-12-14-study-rework.md#one-base-reading-per-genre-2026-12-18-decided).

**Base readings belong to the tradition, not to each rite** (Daniel, 2026-12-11; a per-rite table was drafted and rejected as less clean). The tradition is the rite's existing Temple Authority doctrine (`kehillah_rite_tradition_triggers.txt`). So a rite founded in play keeps its parent's base readings unless its tradition changes. Rites then differ through their tenets.

| Tradition (doctrine) | Rites today | Base readings |
| --- | --- | --- |
| Rabbanite (`temple_authority_rabbinic_doctrine`) | Bavli, Yerushalmi, Ashkenaz, Sepharad, Malabarism, Kuzarism and the rest | Midrash, Homiletics, Aggadah, Iyyun, Pesak |
| Toric / Karaite (`temple_authority_toric_doctrine`) | Karaism | Peshat, Iyyun (independent analysis of Scripture; see R6) |
| Samaritan (`temple_authority_samaritan_torah_doctrine`) | Samaritanism | Peshat |
| Priestly (`temple_authority_kohanim_doctrine`) | Haymanot (Beta Israel) | Peshat, Devotion, Tradition (the Orit read with the priests' inherited law; no Talmud) |

The priestly row replaces the old prototype's treatment of Beta Israel as Rabbanite. Tenets add to these (the table below). Opposition (R6) removes readings from them.

**Two layers** (Daniel, 2026-12-11): the **tradition layer** (above) gives each major Jewish doctrine its own base readings, managed apart from tenets. The **tenet layer** (below) favours readings, and opens them where the tradition does not. Every reading has at least one live tenet, and several tenets may favour the same reading.

Only live, pickable tenets are used. The retired stubs from the November faith revision are not: Pilpul, Pesak, Ge'onut, Minhag Avoteinu, Emunah Temimah, Ba'alei ha-Miqra and Talmud Torah. Communal Identity is held by no Jewish faith in the mod, and Daniel rejected its flavour.

| Tenet | Favours | Note |
| --- | --- | --- |
| Scholarly Study (Rabbanite name: **Oral Torah**) | Midrash, Iyyun, Aggadah | Rabbanite at heart: the Rabbi trait is one of its virtues. Proposed: unpickable for Karaite and Samaritan rites. |
| Literalism | Peshat | Held by Karaism and Samaritanism today |
| Religious Law | Pesak, Defence of Tradition (proposed) | Both law readings. Takes over from Ge'onut and the old Pesak tenet. |
| Reasoned Theology (the old Hokhmah) | Philosophy and Theology | |
| Covenant Community | Homiletics | Teaching and binding the congregation |
| Sacred Liturgy; Asceticism | Ethics and Devotion | |
| Esotericism | Sod, Mysticism | |

**Opposition comes from the tradition layer, not from tenets**, now that Emunah Temimah is gone. Karaite and Samaritan traditions oppose Midrash and Aggadah, and Iyyun on the Talmud. A reader who held a reading before converting keeps it as foreign.

Doctrine caps (Karaites and Midrash, Esotericism and the esoteric readings) are now expressed by this table instead of a separate cap.

The table above is the first draft. The exact list is settled when built, against the tenet definitions.

### R2. What "favoured" gives

- **Held:** a reading the rite holds is open to every member on books that carry it deep enough (the slot rule of section 3, unchanged).
- **Favoured:** when the rite or the reader holds a tenet for the reading:
  - study through it gets a bonus to the mastery chance, shown as its own line in the chance breakdown;
  - a first mastery through it climbs one step on the 12-11 XP ladder.
- **Personal tenets** work like rite tenets for one person: they make the reading known, and give the favoured bonus.
- **Personal leaning** stands in where personal tenets are not available. It is the reading the character has mastered on the most works, and it gives the favoured bonus only, not knowledge.

### R3. How readings spread: books push tenets

There is no yearly score. Books still matter in two places:

1. **Standing** decides which readings a book offers (section 3, unchanged).
2. **Reform pressure.** The Synod already prefers a book controversy's queued tenet when it picks topics (2026-11-26 Synod consolidation). Books carrying a favoured reading do the same for that reading's tenet. Peshat books of high standing in a Rabbanite rite queue Literalism as a proposal. The pioneer loop becomes: pioneer, then book, then standing, then a Synod proposal, then the tenet, then the reading is held.

History then arrives as a decision the player sees, not as a quiet state change.

### R4. Personal knowledge (section 5, simplified)

A character knows a reading if:
- their rite holds it; or
- they hold its tenet personally; or
- they mastered a book through it (any rite or faith).

Mastery-based knowledge is never lost. Pioneer sparks stay: they fire when someone studies a core text through a reading their rite does not hold.

### R5. What gets removed when built

- The rite variables `kehillah_reading_state_*`, `kehillah_reading_score_*` and `kehillah_reading_prev_score_*`, and the trend values.
- The yearly update, the new-rite hooks of 12-10, and the masters lists in the score.
- The state toasts.
- The rite readings panel, rebuilt as a short "Your rite holds" list with each reading's source (baseline or which tenet).
- `event kehillah_reading_debug.1`, or a much smaller version listing holds and sources.

The masters lists stay only for the visiting sage.

Saves: the rite variables are simply ignored and can be cleared once by the old-save pulse.

### R6. Decisions (Daniel, 2026-12-11)

- **Karaite law is analysis, not Pesak.** Pesak is binding rulings by authority. Karaite principle runs the other way: Anan's maxim, "search well in Scripture and do not rely on my opinion", asks each reader to derive the law himself, by analogy and reasoning from the text. So a Karaite rite's baseline is Peshat and Iyyun.
  - For Karaites, Iyyun means analysing Scripture, not the Talmud. The Talmuds have too low a standing in Karaite rites to offer it, so no extra block is needed.
  - Pesak stays possible, through a tenet or a personal tenet. Karaites did write codes, such as Anan's *Sefer ha-Mitzvot*.
  - A Karaite name for their Iyyun (e.g. "Hippus", searching) belongs with the faith-specific names of follow-up 9.
- **Held but not favoured gives a slight bonus.** It is a smaller line in the chance breakdown than the favoured bonus. A reading you know only personally gets neither.
- **A tenet-linked reading needs its tenet.** If a reading is favoured by a tenet and your rite does not hold it, it is open only to those who hold the tenet personally. Where personal tenets are unavailable, a personal leaning counts instead.
  - Readings with no tenet (Midrash, Homiletics, Aggadah) stay learnable from books, **except where your rite opposes them** (next point).
- **Opposed readings are closed, and the opponent's books are read to refute them** (Daniel: a Karaite learning Midrash is "a flavor fail").
  - A rite can oppose a reading. Karaite rites oppose Midrash and Aggadah, and Iyyun on the Talmud. (Opposition is set by the tradition layer; no live tenet opposes a reading.)
  - Members of that rite cannot learn or study through an opposed reading. A reading they knew before converting stays known, but it counts as foreign, as section 8 already says for conversions.
  - A book whose own readings are all opposed for you offers **Defence of Tradition** instead: reading it to refute it. This is the historical Karaite polemicist, such as Salmon ben Jeroham or Qirqisani, who knew rabbinic midrash well and wrote against it. It also works the other way round: Saadia reading Karaite works.
  - Mastering a book this way teaches Defence of Tradition. It does not teach the opposed reading.
- **The book route leads to the personal tenet.** A book always offers its own main reading: Onkelos offers Peshat to anyone. Mastering a book through a tenet-linked reading your rite does not hold offers an event to take up that tenet personally. Where personal tenets are unavailable, the reading becomes your leaning. The pioneer is now simply a holder of the personal tenet, so the Rashi path survives: master Onkelos, take up Literalism, study the Torah through Peshat, write the commentary, and push Literalism at the Synod.

### R8. Core texts need a reading; other books teach one (draft, 2026-12-11)

Daniel: it is wrong to "master" the Torah or the Talmud with no method. Lesser books should be readable without one and teach a method instead. This replaces the "plain study" fallback that was discussed and not adopted.

- **Core texts** (Foundational and above in your rite: the Tanakh, the Talmuds, the Mishnah) can be studied **only through a reading open to you**. With none open, "The Text Before You" offers no study. The card says what would open one: a rite tenet, a personal tenet, or mastering a book that teaches a reading. The current fallback "Open the book", which silently uses the work's first reading, is removed for core texts. This closes the leak by which a Karaite could master the Bavli and learn Iyyun.
  - **Built 2026-12-13, for players.** "Open the book" now shows only when no reading is open and the text is not core. Before, it always showed, repeating the default reading without the chavruta bonus. On a core text with no reading open, the event says what would open one. Every player now also gets **"Never mind."** This ends the course and refunds the Piety if this opening was paid for (`kehillah_study_opening_paid`, set by the Learn Torah decision and by the shelf's Study button). The AI still takes "Open the book" on any text, because it cannot choose the reading options. So the Karaite-Bavli leak stays open for AI readers.
  - **Same day, numbers in place of descriptions** (Daniel: "give specific values instead of just describing mechanics"). Each reading option now lists its chance in the Study button's four groups (You, The book, Where you stand, Help), plus the study partner's bonus and any amount the 5-95 limits cut off. The values are previewed in `immediate` through `kehillah_reading_current_chance_g1`..`g4`, which `scripts/kehillah_reading_option_groups.py` generates along with the 66 loc keys. These lines replace "Your background suits / works against this reading". The frontier lines now show the penalty's value from `kehillah_depth_frontier_penalty`.
- **Every other book always offers its own readings**, whatever your rite holds. This was already true of single-reading books, and becomes true of all non-core books. Mastering a book through a reading teaches that reading. For a tenet-linked reading your rite does not hold, it offers the personal tenet (R6). So commentaries, codes, grammars and works of thought are the doors into new readings. Opposed readings stay closed: such a book offers Defence of Tradition instead (R6).

### R9. Commentaries in the tenet model (draft, 2026-12-11)

A commentary is a book about another book (its **target**: a book of the Tanakh, a Talmud order, the Mishnah). It carries one or two readings. In the tenet model it does four things:

1. **It teaches its readings.** Study it like any non-core book (R8): mastering Rashi on the Torah through Peshat teaches Peshat and offers Literalism.
2. **It guides study of its target.** Owning it gives a bonus to studying the target in the commentary's reading; mastering it gives a larger one. The bonus applies only when that reading is open to the reader through the R0 gates. This is section 6's "alone with a commentary" path, kept. It is the usual way into a core text without a teacher.
3. **It opens nothing by itself** (Daniel, 2026-12-11). An earlier draft let a mastered commentary open its reading on its target past the tenet gate. It was dropped so that holding a tenet keeps its meaning. The commentary's way in is point 1: it teaches the reading and offers the tenet.
4. **It pushes its reading's tenet at the Synod** (R3). The pressure scales with its standing in the rite, and is greater the more it builds on the reading.

**Two readings on one commentary.** A commentary may carry two readings, as Rashi does (Midrash and Peshat). The earlier "Built on / Practises / Touches on" idea gives each reading a level. That level now sets the strength of points 2 and 4, not a rite score. Rashi on the Torah would be built on Midrash and practise Peshat. A commentary written in play gets its readings and levels from the author's choices while writing. That design is still to be agreed (see the 12-11 discussion of the writing flow).

### R7. Still open

- Does any other vanilla tenet belong in the table, such as Communal Identity for Homiletics?
- How large are the favoured and held bonuses (the numbers belong in a values file when built)?

## 1. Readings and families

The eleven methods of the 12-09 build keep their IDs and become **readings**. Each belongs to a **family**, a hermeneutic kind that other faiths could name for themselves later. Families set the colour.

| Family | Colour | Readings |
| --- | --- | --- |
| Analysis | blue | Peshat, Iyyun, Philosophy and Theology |
| Law and disputation | red | Pesak, Defence of Tradition |
| Preaching and teaching | gold | Homiletical Reading, Aggadah, Ethics and Devotion |
| Exposition | teal | Midrashic Reading |
| Esoteric | purple | Esoteric Reading, Mysticism |

No book affords two readings of one family, so colour alone identifies a reading on a book. Each family also has its own icon shape.

## 2. What a book affords

Each catalog work gets `readings`: the readings its text can sustain, in a fixed order. Its **primary** reading comes first.

- **Canonical texts** (Tanakh, Talmuds, Mishnah and the pilot Machshavah works) keep the pilot sets.
- **Commentaries and other works** default by genre and `kinds`. A Torah commentary or midrash takes the reading it practises. Talmudics works take Iyyun, or Pesak for codes and responsa. Hashkafa works take their argument's reading. A short override table in the catalog handles exceptions: Rashi on the Torah is Peshat with Midrash, Genesis Rabbah is Midrash with Homiletics, the Zohar is Mysticism with Devotion.
- A work's readings are also what it **carries** (section 4). A commentary carries its readings to the texts it expounds.

## 3. What a reader is offered

A reading is offered on a work when all three conditions hold:

1. **The work affords it.**
2. **It is recognized.** Either the reader's rite holds the reading at Recognized or Normative (section 4), or the reader personally knows it (section 5).
3. **The work is deep enough in the reader's rite.** Divine, Prophetic and Foundational works offer every recognized reading. Authoritative and Esteemed works offer two. Lower works offer only the primary. The two slots go to the primary reading first, then to the readings the rite holds most strongly.

Readings that fail these conditions are hidden. A reading the reader could reach through a known carrier shows as a dim "?" in the icon row (section 7). As a result, a Rabbanite gets four courses of study from the Torah and one from a popular commentary. Rewards already scale with standing, so the rite's normative texts are also the most rewarding.

## 4. Rite states and trends (superseded by the 2026-12-11 revision; kept as a record of the prototype)

Each rite holds a state for each reading: **0 Unknown, 1 Emerging, 2 Recognized, 3 Normative.** It is stored as `var:kehillah_reading_state_<reading>` on the rite.

**The trend score**, computed by the annual library pulse for each Jewish rite and reading:

- each carrier work extant in the world, weighted by its standing in this rite: Foundational and above 12, Authoritative 8, Esteemed 5, Celebrated 3, Popular 1, Contested and below 0;
- 2 for each living scholar of this rite who has mastered the reading on any work, capped at 20;
- 1 for each use of the reading in a sermon, ruling or disputation in the last ten years (once those uses exist; see section 9).

**Thresholds:** Emerging at 8, Recognized at 20, Normative at 45. A reading falls one state only when the score is a third below the lower threshold, so states do not flicker.

**Doctrine** overrides the score. A blocked reading's state is capped at Emerging:

- Karaite rites (`tradition: karaite` faiths) block Midrashic Reading, Aggadah, Iyyun and Pesak on the Talmuds. Their own scripture reading is Peshat. A Karaite legal reading of scripture is follow-up work.
- Esoteric Reading and Mysticism need Esotericism on the rite (or the person, section 5) to pass Emerging.
- A rite tenet that argues against a carrier (existing `argues_for` data) halves that carrier's weight.

**Start of play.** No separate seed table exists. At game start the pulse runs once, skipping the hysteresis, so each bookmark's states come from the works extant at its date. In 867, Midrash and Homiletics are normative for Rabbanites and Peshat is only emerging. In 1066, Peshat is recognized in Ashkenaz once Rashi's commentary circulates. In 1178, Philosophy is recognized in Sefarad.

**Moments.** When a reading changes state in a rite, every Jewish player of that rite receives one event or toast, for example "In the academies of Ashkenaz, students now read the plain sense as Rashi taught it." The ledger also shows "rising / falling" next to the reading's icon. A reading that becomes Recognized while a cherem or Machloket is active against one of its carriers starts the existing controversy flow, with no new system.

## 5. Personal knowledge and pioneers

A character **knows** a reading if any of these is true:

- their rite recognizes it;
- they mastered a carrier of it, from any rite or faith;
- they mastered it on any work.

Knowledge is stored as `kehillah_known_readings` on the character and is never removed.

A **pioneer** knows a reading that their rite holds only at Unknown or Emerging. They can study it on core works, at the odds of section 6. A first success on a Foundational work offers a writing spark: *the first commentary of its kind in your rite*. The authored work carries the reading, and its standing drives the trend. This loop (pioneer, book, standing, recognized tradition) is how new readings emerge. Masters also add 2 each to the trend.

## 6. How a core work is mastered (revises the chavruta and rebbe system)

A **core work** is Foundational or above in the reader's rite. It can realistically be mastered in a reading in three ways:

| Path | Preparation ceiling | Notes |
| --- | --- | --- |
| **Under a master** | 70–85 | The instructor knows the reading on this work. This happens on the benches of a yeshiva (enrolled, on a Yeshiva Visit, or at one's own community's yeshiva) or at a **Kallah**, where the Gaon counts as teacher for the tractate of that Kallah, for two years after attending. The teacher's Learning and opinion of the student set the ceiling, as on 12-09. |
| **Alone with a commentary** in the reading | 40 (on the shelf), 50 (mastered) | A commentary practising the reading on this work. It rewards a very learned reader: preparation (Learning, depth and traits) fills the ceiling. |
| **Exceptional** | 15 alone; 30 for Genius | Plus rare events: a visiting sage passing through who teaches one course, or a sudden insight. |

The base, language and scheme bonuses stay separate, as in the Talmud model of 12-09, which now covers **every** core work, not just the Talmuds.

**The chavruta becomes a peer.** A study partner no longer counts as a teacher, and neither does a Dayyan on Learn in Chavruta. The partner gives a flat +5, or +10 if they know the reading. They also speed progress through the existing aptitude bonus. The separate partner option in "The Text Before You" is removed. Every reading option studies with the partner if one is available.

**Non-core works** keep the ordinary model (base 32 and the existing factors). People read Rashi, Ibn Ezra and the Kuzari directly. Their commentary bonuses flow to the texts they expound, as now.

**Commentaries.** Every book is studied the same way. A commentary on the shelf gives a guide bonus to anyone studying its target in its reading. A mastered commentary gives a stronger bonus and makes its readings known to the reader (section 5). Mastering a commentary never masters its target.

## 7. What the player sees (prototype level; polish comes later)

- **Ribbons** on shelf spines: one per mastered reading, in its family colour.
- **The ledger card and tooltip** "Your study" row become a row of family icons. Filled means mastered. Outlined means offered but not mastered. Dim means a foreign reading (mastered, but unrecognized in the current rite). A "?" marks a reading reachable through a known carrier. Each icon's tooltip has three lines: the reading and its status, what it is used for, and the best help in reach.
- **A ledger row fraction**, such as "2/4", for works with more than one reading.
- **Option tooltips in "The Text Before You"**, as built on 12-10, plus the path in use (master, commentary or alone).
- **Rite readings.** A small panel on the rite or ledger lists each reading's state and trend arrow.

## 8. Conversion and changes in standing

- Mastery and knowledge are never deleted.
- After a conversion, readings unrecognized in the new rite become **foreign**. They are shown dim and count for nothing in the new rite's uses. They become active again if the rite later recognizes them.
- A work that rises in standing opens new courses. A work that falls closes courses not yet taken, but keeps those already mastered.

## 9. Follow-up (direction, not commitment)

- Uses that pay off a reading: sermons (preaching family), Bet Din and she'elah answers (law), disputations (analysis and defence), and writing sparks by reading. Each use also feeds the trend.
- A Karaite legal reading of scripture.
- Christian and Islamic names for the families, once non-Jewish libraries exist.
- **New rites and divergence (Daniel, 2026-12-10).** A rite can be founded without a Synod; vanilla lets rites diverge in other ways. Since the 2026-12-10 fix, a new rite copies its origin rite's book standings (`origin_rite`, with the faith's main rite as fallback). Its readings are scored at once through `on_rite_created`, and through the Synod's foundings for script-made rites. So a new rite starts with nearly its parent's readings; only doctrine caps (a new tenet) and its own master count differ. A later idea: let a rite deliberately raise or lower a book's standing as an act of divergence. Today standing moves only through reception, reviews, cherem and Machloket. A rite would then drift from its parent, and its readings would follow on the yearly pass. Not designed yet.

## Build order

1. Data: families, `readings` for each work, carriers, and the depth rule. The offered-readings triggers replace `kehillah_current_reading_allows_*`.
2. Rite states and the trend pulse, with the start-of-play pass, the doctrine blocks and the state-change events.
3. Study paths: the core-work ceilings, the peer chavruta, the Kallah teacher window and the exceptional path. Remove the partner option.
4. Personal knowledge, pioneers and the first-of-its-kind spark.
5. UI: icons, ribbons, the ledger fraction and the rite readings list.

Each step ships with a console debug event that logs the relevant state (`kehillah_mastery_methods_debug`), and xTiger must stay clean.

## Live checklist (after the build)

1. 867, 1066 and 1178 starts. Log the rite states for Ashkenaz, Sefarad, Minhag Yerushalmi and Karaites, and compare them with section 4's history.
2. Play a Karaite. The Torah offers no Midrashic Reading, and the Talmud offers nothing.
3. Study the Bavli alone, with Rashi on the shelf, and at a yeshiva. Check the ceilings shown. A chavruta must no longer act as a teacher.
4. Attend a Kallah, then study its tractate at home within two years. The Gaon appears as teacher.
5. Convert rites. Foreign readings appear dim and nothing is lost.
6. Force a reading's score over a threshold. The event fires once, and the ledger shows the arrow.

## Build record (2026-12-10)

**Built:**

- **Readings, families and primary readings.** `scripts/kehillah_reading_traditions.py`, called from `kehillah_mastery_methods.write_methods`. It assigns a primary reading (`PRIMARY`) to the 95 single-reading catalog works. The 100 authored-work slots have none yet.
- **Rite states.** `kehillah_reading_state_<reading>` and `kehillah_reading_score_<reading>` are set on every active Jewish rite.
  - The trend combines carrier standing in the rite with up to 20 for masters, counted from the global list `kehillah_reading_masters_<reading>`.
  - Doctrine caps apply: Toric and Samaritan rites cap Midrash, Aggadah and Iyyun at Emerging. Esoteric Reading and Mysticism need Esotericism on the rite to pass Emerging.
  - States update on the yearly pulse with hysteresis. A toast goes to the rite's players on each change.
  - The first pass is silent: at game start (after standings are seeded), or once on an old save.
  - Debug: `event kehillah_mastery_methods_debug.2` logs every rite's states and scores. `.3` forces an update with toasts.
- **Offered readings.** `kehillah_reading_<work>_<reading>_offered_trigger` checks two things: whether the reading is known (the rite holds it at Recognized or above, the reader knows it personally, or a personal Esotericism meets an Emerging rite state), and the reader's rank against slots by standing (Foundational and above: all; Esteemed and Authoritative: 2; others: 1).
  - The event options, the default reading and a chosen reading all respect this.
  - "The Text Before You" now fires only when there is a choice of two readings or more.
- **Known readings.** Mastering any reading, or any single-reading work, adds it to `kehillah_known_readings` and to its masters list. This is the pioneer path: a known reading is offered even where the rite does not hold it.
- **Library rows.** Four display slots per work (`kehillah_lib_reading_slot_<work>_<n>`, code = reading id × 10 + state) replace the bitmask. Mastered readings show in their family colour, open ones in grey, foreign ones in grey italic.
- **Study paths.**
  - Tanakh and the Talmuds use the preparation ceiling: alone 15 (30 for Genius), a guide on the shelf 40, a mastered guide 50, a master 68–85.
  - The chavruta and the Dayyan on Learn in Chavruta are no longer teachers. A partner who knows the reading adds +5 to the course.
  - The Gaon of a Kallah counts as teacher for two years (`kehillah_kallah_master` on each guest).
  - The partner option is gone from "The Text Before You". The event text names the partner instead.

**Departures from the proposal above:**

- **Core works are a fixed set**, the Tanakh and the Talmuds, not "Foundational in your rite". The Yerushalmi in Bavli rites therefore still uses the ceiling model.
- **The Kallah has no tractate.** The Gaon teaches any reading he has mastered, on any work, for two years.
- **History:** Rashi's Torah commentary is dated 1100 in the catalog, so in 1066 Peshat starts Emerging in Ashkenaz and rises in play, not at the start as section 4 says.

**Not yet built:**

- the first-of-its-kind writing spark for pioneers;
- the visiting-sage event;
- ribbons, family icons and the ledger fraction (the library rows already use family colours);
- the rite readings panel;
- second readings for books outside the pilot as they rise in standing;
- readings for authored works, by their form.

## Completion (2026-12-10, same day)

Daniel asked for the rest of the "Not yet built" list. All six items are now in source:

- **The pioneer spark.** `kehillah_record_reading_method_effect` checks a first mastery of a reading on a core text that is Foundational or above for the reader, where the rite holds that reading at Unknown or Emerging. It then fires `kehillah_reading.0001`, "The First of Its Kind". Accepting does two things:
  - It guarantees a spark in the form that comments on the work (`kehillah_reading_pioneer_spark_effect`: Torah commentary, Talmud commentary or Yerushalmi commentary).
  - It sets `kehillah_reading_pioneer`. The next book the reader writes then carries that reading and gains `kehillah_reading_pioneer_reception` (6). It also gets the global flag `kehillah_wk_<slot>_first_of_kind`.

  Only studies the player sees trigger this (`REPORT = yes`). Yeshiva bookkeeping does not.
- **The visiting sage.** Each month of a course on a core text with no teacher has a 1% chance (`kehillah_reading_sage_monthly_chance`), with a five-year cooldown, to bring a living master of that course's reading on that work, drawn from `kehillah_reading_masters_<reading>`. That is event `kehillah_reading.0002`. If accepted, he counts as teacher for this course: the teacher-ceiling line keyed on `kehillah_reading_visiting_sage_work`. Both variables clear when the open work changes, or after a year.
- **Second readings.** `SECONDARY` in `scripts/kehillah_reading_traditions.py` gives 23 catalog works a second reading of another family. Examples: Rashi on the Torah adds Midrash, the Mishneh Torah Philosophy, the Mekhilta Pesak, Yefet Pesak (the start of a Karaite legal reading).
  - These works become two-reading profiles, and the second reading opens through the existing slot rule at Esteemed standing.
  - They keep the ordinary odds model: the ordinary base and their commentaries, plus the per-reading background rows.
  - A reread is now offered only when an unmastered reading is offered. The suggested reading prefers an unmastered one (`kehillah_reading_new_reading_bonus`, 20).
- **Authored works.** `kehillah_reading_choose_authored_effect` runs when a book is written. It stores `global_var:kehillah_wk_<slot>_reading` in this order:
  1. the pioneer reading, if the author has one;
  2. else the writing form: midrash → Midrash, grammar → Peshat, chronicle and disputation → Defence of Tradition, law, responsa and custom → Pesak, poetry, prayer and ethics → Ethics and Devotion, mystical → Mysticism, dialogue and translation → Philosophy, Talmud commentary → Iyyun;
  3. else by genre and kind.

  A Torah commentary is Peshat if the author knows it (or is Karaite or Samaritan), else Midrash, else Homiletics. The author knows the reading at once. The book feeds the rite's trend through its standing, like any carrier (`kehillah_reading_authored_weight_<slot>`). A reader who masters it learns the reading.
- **Icons, ribbons and the fraction.** `scripts/kehillah_reading_ui_assets.py` draws two 15-frame strips, with frame = (family − 1) × 3 + state:
  - family icons: diamond, square, circle, triangle and star;
  - ribbons.

  The four "Readings" rows now show one icon per reading, each with a three-line tooltip (`kehillah_reading_icon_tt_<code>`), and a "mastered/open" fraction for works with two or more readings. The two wide detail panels keep the coloured names after the icons. Shelf spines hang one ribbon per mastered reading; works with no readings keep the single green ribbon.
- **Rite readings panel.** A new button in the library toolbar (`kehillah_library_utilities`, in `gui/kehillah_library_menu.gui`) has a tooltip listing all eleven readings with their state in the player's rite and "rising" or "falling". The arrow compares this year's score with last year's (`kehillah_reading_prev_score_<reading>`, kept by the yearly update).

**Debug:** `event kehillah_mastery_methods_debug.4` offers the pioneer event for Peshat on the Torah. `.5` fires the visiting sage for the open course, or logs why it cannot.

**Still deferred to the UI pass:**

- the dim "?" for a reading reachable through a known carrier;
- the "best help in reach" line on icon tooltips (it is a static hint now);
- the path in use on the option tooltips.

The generated values file is now 1.8 MB, mostly the eleven-branch display values for the 100 authored slots. Script values are not the GUI text cost recorded in memory, but if boot time grows, these are the first to compact.

**Live checklist additions:**

7. Master Peshat on the Torah in 1066 Ashkenaz, where it is still Emerging. "The First of Its Kind" fires. Write a book, then check that it carries Peshat (the Readings icon in its card) and that the rite's Peshat score rises at the next yearly pulse.
8. `.5` during a Bavli course with no teacher. Accept, then check that the course's ceiling shows the teacher.
9. Hover the Readings icons on Rashi on the Torah, then raise its standing to Esteemed. The second icon (Midrash, teal triangle) appears, and the fraction reads 0/2 or 1/2.
10. Hover the new toolbar button in the library. Eleven lines appear, with states and arrows after a year.
11. Shelf: a mastered Torah shows coloured ribbons, one per mastered reading.

**Fix while writing the runbook (2026-12-10):** the masters lists (`kehillah_reading_masters_<reading>`) were filled only by mastery during play. They therefore started empty, even though historical scholars already have masteries, so the trend's master count and the visiting sage had no one to draw on. `kehillah_reading_seed_all_known_effect` now runs before the first rite pass, at game start and on an old save's first pulse. It makes every character with masteries know their readings and enter the masters lists. Debug helpers `.6`–`.9` (master the open course, know Peshat, raise Genesis Rabbah and the Mishnah to Esteemed, write a Torah commentary at once) back the [runbook](../testing/2026-12-10-reading-traditions-runbook.md).

**Fix from the first live test (2026-12-10):** Minhag Ashkenaz, Sepharad and Yerushalmi are founded by the Synod's own game-start hook (`kehillah_synod_on_game_start`), which ran after the library's, so those three rites stayed unscored for a year. Every reading was Unknown to an Ashkenazi player, and no book offered one. Each Minhag founding in `kehillah_synod_effects.txt` now calls `kehillah_reading_update_new_rites_effect`, which silently scores any living rite with no readings yet, once the library's seed has run. This also covers a Synod founding a rite in play. In the same pass, the family names (Analysis, Law, Preaching, Exposition, Esoteric) became the leading name of each reading, with the eleven Rabbanite names kept as flavour (Daniel's call).

## Addendum (2026-12-11): study rewards follow standing

Daniel approved two changes so that a book's standing in the reader's rite matters more. Both are built in source: xTiger reports nothing new, not live-tested. The numbers are in `common/script_values/kehillah_study_standing_reward_values.txt`.

- **An XP ladder for a first mastery.** It replaces the old 3 XP, +1 at Celebrated, +1 at Foundational:

  | Standing | XP |
  | --- | --- |
  | Obscure and below | 1 |
  | Popular, Celebrated | 2 |
  | Esteemed | 3 |
  | Authoritative | 4 |
  | Foundational and above | 5 |

  This is rabbinic XP (Religious Scholar XP for Karaites). The Talmud Torah bonus XP is unchanged.
- **Sacred study pays in Piety; lesser study pays in learning.** Only a book of Authoritative standing or higher (`kehillah_study_sacred_standing = 8`) gives these:
  - the base Piety of a reading;
  - the Talmud Torah mastery Piety;
  - Spiritual Fulfillment.

  A lesser book gives Learning lifestyle XP instead of the base Piety (`kehillah_study_learning_in_place_of_piety = 15`). The reward tooltip shows it; its total now adds up from several sources through `kehillah_study_reward_lifestyle_effect`.
- **Unchanged:** reread Piety (canon only), failure XP and the Talmud Torah lifestyle XP.
- **Updated text:** the Standing concept and the Talmud Torah doctrine text describe the new rule.
