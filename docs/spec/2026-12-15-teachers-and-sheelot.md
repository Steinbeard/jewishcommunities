**Status:** PROPOSAL, 2026-12-15. Nothing here is built except section 7. Raised by Daniel
while reviewing the study rework. It amends two specs and supersedes their named parts once
approved:
- [she'elot](2026-11-22-sheelot.md), sections 3, 10 and 14: who writes, and the passage letter;
- [mastery depth and lineages](2026-12-12-mastery-depth-and-lineages.md), section 5, with
  [teachers and students](../iteration/2026-12-13-teachers-and-students.md): one teacher at a time.

Related: [the kallah](2026-12-06-the-kallah.md), the
[yeshiva rework](2026-11-22-yeshiva-rework.md) (alumni), and the
[teacher and student relations](../implementation/2026-12-13-teacher-student-relations-ui.md) as built.

**2026-12-15 addendum:** [Learning journeys](2026-12-15-learning-journeys.md) supplies the teachers
and students this note assumes. Students travel to a teacher by one activity, and its section 6.5
settles section 3.2 here (a teacher is someone you stayed with).

# Teachers and she'elot

## 1. Daniel's idea (2026-12-15)

> "One thing I've been mulling over is we could connect the she'elah system to the teacher
> relationship. So you can send she'elot to your teacher (or teachers if we open it back up to
> allow multiple) and having a successful yeshiva gives you students who send you sheelot. That
> would nicely ground the system in interpersonal relationships."

> "For Bavel sheelot from Kairouan I think that could still make sense? People traveled back
> and forth for kallahs right?"

Two problems prompted it:
- The opening event of a Talmud course offered "a she'elah to a qualified community leader".
  That is the Bet Din's case letter, which has nothing to do with not following a sugya. It is
  fixed; see section 7.
- Who writes to whom is decided today by Greatness, distance and rite. No person is behind it.

## 2. What exists

- **Teacher and student.** Built 2026-12-12/13 as the relations `kehillah_rebbe` (student to
  teacher), `kehillah_talmid` (teacher to student) and `kehillah_fellow_talmid`. They are kept
  for life.
  - Former teachers are listed in `kehillah_former_teachers`.
  - A student has one teacher at a time: a new teacher makes the old one a former teacher.
  - You take a teacher with "Ask to Become His Talmid" (in person only), and a yeshiva makes
    the relation on its own.
