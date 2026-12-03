**Status:** built 2026-12-03 at Daniel's request ("2 is a good point … do a rework"); source-checked, xTiger
and live check UNRUN. Amends [V29](v29-yeshiva.md) sections 10.1 (who enrols) and 10.3 (graduation), and the
[2026-11-22 rework](2026-11-22-yeshiva-rework.md). Leaves the player-student path (V29 10.1, the 2026-11-16
mastery route) unchanged.

# Who studies, and what semicha asks

## 1. Why

Before this change:

- **Every learned man enrolled.** The quarterly tick enrolled every unordained rabbinic man at court aged 16+ with
  Learning above 8. There was no age cap and no marriage check, and he could hold a post or a business.
- **Every student was ordained.** The yearly ordination asked for two years and Learning 8, the same floor as
  enrolment. So every student received semicha two years later, and a yeshiva town's merchants and bankers became
  Rabbis.
- **Students fell off the household register.** `kehillah_householder_trigger` excluded every enrolled man, though
  its comment meant only students from away. Married local men left the register for two years.
- **The player chose nothing.** V29 10.1 promised that a player could withdraw a student. That was never built
  for courtiers.

## 2. The rules now

| | Before | Now |
|---|---|---|
| Enrols on his own | any unordained man 16+, Learning > 8 | a **bachur**: unmarried, 16–25, Learning > 8, no post, office or council seat, not raised to head a household, not kept home |
| Enrols when sent | — | anyone else who could study, through **Send to the Yeshiva**, once he holds no post or seat |
| Leaves early | only the player himself | **Keep Him Home**: his study is kept, and he is not enrolled again on his own |
| Semicha (AI student) | 2 years, Learning 8 | 2 years, **Learning 13** (the student's +1 counts), and **30 depth** in at least one track |
| Not ready after 4 years | (could not happen) | goes home a **Lamdan**, a learned layman |
| On the household register | no student | every student except a visitor from away |

- **The Lamdan:**
  - he gets no Rabbi trait;
  - his banked study XP stays, so a Bet Din (Seek Semicha) may still ordain him;
  - he wears a lifelong modifier (+1 Learning, +5% piety);
  - he records the yeshiva as his alma mater;
  - he cannot enrol again;
  - a visiting student who finishes as a Lamdan stays at court as an ordinary courtier, who may now head a
    household;
  - a player leader gets one quiet feed message per year, "Home from the Yeshiva".
- **Player students:** unchanged. They are still ordained through their mastery path, and they keep the old yearly
  rule as a fallback.
- **Old saves:** a student who is already enrolled finishes under the new semicha rule. Nobody is removed from the
  benches.

## 3. Tuning (all in `kehillah_yeshiva_values.txt`)

| Value | Number | Note |
|---|---|---|
| `kehillah_yeshiva_auto_enrol_max_age` | 25 | the householder trigger's age line |
| `kehillah_yeshiva_semicha_learning` | 13 | **a guess.** Travelling students arrive with Learning 9–12 plus an education trait, so most of them pass. Local men at 9–12 mostly become Lamdanim. |
| `kehillah_yeshiva_semicha_depth` | 30 | journeyman. A master head teaches 8 a quarter in the focus, a journeyman head 5 and a shallow head 3, so a shallow head's students need about 10 quarters. |
| `kehillah_yeshiva_max_quarters` | 16 | four years |

**Balance risk:** fewer ordinations mean fewer alumni and fewer Dayyanim. Watch empty seats and alumni counts in
the next soak.

## 4. Code

- **Triggers** (`kehillah_yeshiva_triggers.txt`):
  - `kehillah_yeshiva_auto_enrol_trigger`
  - `kehillah_yeshiva_semicha_depth_trigger`
  - `kehillah_yeshiva_semicha_ready_trigger`
  - `kehillah_yeshiva_can_be_sent_trigger`
  - `kehillah_yeshiva_enrollable_trigger` now excludes a Lamdan.
- **Household trigger:** `kehillah_householder_trigger` now excludes only `kehillah_visiting_student`.
- **Effects** (`kehillah_yeshiva_effects.txt`):
  - the tick's enrolment step;
  - the graduation's graduands and the new Lamdan pass;
  - `kehillah_yeshiva_lamdan_effect`, `kehillah_yeshiva_send_effect` and `kehillah_yeshiva_keep_home_effect`.
- **Interactions:** `common/character_interactions/kehillah_yeshiva_interactions.txt`. Both are player-only, on
  courtiers of the player's own court.
- **Localization:** `localization/english/kehillah_yeshiva_enrolment_l_english.yml`.
- **Debug probes:**
  - `kehillah_yeshiva_debug.11` reports who studies (read-only);
  - `kehillah_yeshiva_debug.12` sets up the screenshots. It adds a married scholar to send and a slow student at
    the end of his years, then holds the ordination.
- **Source test:** `scripts/test_kehillah_yeshiva_enrolment.py`.

## 5. Live checklist

1. In Worms 1066, fire `event kehillah_yeshiva_debug.11`. In `debug.log`, a married man with Learning 9+ reads
   "could be sent", not ENROLLED.
2. Fire `event kehillah_yeshiva_debug.12`. The feed shows "Home from the Yeshiva", and the slow student wears the
   Lamdan modifier.
3. Right-click the married scholar. **Send to the Yeshiva** shows, with its tooltip, and enrols him. He still reads
   as a householder in `.11`.
4. Right-click a student. **Keep Him Home** removes him, and the next tick does not enrol him again.
5. `error.log` shows no new `kehillah_yeshiva` lines.
