**Status:** SUPERSEDED 2026-12-24 by [Kehillah contracts](2026-12-24-kehillah-contracts.md), which merges it. Kept as the record.
Was: PROPOSAL, 2026-12-23, at Daniel's request; nothing here is built or approved. **Revised the same
day** on Daniel's idea: the requests are contracts, and they come from the overlord and from local lords. The
first version said that nothing in the mod gives a hold on a lord. That was wrong; a loan does (section 1).
**Revised 2026-12-24** on Daniel's idea: a request is a contract pin on the map, not a letter event.
Builds on [v36](v36-host-relationship-levers-and-crises.md) (levers and demands),
[v8](v8-task-contracts.md) (contracts), the
[favor contracts prototype](2026-12-21-favour-contracts-proposal.md) and Daniel's ideas in
[contracts as mechanics](../iteration/2026-12-21-contract-mechanics-and-forty-cases.md). If approved, it
answers questions 2 and 3 of the favor contracts proposal and replaces its Courtier chain; the Scholar
and Merchant chains stay undecided. [v31 §7](v31-host-teachings-stances-and-factions.md) stays the design
for the vassal faction. Facts about the build were read from source on 2026-12-23, not live-tested.

# What the lords ask

**In one line:** a few lords near you need things only you can give. Helping one of them can leave him in your
debt, and there is always more than one use for that.

## 1. Why the relationship feels static

- **A lord starts almost nothing unless he dislikes you.** The Lord's Demands need a Cold or Hostile
  outlook. The base chance is then 4% or 10% a quarter, at most once in five years.
- **His goodwill cannot be spent.** Gifts and the Shtadlan's yearly audience move his outlook, which only
  changes odds and modifiers in the background.
- **Worms gets no yearly contract offers.** They come only from the holder of the community's own county, and
  only if he ranks no higher than count (`kehillah_has_task_contract_employer_candidate_trigger`). In
  vanilla's 1066 history the Emperor holds Worms himself. One host does ask for loans already, every three
  years: the king, of a London the player founded. That was live-tested on 2026-09-29.
- **The loan contract looks at the wrong money.** It wants 150 gold in the leader's own purse, which holds
  only his salary. The community's gold is in the chest, and Lend Gold already lends from there.
- **Few things put a lord in your debt.** Vanilla gives a lender a hook on his debtor until the loan is repaid,
  and the mod's loans use that code. Nothing else in the mod does, apart from the debug prototype. A hook
  forces a charter petition through and guarantees refuge in an attack.

## 2. The loop

1. **A contract appears on the map, at a lord's seat.** He needs something, for a reason that is true of him now.
2. **You open it, and accept it or let it lapse.**
3. **News arrives** that changes the picture, and you choose again.
4. **He settles up.** Take payment now, or let him owe you.
5. **You spend the favor**, or lose it: it lapses after ten years, and ends when he dies.

An example at Worms. The Archbishop of Mainz has a fever, and you send your physician. He offers silver, but
you let him owe you. A year later he asks what the Emperor's men say when they pass through your quarter.
Tell him, and you are his man. If it gets out, the lord who sealed your charter knows it too.

## 3. Who asks

A leader deals with **at most four lords**, and the same men come back:

- the **overlord**, who seals the charter;
- the **county's lord**, where he is another man;
- **up to two lords of neighboring counties.**

When one dies or loses his land, his successor takes his place with his own opinion of you. In 1066 the
Emperor is both overlord and county lord at Worms. Archbishop Siegfried holds Mainz and Count Zeisolf holds
Speyer.

| | Overlord | Local lord |
|---|---|---|
| **How often** | About one request in three | The rest |
| **Size** | Large sums, a person for years | Small sums, a few weeks of service |
| **His favor** | Protects your rights | Protects your people |

## 4. What they ask for

| Request | Who | Contract today | Only when | What can go wrong |
|---|---|---|---|---|
| **A loan** | Either | Works; must lend from the chest | He is in debt, or at war and short of gold | He refuses to repay. Lords in your debt already raise Danger |
| **Your physician** | Either | Prototype | He or his close family is ill | The patient dies, and he blames you |
| **A tutor, a translation, rare goods** | Local | Works | As now | As now |
| **A treasurer or interpreter** | Overlord | New | He is in debt, or at war | Your courtier is gone for about three years, is blamed, or stays for good |
| **News** of the overlord or a rival | Local | New | He has a rival, or dislikes his liege | It is found out (section 6) |
| **A tax nobody wants to collect** | Overlord | A council task only | He is short of gold | Grievances against your collectors, which the mod already tracks |

**How each ends**
- **Most contracts:** the payment they give today, or a favor instead of it.
- **A loan:** he is in your debt while he owes, as in vanilla. When you forgive it, he owes you a favor.
  Today, forgiving a loan ends your hold on him.

