**Status:** implemented 2026-12-07 (two passes, see the addendum), xTiger-clean, **not yet live-tested** (checklist below).

**Superseded in its numbers 2026-12-28:** the thresholds are lower, and two further losses were added. See
[the balance pass](2026-12-28-balance-buildings-size-disputes.md), section B. The mechanism below still holds.

# A struck Quarter really loses buildings

Daniel (2026-12-06): "I haven't seen crises actually destroy or degrade any community buildings in
game ... It should be able to knock buildings down a level or destroy internal upgrades."

## What was wrong

Building damage lives in one place, `kehillah_pogrom_effect`
(`common/scripted_effects/kehillah_mob_effects.txt`), which runs only when a crisis ends **Quarter
struck** (outcome 4, the mob breaks in). Spared, Held and bought-off outcomes never touch buildings;
Held is deliberately "the quarter was not breached" (`events/kehillah_crisis_held_events.txt`), and
that is kept.

Within a struck pogrom, four faults:

1. **Succession rebuilt the burned buildings.** The title's record of the Quarter (the `kq_*`
   variables that `kehillah_restore_quarter_effect` rebuilds a new leader's Quarter from) was only
   written when a building *completed*. The pogrom lowered buildings but left the record at the old
   tiers, so the next succession (often the same night, an AI leader may fall) restored everything.
2. **Internal upgrades were never wrecked.** The pogrom lowered the economy chains, the Synagogue
   and the house of study or scribes' workshop, but no annex (mikvah, Bet Din chamber, kuppah,
   watch-house, trade annexes ...).
3. **A Beit Midrash at tier 4 or 5 never burned**: the learning branch read it as a three-tier chain.
4. **A tier-1 scribes' workshop was "lowered"**, but an annex's first tier names its host (the
   Synagogue) as `previous_building`, so lowering it is not a step down its own chain.

## What it does now

By pogrom severity (`kehillah_mob_severity_value`, 10 to 100):

| Severity | Damage |
|---|---|
| 20+ (`kehillah_pogrom_plunder_at`), or the community scattered | one economy building (counting-house, market stalls, workshops, Bankers' Row, Funduq) down one tier; if none can be lowered, an internal upgrade is wrecked instead |
| 30+ (`kehillah_pogrom_wreck_annex_at`) | one internal upgrade wrecked: a two-tier annex loses its upper tier, a one-tier annex is destroyed |
| 45+ (`kehillah_pogrom_burn_synagogue_at`) | the Synagogue down one tier |
| 60+ (`kehillah_pogrom_wreck_second_annex_at`) | a second internal upgrade wrecked |
| 75+ (`kehillah_pogrom_burn_learning_at`) | the Beit Midrash (any tier) or the scribes' workshop down one tier; with no Strong Room or genizah, two works (three from 90) burn from the library |

The thresholds were 30 / 45 / 60 / 75 / 85 in the first pass; lowered the same day (Daniel: "lower
the damage thresholds a bit to see it happen more"), because a community that defended itself
usually struck below 30 (see the addendum).

Then `kehillah_pogrom_rerecord_quarter_effect` forgets every track the pogrom can touch and writes
the record again from what still stands, and syncs the host-map district.

**Decision (conservative): host buildings are lowered, never razed.** The Synagogue and every
multi-tier host (economy chains, Beit Midrash) stop at tier 1, because each hosts internal annexes
that a razed host would orphan, and the Synagogue is the domicile's main building. The old code
could raze a tier-1 host; that is removed. Annex first tiers are removed with
`remove_domicile_building_no_refund` (as `kehillah_cand_clear_quarter_effect` already does).

## Live-test checklist (test save, Worms)

1. `event kehillah_pd_debug.1` then note the `PDAMAGE record` line in `debug.log`.
2. `event kehillah_pd_debug.2` (severity 100). Expect `PDAMAGE struck ... N buildings lost` with
   N of 3 to 5, and a record line with lower tiers.
3. Open the Quarter view: the lowered buildings and the missing annexes match the record line.
4. Check the host-map Jewish Quarter district followed the Synagogue (`event kehillah_qm_debug.1`).
5. Kill the leader (`kill`), let succession run: the new leader's Quarter must match the damaged
   record, **not** the pre-pogrom one. This is the bug Daniel saw.
6. `error.log` has no new `kehillah` lines, especially none on `lower_domicile_building` or
   `remove_domicile_building`.

## Not changed, noticed

`kehillah_record_quarter_effect` has no track for the 2026-11 trades that are not in its list
(orchard, olive press, beekeepers, fishers, dairy, spice sellers, curtain makers, tailors,
shoemakers, chandlers, parchment makers, bookbinders, soap makers, metalsmiths, carpenters,
stonemasons), so succession already drops those annexes whatever happens in a crisis.

## Addendum, 2026-12-07: named losses, and lower thresholds

Daniel: "In the end of violence summary messages, can we also list the people, books, and buildings
actually destroyed instead of just a number? As well as the people converted and injured? Right now
it's impersonal." And: "Please lower the damage thresholds a bit to see it happen more!"

**Why damage was rare (source reading, not measured).** A pogrom's severity is the crisis severity
(type 32 to 72, host outlook about -15 to +17, mood -10 to +20, protections -10 to -20, luck
+/-10), eased 10 or 20 more by progress toward Held, multiplied down to 0.4 for a host worn on the
road, and reduced by every protection won (the lord's men -15, condemnation -10, the gate -10,
arms -25, supplies -10, a plea halves it), with a floor of 10. A defended quarter usually struck
below 30, where nothing at all happened, and 30+ only lowered economy buildings, if any were built.

**Named lists.** The pogrom records, on the community title, who and what it took:
killed, martyrs, forced converts, wounded (new: a survivor is wounded with chance severity / 2 - 5,
`kehillah_pogrom_injury_chance_value`), captives, buildings, books. Four names per kind and
"and N more" (CK3 loc cannot walk a list). Generated by `scripts/kehillah_crisis_loss_lists.py`
(rerun it after adding a domicile building or a library work). Shown in the report
(`kehillah_mob.0010`) and the closing chronicle (`kehillah_crisis_chronicle.0090`); the chronicle
keeps its old unnamed lines as a fallback for a crisis struck before this change. Cleared when a
pogrom or a new crisis begins.

**Books are real now.** Before, "books were burned" was only a flag (`kehillah_crisis_books_lost`,
which still opens the recovery decision). Now named works leave `kehillah_library_works`; the
Tanakh is spared because the yearly pass re-seeds it.

### More live checks

7. Strike a quarter for real (a crisis to Quarter struck): the report names the dead, the
   converted, the wounded, the captives, the wrecked buildings and the burned books, and each name
   is a working tooltip link.
8. The closing chronicle repeats the names.
9. A library book named as burned is gone from the Beit Midrash shelf.
