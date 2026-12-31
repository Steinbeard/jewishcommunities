# Study rework: reading a book, interpretation tracks and book rewards

**Status: APPROVED 2026-12-14 (Daniel: "I think we are now ready to implement"). Building in
stages; see "Build order" at the end, which records what is built.** Written that day as the
"book rewards review" draft, at Daniel's request for "a full list of what the practical, concrete
rewards for each read book and for each depth level of an interpretation track are for each book",
and revised over two passes of his review. Part A records what the build paid **before** this
rework, read from the code with its numbers. Parts B to H are the design.

**Addendum 2026-12-20, PROPOSAL, not built:** [ways of reading](2026-12-20-ways-of-reading-addendum.md) would fold
Homiletics into Midrash, change the Nevi'im and Ketuvim track sets, and reverse D5 (the
philosophy books would teach Philosophy; a tenet opens Remez on the Torah). Until it is built,
this document describes the build.

This supersedes, in content:
- [reading traditions](2026-12-10-reading-traditions.md): the slot rule (section 3), the rite
  score (section 4, already superseded by R1 to R5, which this rework builds), R6's "a tenet-linked
  reading needs its tenet" and R0's gate 4(b) as the only personal route (see H), R8's
  core/non-core split for lesser books, and section 8's conversion rule (see H);
- [mastery depth](2026-12-12-mastery-depth-and-lineages.md): commentary reach as a depth ceiling
  (commentaries give a bonus with no reach, C and D2), and per-reading masteries of lesser books
  (one Read per book, below).

Marks used below: **[decided]** Daniel agreed to it on 2026-12-14. **[proposed]** carried over
without discussion; it is built as written unless Daniel changes it. *Follow-up* needs a mechanic
that isn't mature yet, so it is not counted as a reward and is not part of this build.

## Decisions (2026-12-14)

**Reading a book**
- **Every book has one Read checkmark**, in every rite, always open. Each reward is paid once, the
  first time it is earned. A later conversion never pays it again. No save migration is needed.
- **The first Read of a book below Foundational fires an event** offering the book's main reading.
  The options are written in-world:
  - persuaded: you learn the reading, and its track opens on core texts. You are also offered its
    tenet, with a tooltip saying that holding it would favour the reading. Declining keeps the
    reading open (H);
  - reading it to answer it: concrete rewards come later, once reading against the grain is
    developed;
  - closing the book.

  A rite that opposes the reading offers no "persuaded" option. A reread offers it again.
- **A book teaches one reading and can boost up to two.**
- **Standing sets how hard a lesser book is to Read, not what it gives.** A book's effects are
  fixed. Rabbi XP and Piety still follow standing, as a reputation for reading what your rite
  respects.
- **Books that offer a trait, or a larger reward, are harder to Read.**

**Interpretation tracks**
- Tracks open once the book is Read. **Maximum depth by tier:** Divine 5, Prophetic 4, Foundational
  3, Authoritative 2.
- **The Torah's tracks are PaRDeS:** Peshat, **Remez** (new: philosophical allegory), Midrash and
  Sod. **Homiletics moves to Nevi'im and Ketuvim**, where preaching worked, from the haftarah.
- **Each depth step pays 5 XP**, paid or banked, whatever the standing. Going past your rite's
  frontier gives prestige.

**Study bonuses**
- **Commentaries** (including translations and midrash collections):
  - each has its own strength for each reading on its target, and they stack in full;
  - a smaller bonus just from being on your shelf, and the full one once read. For a given book,
    the read bonus replaces the shelf bonus, and the breakdown shows them as separate lines;
  - the story is "you have learned to read the Talmud with Rashi", not "you read Rashi cover to
    cover".
- **Other books give weaker bonuses**, aimed at a **reading family** so that each one reaches a real
  track:
  - Analysis: Peshat, Iyyun (and Philosophy);
  - Law: Pesak (and Tradition, for the Orit);
  - Preaching: Homiletics, Aggadah (and Devotion, for the Orit);
  - Exposition: Midrash;
  - Esoteric: Sod (and Mysticism).
- **Defence of Tradition and Philosophy are not study targets.** No core track carries them, except
  Tradition on the Orit.

**Other rewards**
- **The non-rabbi fix:**
  - A reader with neither the Rabbi nor the Religious Scholar trait who finishes an Authoritative
    or higher book is offered **Religious Scholar**.
  - **Every non-rabbi banks study XP by track** (parshanut, talmudics, hashkafa). At ordination the
    bank becomes Rabbi track XP.
- **Learning lifestyle XP is a per-book reward**, not a blanket one.
- **Trait offers:** if you already have the trait, you get its XP instead.
- **Fervour comes from a yearly pulse per faith.** Reads of fervour books are counted for each
  faith, player and AI alike. Once a year the faith gains whole points (+1 per 20 reads, at most +3
  a year) and the count resets. It shows as one described line in the faith's fervour history.

**UI**
- Every named concept (a reading, tenet, book, trait, tier or teacher) links to its tooltip.

## A. What reading pays today (as built)

From `kehillah_study_specific_work_effect` (`kehillah_library_effects.txt`),
`kehillah_sefer_after_study_effect` (`kehillah_sefer_effects.txt`) and the values files.

### A1. A first mastery

| Reward | Who | Amount |
|---|---|---|
| Rabbi trait XP, on the book's genre track (parshanut, talmudics, hashkafa) | rabbis | by standing: Obscure and below **1**, Popular/Celebrated **2**, Esteemed **3**, Authoritative **4**, Foundational+ **5** |
| The same XP, banked toward ordination | yeshiva students without the Rabbi trait | same ladder |
| Religious Scholar XP | Karaites who already hold Religious Scholar | same ladder |
| *(nothing)* | lay Rabbanites outside a yeshiva | the gap the non-rabbi fix closes |
| Extra XP | followers of the Talmud Torah tenet | **+1** |
| Piety | book Authoritative or higher in your rite | **+50** (base) **+25** (standing bonus); Talmud Torah followers **+25** more |
| Piety | book Esteemed | **+10** |
| Piety | book Contested or Rejected | **−15** |
| Piety, plus a count toward cherem, plus a warning toast | book Banned or Anathema | **−50** |
| Learning lifestyle XP | book below Authoritative | **+15** (in place of the base Piety) |
| Learning lifestyle XP | Talmud Torah followers | **+40** |
| Spiritual Fulfillment | players; book Authoritative or higher | **+3** |
| Tenet fit | you hold a tenet the book argues for | **+25** Learning lifestyle XP, **+1** Fulfillment |
| Tenet chafe | the book argues against your tenets | minor stress |
| Heterodox reader modifier | reading against your rite | 10 years |
| Tenets the book argues for | everyone | made known to you (`argues_for`) |
| Writing spark | everyone | a chance at an idea for a book |
| Language practice | everyone | counts toward learning the book's language |
| Book's standing | everyone; book not canon | **+2** reception (**+4** if you are a rabbi or Karaite with Learning 15+) |
| Yeshiva | students | counts toward semicha |
| Bet Din | judges | the book can be cited on the orders it covers |
| Sermons | preachers | the book fits sermon topics by its kind (Torah, commentary, targum, midrash, Prophets, Writings, poetry) |
| A failed reading | everyone | **1** XP |

### A2. A reread (canon only) and a depth step

- **Reread:** **+30** Piety, a **25%** writing-spark chance, **1** XP. Talmud Torah followers get
  **+10** Piety and **+20** Learning XP.
- **A depth step on a core text** pays the first-mastery ladder again (5 XP at Foundational and
  above), with the sacred Piety and Fulfillment.

## B. Proposed: what every book pays on its first Read

### B1. Who gets the XP

The XP amount follows the book's standing, as today: Obscure and below **1**, Popular or Celebrated
**2**, Esteemed **3**, Authoritative **4**, Foundational and above **5**. Talmud Torah followers get
**+1**.

| Reader | Gets |
|---|---|
| Rabbi | Rabbi trait XP on the book's track |
| Non-rabbi of a Jewish faith | the same amount **banked** on the book's track, moved into Rabbi XP at ordination [decided] |
| ... who also holds Religious Scholar | Religious Scholar XP as well, now [decided]. Religious Scholar is lost at ordination, since the two traits are opposites |
| Non-rabbi without either trait, finishing an Authoritative or higher book | an event offering **Religious Scholar** [decided] |

### B2. Piety, Fulfillment and Learning by standing

These follow standing, as today [decided]:

| Standing | Piety | Fulfillment (players) |
|---|---|---|
| Authoritative and above | **+75** | **+3** |
| Esteemed | **+10** | — |
| Popular to Obscure | — | — |
| Contested, Rejected | **−15** | — |
| Banned, Anathema | **−50**, a count toward cherem, a warning | — |

- **Removed: the blanket +15 Learning lifestyle XP below Authoritative** [decided]. Learning XP
  becomes a per-form or per-book reward (C, D).
- **Kept** [proposed]: Talmud Torah's +40 Learning XP and +25 Piety, since they're the tenet's own
  reward. Tenet fit or chafe, tenets made known, the writing spark, language practice, +2 to the
  book's standing, and the semicha count all stay as today.

### B3. How hard a Read is

A Read is a roll, as today. Two new terms in the chance breakdown [decided in principle; the numbers
are proposed]:

| Term | Value |
|---|---|
| **Standing:** how many readers and glosses the book has in your rite | Authoritative and above **+10** · Esteemed **+5** · Popular or Celebrated **0** · Obscure **−5** · Contested or Rejected **−10** · Banned or Anathema **−15** |
| **A demanding book:** it offers a trait or a larger reward | **−10** |

The book's language, your Learning and your aids work as today.

### B4. Core texts

Reading a core text (scripture, the Talmud, the Mishnah, when Foundational or higher in your rite)
gives the sacred reward above and opens its tracks. It gives no study bonus [decided]. **Divine texts
pay more** [decided; the amount is proposed]: **the Torah pays +150 Piety in place of +75.**

## C. Proposed: what each form adds

Sizes, to be tuned in a values file: **small +5%, medium +10%, large +15%** to the chance of a
depth step. A **shelf** copy gives half the size, rounded down (large +7, medium +5, small +2).
Every bonus counts only when the reading is open to you.

Learning lifestyle XP comes in two sizes: **+25** and **+50**.

