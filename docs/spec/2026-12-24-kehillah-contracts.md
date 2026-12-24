**Status:** PROPOSAL, 2026-12-24, at Daniel's request ("merge everything into one contract proposal"); nothing
new here is built. Facts about the build were read from source on 2026-12-23 and 24, and are not live-tested
unless a log is linked. Numbers are first guesses.

**Supersedes** [What the lords ask](2026-12-23-what-the-lord-asks.md), the
[favor contracts proposal](2026-12-21-favour-contracts-proposal.md) (its prototype stays in the game, reached
by debug event), and the Contracts section of
[contracts as mechanics](../iteration/2026-12-21-contract-mechanics-and-forty-cases.md). The
[fifteen contract types](../iteration/2026-12-21-contract-type-brainstorm.md) stay as a store of ideas.
**Builds on** [v8](v8-task-contracts.md) and [v11](v11-task-contract-event-chains.md) (how contracts work),
[mutual aid](2026-11-20-mutual-aid.md), [v36](v36-host-relationship-levers-and-crises.md) (the lord's Demands)
and [three pillars, three behaviours](2026-12-24-three-pillars-three-behaviours.md) (a proposal too).

# Kehillah contracts

**In one line:** lords and other communities post work on the map. Your leadership style decides what kind
comes most, your pillars decide who asks and how much, and a job well done can leave someone in your debt.

## 1. What is wrong today

- **Offers barely come.** A yearly roll with about a 20% chance, and only from a county lord ranked no higher
  than count. Worms gets none in 1066, because the Emperor holds it.
- **The loan can't happen.** It asks for 150 gold in the leader's own purse, which holds only his salary. The
  community's gold is in the chest.
- **They don't look like choices.** One offer arrives as an event, and its pin stands on your own county.
- **Style and pillars hardly matter.** Only the loan reads a pillar, and nothing reads the style.
- **Little puts anyone in your debt.** Only a loan does, and forgiving it ends your hold.

## 2. The loop

1. **A pin appears on the map,** at the seat of the lord or community that needs something.
2. **You open it and accept, or let it lapse.** Accepting needs no journey.
3. **News arrives** that changes the picture, and you choose again.
4. **They settle up.** Take payment now, or let them owe you.
5. **You spend the favor,** or lose it.

## 3. How often

- **Up to three offers at once.** While there is room, each quarter has a 40% chance of a new one: about one
  every seven or eight months. Each waits a year.
- **Up to two accepted at once.**
- **Your style's types weigh three times as much.** That makes them roughly six in ten offers. Any leader can
  get any type.
- **No repeats:** the same person doesn't ask for the same thing twice in five years.
- **Notice:** a message and a top-bar alert point to each new pin.
- **Letting one lapse** costs a little of a lord's opinion, never a term of the charter. Nothing if he died or
  no longer needs it.
- **Players only** at first.

## 4. Who asks

Keep the cast small, so the same people come back:

- **Up to four lords:** the overlord, the county's lord where he is another man, and up to two neighbors. When
  one dies or loses his land, his successor takes his place with his own opinion of you.
- **Communities you have a tie to:** those that follow your rulings, seat your former students, have given to
  you or taken from you, or simply live near.

**Rules**
- **Every need is true now.** He is ill, at war, in debt, or has a rival. If nothing is true, nobody asks.
- **Everyone is a real character.** If nobody fits, the offer doesn't come.
- **Any faith.** The needs are the same under a Christian, Muslim or other lord; the wording follows him.
- **Demands stay events.** A contract is something you can turn down. A Hostile lord demands and does not ask.
  A Cold one sometimes asks, and that is the way back.

## 5. The contracts

| Style | Contract | Who asks | Today | You stake |
|---|---|---|---|---|
| **Commercial** | A loan | Lord | Built; must lend from the chest | Gold. He may refuse to repay |
| | Rare goods | Lord | Built | Gold and a promise |
| | An appeal: a ruined or hungry town, a captive | Community | Mutual aid is built; needs a pin | Gold |
| | Collecting his taxes for a term | Overlord | A council task that runs by itself | The town's goodwill |
| **Scholarly** | Translating a book | Lord | Built; not tied to what you know | What you have studied |
| | Hebrew lessons for him or his child | Lord | Built; teaches nothing lasting | Time, and a child's progress |
| | The empty post: whom should we appoint? | Community | New | Your name |
| **Political** | A person for his court: physician, treasurer, scholar | Lord | Physician prototype | Someone you need at home |
| | News of another lord | Lord | New | Being found out |
| | News of a distant realm, through its Jews | Lord | New | The safety of those who told you |

**Notes**
- **The appeal reuses mutual aid,** with its needs, shares and reputation. It must not become a second charity system.
- **The empty post, not another question.** She'elot already bring religious questions.
- **Not included:** the overseas voyage stays a decision until it gets a choice halfway, and Silk & Silver's own
  merchant contracts are closed to our government. Alms for the Land of Israel have a decision already.
- **Variety comes from the facts.** Each type needs two or three versions that differ by who asks and why.

**What every contract shares**
1. The second decision comes after news. The first choice is only a plan.
2. A real person gains or loses by it, and remembers.
3. No answer is the safe one.
4. Some help earns nothing, like the abandoned wife in the prototype, and its tooltip says so.

## 6. Connecting contracts to the pillars

**Recommended: yes, in both directions, but never as points.**

- **Style is what you choose, so it decides the kind of work.** Pillars are what your community has become, so
  they decide who comes and how large the work is.
- **A contract never gives pillar points.** It leaves something in the world that the pillar already counts.
  The redesign turns point-giving events into gold, trade, books and people; new ones would undo that.

| | It shapes the offers | What a contract can leave behind |
|---|---|---|
| **Affluence** | Lords ask for larger sums. Appeals reach you from farther away (built). A Struggling community isn't asked for money | Gold in the treasury, or a trade that earns more for a while |
| **Stability** | At Divided or below, someone at home objects before you lend a person or collect a lord's taxes. At United, nobody does | An empty post, or a grievance that comes to your court as a case |
| **Greatness** | Scholarly work comes from farther away and from greater people | A book, a man you placed in a post, a community that follows you |
| **Danger** | Unchanged: it already measures who means you harm | Lending and tax collecting raise it (built). A lord who likes you lowers it (in the redesign) |

**Why this helps the redesign**
- **Greatness does little until its step 3.** Who comes to you is a visible effect it could have sooner.
- **The Commercial style needs a new effect in step 2.** Choosing your contracts gives all three styles one.
- **Affluence and the treasury can move apart.** A loan empties the chest while the families live as before.

**Limits**
- **One reading for each contract.** Affluence sets a loan's size and nothing else does.
- **Pillars don't change how often offers come.** Otherwise strong communities would get more of everything.
- **Watch the loop:** Greatness brings better scholarly work, which brings Greatness. The redesign's rule that
  each further achievement counts for less should hold it. Check in a soak.
- **Weak communities need work too.** A Struggling one still gets lessons, news and goods, which pay.

**Which can come first?** Either. The redesign keeps the level thresholds, so contracts that read levels through
`kehillah_pillar_at_least_trigger` work before and after it. The trade that earns more waits for its step 2,
and naming a contract's book or man in the record waits for its step 3.

## 7. Favors

A favor is vanilla's hook. The player already knows it, and it shows on the portrait.

- **A choice, not a bonus.** You take it instead of the payment, and only when the job went well.
- **One for each person,** as vanilla allows. It lapses after ten years and ends when he dies.
- **A loan:** he is in your debt while he owes. If you forgive it, he owes you a favor.
- **Spending is certain.** A favor he may refuse is only a better roll.

| Spend it on | Whose favor | State |
|---|---|---|
| A charter term | Overlord | Works today |
| Refuge, or his men, during an attack | Overlord, county's lord | Works today (a Hostile lord sends no men) |
| Dropping one of his Demands | Overlord | **New, stage 1** |
| His word against an accusation: a successful plea, without the roll | Overlord | **New, stage 1** |
| Refuge in his town during an attack | Neighbor | **New, stage 1** |
| One more year before an expulsion | Overlord | Later |
| Somewhere to go after an expulsion | Neighbor | Later |
| Another community in his land that is in danger | Any lord | Later. Nothing is promised in return |
| Backing when you stand for a seat | Lord or community | Later. Your own board resents a lord's pressure |

**What pushes back**
- **Two patrons.** Serving one can cross another. If you are found out, the injured lord's opinion falls and any
  favor he owed you is gone.
- **Death.** An heir who disliked the old lord starts cooler toward those who served him.
- **The barons.** Later, the vassal faction of [v31 §7](v31-host-teachings-stances-and-factions.md).

## 8. Risks

- **Favors are only tense if something threatens you.** Otherwise the charter is always the right use. Plague,
  war, crusade and envy at court raise Danger since
  [2026-12-23](2026-12-23-historical-policies-and-local-resentment.md), and the redesign moves more threats
  there. Measure Danger after both, before adding any more.
- **More offers wear out sooner.** At this pace a player sees about sixteen in ten years. If the second loan
  tells the same story as the first, slow down rather than add text.
- **Too many small systems.** Contracts should replace things: the yearly offer event, and the everyday events
  A Due at the Gate, The Count of the Households and The Physician Is Sent For.

## 9. Stages

1. **Offers worth looking at.** Pins at the asker's seat, three at a time, weighted by style; the overlord and
   neighbors as askers; loans from the chest. Seven types: loan, goods, appeal, translation, lessons, a person
   for the court, news of another lord. Payment or a favor at the end, with the three new uses. Affluence sets
   the sums; Stability brings the objection at home; Greatness sets how far scholarly offers come.
2. **They collide.** The tax, the empty post and news of a distant realm; two patrons; heirs; the later uses of a
   favor; an unpaid loan that becomes a debt to recover.
3. **Into the pillars,** after the redesign's steps 2 and 3: trades that earn more, and named achievements.
4. **The barons,** after the engine test v31 §11 calls for.

**Separate and small:** style could also make a fitting crisis likelier when one comes: debtors for Commercial,
religious debates for Scholarly. It should change which crisis comes, not how often.

**Stage 1 works if,** in ten years at Worms, the player often has two offers to compare, passes one up for a
reason, holds a favor at least once, and can say what he was saving it for.

## 10. For whoever builds it

- **Pins work for our leaders.** An offered contract has one; none was seen on an accepted one
  ([log](../testing/2026-12-21-fix-pass-live-log.md)). Vanilla's banner on the main screen shows accepted ones.
  The Contracts tab and Patrons list show only for adventurers.
- **An offer never expires by itself.** Vanilla drops it when `valid_to_keep` fails, so it needs our own timer.
  `on_invalidated` also runs when the lord dies, so the opinion loss must check the reason.
- **The window has no Refuse button.** The offer's text should say how long he will wait.
- **Accepting starts a new chain, and saved scopes don't follow.** Keep people as variables on the contract.
- **The prototype holds one chain at a time,** in variables on the leader. Two accepted contracts need them on the
  contract.
- **The loan gives vanilla's strong hook,** usable every five years while he owes. See question 2.
- **Contracts need the DLC that opens adventurers,** as all of ours do (`has_playable_adventurer_dlc_trigger`).
- **Check in the game first:** a loan shows its hook, and that hook pushes a petition through; which neighbors
  Worms gets; and a pin far away can be found from its alert.

## 11. Questions for Daniel

1. **Is the pace right?** Recommended: three offers at once, about one new every seven or eight months, and your
   style's types three times as likely.
2. **Should a loan give only a single-use favor?** Recommended: yes. Otherwise lending beats every other kind of
   help.
3. **Should contracts change pillars only through what they leave behind?** Recommended: yes, no points.
4. **Which comes first?** Recommended: step 1 of the pillar redesign, then stage 1 here. It moves the threats that
   make favors matter, so both can be balanced against the same Danger.
