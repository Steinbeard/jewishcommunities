# Teachers and students: naming, one teacher, in-person only

**Status:** 2026-12-13. Parts 1–3 are built (source only, not live-tested). Part 4 is a review
note, not yet approved for building. They amend
[the mastery-depth spec](../spec/2026-12-12-mastery-depth-and-lineages.md), section 5.

## 1. Rename: Teacher and Student (done)

Daniel: "Is the name rebbe anachronistic especially for non Ashkenazi contexts?" It is. *Rebbe*
is the Yiddish form: Ashkenazi, post-medieval, and today mostly suggests a Hasidic leader.
Medieval students wrote *rabbi* or *mori ve-rabbi* ("my teacher and my master"); Sephardi and
Babylonian sources use *rav* or *mori*. "Master" is ruled out, because it clashes with the
Master depth level and with "masters of a book".

What changed:
- Every player-facing "rebbe" and "talmid" now reads **Teacher** and **Student**: the relation
  names, the interactions ("Ask to Become His Student", "Leave Your Teacher"), the chance lines,
  the reading and pip hovers, and the card.
- Kept as they were:
  - *Talmid Hakham* (a title);
  - the yeshiva event "One of the Talmidim" (flavour);
  - the internal ids (`kehillah_rebbe`, `kehillah_talmid`, `kehillah_ask_to_become_talmid_interaction`),
    so saves keep their relations.
- The card's teacher and master rows show full names. Two teachers both named "Isaac" looked
  like a bug.

Isaac ben Judah (`9000101`) has no father in his history, so the game cannot build his
patronym and he shows as plain "Isaac". Giving him a father Judah in
`history/characters/mainz_1066.txt` would fix that. That file is outside this work.

## 2. One teacher at a time (built 2026-12-13)

Daniel: "I feel like it would be better gameplay instead of going around collecting 1 million
teachers and stacking bonuses."

**What happens today.** Teachers already don't stack within a course. A course has one teacher
line: the teacher you study under there, or else the best one present. "What a former teacher
taught you" is a single value per text and reading: the deepest received, not a sum. What
multiplies is the relation list itself: several live teachers, each a source of received
traditions in different readings.

**The proposal.**
- You have one current teacher. Taking a new one, whether at a yeshiva or by asking, ends the
  old bond.
- He becomes a *former* teacher. What he taught you stays as received traditions, so history is
  kept and nothing is lost.

**Drawbacks.**
- A Talmud specialist and a Torah specialist can't both be "current". Moving between them means
  travel and a new bond: a cost, but a historically fair one.
- Yeshiva enrolment assigns the head as teacher. That has to replace your current teacher, or be
  refused while one is alive and you are with him; this needs a rule.
- The 1066 seed gives Rashi two teachers. Under this rule one is current and the other former,
  which suits a man who has gone home to Troyes anyway.
- The relation needs a "former teacher" record, for the card and for schools (section 5, point
  6). A variable on the student is enough.

## 3. In person only (built 2026-12-13, option B)

Daniel: "getting a teacher through a yeshiva visit would be better than also having the remote
interaction option."

- **Option A:** remove "Ask to Become His Student". Teachers come only from enrolling at a
  yeshiva or from a Yeshiva Visit.
- **Option B:** keep the interaction, but valid only in person: at his court, or on a Yeshiva
  Visit to him.

**Recommended: B.** It keeps a clear button for a player standing in front of a scholar who
isn't a yeshiva head, and still forces the journey. AI scholars rarely travel, so AI bonds would
come almost entirely from yeshivot either way.

### What was built (parts 2 and 3)

- **One effect binds a teacher:** `kehillah_depth_bind_teacher_effect` in
  `common/scripted_effects/kehillah_reading_depth_effects.txt`. Every other current teacher
  becomes a former teacher: `kehillah_depth_retire_teacher_effect` puts him on the student's
  `kehillah_former_teachers` list and ends the relation. Received traditions are untouched.
- **Three callers:**
  - the interaction;
  - yeshiva enrolment: **enrolling replaces your teacher** with the head, since you went there to
    study under him;
  - the Rhineland seed: Isaac ha-Levi is Rashi's teacher, and Isaac ben Judah a former one.
- **The interaction** shows "Your current teacher becomes a former teacher" and the old teacher's
  opinion penalty, the same one as Leave Your Teacher.
- **Leave Your Teacher** now also records him as a former teacher.
- **Old saves:** saves from before the rule may hold several teachers.
  `kehillah_depth_keep_one_teacher_effect` keeps the one who teaches here, or else the most
  learned. It runs at the start of every step of depth, and can be run from the console.
- **In person:** `kehillah_depth_talmid_in_person_trigger` (scripted triggers) is the
  interaction's validity check. It holds when the two share a court, when the student is enrolled
  at or visiting the teacher's yeshiva or library, or when they stand in the same province (a
  Yeshiva Visit or a journey).
- **Not changed:** the yeshiva's yearly "a student whose teacher died or left takes the current
  head". It already applies only to a student with no teacher.
- **Not shown yet:** former teachers have no row on the book card. What they taught shows in each
  reading's hover ("Received from a teacher").

## 4. Students as standing (later)

Daniel: "teachers having many students makes sense though, and we could eventually use # of
students as a boost to greatness and prestige."

A teacher keeps any number of students. Possible rewards:
- prestige per living student, with diminishing returns;
- Greatness for a community whose leader or rabbi teaches many;
- counting only students who have taken at least one step of depth under him, so a crowd of
  idle names can't be farmed.
