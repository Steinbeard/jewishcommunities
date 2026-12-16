**Status:** PROPOSAL, 2026-12-15, revised twice the same day after Daniel's answers (sections 12 and 13
supersede the named parts of earlier sections). Nothing here is built. Written at Daniel's request ("Write the
spec") after a design conversation the same day. It extends
[Teachers and she'elot](2026-12-15-teachers-and-sheelot.md), whose students and teachers it
supplies. Once built, it **replaces three systems**:
- the Yeshiva Visit ([V49](v49-yeshiva-visit-from-the-library.md),
  `activity_kehillah_learn_torah_journey`);
- Study at a Yeshiva (`activity_kehillah_yeshiva_study`, 2026-11-16);
- the living yeshiva's background enrolment ([V29](v29-yeshiva.md) section 10,
  `kehillah_yeshiva_effects.txt`).

Old saves may break (Daniel: "We can break old saves I think, since we're still in alpha").

# Learning journeys: one way to go and learn

## 1. Daniel's decisions (2026-12-15)

- **Consolidate.** "We should definitely consolidate all three of these." Going to study a book,
  going to a teacher, and students coming to a yeshiva become one activity.
- **No book in the core flow.** "I don't think we need the path of visiting a Yeshiva to always
  give you a book. Also you don't necessarily own your own library as a visitor!" Books come
  through **Acquire Books**. A visit can raise an occasional copy event (section 4).
- **Open to everyone Jewish.** "This could be open to non-Kehillah characters to visit a yeshiva
  too (and it should be open to them)."
- **Regency, not a workaround.** "Let's test out a probe to see if regencies could work instead of
  writing it off!" The probe passed (section 5).
- **Students.**
  - "the cap on current students could be driven by your community's greatness ... it [should]
    be able to go pretty high", without dozens of entries in the relations screen: "Maybe we
    just show a special 'Star student' tier".
  - "having your courtiers able to study with you as your students if you're a great rabbi, even
    if you don't have a yeshiva".
  - "Maybe tiers of the Yeshiva change where students can come from".
- **The rosh yeshiva.**
  - "a decision to replace the rosh yeshiva with yourself if you're eligible";
  - "dismissed Rosh Yeshivas should keep their student relationships ... and maybe can receive
    invites from other communities";
  - existing succession tools are to be reused: "We already have a mechanic for jewish characters
    to nominate themselves for succession of another kehilla".
- **AI works like the player.** "it can all be funneled through this activity or a streamlined
  version of it for AI that's visibly equivalent to the player".

## 2. What exists, and what happens to it

| System | Today | After |
|---|---|---|
| Yeshiva Visit (V49) | Player only. Pick a book in the Library, see who holds it, travel, study it there, optionally copy it home. | Becomes the **Study a book** purpose. The copy step becomes an occasional event (section 4). The Library's "Held in Other Libraries" roster stays as the way in. |
| Study at a Yeshiva | Player planner over the yeshivot of your faith. You enrol on arrival and study by the quarter. Semicha after `kehillah_yeshiva_quarters_to_graduate` (8) quarters, within `kehillah_yeshiva_study_hold_days` (365). | Becomes the **Study under a teacher** purpose. The destination is a teacher, not a building. Semicha comes from him (section 6.4). The stay is held by the activity, as today (a ruler without an activity snaps home). |
| Living yeshiva (V29 §10) | AI students enrol in the background each quarter, take the head as rebbe and graduate. | Retired. AI students travel by the same activity (section 7). |
| Semicha events (`kehillah_semicha_events.txt`, `kehillah_bet_din_semicha_events.txt`) | Ordination at the end of a yeshiva course. | Kept as written. Only the way you reach ordination changes. |

## 3. One activity, two purposes

One activity, working name **Go Up to Learn**, with two intents (CK3 activity intents, as a hunt
or feast has):

**Study a book.**
- **Destination:** a library that holds the book. That is a Kehillah's quarter, or the domicile or
  temple holding of a Jewish ruler whose library has it. The Library's roster and the
  Plan-a-visit event fill it in, as V49 does.
