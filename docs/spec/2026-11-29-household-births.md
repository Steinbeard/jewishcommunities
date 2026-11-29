**Status:** PROTOTYPE SOURCE BUILT, 2026-11-29, Daniel's request ("add our own modifier on household heads
to have more kids"). xTiger adds no finding. **Not live-tested:** the key assumption (§3) is unconfirmed.
Numbers are first-pass, not calibrated. ROADMAP stays authoritative for what is built.

Depends on [court pressure and population](2026-11-29-court-pressure-and-population.md) (proposal) §2, and the
[household economy](2026-11-27-household-wealth-and-affluence.md) (wealth score). Supersedes nothing.

# Household births

## 1. The problem

Householder families barely grow once founded. This was checked in the CK3 1.21.0.3 files, 2026-11-29.

- **The engine caps living children per couple** (`NChildbirth.BASE_NR_OF_CHILDREN_PER_COUPLE = { 1 1 2 3 5 5 8 }`,
  by the higher tier of the two parents):
  - two unlanded parents get **1**, and a 50% roll (`CHANCE_OF_LOWERED_CHILD_LIMIT`) lowers it to 0;
  - rulers get +2, players +2, extra spouses or concubines +2 each.
  - Every household head is an unlanded courtier, so most families stop at 0–1 children born in play.
- **No modifier raises that cap.** The game's modifier list has `fertility`, `years_of_fertility` and
  `negate_fertility_penalty_add`, but nothing for the child limit.
  - The limit lives in global defines.
  - Changing it would touch every unlanded character in the world.
- **`fertility` only speeds the monthly roll** (the parents' average fertility × 4.75, kept between 1% and
  25%; × 0.85 when neither parent is a ruler). It makes the one allowed child come sooner, not more children.
- Families are seeded with children at creation (`kehillah_household_add_family_effect`). After that only the
  engine adds more.

## 2. The prototype

**A. Fertility on the marker.** `kehillah_baal_bayit_modifier` gains `fertility = 0.2`. This is flavour plus a
small speed-up of the engine's own roll, and it shows in the character window.

**B. A yearly scripted birth roll** (`kehillah_household_births_effect`). It runs at the end of the yearly
household pass (`kehillah_household_yearly_effect`), for every registered household except the leader's own.

| Rule | Value | Where |
|---|---|---|
| Runs only when the Quarter has room | courtiers below capacity (`kehillah_quarter_has_room_trigger`) | effect |
| Couple | head and his primary spouse, both AI, both courtiers of the leader | trigger |
| Wife | 16–39, not pregnant, `is_visibly_fertile`, `can_have_children` | trigger |
| Target living children of the couple | 2; 3 at household wealth ≥ 50; 4 at ≥ 75 | `kehillah_household_birth_target_value` |
| Yearly chance while below target | 30%, −8 per living child of the couple, halved from 35; at least 5% | `kehillah_household_birth_chance_value` |
| Result | `make_pregnant = { father = head }` on the wife; the engine handles the birth | effect |

**Why this shape:**
- **Wealth, not a pillar, sets the target.** Births don't feed wealth, so nothing is circular (court
  pressure spec §2.5).
- **Room stops it.** A crowded Quarter has no new births from the roll, so growth can't run away. The engine's
  own one child still happens.
- **Never a player.** Both parents must be AI.
- **Bounded:** at most one pregnancy per household per year, and never past 4 living children per couple.
  With the current cap of 5 households, that is at most 20 living children of householder couples per
  community at once.

## 3. The open question

**Does `make_pregnant` get past the engine's living-child limit?**
- Vanilla events use it for affairs and fertility treatments. I believe it skips the limit, but haven't
  verified it.
- **If it does,** this prototype works as written.
- **If it doesn't,** switch the effect to `kehillah_household_create_child_effect`'s method. That creates
  the child directly with `create_character`, which no limit touches. It is less natural: no pregnancy,
  and the newborn simply appears. It needs `age = 0` and a birth toast, if any.
- **Debug event `kehillah_household_debug.15` answers it in one call:** it forces the pregnancy on every
  eligible wife and logs PASS/FAIL.

## 4. Interaction with the court-pressure proposal

- That spec counts the population in households, and courtiers are "the named few". Births add courtiers, not
  households. A grown son already heads his own household through the existing yearly promotion
  (`kehillah_household_promotion_chance`), so births become future households about 18–25 years later.
- When that spec's **room** (Synagogue tiers) replaces V33 courtier capacity, the gate here should move to
  "not crowded" by households over room. That is a one-line trigger swap.
- Its §14 performance note applies: every child is a simulated character. The room gate and target keep this
  bounded. The 20-year soak in its §13 slice 7 should count children born by this roll.

## 5. Not built

- A birth notice in community news.
- A household-panel line ("expecting", children count).
- Any AI or player choice, and any Prosperity, Greatness or tradition modifier to the chance.
- Births for the leader's own house: the leader is a ruler, so the engine's limit is already 3 + 2 there.

## 6. Build record

| File | Change |
|---|---|
| `common/modifiers/kehillah_household_modifiers.txt` | `fertility = 0.2` on `kehillah_baal_bayit_modifier` |
| `common/script_values/kehillah_household_birth_values.txt` | new: target, couple's children, chance |
| `common/scripted_triggers/kehillah_household_birth_triggers.txt` | new: `kehillah_household_birth_eligible_trigger` |
| `common/scripted_effects/kehillah_household_birth_effects.txt` | new: `kehillah_household_births_effect` |
| `common/scripted_effects/kehillah_household_effects.txt` | yearly effect calls the births effect last |
| `events/kehillah_household_debug_events.txt` | `.14` read-only report, `.15` forced pregnancies |

- No loc: the debug events are hidden, and the modifier's fertility line is the engine's own text.
- No government, succession-law or title-history edits.
- xTiger run `20261129-063604` added no finding; the new files' only report was the shared "Expected UTF-8
  BOM" warning. The BOM was added and run `20261129-063848` is clean against baseline (0 new, 1 fixed).

**Test checklist:** [docs/testing/2026-11-29-household-births-test-checklist.md](../testing/2026-11-29-household-births-test-checklist.md).