| Form | When read |
|---|---|
| **Commentary** | A bonus to its target in each reading it uses, at the book's own strength (D). Half from the shelf. Stacks in full. Sermons and Bet Din as today. |
| **Translation** | As a commentary, usually Peshat on its target. Language practice as today. |
| **Midrash collection** | As a commentary: Midrash on its book of the Torah; Homiletics on Nevi'im and Ketuvim where it is homiletical. Sermons as today. |
| **Code** | A small Law bonus (Pesak on the Talmud and the Mishnah). Citable in the Bet Din on its orders, as today. *Follow-up: a stronger citation in the citation rework.* |
| **Responsa** | A small Law bonus. Citable only on the orders it covers. That is already narrow in the data: Rashba and Maharam cover Moed, Nashim and Nezikin. A **weaker citation** (`CITE_WEAKER_WORKS`, as the Mishnah is). |
| **Liturgy** | **+25** Piety. A small Preaching bonus. *Follow-up: festival hooks (G).* |
| **Ethics** | A small Preaching bonus. **Lose minor stress.** *Follow-up: a "measure yourself" event about a sin trait.* |
| **Philosophy, allegorical** | A small **Remez** bonus on the Torah. **+50** Learning XP. |
| **Philosophy, rationalist** | A small Analysis bonus (Peshat, Iyyun). **+50** Learning XP. |
| **Apologetic and polemic** | A **fervour book**: counted in the yearly pulse. Its own reward per book (D). |
| **History** | **+50** Learning XP and minor prestige. Its own reward per book (D). |
| **Mysticism** | A small Esoteric bonus (Sod). The **Mystic** trait, or Mystic XP if you have it. A demanding Read. Risk by standing, as today. |
| **Poetry** | Minor prestige. A small Preaching bonus. The **Poet** trait, or Poet XP. A demanding Read. Sermons as today. |
| **Grammar** | **+5 to reading every book in its language.** A small Peshat bonus. |
| **Science** | The **Physician** trait, or Physician XP. **+50** Learning XP. A demanding Read. |

Books written in play take their form from the writing scheme's kinds (`AUTHORED_KINDS`). The
catalog gains a `form` field using the same list, extended with the forms above.

## D. Every historical book

**Standing** is the Rabbanite baseline in the catalog: Ashkenaz in 1066, before play moves it. It
sets the XP (B1), the Piety (B2) and the difficulty (B3). **Strengths:** L large, M medium, S small.
On the Torah, **Sod** is the catalog's `esoteric` reading and **Remez** is new.

### D1. Core texts

| Book | Standing | Tracks | Max depth |
|---|---|---|---|
| The Torah | Divine | Peshat, Remez, Midrash, Sod | 5 |
| Nevi'im | Prophetic | Peshat, Midrash, Homiletics, Sod | 4 |
| Ketuvim | Prophetic | Peshat, Midrash, Homiletics | 4 |
| Mishnah | Foundational | Iyyun, Pesak | 3 |
| Bavli, six orders | Foundational | Iyyun, Pesak, Aggadah | 3 |
| Yerushalmi, four orders | Foundational | Iyyun, Pesak, Aggadah | 3 |
| Samaritan Pentateuch | Obscure (core for Samaritans: Peshat) | Read only for Rabbanites | — |
| Orit | Obscure (core for the Beta Israel: Peshat, Devotion, Tradition) | Read only for Rabbanites | — |

### D2. Commentaries, translations and midrash

| Book | Form | Standing | XP | Teaches | Study bonus when read (half from the shelf) | Also |
|---|---|---|---|---|---|---|
| Targum Onkelos | Translation | Authoritative | 4 | Peshat | Torah: Peshat **L** | |
| Targum Jonathan | Translation | Authoritative | 4 | Peshat | Nevi'im: Peshat **M** | |
| Targum Pseudo-Jonathan | Translation | Celebrated | 2 | Midrash | Torah: Midrash **M** | |
| Samaritan Targum | Translation | Obscure | 1 | Peshat | Samaritan Pentateuch: Peshat **M** | |
| Rashi on the Torah | Commentary | Popular | 2 | Peshat | Torah: Peshat **L**, Midrash **M** | |
| Rashi on the Talmud | Commentary | Popular | 2 | Iyyun | every Bavli order: Iyyun **L** | Bet Din: all orders |
| Rabbenu Hananel | Commentary | Celebrated | 2 | Iyyun | Bavli Moed, Nashim, Nezikin: Iyyun **M** | Bet Din: those orders |
| Tosafot | Commentary | Popular | 2 | Iyyun | Bavli Moed, Nashim, Nezikin, Kodashim: Iyyun **L**, Pesak **M** | Bet Din: those orders |
| Isaac of Siponto on Zeraim | Commentary | Popular | 2 | Iyyun | Mishnah and Bavli Zeraim: Iyyun **M** | Bet Din: Zeraim |
| Tosefta | Commentary | Esteemed | 3 | Iyyun | Mishnah: Iyyun **M** | Bet Din: all orders |
| Ibn Ezra on the Torah | Commentary | Celebrated | 2 | Peshat | Torah: Peshat **L**, Sod **S** | |
| Ramban on the Torah | Commentary | Esteemed | 3 | Sod | Torah: Sod **L**, Peshat **M** | |
| Yefet ben Eli | Commentary (Karaite) | Contested | 1 | Peshat | Torah, Nevi'im, Ketuvim: Peshat **M** | |
| Salmon ben Jeroham | Commentary (Karaite) | Contested | 1 | Peshat | Nevi'im, Ketuvim: Peshat **M** | |
| Sefer ha-Mivhar | Commentary (Karaite) | Contested | 1 | Peshat | Torah: Peshat **M** | |
| Midrash Lekach Tov | Midrash | Popular | 2 | Midrash | Torah: Midrash **M**, Peshat **S** | |
| Genesis Rabbah | Midrash | Esteemed | 3 | Midrash | Torah: Midrash **L** | |
| Leviticus Rabbah | Midrash | Esteemed | 3 | Midrash | Torah: Midrash **M**; Nevi'im, Ketuvim: Homiletics **S** | |
| Midrash Tanhuma | Midrash | Esteemed | 3 | Midrash | Torah: Midrash **L**; Nevi'im, Ketuvim: Homiletics **S** | |
| Pesikta de-Rav Kahana | Midrash | Esteemed | 3 | Homiletics | Nevi'im: Homiletics **L**, Midrash **S** | |
| Mekhilta | Midrash | Authoritative | 4 | Midrash | Torah: Midrash **M**, Pesak (Law) **S** | Bet Din: Moed, Nashim, Nezikin |
| Sifra | Midrash | Authoritative | 4 | Midrash | Torah: Midrash **M** | Bet Din: Kodashim, Tahorot |
| Sifre Numbers | Midrash | Authoritative | 4 | Midrash | Torah: Midrash **M** | Bet Din: four orders |
| Sifre Deuteronomy | Midrash | Authoritative | 4 | Midrash | Torah: Midrash **M** | Bet Din: four orders |
| Lamentations Rabbah | Midrash | Esteemed | 3 | Midrash | Ketuvim: Midrash **M**, Homiletics **S** | |
| Pirkei de-Rabbi Eliezer | Midrash | Popular | 2 | Midrash | Torah: Midrash **M** | |
| Seder Olam Rabbah | Midrash, chronology | Celebrated | 2 | Midrash | Torah, Nevi'im: Midrash **S** | +25 Learning XP |

Changed from the first pass: Homiletics bonuses moved from the Torah to Nevi'im and Ketuvim, and the
second bonuses on the Karaite commentaries (Pesak S) were dropped, since Pesak isn't a Torah track.

### D3. Codes and responsa

Each gives a small Law bonus (Pesak on the Talmud and the Mishnah) and is citable in the Bet Din on
the orders listed.

| Book | Form | Standing | XP | Teaches | Bet Din orders | Also |
|---|---|---|---|---|---|---|
| Halakhot Gedolot | Code | Authoritative | 4 | Pesak | all six | |
| Halakhot of the Rif | Code | Popular | 2 | Pesak | all six | |
| Mishneh Torah | Code | Popular | 2 | Pesak | all six | its first book is philosophy: small Remez bonus |
| Sefer Mitzvot Gadol | Code | Celebrated | 2 | Pesak | all six | |
| Or Zarua | Code | Celebrated | 2 | Pesak | all six | |
| Sefer ha-Chinukh | Code | Celebrated | 2 | Pesak | all six | |
| Arba'ah Turim | Code | Esteemed | 3 | Pesak | all six | |
| Maggid Mishneh | Code (commentary on the Mishneh Torah) | Celebrated | 2 | Pesak | all six | |
| Sefer ha-Mitzvot of Anan | Code (Karaite) | Banned | 1 | Pesak | all six | |
| Kitab al-Anwar | Code (Karaite), rationalist | Rejected | 1 | Pesak | all six | small Analysis bonus · +25 Learning XP |
| Levi ben Yefet's Sefer ha-Mitzvot | Code (Karaite) | Rejected | 1 | Pesak | all six | |
| Eshkol ha-Kofer | Code (Karaite) | Banned | 1 | Pesak | all six | |
| Te'ezaza Sanbat | Code (Beta Israel) | Obscure | 1 | Pesak | Moed | |
| Responsa of the Maharam | Responsa | Celebrated | 2 | Pesak | Moed, Nashim, Nezikin | weaker citation |
| Responsa of the Rashba | Responsa | Esteemed | 3 | Pesak | Moed, Nashim, Nezikin | weaker citation |

### D4. Liturgy, ethics, poetry

| Book | Form | Standing | XP | Teaches | When read |
|---|---|---|---|---|---|
| Seder Rav Amram | Liturgy | Esteemed | 3 | Pesak | +25 Piety · small Preaching bonus · Bet Din: Zeraim, Moed · *follow-up: Pesach Seder option* |
| Machzor Vitry | Liturgy | Celebrated | 2 | Pesak | +25 Piety · small Preaching bonus · Bet Din: Zeraim, Moed · *follow-up: all festivals* |
| Sefer ha-Manhig | Liturgy (minhag) | Popular | 2 | Pesak | +25 Piety · Bet Din: Moed · *follow-up: weight on minhag at the Synod* |
| Defter | Liturgy (Samaritan hymns) | Obscure | 1 | Devotion | +25 Piety · small Preaching bonus |
| Hovot ha-Levavot | Ethics | Celebrated | 2 | Devotion | small Preaching bonus · lose minor stress |
| Sefer Hasidim | Ethics | Obscure | 1 | Devotion | small Preaching bonus · lose minor stress |
| Ma'alot ha-Middot | Ethics | Popular | 2 | Devotion | small Preaching bonus · lose minor stress |
| Avot de-Rabbi Natan | Ethics | Celebrated | 2 | Devotion | small Preaching bonus · lose minor stress |
| Poems of Dunash ben Labrat | Poetry | Obscure | 1 | Devotion | minor prestige · small Preaching bonus · Poet trait or XP · demanding |
| Diwan of Samuel ha-Nagid | Poetry | Popular | 2 | Devotion | the same · **a war-poems event**: the vizier-general's battle poems stir you. Take Blademaster XP if you have that trait, otherwise +2 prowess for 5 years. +10 opinion from your host's commanders |
| Diwan of Solomon ibn Gabirol | Poetry | Celebrated | 2 | Devotion | the same |