- **Stay:** one course of study, **3-6 months** (tunable). It ends with the study roll as today.
- **For a visitor without a library of his own**, this is the only way to read a book he does not
  own.

**Study under a teacher.**
- **Destination:** a teacher (a rabbi who accepts students, section 6.1), wherever he lives.
- **Stay:** one **zman** (the yeshiva term, historically winter and summer), about **5-6 months**
  (tunable). At the end of each zman an event asks: stay another zman, or go home.
- **While there:**
  - he is present, so every course gets the full teacher line;
  - each step taken in his presence is recorded as received from him (`kehillah_received_<w>_<m>`,
    as today);
  - a long enough stay also lets the student read the books in the teacher's library.
- **Semicha** comes from the teacher (section 6.4).

**Both purposes share:**
- one planner, which pins every valid library or teacher on the map;
- the arrival scene, with the real host and teacher in portraits (event prose rules apply);
- the road home.

**Studying at home.** A student whose teacher lives in his own community, or at his own court,
studies without travelling. This is the rule the code already has for a leader whose community
holds the yeshiva. Courtiers studying with their own lord are covered in section 6.2.

**Activity length, compared with vanilla.**
- A hunt or a feast runs a month or two once guests arrive.
- A coronation runs about four months across its phases.
- A pilgrimage is mostly travel, with a short stay.
- A zman is longer than all of these, which is why section 5's regency matters.

## 4. A copy as an occasional event

Instead of always offering a copy, a visit can raise one event when all of these hold:
- the visitor has a library: as a Kehillah leader, or through a Jewish temple holding;
- his library has **no acquisition underway**;
- the library he is visiting holds books his does not.

The event suggests **two or three** of those books (preferring core texts and his rite's
standard works) and asks whether his sofer should borrow one to copy. Accepting starts an
ordinary **Acquire Books** acquisition on the sofer-borrows route. One acquisition at a time, as
before; nothing new is built for the copy itself.

## 5. Leaving the community: a regency

**The probe (2026-12-15), run in Daniel's open Troyes game by a Sonnet agent:**
- `try_start_diarchy = temporary_regency` on Rashi (Kehillah government) started cleanly with no
  `error.log` lines. Five candidates came from his own court, and the first (Yitzhak Yitzhaki)
  became regent.
- `set_diarch` to Gimpel (the shtadlan and study-house tutor, not family) worked.
- The title still read Communal Realm, with its communal appointment succession law. The line of
  succession showed the same names (not checked against the diarchy directly).
- The regent's right-click menu showed only "Swing the Scales of Power" and "Dismiss Regent". None
  of the feudal options appeared there.
- `end_diarchy = yes` ended it. He kept `d_kehillah_troyes` and the Kehillah government.
- Vanilla's notifications fired: Regency Begins, My Regent has Changed, and a "Power Sharing
  Ended" popup.
- **Not checked:** the diarchy panel behind "Swing the Scales of Power" (vanilla's mandates live
  there); a month passing with the regency active; opinion effects of appointing or dismissing.

**Proposal: our own diarchy type, `kehillah_acting_parnas`**, defined the way vanilla defines
`temporary_regency`:
- **Who:** the leader chooses the acting parnas when he sets out, from the community's officers
  (council and court positions), defaulting to the best qualified. `set_diarch` makes the choice.
- **Duties (mandates):** communal ones in place of Fill Coffers, Swell Armies and Promote
  Authority. For example: keep the peace (Stability), gather the community's dues (Prosperity),
  hear the court's cases. Each is a vanilla mandate type of our own.
- **No feudal interactions:** no Syphon Treasury, Imprison, Legal Meddling, Entrench Regency or
  vassal-contract change.
- **Notifications:** our own start and end toasts, in the community's voice; vanilla's popups are
  suppressed or replaced.
- **When it applies:** only for a **Study under a teacher** stay, or any stay longer than a
  tunable number of days. A short book visit needs no one in charge.
- **Ending:** the regency ends when the activity ends. The leader's death abroad runs normal
  succession; nothing in this spec touches it.
- **Live checks before building on it:** the diarchy panel, a month passing with it active, the
  opinion effects, and that the line of succession does not change.

