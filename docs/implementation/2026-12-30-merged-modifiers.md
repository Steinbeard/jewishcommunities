# Merged modifiers: communal taxes and study

**Status:** built 2026-12-30 at Daniel's request. Source tests pass; not yet seen in the game. Needs a restart.
xTiger's one new report, `show_base_value`, is false: the 1.21 `_modifiers.info` documents it and xTiger is built for 1.20.

Daniel: "There might be too many modifiers now but not impactful ones." A leader carried one or two lines for each
workplace, and a line for each reading of each book he had studied. The rewards for writing a book come next and are
not part of this.

## How

A static modifier can take a `scale` (vanilla `common/modifiers/_modifiers.info`): its numbers are multiplied by a
script value, read once, when the modifier is given. So the modifier is taken off and given again at each refresh.
One scale multiplies every line of its modifier.

## Communal taxes

- `kehillah_communal_taxes_modifier`, scaled by `kehillah_communal_taxes_value`: every workplace by name, less the gold
  officers' court positions already pay (those stay under the officers' names). The total is unchanged, without the
  rounding to 0.01.
- It replaces about 3,000 modifiers, one for each possible amount.
- Generator: `scripts/kehillah_employment.py`.

## Study

| Modifier | For each step toward mastery |
|---|---|
| Deep Study: Learning | +1 Learning (Peshat, Remez, Iyyun, Philosophy) |
| Deep Study: Stewardship | +1 Stewardship (Pesak, Tradition) |
| Deep Study: Diplomacy | +1 Diplomacy (Aggadah, Devotion) |
| Deep Study: Piety | +5% monthly Piety (Midrash) |
| Deep Study: Hidden Things | +1 Intrigue, +10% stress loss (Sod, Mysticism) |
| Habits of Study | +3% experience in every lifestyle, for each of the lower levels |

- Skill, Piety and stress totals are as before ("E2 revised" in [the study rework](../spec/2026-12-14-study-rework.md)).
- **Changed:** experience was +5% per level in the reading's own skill. It is now +3% in every lifestyle (`XP_STEP`), so
  that one modifier can carry it. A reader of one kind of book gains less, a broad reader more. This supersedes the
  experience part of "E2 revised". The number is a first draft.
- The book cards and the track tooltips say the new numbers.
- Generator: `scripts/kehillah_reading_rewards.py` (`BOONS`), run by `kehillah_library_catalog.py`.

## Older saves

- The old modifiers stay defined, because older saves hold them. Nothing grants them.
- Taxes: they come off each leader once, at the next refresh (`kehillah_employment_clear_legacy_income_effect`).
- Study: they come off everyone once, at the next yearly update (`kehillah_track_reward_merge_save_effect`). Until then, a
  reader who finishes a level holds both the old and the new.
- The per-book study modifiers have a second use: the study result shows what the level gave by reading them.

## What to look at

1. A leader's modifiers: one Communal Taxes line, and at most six for study.
2. Hover Communal Taxes. **Does it name the workplaces?** The vanilla note says a value's top-level descriptions are
   shown; no vanilla modifier was found that lists several. If only the total shows, the names go into the linked hover.
3. The same for Deep Study: Learning, with the books by name.
4. The monthly income before and after appointing someone to an empty post: the line follows.
5. Finish a level of study: the result names the level's reward, and the merged modifier has grown.
6. In an older save, the old lines are gone after a month (taxes) and a year (study).
