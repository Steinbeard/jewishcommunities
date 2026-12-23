**Status:** PROPOSAL, 2026-12-23, at Daniel's request; nothing here is built or approved. Builds on
[v36](v36-host-relationship-levers-and-crises.md) (levers and demands), the
[favor contracts prototype](2026-12-21-favour-contracts-proposal.md) and Daniel's ideas in
[contracts as mechanics](../iteration/2026-12-21-contract-mechanics-and-forty-cases.md). If approved, it
answers questions 2 and 3 of the favor contracts proposal and replaces its Courtier chain; the Scholar
and Merchant chains stay undecided. [v31 §7](v31-host-teachings-stances-and-factions.md) stays the design
for the vassal faction. Facts about the build were read from source on 2026-12-23, not live-tested.

# What the lord asks

**In one line:** the lord needs things only you can give him. Helping him earns one favor, and there is
always more than one use for it.

## 1. Why the relationship feels static

- **A lord starts almost nothing unless he dislikes you.** The Lord's Demands need a Cold or Hostile
  outlook. The base chance is then 4% or 10% a quarter, at most once in five years.
- **His goodwill cannot be spent.** Gifts and the Shtadlan's yearly audience move his outlook. The outlook
  changes odds and modifiers in the background.
- **Worms gets no contract offers.** The yearly offer requires the holder of the county to rank no higher
  than count (`kehillah_has_task_contract_employer_candidate_trigger`). In vanilla's 1066 history the
  Emperor holds Worms himself. So the ruler who matters most can never ask for a loan.
- **A favor from a lord is already worth a lot, but the mod gives no way to earn one.** Held as a hook, it
  forces a charter petition through and guarantees refuge during an attack. The only thing I found in the
  mod that gives a hook on a lord is the debug prototype. I did not check vanilla's own routes, such as
  blackmail, for a community leader.

So the spending side is partly built. What is missing is the earning, and enough uses to compete.

## 2. The loop

1. **He needs something**, for a reason that is true of him now.
2. **You choose what to stake**: a person, the chest or your good name. You may refuse.
3. **News arrives** that changes the picture, and you choose again.
4. **He asks what you want.** Take a reward today, or let him owe you.
5. **You spend the favor**, or lose it: it lapses after ten years, and it ends when he dies.

An example at Worms. The Emperor is at war and short of money. You lend to him, and he owes you. You could
use that now to win the right to build. Two years later an accusation is raised in the town. If you still
hold the favor, he takes your side at once. If you spent it, you plead like anyone else.

## 3. What he may ask for

| He asks for | Only when | You stake | What can go wrong |
|---|---|---|---|
| **A person for his court**: physician, treasurer or interpreter | He is ill, in debt, or at war | A real member of your court, gone for about three years | He is blamed for a failure, or stays for good |
| **A loan** | He is in debt, or at war and short of gold | The communal chest, through vanilla's loans | He does not repay. Lords in your debt already raise Danger |
| **News** of a rival or of his own liege | He has a rival, or a liege he dislikes | Your good name with travelers | It is found out, and the other lord remembers |
| **A tax nobody wants to collect** | He is short of gold, and greedy or at war | The town's goodwill | Grievances against your collectors, which the mod already tracks |

The first two are the first slice. The person and the news are Daniel's ideas from 2026-12-21, and the tax
extends the existing council task.

**Rules**
- **Pace:** one request open at a time. After a year's wait, a 15% chance each quarter if some need is true.
  That is roughly one every two to three years.
- **Refusing** costs a little of his opinion. It never worsens the charter; that is what Demands are for.
- **A Hostile lord does not ask.** He demands, as now. **A Cold lord sometimes asks**, and that is the way
  back from a bad relationship.
- **Everyone is a real character** at one of the two courts. If nobody fits, he does not ask.
- **Any host faith.** The needs are the same under a Christian, Muslim or other lord; the wording follows him.
- **Players only** at first. AI communities keep the present system.

## 4. The favor

It is vanilla's favor hook. The player already knows it, it shows on the lord's portrait, and it needs no
new number or panel. Opinion and outlook work as they do now.

| Spend it on | State |
|---|---|
| A charter term | Works today |
| Refuge, or his men, during an attack | Works today (a Hostile lord still will not send men) |
| Dropping one of his Demands | **New, first slice** |
| His word against an accusation: the result of a successful plea, without the roll | **New, first slice** |
| One more year before an expulsion | New, later |
| Another community in his realm that is in danger | New, later. Nothing is promised in return |
| His backing when you stand for a seat | New, later. Your own board resents the pressure |

Spending is certain. A favor that he may refuse is only a better roll, and there are plenty of those.

## 5. What pushes back

- **His death.** The favor dies with him. An heir who disliked him starts cooler toward the people who
  served him.
- **His other subjects.** Later, the vassal faction of v31 §7: debt relief, then restriction, then expulsion.
  He must choose between you and his barons, and a favor is one way to hold him to your side.

## 6. The main risk

**If nothing threatens the community, the charter is always the right use, and the choice disappears.** The
[long-game analysis](../iteration/2026-12-19-long-game-analysis.md) put Worms at about 1% a year for any
incident, because Stability cancels the danger that growth adds. Favors will only be tense once danger rises
with success, as [Ambitions and agency §4](../iteration/2026-12-19-ambitions-and-agency-direction.md)
proposes. I would tune the two together.

Two smaller risks:
- **Repetition.** Four requests will repeat within a long game. The reason, the person sent and the news must
  come from the state of the world, so that a second loan is not the same story.
- **Transactional tone.** Some help should earn nothing, as with the abandoned wife in the prototype.

## 7. Stages

1. **He asks, and he can owe you.** The person and the loan; the choice between a reward now and a favor; the
   two new uses. The host may ask whatever his rank, which brings requests to Worms.
2. **The favor has rivals.** News and the tax; his death and his heir; the delayed expulsion, the other
   community, and the seat. The seat waits until candidacy itself has been live-tested.
3. **The faction**, after the engine spike v31 §11 calls for.

**Stage 1 works if**, in ten years at Worms, the player is asked three or four times, holds a favor at least
once, and can say what he was saving it for.

**To check in the game first**
- A courtier lent to the lord's court comes home, or can be brought home by script. The yeshiva already sends
  graduates to a lord, but for good.
- A second favor from the same lord while one is held: vanilla should allow only one, so the "owe me" choice
  must say so.
- Like all the mod's contracts, these would need the Roads to Power DLC. If the requests must work without it,
  they should be plain events.

## 8. Questions for Daniel

1. **Is a spent favor certain?** Recommended: yes, as a vanilla hook.
2. **Is one request every two to three years right?** Recommended: start there and tune by play.
3. **Are the person and the loan the right first two?** Recommended: yes. One stakes people and the other
   gold, and both leave someone to remember.
4. **Should danger be raised in stage 1 or straight after it?** Recommended: in stage 1, because the favor
   depends on it.