## 6. Teachers and students

### 6.1 Who can teach

A character can take students when he is a rabbi (holds semicha) with enough Learning and depth.
Exact thresholds are tunable; the teacher quality value (`kehillah_depth_teacher_quality`) already
measures how well he teaches. No yeshiva is needed to teach; a yeshiva widens the circle
(6.2) and raises the cap (6.3).

### 6.2 Where students come from: the building line

The Beit Midrash line already has the tiers. Its descriptions and the yeshiva's reach text
(`kehillah_yeshiva_reach_*`) become rules:

| Building | Students come from |
|---|---|
| none | a great rabbi teaches his own household and courtiers, at home |
| Cheder | the community's children, under a tutor |
| Beit Midrash | the community's adults; several teachers |
| Yeshiva | nearby communities; the Rosh Yeshiva post opens here |
| Academy | across several lands |
| Metivta | the whole Jewish world; distant communities send their questions |

**Who leads the yeshiva's students.** A student of the yeshiva studies under its rosh yeshiva, or
under the leader if he teaches himself. Below the Yeshiva tier, the leader, the dayyan or the tutor
teaches.

### 6.3 How many, and how they show

- **The cap** on current students grows with the community's **Greatness**, and can go high
  (dozens at a Metivta). A teacher without a yeshiva has a small cap from his own Learning.
- **Talmid muvhak (principal disciple).** Only a few students, 3-5 (tunable), hold a named
  relationship in the Relations panel. These are the student "tier" Daniel suggested. They write
  she'elot most (teachers-and-she'elot 3.3), and can carry on the teacher's school
  (`kehillah_school`).
- **Everyone else** is a roll: a list on the teacher, shown as a count and a list in the Learning
  window and the yeshiva view ("34 students; 6 have semicha").
- A student on the roll can become a muvhak through events: a fine answer, years of study, a
  chavruta with the teacher's son.

### 6.4 Semicha from the teacher

Semicha is granted by the teacher when the student has stayed enough zmanim with him **and**
reached enough depth. This replaces the yeshiva's quarter count. The existing semicha events stay;
the teacher becomes their actor. A teacher who has no semicha himself cannot grant it.

### 6.5 Several teachers

This settles teachers-and-she'elot 3.2. Each teacher is someone you travelled to and stayed with.
Up to three, with one primary, as proposed there.

## 7. AI students, visibly like the player

- AI characters use the **same activity** with the student intent, weighted by:
  - the teacher's fame and the yeshiva's reach;
  - distance;
  - their own Learning and age;
  - whether they already have a teacher.
- The player sees them come and go: "Yosef ben Meir sets out from Mainz to study with you", then
  arrival and departure, as notifications (a popup only for a muvhak).
- A cap per teacher (6.3) and a global pace limit keep the number of AI activities small.
- **Replacing the background enrolment:** the quarterly tick in `kehillah_yeshiva_effects.txt`
  stops enrolling. Students come only by the activity.

## 8. The rosh yeshiva and moving between communities

- **Take the chair yourself.** A decision, available when you are eligible to teach (6.1) and your
  community has a Yeshiva or higher, makes you rosh yeshiva in place of the current one.
- **A dismissed rosh yeshiva keeps his students and muvhakim.** He stays a teacher, and can be
  invited elsewhere.
- **Invitations reuse what exists:**
  - [Stand for the Seat](2026-11-08-stand-for-the-seat.md) and the candidacy interactions
    (`kehillah_candidacy_*`);
  - [Invited candidacy](2026-11-15-invited-candidacy.md);
  - [Invitation letters](2026-11-25-invitation-letters.md);
  - the Rabbi Search (`kehillah_rabbi_search_events.txt`, which seats a dayyan).

  A community without a rosh yeshiva or rabbi invites a teacher by these paths. Since a yeshiva
  community's rosh yeshiva usually also leads it, a leadership invitation is a candidacy.
- **Before building this part:** audit those flows for the rosh-yeshiva case (an invitation to
  teach that is also a leadership candidacy). Any change to succession or titles gets a live
  playtest, per the implementation doc's crash history.

## 9. Saves

