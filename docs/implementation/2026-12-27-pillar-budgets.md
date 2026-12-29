# The pillar budgets

**Status:** built 2026-12-27 on `feature/pillar-budget`, second version. Daniel asked for budgets around the three pillars, then asked of the first version: "It seems like we're not actually directing the money somewhere?" No new xTiger reports; the unit tests fail only where master does. **Seen in game on 2026-12-27** (Worms, 1066): pay, opinions, the short chest, the Gabbai's event, the panel, a leader's death and an old save all work. Two faults from that test are fixed but not yet seen again. Steps 8 and 11 below are still open. All numbers are first guesses.

Replaces [the community chest budget of 2026-12-10](2026-12-10-community-chest-budget.md), and the first version of the same day, which sold flat pillar bonuses (Lean, Customary, Generous) and paid nobody.

## How vanilla does it
A ruler with a treasury gives shares of its income to budgets. Passing a budget fixes a rate for each person it pays, so more people later cost more. The money goes to vassals and ministers, and their opinion follows it. A community has no vassals or ministers, so vanilla's laws paid nobody here. These budgets work the same way, but pay the people a community does have.

## What there is now
| Budget | Whom it pays | Paid above the usual |
|---|---|---|
| Affluence | posts of care, banking and trade, craft and husbandry; families without work | the posts bring more; families feel up to half less of their hardship |
| Stability | the court and Kahal, inspectors, envoys, the watch | the posts bring more |
| Greatness | teachers, preachers, poets, scribes, the library; a stipend for yeshiva students | the posts bring more; up to +10 on the chance of a travelling student each quarter |

Tradespeople live from their trade and are not paid from any budget.

- **Setting one.** Half pay, the usual pay, or 2, 5, 10 or 20% of the chest's monthly income. This fixes a rate, from 0 to 4 times the usual, by the people paid that day. What the rate does not use stays in the chest.
- **The usual pay** is what everyone got before: 0.015 gold a month for each post, and the relief that ma'aser does not cover. A community that sets nothing pays exactly that.
- **The work.** Posts paid less work worse (down to half). Posts paid more bring up to twice the Affluence, Greatness, Stability and care, but no more gold. It follows what was really paid last quarter, not what was promised.
- **Opinion of the leader,** renewed each quarter: +20 from 3 times the usual, +10 from 1.5 times, −10 under 0.9, −25 under half. Families and students only have the good ones.
- **Relief reaches people.** It used to leave the chest and vanish. It is now shared between the families without work. With none, it stays in the chest.
- **Once a year.** After a quarter the chest could not pay in full, a budget may be cut at any time.
- **When the chest falls short,** upkeep, wages and relief are all cut by the same share. Before, upkeep was paid first, then wages, then relief. This changes every community that runs short, budget or not, and its officers now dislike the leader for it. A player is told once a year at most.

## Where it is
- **The Gabbai's accounts** (`kehillah_budget.0001`): in the first year, every three years, and the year after a raised budget fell short. He suggests the lowest pillar; his nature counts for 100 points. An option gives one pillar 10% and the others the usual pay. It is hidden when 10% would not be a rise.
- **The Community Economy panel:** a Budgets section with a row for each pillar.
- **AI communities** give the suggested pillar 10% when the chest holds 150 or more and earns 1 or more a month. Under 50, or after a short quarter, they go back to the usual pay.

## Decisions
- **On the title, not in laws,** so the budgets outlive a leader.
- **No flat pillar bonus.** All a budget does goes through the people it pays.
- **A budget does not follow the income.** The rate stays until it is set again, as in vanilla.

## Files
- `scripts/kehillah_budget.py` writes `common/script_values/kehillah_budget_values.txt` (every number), the panel, its buttons and its text. It also says which posts belong to which budget (`BUDGET_FAMILIES`). `scripts/kehillah_employment.py` reads that, so run it second.
- `common/scripted_effects/kehillah_budget_effects.txt`: setting a budget, and paying people.
- `common/scripted_triggers/kehillah_budget_triggers.txt`, `common/opinion_modifiers/kehillah_budget_opinions.txt`, `common/on_action/kehillah_budget_on_actions.txt`.
- `scripts/templates/kehillah_employment_shared.txt`: the quarter's settlement.
- `scripts/test_kehillah_budget.py`.

## To test in game
`event kehillah_budget_debug.N` from the leader; results are listed between `KE_BUDGET begins` and `KE_BUDGET ends`, as saved scopes named `kb_...`.

1. `.1` at a new start: every rate 1, every cost equal to its usual cost.
2. `.2`: a tenth for each, then settled. In the log, officers' gold rises by three months' pay at the new rate, and a day later their opinion by 10 or 20. The chest falls by last pay + last relief + upkeep.
3. `.4`: the same on a nearly empty chest. Funded is under 1, everyone is paid that share, and the message comes. Opinions follow what was really paid, so they fall only under 0.9 times the usual: 84% of 4 times is still handsome.
4. `.3`: half pay. Opinion −10. The next `.1` shows less from work.
5. `.7`, then `.1`: back to 1.
6. `.5`: the Gabbai's event, with and without a Gabbai; are any options hidden?
7. The panel: six buttons for each row, tooltips with sensible numbers, the year's wait, the salary in a post's tooltip. In a row that must wait, the chosen level still looks pressed and a click on it does nothing.
8. A community with no yeshiva, and one with nobody in a Stability post: the money stays in the chest.
9. A leader's death: the budgets stay. The chest's income reads almost nothing until the new leader's jobs are counted, two days later (`kehillah_treasury.1`).
10. An old save: no errors, and pay as before.
11. Ten years: how often AI communities choose each budget, and what that does to their pillars.