### D5. Philosophy

| Book | Kind | Standing | XP | Teaches | When read |
|---|---|---|---|---|---|
| Philo's Allegorical Treatises | Allegorical | Obscure | 1 | Philosophy | small Remez bonus · +50 Learning XP |
| Moreh Nevukhim (Arabic) | Allegorical | Obscure | 1 | Philosophy | small Remez bonus · +50 Learning XP |
| Moreh Nevukhim (Ibn Tibbon) | Allegorical | Celebrated | 2 | Philosophy | small Remez bonus · +50 Learning XP |
| Mekor Hayyim | Allegorical, Neoplatonic | Obscure | 1 | Philosophy | small Remez and Sod bonuses · +50 Learning XP |
| Theology of Aristotle | Allegorical, Neoplatonic | Contested | 1 | Philosophy | small Remez bonus · +50 Learning XP |
| Milhamot ha-Shem | Allegorical (cosmology) | Obscure | 1 | Philosophy | small Remez bonus · +50 Learning XP |
| Emunot ve-De'ot | Rationalist | Esteemed | 3 | Philosophy | small Analysis bonus · +50 Learning XP · **fervour book** (it defends the faith against Karaites and sceptics) |
| Etz Hayyim (Karaite) | Rationalist | Rejected | 1 | Philosophy | small Analysis bonus · +50 Learning XP |

Philosophy is not a fervour form in general: the Maimonidean controversy split communities. Only
Emunot ve-De'ot, an apologetic work, counts.

### D6. Apologetic and polemic, history

| Book | Form | Standing | XP | Teaches | When read |
|---|---|---|---|---|---|
| Kuzari | Apologetic | Celebrated | 2 | Homiletics | small Preaching bonus · **fervour book** |
| Toldot Yeshu | Polemic | Contested | 1 | — | **fervour book** · resistance to Christian conversion pressure (apostasy) · **danger:** if an accusation reaches your library, owning it counts as evidence |
| Sefer ha-Berit | Polemic | Obscure | 1 | — | **fervour book** · +10 opinion from your own faith's clergy |
| Sefer ha-Qabbalah | History, anti-Karaite | Celebrated | 2 | — | **fervour book** · +50 Learning XP · your reviews of Karaite books count for more · +10 opinion from Rabbanite rabbis |
| Iggeret Rav Sherira Gaon | History | Celebrated | 2 | — | +50 Learning XP · +10 opinion from the Gaon and the Exilarch · weight in recognition claims |
| Sefer Yosippon | History | Celebrated | 2 | — | +50 Learning XP · minor prestige · makes Kiddush Hashem known |
| The Jewish War (Josephus) | History | Obscure | 1 | — | +50 Learning XP · +15 opinion from learned Christians at your host's court, who prized Josephus |
| Copper Plates of Joseph Rabban | History (a royal charter) | Obscure | 1 | — | better terms when negotiating your host charter |

### D7. Mysticism, grammar, science

| Book | Form | Standing | XP | Teaches | When read |
|---|---|---|---|---|---|
| Sefer Yetzirah | Mysticism | Popular | 2 | Mysticism | small Esoteric bonus · Mystic trait or XP · demanding |
| Hekhalot Rabbati | Mysticism | Obscure | 1 | Mysticism | the same |
| Shiur Qomah | Mysticism | Contested | 1 | Mysticism | the same |
| Sefer ha-Razim | Mysticism (magic) | Rejected | 1 | Mysticism | the same |
| Sefer ha-Bahir | Mysticism | Contested | 1 | Mysticism | the same |
| Zohar | Mysticism | Obscure | 1 | Mysticism | the same, but a **medium** Esoteric bonus |
| Agron of David al-Fasi | Grammar (Karaite) | Obscure | 1 | Peshat | +5 to reading every Hebrew book · small Peshat bonus |
| Sefer ha-Shorashim | Grammar | Esteemed | 3 | Peshat | +5 to reading every Hebrew book · small Peshat bonus |
| On the Usefulness of the Parts (Galen) | Science | Contested | 1 | — | Physician trait or XP · +50 Learning XP · demanding |

Notes on the data:
- Eleven books have no main reading in the catalog. The "Teaches" column fills some in. "—" means
  the book teaches no reading: its Read event has only "close the book" and the form's rewards.
- Some baselines are off for 1066: Rashi is already Popular, and the Mishneh Torah has a baseline
  before 1180. The rewards read live standing, so this is a separate fix.
- The opinion amounts and the charter, review and claims hooks need checking against those systems
  before building. Each one names an existing system.

## E. Interpretation tracks: what each depth step pays

**Decided:**
- **5 XP per step**, on any core track, whatever the tier. It is paid as Rabbi XP, or banked for a
  non-rabbi, and is also Religious Scholar XP for a scholar.
- **Prestige for reaching or passing your rite's frontier**, plus the pioneer writing spark (built).