No migration:
- old saves with the retired activities or yeshiva rolls may break;
- the release notes say so.

## 10. Slices

1. **Study under a teacher, for the player.** Add the intent to the Yeshiva Visit activity, with
   the zman stay, the end-of-zman event, received tracking and semicha from the teacher. Retire
   Study at a Yeshiva.
2. **The acting parnas.** Add the diarchy type, the choice on setting out, and the live checks
   from section 5.
3. **Study a book without the copy.** Remove the copy step and add the copy event (section 4).
   Open the activity to non-Kehillah Jewish characters.
4. **Students.** Add the roll, the muvhak relation, the cap by Greatness and the catchment by
   building tier. Add courtiers studying at home.
5. **AI students by the activity.** Retire the background enrolment.
6. **The rosh yeshiva.** Add the take-the-chair decision, students kept on dismissal, and the
   invitation audit and its fixes.

Before slice 1, a Sonnet agent should run the current Yeshiva Visit and Study at a Yeshiva in
game against the study rework, and note what works and what is rough. That is a free-standing
check; it does not block writing this spec. **Dropped 2026-12-15 (section 12.8).**

## 11. Open questions for Daniel (answered 2026-12-15, see section 12)

1. The activity's name. **Keep "Yeshiva Visit".**
2. Zman length. **Two terms a year on the calendar, joined as a cohort.**
3. Teaching without semicha. **A layman teaches the Cheder; a yeshiva needs a rabbi** (12.3).
4. The muvhak count. **3-5 to start; renamed** (12.6).
5. A leader away for years. **Answered by vanilla's own power swing** (12.7).

## 12. Revision after Daniel's answers (2026-12-15)

This section supersedes the named parts of sections 3, 5, 6 and 7 where they differ.

### 12.1 The name

The activity stays the **Yeshiva Visit**. "Go Up to Learn" is dropped.

### 12.2 Terms and cohorts (replaces the zman length in section 3)

Daniel: "a zman fitting the Jewish calendar ... with 2 semesters a year ... You'd travel and join a
cohort for the semester."

**Two terms a year.** Dates use Gregorian month approximations, the way the holiday system already
places the festivals:

| Term | Hebrew months | About |
|---|---|---|
| **Winter zman** | Cheshvan to Shevat | November to February |
| *Adar kallah* | Adar | March |
| **Summer zman** | Iyar to Tammuz | May to July |
| *Elul kallah* | Elul | August to September |

**The gaps are the kallah months.** This is historical: in Babylonia the academies filled in Adar
and Elul, between the terms, with men who worked the rest of the year. A Gaon's Kallah (12.5)
falls in those months, so it never competes with a term.

**Joining a term:**
- A player plans the visit any time. He travels to arrive before the term opens, and stays to its
  end.
- Everyone who arrives for the same term is **one cohort**. The cohort gives the chavruta,
  dispute and newcomer events their cast (the existing study pool, `kehillah_study_peers_trigger`).
- Arriving after the term has opened is allowed, but the late student misses its first events.

**How long each kind of student stays:**
- **The player:** one term at a time. At its end, an event asks whether to stay for the next.
- **AI and courtier students:** several terms. A talmid usually stays two to four years before
  semicha, so the benches are never empty.
- **Semicha:** the same rule for everyone, enough terms **and** enough depth (section 6.4). The
  player gets there faster because he chooses how he studies, through the study events; AI
  students simply stay longer.

**Long stays as guests.** An AI student staying for years should not hold a travel activity that
long. He moves to the teacher's court as a **guest** (vanilla's guest system) and stays on the
roll. Only the player and short visits use the activity itself. This keeps the number of live
activities small.

### 12.3 Who teaches: history and mechanics (replaces section 6.1)

**History:**
- In medieval Ashkenaz the cheder's teacher, the **melamed**, was a hired layman. Children learned
  to read the Torah, then Mishnah, from him.
- A yeshiva was led by a recognised scholar. In 1066 Ashkenaz had no formal ordination; the
  *morenu* semicha appears there in the fourteenth century. A head was a rabbi because the
  communities recognised him.
