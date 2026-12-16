# Study agents: the chavruta and the teacher as scheme agent slots

**Status:** implemented 2026-12-16, source-verified and xTiger-clean, not yet live-tested.
Builds on the study scheme (`common/schemes/scheme_types/kehillah_study_torah_scheme.txt`), the
chavruta partnership (2026-12-15, `kehillah_chavruta_effects.txt`) and the reading system's
teacher lines (`scripts/kehillah_reading_depth.py`). Supersedes the 2026-12-15 chavruta offer at
the start of a course, and the "rebbe is here" rule for player readers.

Daniel, 2026-12-16: "Let's change chavruta and teacher to be agent slots in the study scheme! …
when studying on your own, your chavruta assignment is free via the UI and your eligible pool
would be your court, versus while on a yeshiva activity it's assigned and from your teacher and
fellow students."

## 1. The two slots

`common/schemes/agent_types/kehillah_study_agent_types.txt`. The scheme adds both slots once
(`kehillah_study_add_agent_slots_effect`, from `on_start`, and from `on_monthly` so a course begun
before this change gains them). The scheme window shows each agent's contribution line by line,
vanilla's agent aptitude display, which is how Daniel asked aptitude to be shown.

| Slot | Contributes | From | Who may fill it |
|---|---|---|---|
| Chavruta (`kehillah_agent_chavruta`) | success chance (the mastery roll) | his aptitude in the discipline being read (the old CHAVRUSA factor's value), +5 if your friend | a Jew of your court, or one where you are (`kehillah_chavruta_can_partner_trigger`) |
| Teacher (`kehillah_agent_teacher`) | speed | Learning × 0.75 (cap 25), diligent / patient / humble, +5 if he is your rebbe; lazy / impatient / arrogant cost | `kehillah_study_teacher_eligible_trigger`: a rosh yeshiva; a rav heading a community's house of study; a rabbi holding a temple holding; a Karaite with Learning 14+ |

The teacher's other gift, the readings he can teach, stays in the mastery roll: the reading
system's teacher line now reads the slot.

## 2. Syncing the slots to the rest of the mod

`kehillah_study_sync_agents_effect` (monthly, and at the end of every book) copies the slots to the
variables the rest of the mod already reads:

- the chavruta slot → `kehillah_chavruta_partner` (bound with `kehillah_chavruta_bind_effect`, so
  courses together, friendship and opinion work as before) and `kehillah_study_chavrusa`;
  an empty slot ends the partnership;
- the teacher slot → `kehillah_study_teacher_agent`.

`kehillah_depth_rebbe_is_here_trigger`: a player's rebbe teaches him when he sits in the teacher
slot. An AI reader's rebbe still counts when near (`kehillah_depth_rebbe_nearby_trigger`, the old
rule). In the generated teacher lines, the court's rosh yeshiva and the enrolled or visited
yeshiva's roshim teach only AI readers; for a player the slotted teacher is the source. The kallah
master and a visiting sage are unchanged.

The course no longer opens with the chavruta offer event (`kehillah_study_course.0050`); at home
the chavruta is picked in the scheme window.

## 3. On a Yeshiva Visit

See section 4 (added with the visit change).

## Live-test checklist

1. Start a course from Learn Torah: the scheme window shows Chavruta and Teacher slots, each
   with its contribution breakdown; the chavruta pool is your court.
2. Put a courtier rabbi with a temple holding, or your rosh yeshiva, in the Teacher slot: phase
   length falls; a plain courtier is refused.
3. After a month, a slotted chavruta shows as your partner (the course-done count rises at the end
   of the book; friendship after enough books).
4. An old save with a course running gains both slots within a month.
5. `error.log` stays clean of `kehillah_study_agent` lines after opening the scheme window.
