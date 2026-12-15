**Status:** PROPOSAL, 2026-12-15. Nothing here is built. Written at Daniel's request ("Write the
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
check; it does not block writing this spec.

## 11. Open questions for Daniel

1. **The activity's name.** "Go Up to Learn" (*la'alot*), or keep "Yeshiva Visit"?
2. **Zman length.** 5-6 months, or tie it to the calendar (Tishrei to Nisan, Nisan to Elul)?
3. **Who may teach without semicha.** May a learned layman take students for Torah reading (the
   Cheder tier) without semicha, while semicha is needed to teach Talmud and to ordain?
4. **The muvhak count.** Is 3-5 right, and should it grow with the yeshiva tier?
5. **A leader studying abroad for years.** Should a regency that runs long enough make the
   community restless (Stability falling), or call him home with an event?