- The mod already uses semicha as its mark of that recognition, so the rule below keeps it.

**The rule:**
- **Cheder:** a learned layman (the existing tutor role) teaches. No semicha is needed.
- **Beit Midrash and up:** a teacher who takes students for a term needs semicha.
- **A Rabbanite community with no one holding semicha** cannot run terms. Its leader invites a
  rabbi through the existing **Rabbi Search**.

**The Cheder has no visiting students.** Daniel was right: cheder pupils are the community's own
children. It is never a Yeshiva Visit destination. It improves the education of the community's
children (the tutor), as it does now.

### 12.4 Destinations by tier (replaces section 6.2)

The host community's quarter is the destination, and its tier sets what it offers:

| Tier | Book visit | Terms with a teacher | Who comes |
|---|---|---|---|
| Cheder | no | no | the community's children only |
| Beit Midrash | yes: its library | yes, if a rabbi with semicha teaches | the community and its near neighbours |
| Yeshiva | yes | yes | nearby communities |
| Academy | yes | yes | several lands |
| Metivta | yes | yes | the whole Jewish world |

**What a higher tier gives a student.** Each item shows in the planner as a reason to pick this
destination:
- **Shiur quality:** a factor in the study chance breakdown, in the same group as the teacher line
  (for example "The benches of an Academy"). Small at Beit Midrash, larger at each tier.
- **A bigger cohort:** more peers, so chavruta and dispute events are more likely.
- **Reach:** where students come from.
- **More teachers:** the yeshiva's heads of rows teach alongside the rosh yeshiva, so a student can
  find a teacher with depth in the book he wants.

The library's own books stay with the library, not the tier.

**What it gives the host:** a higher student cap, and more Greatness from his students and
alumni (the existing yeshiva fame).

**AI destination choice** weighs the same things the planner shows the player: tier, teacher
quality and books held, against distance.

### 12.5 Karaites, the Kallah and the Gaon

**Karaites (the Baalei ha-Miqra rite):**
- Karaites have no semicha and no Talmud course, so for them the Yeshiva Visit has only the
  **book** intent.
- Lay teachers are allowed at every tier.
- The building line and its catchment apply as for Rabbanites, with no Gaon at the top.

**The Kallah stays its own activity.** It is built and live-tested. It is the Gaon's assembly in
the kallah months between terms, and it draws far more guests than any term. A student studying
for a term at a Metivta is invited to its Kallah as one of "the academy's disciples" (an existing
invitation rule). The Kallah is not flipped into a visit.

**The Gaon: recognition by the Metivta.**
- **Today** the Gaonate is a decision: an Illustrious yeshiva held for ten years, a head learned in
  two tracks, a Flourishing community, and a cap of `kehillah_gaonate_max_living` (3) living
  Gaonates per faith.
- **Daniel's proposal,** which I agree with:
  - **A Metivta is required.**
  - **The head is Rabbanite.**
  - **Seats are limited by tradition:**
    - **two** for the Babylonian Talmud tradition: Minhag Ashkenaz, Minhag Sepharad and the
      base Rabbanite rite (historically Sura and Pumbedita);
    - **one** for Minhag Yerushalmi (historically the Palestinian Gaon).
- **How it happens:**
  - When a seat is open, the Metivta of that tradition with the highest fame gets an event: the
    communities write to its head as Gaon.
  - The recognition stays with the academy. Whoever heads it is the Gaon.
  - An academy that drops below Metivta loses the mark at the next yearly check.
  - Restoring a fallen Gaonate (Sura, Pumbedita) stays as the decision it is now, and takes
    priority for an open seat.
- **Why this works:** the seats bound it, so the late game cannot fill with Gaonim, and the
  Metivta becomes the visible goal of the building line.
- **Before building:** read the Exilarchate redesign (2026-12-06-exilarchate-and-geonim.md,
  section 11). Its electors are "the rabbi leaders of the two greatest yeshivot" near the seat. Check
  how the Gaon decisions feed it, and keep the electors working.

### 12.6 Principal disciples (replaces the naming in 6.3)

