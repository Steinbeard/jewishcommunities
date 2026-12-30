# The pillar budgets

**Status:** built 2026-12-27 on `feature/pillar-budget`, second version. Daniel asked for budgets around the three pillars, then asked of the first version: "It seems like we're not actually directing the money somewhere?" No new xTiger reports; the unit tests fail only where master does. **In the testing queue; not yet seen in game.** All numbers are first guesses. **Changed 2026-12-29:** four levels instead of six (below). **2026-12-30:** set in the treasury budget window.

Replaces [the community chest budget of 2026-12-10](2026-12-10-community-chest-budget.md), and the first version of the same day, which sold flat pillar bonuses (Lean, Customary, Generous) and paid nobody.

## 2026-12-30: in the treasury budget window
Daniel: "Did we never implement it in the actual budget manager? I feel like it might take up too much real estate in the community economy view tbh." We had not: vanilla's window lists budget laws, and a community has none since 2026-12-27, so it was empty.

- **Your Realm > Manage Treasury Budget**, and the treasury counter at the top of the screen, now show the three budgets: whom each pays, and for each level its cost and what it does. `gui/window_treasury_budget_change.gui` is a new override; other governments see vanilla's window unchanged.
- **The Community Economy panel** keeps one line, with the cost of all three, that opens the window.
- **A leader who holds land** has no treasury, so the same page opens in a window of our own (`kehillah_budget_window`), from the same line in the panel.
- A click sets a budget at once, as before. There is no Enact button.

## 2026-12-29: Half, Usual, Double, Triple
Daniel, from play: 10% and 20% of the income showed the same cost and effect in the Affluence row. "Should we simplify the options to 4 maybe? Half, Usual, Double, Triple?" Pay was capped at 4 times the usual, and in a small community even 10% of the income is more than that, so both buttons gave the same 4.

- A budget now pays 0.5, 1, 2 or 3 times the usual. Shares of the income are gone.
- Triple is the new top, so it gives the full effect that 4 times gave: the posts bring double. Double gives half of that rise. Opinion: +10 at double, +20 at triple, as before (lowered the same day, below).
- The Gabbai's event and AI communities now give the chosen pillar **double** pay. An AI community does so only if that costs a tenth of its chest's income or less.
- Old games: a rate over 3 counts as 3 at once. At the next yearly review each old budget becomes the nearest level; until then no button is lit.

**Same day, Daniel, second round:** "We should have each row specifically increase the corresponding pillar reward. I like that double pay doesn't double yield also. It should be a little inefficient." Until then a raise lifted every pillar its posts bring: a physician paid from Affluence brings 3 Affluence and 20 Stability, and both grew.

- A raise now lifts only the row's own pillar: +50% at double, +100% at triple. Half pay still lowers all that the posts bring, since the people work worse.
- The Affluence row pays mostly carers, who bring 3 Affluence each. Its raise now does little through them; it does more through a banker or a factor (about 30 each) and by easing the hardship of families without work.
- Opinion of the well paid: +2 at double and +4 at triple (was +10 and +20). The bad opinions stay at -10 and -25.

**Same day, third round:** "I feel like all rewards for each pillar should be boosted by that pillars budget." This replaces the rule just above, which lifted only the row's own posts: 11 of the 96 jobs that bring Affluence.

- A raised budget now lifts its pillar from **every** job, whoever pays the worker, tradespeople too: +50% at double, +100% at triple. Gold and care are never lifted.
- It must have someone to pay. One that paid nobody last quarter costs nothing, so it lifts nothing.
- **Its cost grows with the jobs it lifts** (Daniel, same day: "Let's increase the costs"). The part above the usual, 0.015 gold a month at double and 0.03 at triple, is paid to everyone whose work brings the pillar, not only to the budget's own posts. Forty trades add 1.2 a month to a triple Affluence budget. The money reaches their purses. Tradespeople then think better of the leader (+2, +4); a salaried officer's opinion still follows the budget of the post.
- The usual pay and half pay cost what they did.
- An AI community now gives a raised budget up to a fifth of its chest's income (was a tenth), since a raise costs more.

## How vanilla does it
A ruler with a treasury gives shares of its income to budgets. Passing a budget fixes a rate for each person it pays, so more people later cost more. The money goes to vassals and ministers, and their opinion follows it. A community has no vassals or ministers, so vanilla's laws paid nobody here. These budgets work the same way, but pay the people a community does have.