**Rules**
- **Pace:** one request open at a time, from any of them. After a year's wait, a 20% chance each quarter if some
  need is true. That is about four in ten years. It replaces the present yearly offer for players.
- **Notice:** the offer is a pin at the lord's seat, as an adventurer's contracts are. The mod's offers already get
  one (seen in game, [2026-12-21 log](../testing/2026-12-21-fix-pass-live-log.md)). Clicking it opens vanilla's
  contract window, with his portrait and the terms. Because offers are rare, a message and a top-bar alert announce
  each one. An accepted contract seems to lose its pin, and vanilla's banner on the main screen takes over. The
  Contracts tab and the Patrons list still show only for adventurers.
- **Place:** the pin stands at the lord's capital. Today's yearly offers put theirs on the community's own county,
  which hides who is asking. Accepting needs no journey.
- **Letting it lapse** costs a little of his opinion, never a term of the charter. The window has no Refuse button,
  so its text says how long he will wait.
- **Demands stay events.** A contract is something you can turn down. A Hostile lord demands and does not ask.
  A Cold one sometimes asks, and that is the way back.
- **Everyone is a real character** at one of the two courts. If nobody fits, he does not ask.
- **Any faith.** The needs are the same under a Christian, Muslim or other lord; the wording follows him.
- **Players only** at first. AI communities keep the present system.

## 5. Spending a favor

A favor is vanilla's hook. The player already knows it, it shows on the lord's portrait, and it needs no new
number. Opinion and outlook work as they do now.

| Spend it on | Whose favor | State |
|---|---|---|
| A charter term | Overlord | Works today |
| Refuge, or his men, during an attack | Overlord, county's lord | Works today (a Hostile lord still sends no men) |
| Dropping one of his Demands | Overlord | **New, stage 1** |
| His word against an accusation: the result of a successful plea, without the roll | Overlord | **New, stage 1** |
| Refuge in his town during an attack | Neighbor | **New, stage 1** |
| One more year before an expulsion | Overlord | New, later |
| Somewhere to go after an expulsion | Neighbor | New, later |
| Another community in his land that is in danger | Any | New, later. Nothing is promised in return |
| His backing when you stand for a seat | Any | New, later. Your own board resents the pressure |

Spending is certain. A favor he may refuse is only a better roll, and there are plenty of those.

## 6. What pushes back

- **Two patrons.** Serving one can cross another. If you are found out, the injured lord's opinion falls and any
  favor he owed you is gone.
- **Death.** The favor dies with the lord. An heir who disliked him starts cooler toward those who served him.
- **The barons.** Later, the vassal faction of v31 §7. The overlord must choose between you and them, and a favor
  is one way to hold him to your side.

## 7. The main risk

**If nothing threatens the community, the charter is always the right use, and the choice disappears.** The
[long-game analysis](../iteration/2026-12-19-long-game-analysis.md) put Worms at about 1% a year for any
incident, because Stability cancels the danger that growth adds. Favors will only be tense once danger rises
with success, as [Ambitions and agency §4](../iteration/2026-12-19-ambitions-and-agency-direction.md)
proposes. I would tune the two together.

Two smaller risks:
- **Repetition.** The reason, the person sent and the news must come from the state of the world, so that a
  second loan is not the same story.
- **Transactional tone.** Some help should earn nothing, as with the abandoned wife in the prototype.

## 8. Stages

1. **Lords ask, and can owe you.** The four lords; the four working contracts and the physician; loans from the
   chest; payment or a favor at the end; the three new uses marked above.
2. **The favors collide.** News, the treasurer and the tax; death and the heir; the later uses. The seat waits
   until candidacy itself has been live-tested.
3. **The faction**, after the engine spike v31 §11 calls for.

**Stage 1 works if**, in ten years at Worms, the player is asked about four times by at least two lords, holds a
favor at least once, and can say what he was saving it for.

**To check in the game first**
- A pin at the capital of an overlord far away can be found from the message or the alert.
- A loan to a lord shows its hook on him, and that hook pushes a charter petition through.
- Which counties border Worms, and so which two neighbors it gets.
- A second favor from a lord while one is held. Vanilla should allow only one, so that choice must say so.
- Contracts need the Roads to Power DLC, as all of the mod's do. Without it there are no requests.

## 9. Questions for Daniel

1. **Is a spent favor certain?** Recommended: yes, as a vanilla hook.
2. **Should a loan be the strongest hold on a lord?** From source, the loan contract gives vanilla's *strong*
   hook, which can be used again every five years while he owes. Recommended: no. Make it a single use, so
   that lending does not beat every other kind of help.
3. **Is one request about every two years right?** Recommended: start there and tune by play.
4. **Should danger be raised in stage 1 or straight after it?** Recommended: in stage 1, because the favor
   depends on it.