**The name.** *Talmid muvhak* is a real Talmudic term (Bava Metzia 33a: the teacher from whom
one learned most of his wisdom), but it is obscure to most players. Proposal:
- the relation on the teacher's side is **Disciple**; everyone else on the roll is a **Student**;
- the term *talmid muvhak* appears in the Disciple tooltip as the concept behind it.

**The student's side.** Daniel: "From a student perspective it should probably look like the same
relationship." A disciple and a student both see their teacher as **Teacher**. The difference shows
only on the teacher's side.

**Events and notifications:**
- **The teacher:**
  - with a **Disciple**: full events, including the she'elot he sends and his milestones (semicha,
    first teshuvah, a book he writes);
  - with any other **Student**: a side notification, filterable, as vanilla's message settings
    allow.
- **The student:** the same events whether he is a disciple or not. The player as a student is
  never told he is "only" on the roll.

**The count** starts at 3-5 for balancing. Whether it grows with the yeshiva tier is decided after
play.

### 12.7 The regency: what vanilla already does (adds to section 5)

Read from vanilla, 2026-12-15:

**Vanilla never starts a regency for a Kehillah leader by itself.**
- Its automatic travel regency (`diarchy.0002`, fired from the travel start on_action) checks
  `basic_eligible_for_diarchy_trigger`.
- That trigger needs `is_landed_or_landless_administrative_or_theocratic`.
- A Kehillah leader is landless and not administrative, a republic or a theocracy, so he fails it.
  A regency happens only when our script starts one.

**It ends on return.** On travel's end vanilla fires `diarchy.0112`, which dismisses a temporary
regency through `liege_dismiss_temporary_regency_interaction` when it can. Our own type needs its
own end, from the activity.

**Takeover by the power swing is slow.**
- The swing moves toward the type's balance at `DIARCHY_MONTHLY_POWER_CHANGE` = 0.25 a month.
  For `temporary_regency` that balance is 100.
- A term (about 4 months) moves it about 1 point, and two years about 6.
- Diarch Imprison unlocks at 33, about 11 years of absence; Entrench Regency at 100, about
  33 years.
- Absence alone is not a takeover risk.

**The real risks:**
- **Syphon Treasury unlocks at swing 0.** An AI regent could drain the community's treasury on his
  first day. Our own type must not have it.
- **Politicking events.** `on_entered_diarchy` fires for any diarchy type. It runs `diarchy.0101`
  at 3-9 months, the vizierate politicking cycle at 6-18 months and `vizierate.0501`. Most check
  their own diarchy types, but each needs checking for a Kehillah.

**Question 5, answered with the swing.** Give `kehillah_acting_parnas` its own power levels,
reached by staying away:

| Power | About | What happens |
|---|---|---|
| 0 | at once | he keeps the peace and hears cases (communal mandates) |
| 33 | about a year | he acts on his own authority; the council starts writing to the leader |
| 66 | about two years | an event calls the leader home; ignoring it costs Stability |

The exact timings come from our own `swing_balance` value. There is no Entrench, and no change of
title. If the leader dies abroad, normal succession runs, and the acting parnas can stand for the
seat like anyone else.

**Live checks before slice 2:**
- the diarchy panel behind "Swing the Scales of Power";
- a month passing with the regency active;
- `diarchy.0101` and the vizierate events under a Kehillah;
- opinion modifiers on appointing and dismissing;
- that the line of succession is unchanged.

### 12.8 Before the rework: no audit of the old activities

Daniel asked whether to spend tokens auditing the current Yeshiva Visit and Study at a Yeshiva.
**No.** Both are being replaced, so an audit would mostly describe code about to be deleted. This
drops the audit suggested at the end of section 10.

What slice 1 needs instead:
1. **The regency live check** (12.7), a short Sonnet probe, before slice 2 rather than slice 1.
2. **A source read of what slice 1 reuses** (no game needed):
   - the study pool and cohort triggers;
   - the received-teaching tracking;
   - the semicha events;
   - the Library's other-libraries roster;
   - how the Kallah sets up a landless venue (`province_filter = domicile_domain`).
