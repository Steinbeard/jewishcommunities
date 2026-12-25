**Status:** APPROVED by Daniel 2026-12-24 ("please build all steps"), with the recommended answers to section 11.
**Stages 1a and 1b are built** ([the lords' board](../implementation/2026-12-24-kehillah-contracts-stage-1a.md),
[the appeals](../implementation/2026-12-24-kehillah-contracts-stage-1b-appeals.md)), and stage 3 with
[steps 2 and 3 of the redesign](../implementation/2026-12-24-three-pillars-step-3.md); stage 2 is built too
([the record](../implementation/2026-12-24-kehillah-contracts-stage-2.md)); only stage 4 is not yet. **What was added after this text was written is in [section 12](#12-added-after-this-was-written),
and that section wins over the older ones. How often, the two game rules and work for the other
communities are in [section 13](#13-how-often-and-work-for-the-other-communities) (built the same day), which wins over section 12 too.** The whole system on one page:
[as built](../implementation/2026-12-24-pillars-and-contracts-as-built.md). Written the same day at his request ("merge everything into one contract proposal"). Section 1 describes the
game before stage 1a.
**Five additions the same evening** (an Envoy, a poem, books we know, a child's tutor, goods from where they are found) are in
[More kinds of work](2026-12-24-more-kinds-of-work.md).
**One-star work leaves no favor** since the evening of the same day: [section 14](#14-favors-only-for-larger-work) wins over sections 6 and 7.
**Revised the same day** to agree with the pillar redesign, after Daniel asked the two sessions to align. What he
said himself is in section 6; the rest is what the sessions propose.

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
comes most, your pillars decide how great the work and the asker are, and a job well done can leave someone in
your debt.

## 1. What is wrong today

- **Offers barely come.** A yearly roll with about a 20% chance, and only from a county lord ranked no higher
  than count. Worms gets none in 1066, because the Emperor holds it.
- **The loan can't happen.** It asks for 150 gold in the leader's own purse, which holds only his salary. The
  community's gold is in the chest.
- **They don't look like choices.** One offer arrives as an event, and its pin stands on your own county.
- **Style and pillars hardly matter.** Only the loan asks for a pillar level, and nothing reads the style.
- **Little puts anyone in your debt.** Only a loan does, and forgiving it ends your hold.

## 2. The loop

1. **A pin appears on the map,** at the seat of the lord or community that needs something.
2. **You open it and accept, or let it lapse.** Accepting needs no journey.
3. **News arrives** that changes the picture, and you choose again.
4. **They settle up.** Take payment now, or let them owe you.
5. **You spend the favor,** or lose it.

## 3. How often

- **Three places for offers.** While one is free, each quarter has a 40% chance of a new one: about one
  every seven or eight months. Each waits a year.
- **Up to two accepted at once.**
- **Your style's types weigh three times as much.** That makes them roughly six in ten offers. Any leader can
  get any type.
- **No repeats:** the same person doesn't ask for the same thing twice in five years.
- **Notice:** a message and a top-bar alert point to each new pin.
- **Letting one lapse** costs a little of a lord's opinion, never a term of the charter. Nothing if he died or
  no longer needs it.
- **Appeals for help are separate.** They come because something happened to a community, so they use none of the
  three places, don't count as accepted work, and ignore your style. At most one new appeal stands at a time.
- **Players only** at first. Mutual aid keeps running underneath for AI communities.

## 4. Who asks

Keep the cast small, so the same people come back:

- **Up to four lords:** the overlord, the county's lord where he is another man, and up to two neighbors. When
  one dies or loses his land, his successor takes his place with his own opinion of you.
- **One great ruler from far away,** and only at the top rung (section 6).
- **Communities you have a tie to:** those that follow your rulings, seat your former students, have given to
  you or taken from you, or simply live near.

**Rules**
- **Every need is true now.** He is ill, at war, in debt, or has a rival. If nothing is true, nobody asks.
- **Everyone is a real character.** If nobody fits, the offer doesn't come.
- **Any faith.** The needs are the same under a Christian, Muslim or other lord; the wording follows him.
- **Demands stay events.** A contract is something you can turn down. A Hostile lord demands and does not ask.
  A Cold one sometimes asks, and that is the way back.

## 5. The contracts

Nine types, three for each style. Each reads **one** pillar for its rung (section 6).

| Style | Contract | Who asks | Pillar | Today | You stake |
|---|---|---|---|---|---|
| **Commercial** | A loan | Lord | Affluence | Built; must lend from the chest | Gold. He may refuse to repay |
| | Rare goods | Lord | Affluence | Built | Gold and a promise |
| | Collecting his taxes for a term | Overlord | Stability | A council task that runs by itself | The town's goodwill |
| **Scholarly** | Translating a book | Lord | Greatness | Built; not tied to what you know | What you have studied |
| | Hebrew lessons for him or his child | Lord | Greatness | Built; teaches nothing lasting | Time, and a child's progress |
| | The empty post: whom should we appoint? | Community | Greatness | New | Your name, or your own scholar |
| **Political** | A person for his court: physician, treasurer, scholar | Lord | Stability | Physician prototype | Someone you need at home |
| | News of another lord | Lord | Stability | New | Being found out |
| | News of a distant realm, through its Jews | Lord | Stability | New | The safety of those who told you |

**Appeals for help** come from a struck community, one with a captive, or a young and starving one. This
document covers only the pin, its timer and the chain. **What is asked, who pays and what giving brings are in
[the pillar redesign](2026-12-24-three-pillars-three-behaviours.md), section 5.3.** The needs come from mutual aid,
which already finds them. Beggars, Torah learners and the emissary from the Land of Israel are events there.

**Notes**
- **The empty post, not another question.** She'elot already bring religious questions. In one version they ask
  for your own Dayyan or best scholar by name.
- **News of another lord:** where the community is Divided, an informer at home may be how you are found out
  (redesign, section 4.11).
- **Not included:** the overseas voyage stays a decision until it gets a choice halfway, and Silk & Silver's own
  merchant contracts are closed to our government.
- **Variety comes from the facts.** Each type needs two or three versions that differ by who asks and why.

**What every contract shares**
1. The second decision comes after news. The first choice is only a plan.
2. A real person gains or loses by it, and remembers.
3. No answer is the safe one.
4. Some help earns nothing, like the abandoned wife in the prototype, and its tooltip says so.

## 6. Contracts and the pillars

Daniel, 2026-12-24: "I like the idea of your pillars changing the quality of contract you get! Greater, wealthier,
more stable communities get different kinds of requests from more prominent people."

- **Style is what you choose, so it decides the kind of work.** Pillars are what your community has become, so
  they decide its quality.
- **Three rungs.** The level names are the redesign's (section 4.4).

| Rung | The type's pillar is at | What comes |
|---|---|---|
| **Local** | Below Modest / Settled / Well Known | Small paid work |
| **Regional** | From that level | Larger sums, longer terms, work that matters to him |
| **Great** | From Comfortable / United / Far-Famed | Kinds the lower rungs never see, and the great ruler far away |

**Rules**
1. **The overlord can ask on every rung.** The rung sets what he asks and how much. Most uses of a favor need his,
   and weak communities need them most.
2. **A higher rung adds offers and never replaces the lower ones,** so the local lords you know stay. At most one of
   the three places holds a Great offer.
3. **One pillar for each type,** as in section 5.
4. **Where Stability is Divided or worse,** someone at home objects before you take work that reads Stability.
5. **Pillars don't change how often work comes.** Appeals are different: richer communities get more of them.

**What each rung brings, first draft**

| | Local | Regional | Great |
|---|---|---|---|
| **Loan** | A small sum | A war chest | A distant king's crown debts |
| **Rare goods** | A gift for a feast | A wedding | Something only one city sells |
| **Taxes** | – | One town, one year | A district, for years |
| **Translation, lessons** | A letter; the alphabet | A book you know; his child | A work for a great court; his heir |
| **The empty post** | A teacher | A judge | The head of a yeshiva, or your own Dayyan |
| **A person** | A physician for a week | A physician or interpreter for a year | A treasurer for a great ruler |
| **News** | What the market says | A rival's plans | A distant realm before a war |

**No new pillar points.** A contract leaves something in the world that a pillar already counts:

| | What a contract can leave behind |
|---|---|
| **Affluence** | Gold in the treasury, or a trade that earns more for a while |
| **Stability** | An empty post, or a grievance that comes to your court as a case |
| **Greatness** | A book, a man you placed in a post, a community that follows you |
| **Danger** | Lending and tax collecting raise it (built). A lord who likes you lowers it (in the redesign) |

**Points given today** by the translation contract, the loan's negotiation and its repayment stay until step 3 of the
redesign, which has a record to put them in.

**Watch for**
- **A loop:** Greatness brings better scholarly work, which brings Greatness. The redesign's rule that each further
  achievement counts for less should hold it. Check in a soak.
- **Small communities:** Affluence is to be the community's total wealth, so a small one may never be Comfortable.
  Its way to great askers is Greatness or Stability.

## 7. Favors

A favor is vanilla's hook. The player already knows it, and it shows on the portrait.

- **A choice, not a bonus.** You take it instead of the payment, and only when the job went well.
- **One for each person,** as vanilla allows. It lapses after ten years and ends when he dies.
- **Appeals give none here.** Mutual aid already gives one to the community that gave the most, and that stays the
  only one, so charity is not a trade.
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
| Somewhere to go after an expulsion | Neighbor, or the great ruler | Later |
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

1. **Offers worth looking at.**
   - **1a. The board.** Pins at the asker's seat, three places, weighted by style, with the three rungs; loans from the
     chest. Six types: loan, goods, translation, lessons, a person for the court, news of another lord. Payment or a
     favor at the end, with the three new uses.
   - **1b. Appeals,** together with the redesign's giving rules. The board doesn't wait for them.
2. **They collide.** The tax, the empty post and news of a distant realm; two patrons; heirs; the later uses of a
   favor; an unpaid loan that becomes a debt to recover.
3. **Into the pillars,** with the redesign's steps 2 and 3: trades that earn more, and named achievements.
4. **The barons,** after the engine test v31 §11 calls for.

**With the redesign, the recommended order is:** its step 1; 1a; 1b with its giving rules; then its steps 2 and 3 with
stage 3 here. Stage 1a also works before its step 1, because the level thresholds don't change and
`kehillah_pillar_at_least_trigger` reads them either way.

**Separate and small:** style could also make a fitting crisis likelier when one comes: debtors for Commercial,
religious debates for Scholarly. It should change which crisis comes, not how often.

**Stage 1 works if,** in ten years at Worms, the player often has two offers to compare, passes one up for a
reason, holds a favor at least once, and can say what he was saving it for.

## 10. For whoever builds it

- **Test distance first.** All our contracts have `use_diplomatic_range = no`, which the game's notes say limits the pin
  to a squared distance of 22,500 (150 map units) from home. Mutual aid reaches 722,500 (850 units) and more. Appeals, the
  great ruler and perhaps an overlord's capital need `use_diplomatic_range = yes`. If that fails, the pin can stand
  on our own county, as today's offers do.
- **Pins work for our leaders.** An offered contract has one; none was seen on an accepted one
  ([log](../testing/2026-12-21-fix-pass-live-log.md)). Vanilla's banner on the main screen shows accepted ones.
  The Contracts tab and Patrons list show only for adventurers.
- **An offer never expires by itself.** Vanilla drops it when `valid_to_keep` fails, so it needs our own timer.
  `on_invalidated` also runs when the lord dies, so the opinion loss must check the reason.
- **The window has no Refuse button.** The offer's text should say how long he will wait.
- **Accepting starts a new chain, and saved scopes don't follow.** Keep people as variables on the contract.
- **The prototype holds one chain at a time,** in variables on the leader. Two accepted contracts need them on the
  contract.
- **The loan contract asks for the Modest level today** (`kehillah_band_healthy_threshold`). The Local rung drops that.
- **The loan gives vanilla's strong hook,** usable every five years while he owes. See question 2.
- **Contracts need the DLC that opens adventurers,** as all of ours do (`has_playable_adventurer_dlc_trigger`).
- **Check in the game first:** a loan shows its hook, and that hook pushes a petition through; which neighbors
  Worms gets; and a pin far away can be found from its alert.

## 11. Questions for Daniel

1. **Is the pace right?** Recommended: three offers at once, about one new every seven or eight months, and your
   style's types three times as likely.
2. **Should a loan give only a single-use favor?** Recommended: yes. Otherwise lending beats every other kind of
   help.
3. **Do the rungs in section 6 look right?** They are a first draft of your idea.
4. **Which comes first?** Recommended: step 1 of the pillar redesign, then stage 1a here. It moves the threats that
   make favors matter, so both can be balanced against the same Danger.

## 12. Added after this was written

Added 2026-12-24, after building and playing. Where this and an earlier section disagree, this is right.

| What | Where it came from |
|---|---|
| **An offer says who will mind before you accept:** the lord, the chance that he hears, the opinion and the favor it costs. Only a lord the offer named can blame you | Daniel: "if helping one person will affect your relationship with your local lord or liege that should be clear as part of the contract offer before you accept" |
| **A lord pays from his own gold.** If he can't pay even half, he owes a favor for the rest; if he pays half or more, that settles it. The fee used to come from nowhere | Found in review; the half, in the second review |
| **A Nagid's own ruler asks him for what he does,** more often, and a lie he is caught in costs the office | [Heads of the Jews, and the tribute](2026-12-24-heads-of-the-jews-and-tribute.md), sections 2 to 6 |
| **The other direction:** a ruler you play asks a community for gold, a physician or a teacher | Daniel; [the record](../implementation/2026-12-24-ruler-asks-a-community.md) |
| **A ruler another person plays never sends offers by himself** | Follows from the last one |
| **An unpaid bond** is work the community sets itself, with no lord who pays | Built with stage 2 |
| **At the ruler's own seat** more offers come: 55% a quarter, not 40% | [Heads of the Jews, and the tribute](2026-12-24-heads-of-the-jews-and-tribute.md) |

**How often offers come (section 3), measured 2026-12-24.** About 1.6 a year, and 2.1 at a ruler's seat, for the community a player leads.
None of the additions above slowed it. In a world twenty years old, 63 communities had 2 to 5 lords each who could ask and 7 to 27
different requests open to them (17 in the middle), so nobody runs dry. Raising the chance alone tops out near 2.7 a year, because
a lord waits five years before he asks for the same thing again.

**Section 7 changes with this:** the same favor also founds or saves a Nagid's office, and since the game allows one hook between two
people, a lord who still owes a loan can't also owe a favor. The offer then says so.

## 13. How often, and work for the other communities

Added 2026-12-24 at Daniel's request ("Build all five"), and built the same day. It replaces the numbers in section 3 and
section 12's measured pace, and ends "players only".

Daniel expected "at least a few a year for each kehillah", and asked for a light version for the communities the computer leads,
with its frequency in the player's hands. The question was whether some of their work should be made up. It isn't: **all of it is
real,** with a lord who has that need now.

**Two game rules.**

| Work Offered to Your Community | A quarter's chance | Places | A lord asks for the same again after | Offers a year |
|---|---|---|---|---|
| Rare | 40% | 3 | 5 years | about 1.6 |
| **Normal** (default) | 75% | 3 | 3 years | about 3 |
| Often | 100%, twice a quarter | 5 | 2 years | about 7 |

A ruler's own seat adds 15 points. Up to two are accepted at once, as before.

| Work for Other Communities | For each community |
|---|---|
| Off | None |
| Rare | One every five years |
| **Normal** (default) | One every two to three years |
| Often | One a year |

**What another community does.** Once a year, as often as the rule says, it looks for work the way yours does: the same lords, and
only a need that is true now, and only work it can pay for. There is no pin and no event. The best of its people makes one roll
on the skill the work needs (60%, 4 points for each point of skill above or below what the asker expects, 15 to 90%).

| Work | If it goes well | If it goes badly |
|---|---|---|
| Loan | From its chest, at interest, on the terms a player gets. Never more than half the chest, so for years after the start hardly anyone can | No roll. Whether he pays is seen later |
| Rare goods | He pays, and has something to show | What they were bought for is lost |
| Translation, lessons | He pays, reads a little better, and counts as a ruler they served (Greatness) | He is disappointed |
| A physician or a reckoner | He pays. Their man is away for a year | The same, unpaid |
| News of another lord | He pays | The other lord hears who was asking |
| Taxes, news of a distant realm | He pays | He is disappointed |

He pays from his own gold. If he rules them he sometimes gives his word instead: a favor (35%, and only for two stars or more). A post in another community stays
with players.

**Measured** in [twenty years without a player](../testing/2026-12-24-pillars-and-contracts-playtest.md#work-for-everyone-and-twenty-years-again):
the lords can afford it, and the middle of the Greatness scale moved up a little.

**You hear of it when it was your own lord,** the count of your county or his overlord, and when another community was caught asking
about you. The offers are separate, the lords are shared: a loan or a physician from elsewhere can meet a need before he brings it to you.

**A lord they taught still asks you for lessons.** Theirs are a start, not the language. Otherwise sixty communities would
teach every ruler Hebrew within twenty years. Nobody who reads Hebrew asks for lessons any more.

**Ask Around for Work.** A decision, after the merchants' own: 75 prestige, once in two years, with a place free. Someone
nearby who has a need makes an offer. It says so when nobody has one, and if none comes of it after all, the prestige comes back.

## 14. Favors only for larger work

Added 2026-12-24. Daniel: "limiting favors to 2 and 3 stars is the right call".

A favor is the same at every size, and it was worth far more than a one-star fee of 20 gold, so taking the fee was nearly always
the wrong choice. **Work of one star now leaves gold and nothing else:**

| Where a favor could come from | At one star now |
|---|---|
| The choice at the end of a job, or of another community's post | The fee, or its thanks. The favor is greyed out, with the reason |
| A loan without interest for his word | At interest only |
| Tearing up an unpaid debt | Court, a buyer or his goods. The debt can still be let go |
| A lord who can't pay half | He pays what he has. The offer shows how much that is. At the start 42 of 54 lords can pay it in full, and 6 can't pay half |
| Another community's lord giving his word (section 13) | He pays |

**What stays:** a favor from someone you deceive the lord for, the man at the toll or the ruler you warn. It costs you the job,
so it isn't cheap at any size.

**What this does to a weak community.** Section 6 let the overlord ask on every rung because weak communities need favors most.
Below the third level in every pillar, work no longer brings any. A year after the start 60 of 61 communities stand at the
third level or higher in Stability, so this meets only those that have fallen far.