- **The passage letter.** It is a mode of the "Send a She'elah" interaction
  (`kehillah_send_sheelah_interaction`, option `kehillah_sheelah_study`; she'elot section 10).
  - Any ordained rabbi of your faith can receive it, whether or not he taught you. It costs a
    small gold gift.
  - The reply (`kehillah_sheelah.0011` to the rabbi, `.0012` back) explains briefly, explains in
    full, or declines.
- **The case letter.** Leader to leader, from the asking community's own docket.
  - The AI picks a posek by Greatness band, distance, rite, an existing tie, semicha, a Scholarly
    leadership style, and whether the community has a yeshiva.
  - A yeshiva weight already exists, from the yeshiva rework: the asker's rabbi studied at the
    candidate's yeshiva.
- **The kallah.** Its third phase, "The Questions of the Exile", reads the letters of the
  communities in reach and answers them.
  - It is deliberately separate from the she'elah records (kallah spec, line 114).
  - This is where the Geonim's institutional answers come from.

## 3. Proposal

### 3.1 Asking your teacher about a passage

- **Who receives it.** The passage letter goes to your teacher, or to a former teacher who is
  still alive. No gift.
- **How good the answer is.** It depends on:
  - whether the teacher has mastered the book you are reading (a full answer becomes likely);
  - his opinion of you;
  - his depth in the reading you are studying.

  These are shown as a chance in the option tooltip, not as prose.
- **Reward to the student.** The reply already gives the course an insight. A full answer from a
  teacher also moves the student a little toward the teacher's strongest reading. This reuses
  "what he teaches stays", from section 5 of the depth spec.
- **Without a teacher.** A reader with no living teacher can still write to a rabbi of his faith,
  as today, with the gift.

  Alternative for Daniel: drop this, so a reader without a teacher has to find one. That is
  stricter, and it makes "Ask to Become His Talmid" matter more.
- **Reworded hint.** The opening event's hint now speaks of writing to "a rabbi of your faith".
  If 3.1 is built, it should name your teacher when you have one.

### 3.2 More than one teacher

Reopen several teachers. Studying under more than one master was normal.

- **The primary teacher** is the one you asked last, or the one you chose. He gives the course
  its rebbe line, as today.
- **Other living teachers** can each be written to, and each still counts for "what he teaches
  stays".
- **A cap of three** living teachers keeps the Relationships tab readable.

This changes the 2026-12-13 decision ("one teacher at a time"), so it needs Daniel's yes.

### 3.3 Students write to you

- **Who writes.** A teacher's former students, once they lead or serve as rabbi of another
  community, write to him first. Their cases and passages count before the Greatness weighting.
  - The candidate list in she'elot section 3 gains a large weight for "the asker, or his
    community's rabbi, is your talmid".
  - The existing weight for "studied at your yeshiva" stays, below it.
- **The yeshiva's payoff.** A yeshiva that trains many students now pays back decades later as a
  network of letters. Each letter names the student, with a portrait.
- **Students still with you** (courtiers, yeshiva students) send passage letters to the player
  teacher. This is a new, small event: the student, the book, and the passage.
  - The answer options mirror `kehillah_sheelah.0011`: answer briefly, answer at length (needs
    mastery of the book), or decline.
  - Rewards: the student's opinion and progress, and Learning experience for the teacher.
  - Pace: at most one such letter a year reaches the player as an event. Further ones become a
    notification, as in she'elot section 14.
- **The tie.** A student who writes to his teacher's community leans his own community toward
  following its rulings. The tie in she'elot section 5 already models this.

### 3.4 Distant questions: the kallah stays

The kallah is the channel for communities with no personal tie. Kairouan wrote to Pumbedita;
Sherira Gaon's epistle of 987 answers a question from Kairouan.
- Letters went with merchants and were read at the Adar kallah. Some students did travel for the
  kallah months.
- Proposal: "Bring Our Question" at a kallah may also start a tie when the answer is good, as a
  case letter does. The questions phase stays a separate event; only its outcome joins the
  she'elah records.

## 4. AI and pace

- **AI to AI.** AI teachers and students run on the abstract path of she'elot section 13 (the
  soak counters), weighted by the new talmid term.
- **The player.**
  - At most one letter a year from his students reaches him as an event, and one case letter as
    today; the rest are notifications.
  - Passage letters to the player's teacher are his own decision; there is no AI pulse.

## 5. Slices

1. **Passage letter to your teacher:** 3.1, without a second teacher.
2. **Students write to you:** the talmid weight on case letters (3.3, first two points), the
   passage event from a student, and its notification.
3. **Several teachers** (3.2), if Daniel approves.
4. **Kallah answers start a tie** (3.4).

Each slice gets debug events in the `kehillah_sheelah_debug` namespace, and a live test.

## 6. Open questions for Daniel

1. Should a reader with no living teacher still write to any rabbi, with a gift (3.1)?
2. Several teachers, with a cap of three and a primary one (3.2)?
3. Should a student's passage letter to the player use its own popup each year, or share the
   one-a-year limit with case letters?
4. Should the kallah's answers start ties (3.4)?

## 7. Built with this note (2026-12-15)

- **The hint** (`kehillah_reading_sheelah_hint`). It no longer offers a she'elah to a community
  leader. It says you can write to a rabbi of your faith about a passage, which is the existing
  passage letter. It now shows for any reader of a Talmud text who has no guide to the reading,
  not only a leader, since the passage letter is open to every reader.

## 8. Daniel's direction (2026-12-16)

> "I think maybe you should just be able to send sheelot to your teachers and maybe the head of
> your rite and the mainline rite of your faith"

This answers open question 1 (section 6) for the passage letter: **no**, a reader no longer writes
to any rabbi of his faith. He writes to:
- his teacher, or a living former teacher;
- the head of his own rite;
- the head of his faith's main rite, when that is a different person.

**Built 2026-12-16** (see the learning-journeys implementation note, "Ready-to-build batch", part 1), with 3.3's talmid weight and student letters. What it needed:
- the passage letter's recipient gate (`kehillah_study_help_teacher_trigger`) narrowed to those
  three;
- a rite head to point at. Another session is building rite heads (`kehillah_rite_head_*`, not
  yet committed on 2026-12-16), so this waits for that;
- the gold gift dropped for a teacher, and kept for a rite head.

The case letter (leader to leader, about a community's dispute) is not covered by Daniel's note,
and stays as it is until he says otherwise.
