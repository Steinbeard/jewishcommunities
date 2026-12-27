**Status:** implemented 2026-12-10, xTiger-clean on its own files, not live-tested.

**Superseded 2026-12-27 by [the pillar budgets](2026-12-27-pillar-budgets.md).** The laws described here paid nobody: they fund vassals and ministers, and a community has neither.

# The Community Chest: the Kehillah's treasury-budget event

## Why

Vanilla's `tgp_china_ministry.0100` ("The [realm] Treasury", from the China
DLC) fires once a year (`yearly_playable_pulse`, `yearly_on_actions.txt`) for
every independent ruler with a treasury who is not a republic or theocracy. A
Kehillah has `treasury = yes`, so a playtest on 2026-12-10 got "The Troyesian
Jewish Treasury" event, with options like "A strong military is a strong
realm."

The budget does matter for a Kehillah. Vanilla's `budget_allocation_*` realm
laws split the treasury between salaries (officers, councillors) and military
(men-at-arms). So we keep the lever and change how it is presented.

## What

- `events/dlc/tgp/tgp_china_ministry_events.txt`: a **whole-file override** of
  vanilla, the same pattern as `events/dlc/ep3/ep3_laamp_decision_events.txt`.
  The only change is `NOT = { government_has_flag = government_is_kehillah }`
  in 0100's trigger, marked with a header comment. **Re-copy and re-apply this
  after any game patch that touches that file.** xTiger reports one
  `strict-scopes` error at line 182; that is in vanilla's own code, not ours.
- `events/kehillah_treasury_budget_events.txt`: `kehillah_budget.0001` and
  `.0002`. It fires for the same reasons as vanilla (96 months since the last
  budget for players and 60 for AI, 30% surplus capacity, or a deficit worse
  than -50/month). The council Gabbai (vanilla's steward seat) presents it.
  The choices are "Pay our officers well", "Strengthen the watch" and "Keep
  the scales even". These call vanilla's
  `tgp_treasury_enact_meritocratic_*_budget_effect`, so the laws, costs and
  opinion effects are exactly vanilla's.
- `common/on_action/kehillah_treasury_budget_on_actions.txt`: hooks it to
  `yearly_playable_pulse`.
- The vanilla AI fallback (`enact_treasury_budgets` in yearly_on_actions) is
  untouched and still covers AI communities.

## Live-test checklist

1. In a Kehillah game, `event kehillah_budget.0001 <your id>`. The Gabbai
   shows on the right, and the reason text fits the treasury state.
2. "Let us set new allocations" opens .0002. Each option's tooltip shows the
   salary/military percentages, and the flavor line renders its icons.
3. Over a year or two, vanilla's "Treasury" event never fires for the Kehillah.
4. `error.log` has no new `kehillah_budget` lines.