**Proposed** (carried over from today's build, or new):
- **Piety rises with depth: 25 × the depth reached**, so 25, 50, 75, 100 and 125. **×1.5 if the
  reading is favoured** by your rite's tenets or your own (E3). **+3 Fulfillment per step.**
- **Talmud Torah followers: +1 XP, +25 Piety and +40 Learning XP per step**, as today.
- **A writing-spark chance per step**, 25%, as a reread has today.
- **Completing a track** (reaching its maximum): **medium prestige** and a *siyum* toast.
  - A full Torah track at 5 is a lifetime's work.
  - A Talmud track at 3 is quicker, but there are six orders.

  *Follow-up:* a small siyum feast.
- *Follow-up for the Bet Din citation rework:* depth in Pesak and Iyyun on an order strengthens
  rulings on it.

**Totals for one character** [proposed]:

| | Steps | XP | Piety (none favoured) |
|---|---|---|---|
| The Torah, all four tracks to the top | 20 | 100 | 1,500 |
| The six Bavli orders, all three tracks to the top | 54 | 270 | 2,700 |

The Bavli's total is far larger. That is the "big but late" reward of a large canon. The
small-canon reward (G) is what balances it. A single deep Torah step (125, or 187 if favoured) pays
more than any Talmud step (75), which reflects the Torah's rank.

### E2. What each track gives you to keep [decided in principle; Analysis, Law and Preaching decided]

> **Superseded 2026-12-15** by "E2 revised: lasting rewards per book" at the end of this doc. The
> family totals below are no longer added to characters.

So that depth means more than a payout, each **reading family** gives a lasting modifier. It grows
with your **total pips** in that family's tracks, across every core text: **3 pips** for level I,
**8** for level II, **15** for level III. One modifier per family, shown in the character's modifier
list, linked to the family's tooltip.

| Family | Tracks counted | Level I / II / III |
|---|---|---|
| **Analysis** | Peshat, Remez, Iyyun | +1 / +2 / +3 Learning |
| **Law** | Pesak (and Tradition, on the Orit) | +1 / +2 / +3 Stewardship. *Follow-up: stronger Bet Din rulings, in the citation rework* |
| **Preaching** | Homiletics, Aggadah (and Devotion, on the Orit) | +1 / +2 / +3 Diplomacy |
| **Exposition** | Midrash | +5% / +10% / +15% monthly Piety [decided] |
| **Esoteric** | Sod | +10% / +20% / +30% stress loss, and **+2 Intrigue at level III** [decided] |

The tracks also feel different because of where their pips come from:
- **Law and Analysis** grow through the Talmud's six orders: many shallow tracks.
- **Remez and Sod** grow only on the Torah and the Prophets: few tracks, but deep.
- **Preaching** lives on Nevi'im, Ketuvim and the Talmud's Aggadah.

This also answers part of the learning-skill question from earlier in the day: deep study, not
holding a post, raises skills.

### E3. Tracks and tenets [the R0–R2 rules, with Remez added]

How tenets already interact with readings (reading-traditions R0–R2, approved 2026-12-11):
- **Your rite holds a reading** when its tradition gives it as a base reading (Rabbanite: Midrash,
  Homiletics, Aggadah, Iyyun, Pesak), or one of its tenets favours it. A held reading's track is
  open to every member.
- **Your own tenets** open the readings they favour, for you alone.
- **A reading favoured by a tenet**, your rite's or your own, gets a bonus to your chance on its
  track. It now also gets **×1.5 Piety per step** (E, above).
- **A reading your rite opposes** is closed: Karaite and Samaritan traditions oppose Midrash,
  Aggadah, and Iyyun on the Talmud.

The tenet table, updated for the new tracks:

| Tenet | Favours |
|---|---|
| Scholarly Study (Oral Torah) | Midrash, Iyyun, Aggadah |
| Literalism | Peshat |
| Religious Law | Pesak |
| Reasoned Theology (Hokhmah) | **Remez** (was Philosophy) |
| Covenant Community | Homiletics |
| Sacred Liturgy; Asceticism | Devotion |
| Esotericism | Sod |

So a Rabbanite rite opens Remez only through Reasoned Theology, and Sod only through Esotericism.
That's the shape of the Maimonidean controversy: a rite that takes up one of them is choosing a
side. Holding both, through the rite or personally, is allowed and historical. Nachmanides was a
kabbalist who tried to mediate the controversy in 1232; his Torah commentary carries Sod and Peshat.

## F. UI text (draft)

**An unread commentary.** Every named item links to its tooltip.
> **When read**
> Large bonus to studying the Torah through Peshat
> Medium bonus to studying the Torah through Midrash
> +2 Parshanut experience *(rabbis)*
> *On your shelf now:* half of these bonuses

**A Read book.** The checkmark's tooltip lists its lasting effects: the study bonuses, the Bet Din
orders and any persistent modifier. One-off rewards aren't repeated.

**A core text:**
> **Your study of the Torah** · Read ✓
> Midrash ●●○○○ Versed
> Peshat ●○○○○ Acquainted
> Your Yeshiva studies and the books you have read give you a **large** bonus to Midrash and a
> **medium** bonus to Peshat.

Hovering a size shows the breakdown: each book (read or on the shelf) and each named teacher, with
its bonus.

### F2. The track tooltip (polish pass, at the end of this work) [decided]

Daniel, 2026-12-14, on the current Peshat tooltip: it is messy, and it should say concretely what
makes a track available or not. Problems in today's tooltip:
- the status sentence is vague ("your present rite does not hold it");
- the reach language ("a commentary that reaches Versed") no longer applies, now that commentaries
  have no reach;
- lines overflow and cut off names ("Rav Isaac of Kehillah of Wo…");
- three separate "help" lines repeat one another.

The new tooltip has four blocks. Every name in it links to its own tooltip.
1. **Heading:** the reading's name, its family and its one-line description.
2. **Why it is open or closed.** It names the actual source, and for a closed track it names
   **every route in**: your rite, a tenet, a book, or a teacher. The wording depends on the gate
   rule in H. Examples:
   - *Open:* "Minhag Ashkenaz holds Midrash: a base reading of the Rabbanite tradition."
   - *Open:* "You learned Peshat from Rashi on the Torah."
   - *Open:* "You learned Sod from your rebbe, Rav Isaac, at the Yeshiva of Worms."
   - *Closed:* "To open Sod: read a book that teaches it (Ramban on the Torah, Sefer ha-Bahir),
     study under a teacher who has it, or take up Esotericism."
   - *Opposed:* "Karaite tradition rejects Midrash."
3. **You:** your depth (Acquainted, 1 of 5), your chance for the next step, and your rite's
   frontier with who holds it.
4. **What helps:** the size line ("large bonus") with its breakdown: each book, read or on the
   shelf, each teacher and each tenet. Names are on their own lines so they don't overflow.

### F3. Study events [decided in direction]

While this is built, the Torah study scheme gets better events:
- **A completion event per work, built from parts:** the book, its standing in your rite, the
  reading you used, how you studied (alone, with a chavruta, a teacher, or a commentary at your
  elbow), the depth reached, and the place. It says what you learned. Today's completion text is
  the starting point.
- **Events during the course**, some with a choice. Ideas:
  - a sugya you can't untangle;
  - a night by the candle;
  - your chavruta disagrees with you, and you defend your reading or yield;
  - an error in your copy, using the condition system;
  - a question that becomes a *she'elah*;
  - a Christian neighbour asks about the book;
  - a dream while studying Sod;
  - a child's question, for Homiletics.
- Option text is in-world, and effects go in tooltips.

## H. Learning a reading from a teacher, and the gate rule [decided 2026-12-14]

**Teachers teach readings** [decided 2026-12-14: part of this work]. Today a teacher is only an aid
line (mastery-depth spec, section 5, not yet built). New:
- Finishing a course under your rebbe, at his yeshiva or court, can teach you **his** strongest
  reading that you don't know yet.
- It works like a book's Read event, written in-world ("his way of reading the text takes hold of
  you"), with the same options.

**The gate rule, loosened** [decided 2026-12-14]. This supersedes reading-traditions R6's "a
tenet-linked reading needs its tenet", and R0's gate 4(b) as the only personal route.
- **Learning a reading from a book or a teacher opens its track on core texts**, whether or not you
  take its tenet.
- The same event **offers the tenet**, with a tooltip saying that holding it would favour the
  reading: a bonus to your chance, and ×1.5 Piety per step. Declining keeps the reading open.
- **A rite-level tenet** still opens the reading to every member, without anyone having to learn it
  first.
- **Opposition is unchanged.** A reading your rite opposes stays closed: Karaite tradition still
  rejects Midrash.
- **A conversion freezes only the readings your new rite opposes.** This replaces "tracks your new
  rite doesn't offer show frozen".
- **The gradient**, from R6: **favoured** by a tenet (yours or your rite's) gives the largest bonus
  and ×1.5 Piety; **held** by your rite gives a small bonus; **known** only from a book or teacher
  gives no bonus.

Why it changed (Daniel and Claude, 2026-12-14):
- Tenets now carry real weight of their own: the favoured bonus, the ×1.5 Piety, Synod pressure and
  the rite-wide hold.
- A "persuaded" option that left the track locked was a trap.
- It's historical: Rashi practised Peshat without a doctrine of literalism.
- The Maimonidean controversy is better carried by standing (banning the Moreh) and by which tenets
  a rite holds.

## G. Ideas and follow-ups

- **Completing your canon.** Reading every core text of your rite pays a reward.
  - A large canon pays big and late (the *siyum ha-Shas*).
  - A small canon pays something different and lasting, earned sooner, so it is a legitimate
    alternative.
  - A depth version can come later.
- **Festival hooks for liturgy:**
  - a festival feast gains a "lead the service yourself" option;
  - Seder Rav Amram, with the earliest full Haggadah, gives a Pesach Seder option;
  - Machzor Vitry gives a smaller bonus at every festival;
  - an officer who has read a liturgy turns the yearly holiday events into a little Stability.
- **Reading to answer it:** concrete rewards once reading against the grain is developed.
- **The yeshiva invitation:** a Rabbanite with a large bank of study XP is invited to study for
  semicha (invitation letters).
- **Piety sinks.** Study now pays a lot of Piety, so it needs uses:
  - writing a sefer costs Piety, scaled by its form;
  - rite reform and divergence at the Synod (vanilla already charges Piety);
  - giving a *haskamah* (approbation) to another's book costs Piety;
  - hosting a Kallah or endowing a yeshiva place.

## Tunable defaults

These were open when the design was approved. They are built at the values below, each in a values
file, and tuned after a live test:
1. The sizes: S/M/L at +5/+10/+15, the shelf at half, and the standing difficulty at −15 to +10.
2. The fervour pulse: 20 reads per point, at most +3 a year.
3. The family thresholds (E2): 3, 8 and 15 pips.

## Build order

Each stage is generated where the existing generators already generate (`scripts/`), checked with
xTiger, committed on its own and given a live checklist. Later stages build on earlier ones.

1. **The reading model.**
   - The rite **holds** a reading from its tradition's base readings plus the tenets that favour it
     (reading-traditions R1). This replaces the rite score, states, toasts and yearly update (R5).
   - The tradition **opposes** readings (R6).
   - A reading is **open** to a character on a core text when it isn't opposed, and the rite holds
     it, the character holds a tenet favouring it, or the character has learned it (H).
   - **Favoured** and **held** bonuses in the chance breakdown.
   - **Remez** as a new reading (id 12, Analysis family), favoured by Reasoned Theology in place of
     Philosophy.
   - The track sets of D1: the Torah's PaRDeS, Homiletics on Nevi'im and Ketuvim.
   - **Depth caps by tier:** the standing in the reader's rite minus 6, so Divine 5, Prophetic 4,
     Foundational 3, Authoritative 2. An Authoritative book has one track, in its main reading.
   - Conversion freezes only opposed readings.
2. **Reading a book.**
   - One Read per book (the existing mastered-works list), paid once ever.
   - The Read event: persuaded, read to answer it, close the book. It offers the tenet.
   - The standing and demanding-book terms in the chance (B3).
   - The shared rewards (B1, B2, B4), the non-rabbi bank by track, the Religious Scholar offer,
     and the bank's transfer at ordination.
3. **What books give.**
   - A catalog `form` field.
   - Commentary bonuses by target and reading (D2), half from the shelf, stacking in full.
   - Family bonuses from other forms (C).
   - The per-book extras of D3 to D7, each against its named system, dropping any that needs a
     mechanic not yet built.
   - Depth-step rewards (E): 5 XP, Piety 25 × depth (×1.5 favoured), Fulfillment, the spark
     chance, and track completion.
   - The family modifiers (E2).
4. **Teachers and fervour.**
   - A rebbe teaches his strongest reading you don't know (H).
   - The yearly fervour pulse per faith (Decisions).
5. **Interface and events.**
   - "When read" lists, the core-text card and its size breakdown (F).
   - The four-block track tooltip (F2).
   - The completion event built from parts, and the mid-course study events (F3).
   - Every named concept links to its tooltip.

The Bet Din citation rework that uses depth in Law
([Bet Din topics](2026-12-14-bet-din-topics.md)) comes after this build.

## Build record

### Stage 1, part 1: holds, the opening rule, Remez and the track sets (2026-12-15)

Source-checked and xTiger-clean (no new reports against the 2026-12-14 baseline). Not live-tested.

**Built:**
- **Holds replace the rite score** (`scripts/kehillah_reading_traditions.py`). A rite's state in a
  reading is computed from its tradition (`BASE`, `OPPOSES`) and its tenets (`FAVOURED_BY`):
  0 not held, 2 held, 3 favoured. `kehillah_reading_rite_state_<m>` (character scope) and
  `kehillah_rite_reading_hold_<m>` (rite scope) read it live, so a tenet taken up at the Synod
  opens its reading at once. The score, its parts, thresholds, hysteresis and trend are gone; the
  trend value stays at 0 for the GUI that reads it.
- **The stored state** (`kehillah_reading_state_<m>`) is kept only for the toast: the yearly
  reckoning compares it with the hold and tells the rite's players when it changes. The toast now
  says why: base reading, a tenet of the rite, or neither.
- **Opposition:** `kehillah_reading_doctrine_caps_<m>_trigger` (same name) is now the tradition's
  rejection: Karaite and Samaritan traditions reject Midrash and Aggadah.
- **The opening rule (H):** `kehillah_reading_known_<m>_trigger` is true unless the rite rejects
  the reading, when the rite holds it, the character holds a tenet that favours it, or the
  character learned it. A learned reading shows as foreign only where the rite rejects it.
- **Favoured and held lines** in every study chance: +10 when a tenet favours the reading (the
  rite's or your own), +3 when the rite holds it without one
  (`kehillah_reading_favoured_bonus`, `kehillah_reading_held_bonus`). The tenet terms inside the
  old affinities (Literalism, Esotericism, Religious Law, Reasoned Theology) moved into these lines.
- **Remez** (id 12, Analysis): favoured by Reasoned Theology, with its option in the study event,
  its chance preview, its Learning-window block and its loc.
- **Track sets:** the Torah is Peshat, Remez, Midrash, Sod; Nevi'im is Peshat, Midrash,
  Homiletics, Sod; Ketuvim is Peshat, Midrash, Homiletics; **the Mishnah is a core text** with
  Iyyun and Pesak.
- **The debug window** (`event kehillah_reading_debug.1`) lists holds and their sources;
  `event kehillah_mastery_methods_debug.2` logs them for every rite; `kread.2` and `kread.3` rerun
  the reckoning.

**Departures from the text above:**
- **Allegorical philosophy teaches Remez**, not Philosophy (Philo, both Moreh, Mekor Hayyim,
  Theology of Aristotle, Milhamot). D5's "Teaches" column said Philosophy, but Philosophy has no
  core track, so being persuaded would have opened nothing. Rationalist works keep Philosophy.
- **Peshat is a Rabbanite base reading**, as the 2026-12-12 mastery-depth spec decided; E3's list
  copied R1 from before that decision.
- **Scholarly Study's and Literalism's general study bonuses** on the Talmud and the Tanakh stay as
  they were. They are the tenets' own rewards, separate from the favoured line.


**Live checklist (Worms 1066, Minhag Ashkenaz):**
1. `event kehillah_reading_debug.1`: Ashkenaz holds Peshat, Midrash, Homiletics, Aggadah, Iyyun and
   Pesak; any tenet of the rite shows its readings as favoured.
2. Seder Rav Amram's card: Pesak is open. Devotion stays closed, and its lock tooltip names the
   routes in (the rite, a book or teacher, Sacred Liturgy or Asceticism).
3. The Torah's card: four tracks, in PaRDeS order. Remez is closed without Reasoned Theology, Sod
   without Esotericism. Nevi'im shows Homiletics. The Mishnah shows Iyyun and Pesak.
4. Study the Torah: the reading options include Remez when it is open; the chance breakdown shows
   "A tenet favours this reading" or "Your rite holds this reading".
5. `error.log` stays clean after opening the library, the Learning window and the study event.

### Stage 1, part 2: depth by tier, one track per book (2026-12-15)

Source-checked and xTiger-clean (no new reports). Not live-tested.

**Built:**
- **Depth by tier.** A work has depth tracks while it stands Authoritative or higher in the
  reader's rite (`kehillah_reading_<w>_core_trigger`, now standing 8+). Its deepest step is
  `kehillah_reading_<w>_max_depth`, the standing minus 6: Divine 5, Prophetic 4, Foundational 3,
  Authoritative 2. Steps stop there, and the study option's depth line reads "as deep as this
  book goes in your rite" at the cap. Depths already past a new cap in a saved game are kept; they
  just go no deeper.
- **One track per book.** Every book in `PRIMARY` has one track, in the reading it teaches. The
  second readings (`SECONDARY`) and the two-reading works of thought (`THOUGHT`) are gone. The works
  of thought teach, per D5–D7: Emunot ve-De'ot Philosophy, the Moreh Remez, the Kuzari Homiletics,
  Hovot ha-Levavot Devotion, and Sefer Yetzirah, Hekhalot Rabbati and the Zohar Mysticism.
- **The slot rule is gone.** A sacred text (Foundational or higher in the rite,
  `kehillah_reading_<w>_sacred_trigger`) offers each of its readings that is open to the reader.
  Any other book offers its main reading unless the rite rejects it. The Learning window's lock
  tooltip says so for the extra tracks of a sacred text read where it is not sacred.
- **The Samaritan Torah and the Orit** are core texts (D1): Peshat for the Samaritan Torah, and
  Peshat, Devotion and Tradition for the Orit. Each is Divine only in its own rite; elsewhere it
  is a lesser book offering Peshat.
- Lesser books keep the ordinary chance and the commentaries on them; only the sacred texts use the
  preparation model.

**Checklist (adds to part 1's):**
6. A Talmud order's study option at depth 3 shows "as deep as this book goes"; the Torah's goes
   to 5.
7. An Authoritative book (Halakhot Gedolot in Ashkenaz) shows one depth track, Pesak, stopping at
   2. An Esteemed book shows a reading but no depth.
8. The Kuzari's and the Zohar's cards each show one reading.

### Stage 2: reading a book (2026-12-15)

Source-checked and xTiger-clean (no new reports). Not live-tested.

**Built:**
- **One Read per book** is the existing mastered-works list. Its rewards were already paid once
  only, and a conversion never repays them.
- **The Read event** (`kehillah_reading_read.0001`, generated by
  `scripts/kehillah_reading_read.py`). A successful Read of a book below Foundational in the
  reader's rite no longer teaches its reading by itself. Until the reader learns the reading, each
  Read (rereads included) brings the event:
  - "Its way of reading has taken hold of me" teaches the reading;
  - one option per tenet that favours it, for a playable reader who could take it: it teaches the
    reading and takes the tenet as a personal tenet (`kehillah_minds_adopt_tenet_effect`,
    replacing his least fulfilling one when he has no free slot);
  - "I read it through, to answer it" and "I close the book" give nothing yet.

  A rite that rejects the reading shows no "persuaded" option. The AI is persuaded half the time
  (`kehillah_read_ai_persuaded_chance`), and never of a reading its rite rejects. A sacred text
  still records the reading it was read through, since only an open reading can be chosen on one.
- **B3 in the chance of a lesser book:** standing in the rite gives Authoritative and above +10,
  Esteemed +5, Popular and Celebrated 0, Obscure −5, Contested and Rejected −10, and Banned and
  Anathema −15. A demanding book gives −10: the mysticism, poetry and science books, listed in
  `DEMANDING` in the catalog generator until stage 3 adds the `form` field. The core texts keep
  their own preparation model.
- **B1, the non-rabbi bank:** every non-rabbi banks study XP by track
  (`kehillah_study_non_rabbi_xp_effect`); the bank was only for yeshiva students before.
  Ordination already paid it in. A Religious Scholar gains its XP as well.
- **The Religious Scholar offer** (`kehillah_reading_read.0002`): a Jew who is neither a rabbi nor
  a Religious Scholar, finishing a book Authoritative or higher in his rite, is offered the trait.
  The AI takes it half the time (`kehillah_read_ai_scholar_chance`); AI yeshiva students wait for
  semicha. Ordination already absorbed the trait.
- **B2 and B4:** the blanket +15 Learning lifestyle XP for a lesser book is removed. A Divine text
  pays 150 Piety on its first Read: the base 50, plus 100 in place of the Authoritative 25. The
  rest of B2 was already as specified.

**Departures:**
- **Rereads.** The Read event fires on any successful Read while the reading is unlearned, so a
  reread offers it again, as Decisions says. Which lesser books can be reread is unchanged.
- **The interval before stage 3.** Lesser books give no Learning XP until stage 3's per-form
  rewards land.

**Checklist:**
1. Study Seder Rav Amram as a lay Ashkenazi player (Pesak is held, but not learned): on success,
   the Read event offers "taken hold of me" and, without Religious Law, a Religious Law option.
   The study chance shows "Book standing: Esteemed in your rite".
2. Take the persuaded option: `kehillah_known_readings` gains Pesak (`event
   kehillah_mastery_methods_debug.2`), and a second Pesak book brings no event.
3. As a Karaite, finish a Midrash book: the event shows only "answer it" and "close".
4. As a lay player, finish an Authoritative book (Halakhot Gedolot): the Religious Scholar offer
   appears. Taking it, a later study XP line also raises the Religious Scholar trait.
5. A first Read of the Torah pays 150 Piety; a Popular book pays no Learning XP.
6. Sefer Yetzirah's chance breakdown shows "A demanding book".
7. `error.log` stays clean through the event and its tenet option.

### Stage 3: what books give (2026-12-15)

Source-checked and xTiger-clean (no new reports). Not live-tested.

**Built:**
- **The `form` field.** Every one of the 95 historical works in `scripts/kehillah_library_catalog.json`
  has a `form` (`scripts/kehillah_book_forms.py`, which writes it and fails on a work without one).
  The demanding books (B3) now come from it: mysticism, poetry and science.
- **Commentary bonuses (D2).** Each commentary, translation and midrash collection on a core text's
  track is its own line in that track's depth chance: small, medium or large (+5, +10, +15) once
  read, half from the shelf (+2, +5, +7), all stacking. They replace the best-guide chain and the
  tools line of 2026-12-12. A commentary written in play keeps its own line.
- **Family bonuses (C).** Other books give one line per track, "Other books of the Law family" and
  the like, aimed at a reading family: codes and responsa Law (Pesak); liturgy (not Sefer
  ha-Manhig), ethics, poetry and the Kuzari Preaching (Homiletics, Aggadah); allegorical philosophy
  Remez; rationalist philosophy Analysis (Peshat, Iyyun); mysticism Sod; grammars Peshat. The
  extras of D3–D7 are in: Kitab al-Anwar's Analysis, the Mishneh Torah's Remez, Mekor Hayyim's Sod,
  the Zohar's medium Sod.
- **When read, once (C, D3–D7),** through `kehillah_book_read_<work>_effect`
  (`common/scripted_effects/kehillah_book_read_generated_effects.txt`), on a first Read:
  - +50 Learning XP: allegorical and rationalist philosophy, the four history books D6 names, and
    Galen; +25: Kitab al-Anwar and Seder Olam Rabbah;
  - liturgy +25 Piety; ethics lose minor stress; poetry and Sefer Yosippon minor prestige;
  - mysticism the Mystic trait, poetry the Poet trait, Galen the Physician trait, or their XP when
    the trait is held;
  - Sefer Yosippon makes Kiddush Hashem known;
  - a grammar read gives +5 to reading every Hebrew book ("A Hebrew grammar you have read");
  - the responsa are a weaker citation in the Bet Din (`CITE_WEAKER_WORKS`), as the Mishnah is.
- **E3's opposition on the Oral Torah.** Karaite and Samaritan rites oppose Iyyun on the Mishnah and
  the Talmuds, and a Read there brings no offer.
- **Books that teach nothing.** Iggeret Rav Sherira, Sefer ha-Qabbalah, Sefer ha-Berit, Toldot
  Yeshu and Galen bring no Read event.
- **Depth steps (E).** A step pays 5 XP whatever the tier (`kehillah_depth_step_xp`), as Rabbi XP or
  banked, and Religious Scholar XP for a scholar; Talmud Torah's +1 as before. Piety is 25 × the
  depth reached, ×1.5 in a reading a tenet favours (the rite's or the reader's own). It replaces
  the reread's +30 and the base Piety on that reread. Fulfillment, Talmud Torah's Piety and Learning
  XP, and the 25% spark were already paid per step.
- **The siyum.** Reaching a track's deepest step gives medium prestige, with a toast for a player.
- **The family modifiers (E2):** `kehillah_reading_family_<family>_<1-3>`
  (`common/modifiers/kehillah_reading_family_modifiers.txt`), set after every step from the pips
  in that family's tracks.

**Departures:**
- **The family bonus is capped** at +15 a track (`kehillah_study_family_bonus_max`). Without a cap,
  fifteen codes would add +75 to Pesak on every Talmud order.
- **Thresholds for Exposition and Sod.** Their tracks can't reach 15 pips: Midrash holds at most 13
  (Torah 5, Prophets 4, Writings 4) and Sod 9 (Torah 5, Prophets 4). Exposition is 3/7/12 and
  Esoteric 2/5/8, so Sod's Intrigue, at level III, takes near-full depth on both. All thresholds are
  tunables in `kehillah_study_bonus_values.txt`.
- **Grammars help Hebrew.** The Agron is written in Judeo-Arabic but is a dictionary of Hebrew, so
  both grammars help Hebrew books.
- **The Mekhilta's Pesak on the Torah** is dropped: the Torah has no Pesak track.
- **The Memar Marqah** (Samaritan theology, missing from D) has the form `theology`, with no
  rewards yet.
- **Waiting for their systems** (D6's note says each must be checked first):
  - the opinion bonuses: Sefer ha-Berit, Sefer ha-Qabbalah, Iggeret Rav Sherira and Josephus;
  - Toldot Yeshu's apostasy resistance and danger;
  - the charter terms, the review weight and the recognition claims;
  - Samuel ha-Nagid's war-poems event;
  - the fervour books, which are stage 4.

**Checklist:**
1. The Torah's Peshat step chance, with Rashi on the Torah read: "Rashi on the Torah, read" at large.
   With Targum Onkelos on the shelf, unread: "Targum Onkelos, on your shelf" at half.
2. Bavli Moed's Pesak chance, with two codes read: one "Other books of the Law family" line, at
   twice small.
3. Read Machzor Vitry: +25 Piety. Read Sefer Yetzirah as a non-mystic: the Mystic trait. Read
   Sefer ha-Shorashim, then any Hebrew book: its chance shows "A Hebrew grammar you have read".
4. A Torah depth step from 2 to 3 pays 75 Piety, or 112 under Literalism (Peshat); no +30 reread line.
5. The Talmud track's third step: "A Siyum" toast, and medium prestige.
6. After three Iyyun steps on the Talmud, the character has "Analysis I".
7. As a Karaite, finish Bavli Nezikin: no Read offer of Iyyun.
8. `error.log` stays clean through study, the toast and the modifier.

### Stage 4: teachers and fervour (2026-12-15)

Source-checked and xTiger-clean (no new reports). Not live-tested.

**Built:**
- **A rebbe teaches (H).** A course is any successful Read or reread. When a student finishes one
  where his rebbe is (`kehillah_depth_rebbe_is_here_trigger`: at his court, his host's, or the
  yeshiva he is enrolled at), the rebbe may teach him a reading
  (`kehillah_reading_teacher_offer_effect`).
  - It is the reading the rebbe has gone deepest in (`kehillah_reading_strength_<m>`, his pips in
    its core tracks) that is not yet open to the student and that the student's rite does not
    reject.
  - A player gets `kehillah_reading_read.0003`, "As My Rebbe Reads", with the Read event's options,
    tenets included. The AI is persuaded on the same roll as for a book.
  - The offer uses its own variables (`kehillah_teach_offer`, `kehillah_teach_teacher`), so a
    book's offer from the same course is never overwritten.
- **The fervour pulse.** A first Read of a fervour book (Emunot ve-De'ot, the Kuzari, Toldot Yeshu,
  Sefer ha-Berit, Sefer ha-Qabbalah) counts for the reader's faith
  (`kehillah_fervour_read_effect`, `common/scripted_effects/kehillah_fervour_effects.txt`). Each
  year the faith gains one fervour per 20 reads, at most 3, as one line in its fervour history
  ("Works defending the faith read among its scholars"), and the count resets.

**Departures:**
- **The rebbe must have depth in the reading.** One he holds but never studied deeply has no
  strength to teach from.
- **One offer every three years** (`kehillah_teach_offer_cd`), taken or not, so that each course
  under the same rebbe doesn't repeat it.
- **Reads count once.** Only a first Read counts for fervour, in line with one Read per book.

**Checklist:**
1. A lay Ashkenazi student enrolled at a yeshiva, whose rebbe has Sod depth on the Torah (`event
   kehillah_mastery_methods_debug.2` shows it), finishes a course: "As My Rebbe Reads" offers Sod,
   with an Esotericism option.
2. Taking it: the Torah's Sod track opens for the student. A course within three years brings no
   second offer.
3. Read the Kuzari as a player, then `event kread.5` (the yearly pulse now): no fervour line for
   one read. `event kread.4` (twenty reads for your faith), then `event kread.5`: +1 fervour and a
   line in the faith's fervour history; `debug.log` shows the before and after.
4. `error.log` stays clean through the course, the event and the pulse.

### Stage 5, part 1: the book card and the track tooltip (2026-12-15)

Source-checked and xTiger-clean (no new reports). The script tests fail exactly as on the previous
commit (12, none in this work). Not live-tested. This is GUI work, so the checklist matters more
than usual.

**Built:**
- **A concept for each reading** (`kehillah_reading_<m>`, under Reading). Every reading named in
  the new text links to it: its family and a one-line description.
- **"When read" on the book card** (`gui/kehillah_domicile_library.gui`, `kehillah_book_card`).
  An unread book lists:
  - its study bonuses as sizes, e.g. "Large bonus to studying the Torah through Peshat"
    (`kehillah_book_gives_<work>`);
  - what a first Read pays, shown by the game itself from the reward effect (a never-executed
    scripted GUI per work, `kehillah_book_when_read_<work>`, through BuildTooltip).

  With a copy on your shelf, a line says half of the study bonuses already apply. A Read book
  shows "Read ✓"; its hover lists what lasts, the study bonuses.
- **Why a track is open** (F2 block 2). Each track tooltip has an "Open:" line naming the source:
  - your rite's tenet that favours it (linked);
  - your rite's base reading;
  - your own tenet;
  - learned from your teacher, or from a book.

  The Read and teacher events record which (`kehillah_reading_note_source_effect`).
- **A closed track names every route in.** For example: "To open Sod: read a book that teaches it
  (Ramban on the Torah), study under a teacher who has it, or take up Esotericism, yourself or as
  a rite." An opposed track says only that the tradition rejects it, since no route opens it.
- **The reach language is gone.** "A teacher or commentary that reaches Versed" became one "Helps"
  line: commentaries on this book, other books of its family, your rebbe, and a tenet that favours
  it.
- **Rebbe rows** in the track tooltip put the name on its own line, with his depth and where he
  is below it, so "Rav Isaac of Kehillah of Wo…" no longer cuts off.

**Left for stage 5, part 2:**
- the core-text card's size line ("Your books give you a large bonus to Midrash"), and its
  breakdown on hover;
- block 3: depth as "1 of 5", the next step's chance per track, and the frontier holder's name;
- naming the actual book or teacher a reading was learned from (only the kind is shown now);
- F3: the completion event built from parts, and the mid-course study events.

**Checklist:**
1. Hover Rashi on the Torah (unread, not held): "When read" lists a large Peshat and a medium
   Midrash bonus on the Torah. Its Read rewards, if any, show below in the game's own format.
2. Hover a book on your shelf but unread: "On your shelf now: half of these study bonuses." Hover
   one you have Read: "Read ✓", and its hover lists the bonuses under "What it gives you".
3. Hover Sefer Yetzirah unread: "When read" shows the Mystic trait (or Mystic XP) and the Sod
   bonus.
4. Hover the Torah's Peshat track (Ashkenaz): "Open: your rite holds Peshat, a base reading of its
   tradition." Sod without Esotericism shows the "To open Sod" sentence.
5. As a Karaite, the Torah's Midrash track: only "The rite's tradition rejects Midrash."
6. Learn a reading through the Read event, then hover its track: "Open: you learned … from a
   book."
7. Rebbe rows in a core track's tooltip: full name on one line, nothing cut off.
8. The reading names in the new text are links, and their tooltips show the family and
   description.
9. `error.log` stays clean after hovering cards and tracks (tooltip-only errors flood here first).

### Copy fixes and the held-back book rewards (2026-12-15)

Daniel, 2026-12-15, on the copy:
- no "rebbe" in player text: it is anachronistic and wrong for non-Ashkenazi characters;
- "As My Rebbe Reads" is infantilising;
- a teacher passes on a *method*, not his depth.

**Copy built:**
- The teacher event (kehillah_reading_read.0003) is now "A Method of Study".
  - It says what the student took from the course: how the reading works, what it asks of a
    verse, and what it finds there.
  - The reading opens at depth 0. Learning from a teacher never fast-tracks you to his depth.
- Its options:
  - "I will study this way myself."
  - "I learned it well enough to argue against it."
  - "It is not my way."
  - The tenet options: "I will study this way, and live by X."
- "Rebbe" stays only in internal identifiers. "Rebbetzin" spouse titles are kept.

**Rewards built** (D4, D6; `common/scripted_effects/kehillah_book_read_extras_effects.txt`):

| Book | What it pays |
|---|---|
| Toldot Yeshu | Accusations against the community are likelier while its library holds the book under a Christian lord (`kehillah_toldot_yeshu_accusation_chance`). The friars' mission never converts a courtier who has read it. |
| Sefer ha-Berit | +10 opinion from the faith's head and from the rabbis of his faith at the reader's court. |
| Sefer ha-Qabbalah | +10 opinion from Rabbanite rabbis at court and from the Gaon. The reader's haskamah or cherem on a Karaite book moves its reception ×1.5. |
| Iggeret Rav Sherira | +10 opinion from the Gaon and from the Exilarch. An AI Gaon weighs his opinion when recognising an Exilarch. |
| Josephus | +15 opinion from learned Christians (Learning 12+) at his lord's court. |
| Samuel ha-Nagid's diwan | Blademaster XP if he has the trait, otherwise +2 prowess for five years; +10 opinion from his lord's knights. A direct reward, not an event. |
| The Copper Plates | +10 to the Shtadlan's charter petition. |

The book card lists the lasting ones.

### Stage 5, part 2: the track tooltip's blocks 3 and 4 (2026-12-15)

xTiger-clean: no new reports. The script tests fail as before: the same 12 failures, none in this
work. Not live-tested.

**Built:**
- **Block 3: you.**
  - "You: Versed (2 of 4)", measured against the book's own deepest step at its standing.
  - The next step's chance on *this* track: `scripts/kehillah_track_chance.py` clones the
    course's chance chain once per reading, with the reading fixed
    (`kehillah_lib_mastery_chance_<w>_t<id>`, 123 tracks, about 0.9 MB of script values).
  - At the deepest step: "Nothing deeper remains in this book."
- **Your rite's deepest, and who reached it.**
  - The rite records the character who set its frontier (`kehillah_frontier_holder_<w>_<m>`).
    It is set by the step effect and by the yearly reckoning, and cleared by the reset.
  - The tooltip says "Your rite's deepest: Expert, reached by Rav Isaac".
  - A frontier that only a written commentary sets has no name.
- **Block 4: what helps.**
  - A size line: "What helps you here: a large bonus".
  - Below it, every source on its own line with its share: each commentary read or on the shelf,
    other books of the family, a teacher, a former teacher's gift, a commentary written in play,
    and the rite's regard for the reading.
  - The stale "Aids for a step deeper" line, from the 12-12 guide/tools codes, is gone.
- **The card:** on a core text, "What helps your study", then one line per open track: "Large
  bonus to Peshat".
- **Sources by name.** The Read and teacher events record the book (a flag) and the teacher (a
  character). The Open line says "you learned Peshat from Rashi on the Torah" or "from Rav
  Isaac".
- Per-slot values (`kehillah_track_slot_generated_values.txt`) exist for every work and slot, so
  the GUI never asks for a value that is not there.
- The ledger's compact tooltip gets blocks 3 and 4 as text. It does not name the frontier holder,
  because that needs a variable lookup that is safe only in a gated widget.

**Departures:**
- F2 asked for a breakdown on hover of the card's size line. The breakdown is in the reading's own
  hover; the card line's hover says so. A tooltip nested in a tooltip is fragile in CK3.
- The help sizes are the card's own bands: large 15+, medium 8+, small above 0
  (`kehillah_track_help_large` and `kehillah_track_help_medium`).

**Checklist:**
1. Hover the Torah's Peshat track as an Ashkenazi rabbi: "You: … (n of 5)", a chance, your rite's
   deepest, and "What helps you here" with Rashi and Onkelos lines when you have them.
2. Console `event kread.6`. The course's chance must equal the `t<id>` clone for its reading in
   `debug.log`.
3. Step a track past the rite's deepest. The hover then names you as the one who reached it.
4. Read a book through the Read event, or learn from a teacher. The Open line names the book or
   the teacher.
5. `error.log` stays clean after hovering tracks, especially the "reached by" line.

### F3: moments in a course, and how the course was read (2026-12-15)

xTiger-clean: no new reports. Not live-tested.

**Built:**
- **How the course was read.** The course's closing event (kehillah_study_torah.0001) gains a
  sentence on how it was read:
  - across the table from your chavruta, named;
  - on the yeshiva's benches;
  - in another community's library;
  - alone.

  The book's own paragraph, the reading used and the depth reached were already there (the
  mastered-book and depth-step texts).
- **Six new moments** (`events/kehillah_study_course_events.txt`). They join the course's single
  pulse, so a course still has at most one moment. Each has a trigger, so it comes only where it
  fits:
  1. *A Passage That Will Not Open* (any book): stay with it (a Learning check), take it to a
     learned courtier, or read on.
  2. *Across the Table* (with a chavruta): hold to your reading (a Learning duel against the
     chavruta), concede, or go back to the text together.
  3. *A Fault in the Copy*: restore the line (a Learning check), pay for another copy to compare,
     or note it for the next reader.
  4. *A Question from Next Door* (a Christian county of another culture): answer plainly, deflect,
     or read a passage aloud. Each raises acceptance between the two cultures; reading aloud
     raises it most, at a little Piety.
  5. *What the Night Showed* (while reading Sod): write the dream down (an insight, and Mystic
     experience for a Mystic), keep silent (less stress), or ask an elder (Piety).
  6. *The Book and the Custom* (while reading for practice, Pesak): rule by the book (a Learning
     check, for Prestige and Piety or a loss of face), keep the custom, or work through both.
- Every roll ends in a toast. An insight is the course's existing "Insight during the course" line
  (`kehillah_study_course_insight_effect`, with its own tooltip).
- The Lamp Burns Low and A Child's Question already existed (kehillah_study_torah.0006 and .0007).

**Departures:**
- *A Fault in the Copy* does not touch the copy's condition. The condition is per work and per
  library, so changing it would need a generated switch over every work. That is left for later.
- *The Book and the Custom* does not open a real she'elah. The she'elah system needs a posek and a
  community leader as asker, which a mid-course moment cannot assume.

**Checklist:**
1. Start a course, then console `event kread.7` through `kread.12`: each fires its moment inside
   the running scheme. .0005 needs a Sod course and .0006 a Pesak course; otherwise their
   trigger fails quietly.
2. Each option's tooltip shows what it does. A check's outcomes show in the vanilla duel layout,
   and the roll ends in a toast.
3. The course's closing event has the "how" sentence: with a chavruta, it names them.

## Build record: the review of 2026-12-15 (card, tooltips, events, chosen chavruta)

Daniel reviewed the first screenshot run (`docs/testing/2026-12-15-study-rework-screenshot-log.md`)
and asked for everything below. Commits `8dc56338` (card and tooltips) and the one after it
(events and chavruta).

**Card and tooltips** (F2, superseding the "What helps your study" block and "When read"):
- The library tab's card shows your study as one sentence; hovering it shows the rows. The other
  views keep the rows (type `kehillah_book_readings`).
- "Reward:" and an icon for each kind of reward replace "When read". The hover gives exact
  numbers, read from the script values.
- The track tooltip is left-aligned and ends with the next step's chance and its breakdown. Each
  group in a breakdown lists its terms beneath it.
- A locked track names no book.

**Chosen chavruta** (supersedes the per-course random partner of 2026-11-25 and 2026-12-10):
- **Choosing a partner.** You choose from your court:
  - when a course opens, `kehillah_study_course.0050` names the three most learned candidates and
    the bonus each would bring;
  - at any time, the "Ask to Study Together" interaction.

  "Study alone for now" stops the offer for 3 years.
- **The partnership.** It lasts until one partner dies, leaves the court and the place, or is
  imprisoned, or until you end it by interaction.
  - Each course finished together adds +1 to the chance, up to +5.
  - From the third course together, each finished course has a 25% chance of making the two
    friends.
- **Where it shows.** The Learning window shows the partner. A Dayyan on "Learn in Chavruta"
  stands in only when you have no partner. Nobody is ever picked at random.

**Course moments rewritten**:
- **People.** Every person in a moment is a real character, saved in `immediate` and shown in a
  portrait. If no such person exists, the option that needs them is hidden.
- **The question at court.** .0004 is now "A Question at Court". The guest is a non-Jew at the
  court of the lord who holds the county, or that lord; it works under any faith.
- **One moment per reading:**
  - Peshat: a word found nowhere else (.0007);
  - Remez: an allegory (.0008);
  - Midrash and homiletics: a Shabbat sermon (.0009);
  - Iyyun: two passages that disagree (.0010);
  - Devotion (.0011);
  - mysticism: the fast (.0012);
  - Sod: the dream (.0005);
  - Pesak: the case at the door (.0006).

  Each has weight 2 in the course's pulse.
- **Retired.** `kehillah_study_torah.0004` (A Companion in Study) left the pulse.
- **Text.** The text was rewritten to Daniel's notes: concrete, naming the book and the people,
  with no aphorisms. The sermon and moments with a student use `diplomacy` or `learning` duels.
- **Debug.** `kread.13`–`kread.18` fire .0007–.0012 in a running course. `kread.19` offers a
  partner, and `kread.20` logs the partnership.

Not live-tested.

## Fixes from the second screenshot run (2026-12-15)

Log: `docs/testing/2026-12-15-study-rework-screenshot-log-2.md`. Fixed:
- **Breakdown terms.** A group added by name (`add = { value = kehillah_lib_chance_g1_... desc = ... }`)
  keeps its terms to itself, so the track tooltip showed bare group lines. Each group now reads its
  own value's breakdown (`kehillah_chance_group` in `gui/kehillah_language_breakdown.gui`), with its
  terms indented beneath.
  - Rows with no track get zero stubs, so every name exists.
  - The Study button's tooltip lists the terms inline too. Its group hovers keep the explanation.
- **Alignment and error.log.**
  - The track tooltip's lines fill the width, so nothing is centred.
  - The group totals moved into loc keys, ending the five "Unlocalized text" errors.
- **Wording.**
  - "You have gone as deep as this book goes" now shows only on a finished track, not under a
    locked one.
  - The summary drops a repeated depth word: "acquainted with Iyyun and Pesak".
- **Rewards.**
  - A core text's Reward line shows the reading-family modifiers each step deeper counts toward,
    with your own count (`kehillah_book_steps_<work>`, read state +1000).
  - A read book's reward hover drops the "on your shelf unread" note.
- **Course text.**
  - The scheme is "Course of Study", not "Studying Torah".
  - The course options say "Guide to this reading" rather than "Best help", so "none" no longer
    sits beside a study partner.
- **Bugs.**
  - The Targum Onkelos option of `kehillah_study_course.0007` has a localized requirement.
  - The Learning window's Chavruta line is held to the plate's 300 px, so it no longer widens it
    over the portrait.
- **The she'elah hint.** It now points to the passage letter. See
  `docs/spec/2026-12-15-teachers-and-sheelot.md`, section 7.

Left as they are:
- **The middle-click lock.** Opening a track's tooltip from inside the summary's hover needs
  vanilla's tooltip lock (middle-click, or holding still). Nested tooltips work this way
  everywhere in the game.
- **Flat course options.** The course-start options keep flat group lines: an event option's
  tooltip cannot hold a breakdown widget. The terms are on the Study button.
- **Remez and Devotion moments** were not reached in the test, for lack of a course read that way.
- **Pre-existing layout error.** The 11 errors at `gui/kehillah_learning_window.gui:577`, a flow
  container with a vbox child, predate this work.

## E2 revised: lasting rewards per book (2026-12-15) [decided]

**Supersedes E2.** Daniel, on seeing the card count Peshat steps from the Torah under an unstudied
Ketuvim: rewards should be per book, "like a reward for finishing a level". The rewards of each tier
should get better, the last two tiers give +1 and +2 to a skill, and the Talmud gives less than the
Torah because there are more Talmud orders.

**The rule.** Every depth track (one book, read one way) has its own lasting modifier, named for the
book and the reading ("The Torah: Peshat I"). How much it gives follows the book's deepest level in
your rite (its standing, stage 1 part 2):

| Book's deepest level | Example | Lasting reward |
|---|---|---|
| 5 (Divine) or 4 (Prophetic) | Torah; Nevi'im, Ketuvim | +1 at the second-to-last level, +2 at the last |
| 3 (Foundational) | the Mishnah, each Talmud order | +1 at the last level only |
| 2 (Authoritative) | Halakhot Gedolot | none; the book's study bonuses are its reward |

The one-off rewards of each step (E) are unchanged, and already grow with depth (Piety 25 × the
depth reached, XP, frontier prestige, the siyum at the last level).

**What each reading gives** (E2's pairing kept):

| Readings | Level I | Level II |
|---|---|---|
| Peshat, Remez, Iyyun, Philosophy | +1 Learning | +2 Learning |
| Pesak, Tradition | +1 Stewardship | +2 Stewardship |
| Homiletics, Aggadah, Devotion | +1 Diplomacy | +2 Diplomacy |
| Midrash | +5% monthly Piety | +10% monthly Piety |
| Sod, Mysticism | +10% Stress loss, +1 Intrigue | +20% Stress loss, +2 Intrigue |

A Foundational book's single reward is Level I.

**The ceiling.** A scholar who finishes everything gets, roughly:
- Learning: Peshat in the Torah, Nevi'im and Ketuvim (+6), Remez in the Torah (+2), and Iyyun in the
  Mishnah and the six Bavli orders (+7);
- Stewardship: Pesak in seven Foundational books (+7).

That is a lifetime's work (each Talmud track is three levels; a Torah track five), so it is left as
is. If it proves too much, the levers are the Foundational +1 or a cap per stat.

**The card.** The reward hover ("Going deeper") shows only this book: each track, your level in it,
and what its last levels give ("Peshat: level 2 of 5", then "level 4: +1 Learning · level 5: +2
Learning").

**Built (2026-12-15).** `scripts/kehillah_reading_rewards.py` (`write_track_rewards`):
- the modifiers go to `common/modifiers/kehillah_track_reward_modifiers.txt`;
- the values are `kehillah_track_reward_kind_<work>` (2, 1, 0), `kehillah_track_reward_first_<work>`
  and `kehillah_track_reward_level_<work>_<reading>`;
- `kehillah_track_reward_update_effect` sets them. It runs from
  `kehillah_reading_family_modifiers_update_effect`, which now only removes the old family
  modifiers. Their definitions stay, so a saved game that has them loads.

The card is built by `scripts/kehillah_book_forms.py` (`step_lines`, `kehillah_book_steps_<work>_<kind>`).
The reward hover now shows for any book whose tracks reward you in your rite.

**Not handled yet.** The modifiers are only re-set on a depth step. A change in a book's standing
(the Synod) does not re-set them until the reader's next step.

**Checklist:**
1. Ketuvim card, unstudied: "Going deeper" lists Peshat, Midrash and Homiletics at level 0 of 4,
   each with "level 3: … · level 4: …". There are no counts from other books.
2. A Talmud order's card: one line per track, "level 3: +1 …".
3. Take a Torah Peshat track to depth 4 (study, or set `kehillah_depth_work_tanakh_torah_pshat` and run a step): the character gains "The Torah: Peshat I" (+1
   Learning); at 5 it becomes "The Torah: Peshat II".
4. A character who had a family modifier (Analysis I) loses it on their next depth step.

### Every level pays, and a shorter card (2026-12-15, later the same day) [decided]

**Amends the rule above.** Daniel: the hover had "too much info", and "we should give some bonus for
all levels of mastery". Every level of a depth track now gives lasting **lifestyle XP** in the
reading's skill: +5% per level (Peshat, Remez, Iyyun, Philosophy and Midrash speed Learning; Pesak
and Tradition Stewardship; Homiletics, Aggadah and Devotion Diplomacy; Sod and Mysticism Intrigue).
The last levels add the flat reward from the table above, and the XP stays at its highest.

| Book's deepest level | Lower levels | Last levels |
|---|---|---|
| 5 (Torah) | 1-3: +5%, +10%, +15% XP | 4: also +1 · 5: also +2 |
| 4 (Nevi'im, Ketuvim) | 1-2: +5%, +10% XP | 3: also +1 · 4: also +2 |
| 3 (Mishnah, Talmud orders) | 1-2: +5%, +10% XP | 3: also +1 |
| 2 (Authoritative) | 1-2: +5%, +10% XP | none |

The thresholds above therefore move: Nevi'im and Ketuvim pay the flat reward at 3 and 4.

**Stacking.** A great scholar could reach about +100% Learning XP across every book, very late. If
that is too much, the lever is a smaller XP step (`XP_STEP`) on Foundational and Authoritative books.

**The card's hover**, "Going deeper", is now three lines:
- a rule line by the book's kind in your rite ("Every level of a reading gives lasting lifestyle XP
  in its skill; the last two levels add a further bonus");
- **Earned:** the book's rewards so far, summed per stat;
- **Still to earn:** what is left, summed per stat.

Each reading's own ladder ("Level 1: +5% Learning XP … Level 5: also +2 Learning") is in its track
tooltip, under "You: …".

**Built.**
- In `write_track_rewards`, each track holds one modifier at a time, by state code
  (XP tier × 10 + flat level: 10, 20, 30, 21, 22, 31, 32). That is 7 modifiers × 123 tracks.
- The card's sums are `kehillah_book_rw_<e|t|r>_<stat>_<work>` (`SUMMARY`). The ladders are
  `kehillah_track_ladder_<reading id>_<max depth>`.
- A book with depth tracks of any kind shows the hover; the read state's +1000 is now
  `max_depth > 0`.

**Also (Daniel, on the Esteemed Tosefta's "Iyyun · Open").** On a book with no depth in your rite,
the readings heading says "What it teaches", not "Your mastery". The word after the reading is "Not
yet read" or "Read", not "Open" or "Mastered". Such a book is read or not read. If a Synod raised it
to Authoritative, it would gain a two-level track. Depth gained while it stood higher is kept, but
goes no deeper.

**Checklist (replaces 1-3 above):**
1. Torah hover, Rashi: the rule line; "Earned: +5% Learning XP …" from his Peshat 1 and Midrash 2;
   "Still to earn" with the rest. A stat at 0 is left out.
2. The Torah's Peshat track tooltip ends with the ladder: levels 1-3 XP, 4 and 5 "also +1/+2
   Learning".
3. A Talmud order: rule line "the last level adds a further bonus"; ladder 1-2 XP, 3 "also +1".
4. The Tosefta: "What it teaches", "Iyyun · Not yet read".
5. A depth step adds the track's modifier ("The Torah: Peshat") with the right XP. `error.log`
   stays clean after hovering the reward line and the track tooltips.

### Track tooltip polish and the absent teacher (2026-12-15) [decided]

Daniel's notes on the Torah's Peshat tooltip.

**The absent teacher.** Daniel first asked: "Do teachers not give you a bonus if they're not
there? ... as if you read a living commentary".
- dc2e9d36 made any living rebbe who was away help at half his quality.
- Daniel then corrected it: "it should actually be like a commentary only if you studied it with
  him", and asked to seed that for characters who start with a teacher. dc2e9d36's away line is
  taken back out.

The rule is as before: a rebbe who is away counts only through what you received from him. That is
`kehillah_received_<w>_<m>`, set when a step is taken in his presence (quality 8, reaching his
depth then). The line is now named "What your teacher taught you", under Help.

**Seeded at the bookmark** (`kehillah_depth_seed_received_effect`, run from
`kehillah_library_on_game_start` after the Rhineland seed). Every living character with a
`kehillah_rebbe` has received, on each track both of them have begun, his teacher's depth there,
as if each step had been taken in his presence. An existing received value is kept. At Worms 1066,
Rashi's teachers hold Talmud Iyyun and the Torah's Midrash, which the Rhineland seed already sets.
His Torah Peshat stays without a received line, because neither teacher has begun it.

**The base-reading line** names the faith, with its tooltip: "Open: [faith] holds Peshat as a base
reading."

**The ladder** in the track tooltip is two lines, as a vanilla modifier tooltip would put them:
"Each level: +5% Learning XP, up to +15%", then "Level 4: +1 Learning · Level 5: +2 Learning".

**"Previously mastered"** sat in "Going deeper" beside "Each step deeper is harder". Together they
read as cancelling.
- It is the bonus for having read the book this way: a flat amount once you have begun the
  track.
- The penalty grows with each level you hold.
- It now sits under **This book**, as "You have read it this way". "Going deeper" keeps only what
  grows with depth: the step penalty and the frontier.

### The chance line says what it is for (2026-12-23)

**Status: built 2026-12-23; not yet seen in the game.** Daniel, on the Iyyun tooltip: not clear what
the percentage is for, and maybe too much in one tooltip. This supersedes "ends with the next step's
chance and its breakdown" above.
- The line names the depth it would reach: "Chance to reach Learned in your next course: 26%". It
  sits right under "You: Versed (2 of 3)". The ledger's compact tooltip uses the same words.
- What the chance is made of (You, This book, Going deeper, Help) is in that line's own hover.
- "You have read this book this way" is left out once you have depth in the track, and so is the
  second line saying that nothing deeper remains.
- Order: the reading, why it is open, you and your chance, your rite's deepest, the lasting reward,
  your teachers.

## One base reading per genre (2026-12-18) [decided]

**Status: built 2026-12-18; live check pending.** Daniel: "each only has ONE base reading per genre
(Talmudics, Parshanut, Machshavah)", with Midrash for Rabbinic Jews and Peshat kept for Rashi.
This supersedes the base readings in E3, the table in R1 of
[reading traditions](2026-12-10-reading-traditions.md), and "Peshat for Rabbanites" in
[mastery depth](2026-12-12-mastery-depth-and-lineages.md).

| Tradition | Parshanut | Talmudics | Machshavah |
| --- | --- | --- | --- |
| Rabbanite | Midrash | Iyyun | Devotion |
| Karaite | Peshat | Iyyun | Philosophy |
| Samaritan | Peshat | Tradition | Philosophy |
| Beta Israel | Peshat | Tradition | Devotion |

Daniel set the rule and Rabbanite Midrash. The other cells are Claude's choices: Karaite Iyyun keeps
the 2026-12-11 decision (their law is analysis, not Pesak), and Karaite and Samaritan Philosophy
follows their own books of thought (Etz Hayyim, Memar Marqah).

- **Every other reading** opens through a tenet, a book or a teacher, as before. Tenets now separate
  the rites: Pesak on the Talmud is open to Sepharad (Religious Law) but not to Ashkenaz, and
  Aggadah to Ashkenaz (Oral Torah) but not to Sepharad.
- **Peshat for Rabbanites** comes from a book. Targum Onkelos and Targum Jonathan are Authoritative,
  not Foundational, so any Rabbanite can study them and learn it.
- **Rashi** starts having read Targum Onkelos (Peshat, Acquainted), recorded as where he learned
  Peshat. He keeps his Peshat on the Torah.
- **The rite readings tooltip** is a table: genre, base reading, readings favoured by a tenet, then
  any the tradition rejects. Readings not open through the rite are no longer listed.

**Live check:** as Rashi in a new 1066 game, hover the subject line of a library card for the table;
the Torah's Peshat track should say he learned it from Targum Onkelos; a Talmud volume's Pesak track
should be closed.

## Addendum, 2026-12-31: reading pays less Piety

Daniel: "the book read piety reward is too high since you can finish a book every month or so now." This replaces the
Piety amounts in A, B2, B4 and the Liturgy form. Experience, Fulfillment and the losses for contested and banned books
are unchanged.

| Piety for | Was | Now |
|---|---|---|
| Any course on a book Authoritative or higher (base) | 50 | 15 |
| First Read, Authoritative to Prophetic, added | 25 | 10 |
| First Read, Divine, added | 100 | 35 |
| First Read, Esteemed | 10 | 5 |
| First Read, Liturgy, added | 25 | 10 |
| Talmud Torah followers, first Read / reread, added | 25 / 10 | 10 / 5 |
| Reread, added | 30 | 5 |

A step of depth (E) pays 15 x the depth, so 15 to 75 (was 25 x, so 25 to 125), still x1.5 in a favored reading. What a
step costs to try, 10 to 50 Piety, is unchanged. Daniel chose this the same day.