3. **A check that a Kehillah quarter can host a travel activity** for a visitor who is not its
   leader. The Kallah and the Bet Din already host guests there, so this is likely fine. Confirm it
   in the first live test of slice 1, not before.

## 13. Second revision: one ladder, semicha by tier, vanilla regency (2026-12-15)

This section supersedes the named parts of sections 5, 10 and 12 where they differ.

### 13.1 The yeshiva today has four scales

Daniel: "It feels confusing having the building upgrade track and Yeshiva reputation and greatness
all separately."

| Scale | Where | What it does |
|---|---|---|
| **Building line** | Cheder, Beit Midrash, Yeshiva, Academy, Metivta (`kehillah_beit_midrash_01`-`05`) | The Greatness ceiling. Offices: rosh yeshiva, resh kallah, resh sidra. Tier 3 is "having a yeshiva" (`kehillah_has_yeshiva_trigger`), founded by the Found a Yeshiva decision. Tier 4 and up hold a library and host travelling scholars. |
| **Fame and its renown tiers** | `kehillah_yeshiva_fame` (0-200) on the title: Modest, Respected (40), Renowned (80), Illustrious (140) | Reach, the travelling students' quality, the visiting scholar, alumni placement. It decays each quarter, faster when Stability is low. |
| **Greatness** | the pillar | Fame adds to it (half the fame, capped). |
| **Map building** | Yeshiva / Great Yeshiva in the quarter district | Raised to Great Yeshiva at Illustrious renown. |

The Gaonate decisions read the renown tier (Illustrious for ten years), not the building.

### 13.2 Proposal: one ladder

**The building line is the only tier.**
- Renown tiers lose their names.
- Reach moves to the building: Yeshiva, nearby communities; Academy, several lands; Metivta, the
  whole Jewish world.
- The map building follows the line: Yeshiva at tier 3, Great Yeshiva at Metivta.

**Fame stays, as a number with two jobs:**
- **It gates the next tier.** An Academy needs fame X, a Metivta fame Y, on top of today's
  Greatness gate. A yeshiva climbs by drawing students, not only by paying.
- **It sets how full the benches are.** Students come in proportion to fame, within the
  tier's cap. A yeshiva whose fame decays keeps its building but empties. Buildings never
  downgrade.

**Greatness stays the community's pillar.** Fame feeds it, as now.

**Shown to the player:** the tier's name; one fame bar toward the next tier; "N of M places
filled".

**The Gaon reads the Metivta and the seats (12.5).** It no longer reads Illustrious-for-ten-years.

This removes one of the four scales (the renown tier names) and gives fame a clear role. Reach
moves to the ladder the player builds.

### 13.3 Semicha by rite and by tier

**History** (11th century; general scholarship):
- **Classical semicha** was conferred only in the Land of Israel, and lapsed in late antiquity.
  Babylonian sages were styled *Rav*, not *Rabbi*, for that reason.
- **The geonic academies, Babylonian and Palestinian,** conferred formal titles instead.
  - A Gaon named a scholar *haver* (fellow of the academy) or *alluf* (head of a row).
  - In Babylonia this was announced at the kallah.
  - These were real, public ranks.
