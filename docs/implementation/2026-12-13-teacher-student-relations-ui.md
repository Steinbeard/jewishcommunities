# Teacher, Students and Chavruta on the Relationships tab; fellow students

**Status:** built 2026-12-13 (Daniel: "Could you implement a reasonable UI display here? And whatever
else you think we should add"). Source-checked and xTiger-clean, **not yet live-tested**: see
[the test checklist](../testing/2026-12-13-teacher-student-relations-test-checklist.md). This
builds on [Teachers and students](../iteration/2026-12-13-teachers-and-students.md) (one teacher at a
time, in person only) and the relations of [the mastery-depth spec](../spec/2026-12-12-mastery-depth-and-lineages.md)
section 5. It does not change how teachers are gained or what they do for study.

## Why it looks like this

Vanilla has more relations than the Relationships tab shows. The tab is three rows of about seven
portrait slots. When All Under Heaven added the elder and disciple, it did not add rows: the
**Elder** takes a slot in the first row and **Lovers** drop from 5 to 4, and **Disciples** take
three slots in the second row and **Friends** drop from 7 to 4. A fourth row does not fit in the
window. This mod's teacher relations are the same kind of bond, so they use the same pattern.

We do not reuse vanilla's `elder` and `disciple`. They carry merit, movement membership, family
accomplishments and their own events and notifications.

## What was built

### Relationships tab (`gui/window_character.gui`)

The mod already overrides this file. Every addition is marked "Jewish Communities mod (2026-12-13)".

| Row | Shown when | Takes room from |
| --- | --- | --- |
| 1 | **Teacher**: one portrait (`kehillah_rebbe`) | Lovers: 5 → 4. With a diarchy or an elder as well: 3 |
| 2 | **Students**: three portraits and "+N" (`kehillah_talmid`); the header shows the count | Friends: 7 → 4. With vanilla disciples as well: 1 |
| 3 | **Chavruta**: one portrait (`kehillah_chavruta`) | Rivals: 7 → 6 |

- More than three students: the expand button opens a full scrolling list, like Disciples.
- Vanilla's visibility conditions for the Lovers and Friends variants were widened to count the new
  slots. With none of the new relations, the tab is exactly vanilla.
- **Not done:** portrait relation icons, like vanilla's blood brother and disciple. Those are a
  fixed list in `gui/shared/portraits.gui`, which the mod does not override. They are not worth a
  fork of that file.

### Fellow students (`kehillah_fellow_talmid`)

This is vanilla's `fellow_disciple`, for this mod.

- **What it is:** a hidden, two-way relation. When a student binds to a teacher, he becomes a fellow
  student of the teacher's other current students.
- **Where it's set:** `on_set_relation_kehillah_talmid` and `on_set_relation_kehillah_rebbe`, in
  `common/on_action/kehillah_teacher_relation_on_actions.txt`.
- **Departure from vanilla:** vanilla drops `fellow_disciple` when the disciple leaves. Here the bond
  is **kept for life**, because the two did study together. A new student of the same teacher is
  linked only to those studying under him now.
- **Old saves:** saves from before this have no links. The first yearly pulse links every teacher's
  students once (`kehillah_teacher_fellows_backfill`, global variable
  `kehillah_teacher_fellows_backfilled`).

### When a teacher dies (`kehillah_teacher.0001`, "Our Teacher Is Gone")

This is modelled on vanilla's `tgp_china_career.0030`, where a disciple whose elder died may follow a
senior fellow disciple.

- **The record:** `on_death_relation_kehillah_talmid` puts the dead teacher on each student's
  `kehillah_former_teachers` list. Until now a dead teacher simply vanished, so he was missing from
  that list. Only a teacher the student had left was recorded there.
- **Who gets the event:** a player student, three days after the death.
- **Option A, study on with the fellow:** the event names the most learned fellow student who also
  studied under the dead teacher. He must be more learned than you and able to take a student
  (`kehillah_depth_can_take_talmid_trigger`). The option binds him as your teacher through
  `kehillah_depth_bind_teacher_effect`.
  - It obeys the in-person rule (part 3 of the teachers note). If he is not with you, the option is
    shown but cannot be picked, with the reason.
- **Option B, "His words will stay with me":** minor piety.
- **AI students get no event.** An AI student at a yeshiva already takes the new head as teacher at
  the yearly tick. This matches vanilla, whose event is player-only.

## Not done, and why

- **Teacher-death toasts:** vanilla fires `msg_set_relation_<relation>` by name, so a message type
  with that name would give a toast whenever a teacher or student is gained. It was left out:
  - the binding usually runs in a `hidden_effect` during yeshiva enrolment, which already reports its
    newcomers;
  - a second toast for the same moment would be noise.
- **Prestige or Greatness per student:** that is part 4 of the teachers note, still a review item. A
  relation `modifier` would add one modifier line per student to the teacher's modifier list, so it
  needs a scaled character modifier instead.
- **Former teachers on the tab:** there is no vanilla slot pattern for a list of former teachers. The
  book card is the place for them (mastery-depth spec, section 8).

## Files

- `common/scripted_relations/kehillah_yeshiva_relations.txt`: `kehillah_fellow_talmid`
- `common/on_action/kehillah_teacher_relation_on_actions.txt`: set, death and backfill hooks
- `common/scripted_effects/kehillah_teacher_relation_effects.txt`
- `common/script_values/kehillah_teacher_relation_values.txt`: counts for the probes
- `events/kehillah_teacher_events.txt`: `.0001`
- `events/kehillah_teacher_debug_events.txt`: `kehillah_teacher_debug.1` (report),
  `.2` (re-run the backfill), `.3` (preview `.0001` with your living teacher)
- `localization/english/kehillah_teacher_relations_l_english.yml`
- `gui/window_character.gui`: the three rows and the expanded students list

## Open risks for the live test

- `CharacterWindow.ToggleExpandedRelation( 'kehillah_students' )` uses a key vanilla never uses. If
  the engine keeps only known keys, the expand button does nothing. The "+N" count still shows.
- On a death, this assumes root is the dead character and `scope:target` the survivor, as vanilla's
  `on_death_relation_friend` reads. If it is the other way round, `.0001` never fires (the trigger
  needs a living root). `kehillah_teacher_debug.1` then shows no former teacher after the death.