## What there is now
| Budget | Whom it pays | Paid above the usual |
|---|---|---|
| Affluence | posts of care, banking and trade, craft and husbandry; families without work | every job brings more Affluence; families feel up to half less of their hardship |
| Stability | the court and Kahal, inspectors, envoys, the watch | every job brings more Stability |
| Greatness | teachers, preachers, poets, scribes, the library; a stipend for yeshiva students | every job brings more Greatness; up to +10 on the chance of a travelling student each quarter |

Tradespeople live from their trade and are not paid from any budget.

- **Setting one.** Half, the usual, double or triple pay. What a budget does not use stays in the chest.
- **The usual pay** is what everyone got before: 0.015 gold a month for each post, and the relief that ma'aser does not cover. A community that sets nothing pays exactly that.
- **The work.** Posts paid less work worse (down to half). A raised budget lifts its own pillar from every job, up to twice. It follows what was really paid last quarter, not what was promised.
- **Opinion of the leader,** renewed each quarter: +4 from 3 times the usual, +2 from 1.5 times, −10 under 0.9, −25 under half. Families and students only have the good ones.
- **Relief reaches people.** It used to leave the chest and vanish. It is now shared between the families without work. With none, it stays in the chest.
- **Once a year.** After a quarter the chest could not pay in full, a budget may be cut at any time.
- **When the chest falls short,** upkeep, wages and relief are all cut by the same share. Before, upkeep was paid first, then wages, then relief. This changes every community that runs short, budget or not, and its officers now dislike the leader for it. A player is told once a year at most.

## Where it is
- **The Gabbai's accounts** (`kehillah_budget.0001`): in the first year, every three years, and the year after a raised budget fell short. He suggests the lowest pillar; his nature counts for 100 points. An option gives one pillar double pay and the others the usual pay.
- **The treasury budget window** (Your Realm, or the treasury counter): a card for each pillar. The Community Economy panel has one line that opens it.
- **AI communities** give the suggested pillar double pay when the chest holds 150 or more, earns 1 or more a month, and double pay costs a fifth of that or less. Under 50, or after a short quarter, they go back to the usual pay.

## Decisions
- **On the title, not in laws,** so the budgets outlive a leader.
- **No flat pillar bonus.** All a budget does goes through the people it pays.
- **A budget does not follow the income.** The rate stays until it is set again, as in vanilla.

## Files
- `scripts/kehillah_budget.py` writes `common/script_values/kehillah_budget_values.txt` (every number), the window's page, the panel's line, the buttons and the text. It also says which posts belong to which budget (`BUDGET_FAMILIES`). `scripts/kehillah_employment.py` reads that, so run it second.
- `common/scripted_effects/kehillah_budget_effects.txt`: setting a budget, and paying people.
- `common/scripted_triggers/kehillah_budget_triggers.txt`, `common/opinion_modifiers/kehillah_budget_opinions.txt`, `common/on_action/kehillah_budget_on_actions.txt`.
- `scripts/templates/kehillah_employment_shared.txt`: the quarter's settlement.
- `scripts/test_kehillah_budget.py`.

## To test in game
`event kehillah_budget_debug.N` from the leader; results are logged as `KE_BUDGET`.

1. `.1` at a new start: every rate 1, every cost equal to its usual cost.
2. `.2`: double pay for each, then settled. In the log, officers' gold rises by three months' pay at the new rate, and their opinion by 2. The chest falls by last pay + last relief + upkeep.
3. `.4`: the same on a nearly empty chest. Funded is under 1, everyone is paid that share, opinions fall, and the message comes.
4. `.3`: half pay. Opinion −10. The next `.1` shows less from work.
5. `.7`, then `.1`: back to 1.
6. `.5`: the Gabbai's event, with and without a Gabbai.
7. The budget window, from Your Realm, from the treasury counter and from the Community Economy panel: three cards, four buttons on each with its own cost, the year's wait, and no text cut off. The salary in a post's tooltip. A leader who holds land: the panel's line opens the page. Another government with a treasury: vanilla's window as before.
8. A community with no yeshiva, and one with nobody in a Stability post: the money stays in the chest.
9. A leader's death: the budgets stay.
10. An old save: no errors, and pay as before.
11. Ten years: how often AI communities choose each budget, and what that does to their pillars.