- **Ashkenaz and Sepharad** had no formal ordination. A scholar ruled because his teacher let
  him (*heter hora'ah*, permission to decide) and the communities accepted him. The Ashkenazi
  *morenu* title came in the fourteenth century.
- **Karaites** had no ordination at all.

**Daniel's idea fits this:** the grandeur follows the yeshiva's tier.
- **Metivta (geonic academy):** a formal title.
  - The semicha event is grand, conferred by the Gaon, ideally at the Kallah.
  - The student is named *Haver* of the academy, as a visible title or rank.
- **Yeshiva and Academy:** informal.
  - The teacher gives permission to rule, in the voice Daniel suggested: "You have learned a lot
    and I trust you to make good judgments grounded in the tradition I have taught you."
  - He gets the same Rabbi trait as at a Metivta.
- **Karaites:** no semicha event. A teacher's recognition as *maskil* (a learned teacher), with no
  ordination.

**Mechanics are identical across tiers:** the same Rabbi trait and the same rights. Only the
event's grandeur and the *Haver* title differ.

### 13.4 Destinations, again (replaces the table in 12.4)

| Tier | Study a book | A term with a teacher |
|---|---|---|
| Cheder | no | no |
| Beit Midrash | yes | **no** |
| Yeshiva, Academy, Metivta | yes | yes |

A term needs a real yeshiva (tier 3 and up).

### 13.5 AI students simulate the activity

Daniel: "AI should probably actually be guests that simulate the activity."

- **An AI student** moves to the teacher's court as a **guest** and joins the roll.
- His terms tick on the yeshiva's quarterly pulse, which already runs enrolment and graduation.
- He never holds a travel activity.
- **The player sees him** in the cohort events and in the Disciple and Student lists, as now.

This keeps most of the living yeshiva's code (`kehillah_yeshiva_effects.txt`). Only the way
students get there changes, from a background enrolment to a guest arriving. So section 7's
"retire the background enrolment" becomes **"rebuild the background enrolment as guests"**.

### 13.6 The regency: vanilla's, switched on (replaces 12.7's proposal)

Daniel: "Let's just enable powersharing to happen for kehillah leaders too so that someone steps in
while they're away ... I don't know if we need our own custom events for the regent abusing
power."

**The plan:**
- A travel-start on_action for Kehillah leaders does what vanilla's `diarchy.0002` does for landed
  rulers: `try_start_diarchy = temporary_regency`.
- Vanilla's `diarchy.0112` already ends it on return.
- This covers every journey, not only the Yeshiva Visit, which is what Daniel asked for.
- **No custom diarchy type and no abuse events.** This drops 5's `kehillah_acting_parnas` and
  12.7's power table.
- **Why our own on_action:** vanilla's `basic_eligible_for_diarchy_trigger` is not overridden, so
  vanilla files stay untouched.

**What a travelling leader is locked out of today:**
- convening the Bet Din (`NOT = { exists = involved_activity }`);
- vanilla's one-activity-at-a-time rule.

Nothing else in the mod's decisions checks travel. The regency adds no lockout; the leader can
still dismiss the regent.

**The small slice that remains** (it was slice 2):
1. Add the on_action.
2. Live-check it: the regency starts on a real journey and ends on return; the diarchy panel; a
   month of play; whether `diarchy.0101` and the vizierate politicking events fire for a Kehillah.
3. Accept or block **Syphon Treasury**. It unlocks at swing 0, so an AI regent can use it at once.
   That is vanilla's flavour, and it is the one item to decide after the live check.

### 13.7 The visitor check (drops 12.8 item 3)

12.8 asked to check that a quarter can host a visitor who is not its leader. **The Yeshiva Visit
already does this:** the visitor owns the activity, and its location is the other community. Since
AI students no longer use the activity (13.5), no AI-hosted activity is needed either. That
avoids the landed stand-in workaround the Kallah and the Bet Din need for AI hosts. No separate
check.

### 13.8 The Kallah's record

- **Built** 2026-12-06.
- **Live-tested by an agent on the 867 bookmark** (playing Amram Gaon of Sura): 20 came, all four
  phases ran, fame +15 at the close, and four bugs were fixed (section 5 of the Kallah spec).
- **Not live-tested:**
  - AI-hosted Kallot: one five-month watch saw an attempt but no handoff;
  - the shared study pool (2026-12-07).
- **Daniel has not reviewed it in play.** Before the Gaon rework leans on it, it needs Daniel's
  playthrough: play a Gaon and hold one.

### 13.9 Slices, revised (replaces section 10)

1. **One ladder** (13.2): fame gates tiers, reach by building, renown names retired, the Gaonate
   reads the Metivta.
2. **The Yeshiva Visit term for the player** (12.2): cohorts, the term calendar, semicha by tier
   (13.3), Study at a Yeshiva retired.
3. **The regency** (13.6).
4. **Book visits** without the copy, plus the copy event (section 4); open to non-Kehillah Jews.
5. **Disciples and students** (12.6), with AI students as guests (13.5).
6. **The Gaon by seats** (12.5), after Daniel reviews the Kallah (13.8).
7. **The rosh yeshiva** (section 8).
