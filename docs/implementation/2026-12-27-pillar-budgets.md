# The pillar budgets

**Status:** built 2026-12-27 on `feature/pillar-budget`, Daniel's request ("Could we have the budget around the three pillars, greatness, affluence, and stability?"). No new xTiger reports; unit tests as before, plus nine new ones. **Not yet seen in game.** All numbers are first guesses.

Replaces [the community chest budget of 2026-12-10](2026-12-10-community-chest-budget.md).

## Why the old budget went
It set vanilla's salary and military budget laws. Those pay vassals, sub-vassals and ministers. A community has none, and its government has neither budget flag, so the laws paid nobody. The officers' wages have always come from the quarterly settlement.

## What there is now
Three budgets, one for each pillar, each Lean, Customary or Generous. Customary is what the community paid before, and changes nothing.

| Budget | Generous | Lean |
|---|---|---|
| Affluence | families without work cost half as much; trades earn 5% more | they cost a quarter more; trades earn 5% less |
| Stability | +60 | −30 |
| Greatness | +10 to the chance of a travelling student each quarter, and of a bookseller each year | −5 to both |

- **Cost.** Generous: a fifth of the chest's monthly income, at least 0.25. Lean gives back half of that. Together, Lean budgets save at most half the upkeep, so they never make gold.
- **Paid first, felt after.** A Generous budget works from the first quarter it is paid, and only as far as it is paid. A Lean one is felt at once.
- **Once a year.** Each budget can change once a year. After a quarter the chest could not pay in full, it may be cut at any time.
- **When the chest falls short,** upkeep, wages, relief and Generous budgets are all cut by the same share. Before, upkeep was paid first, then wages, then relief. This changes every community that runs short, with or without a budget. A player is told once a year at most.

## Where it is
- **The Gabbai's accounts** (`kehillah_budget.0001`): in the first year, every three years, and the year after a Generous budget fell short. He suggests the lowest pillar. His nature counts for 100 points: compassionate or generous for Affluence, just or diligent for Stability, zealous or ambitious for Greatness. Without a yeshiva he never suggests Greatness.
- **The Community Economy panel:** a Budgets section with three rows. The net cost is in its heading and in the monthly balance.
- **AI communities** follow the same advice when the chest holds 150 or more and earns 1 or more a month. Under 50, or after a short quarter, they go back to Customary.

## Decisions
- **On the title, not in laws.** The levels are variables on the community's title, so they outlive a leader. The event that restored the laws after a succession is gone. Old laws are removed at the next yearly pulse.
- **No Danger term.** The first idea gave the Stability budget one. Danger already falls as Stability rises, and nothing counts in a pillar and in Danger.
- **No Greatness points.** Greatness is earned, so its budget buys chances.
- **Relief is capped by hardship,** so the Affluence budget cannot feed on itself.
- **Relief is worked out with last quarter's share of wages paid,** because all bills are now added up before any is paid. Only a chest in trouble sees the difference.

## Left out
- Officers' opinion of the leader does not follow the Stability budget.
- The Greatness budget does not bring more teachers.

## Files
- `common/script_values/kehillah_budget_values.txt`: every number.
- `common/scripted_effects/kehillah_budget_effects.txt`, `common/scripted_triggers/kehillah_budget_triggers.txt`, `common/on_action/kehillah_budget_on_actions.txt`.
- `scripts/templates/kehillah_employment_shared.txt`: the settlement. Rerun `scripts/kehillah_employment.py`.
- `scripts/kehillah_budget_ui.py`: writes the panel section and its buttons.
- `scripts/test_kehillah_budget.py`.

## To test in game
`event kehillah_budget_debug.N` from the leader; results are logged as `KE_BUDGET`.

1. `.1` at a new start: all levels 0, extra 0.
2. `.2`: all Generous, then settled. The chest falls by upkeep, wages, relief and three fifths of a quarter's income; funded is 1.
3. `.4`: the same on a chest of 1 gold. Funded is under 1, each effect shrinks with it, and the message comes.
4. `.3`: all Lean. The chest pays less, and never gains.
5. `.5`: the Gabbai's event, with and without a Gabbai.
6. The panel: buttons, tooltips, the year's wait, the balance.
7. A leader's death: the budgets stay.
8. Ten years: how often AI communities choose each budget, and what it does to Stability.
