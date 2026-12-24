**Status:** PARTLY BUILT 2026-12-24. Daniel: "Please also actually implement the Nagid and ruler-side contract
implementations before playtesting, so we can capture whether our first attempt works." **Built:** sections 2 to 6, with the
recommended answers to questions 1, 2 and 3; see [what was built](../implementation/2026-12-24-nagid-at-court.md). **Not built and
not approved:** the tribute (7), the barons (8), Jewish realms (9), new powers for a Nagid (question 5). "Today" below means
`master` at e306d2e7, before this was built. Numbers are first drafts.

**Revises, for the built sections:**
- [The Nagid](2026-10-30-the-nagid.md): section 8 (who pays the fee), section 9 (what the office gives its
  community) and section 10.3 (how a Nagid falls).
- [The Exilarchate](2026-12-06-exilarchate-and-geonim.md): adds to section 11.8. The election and the confirmation stay.
- [Kehillah contracts](2026-12-24-kehillah-contracts.md): sections 4, 5 and 7, with new rules for a leader who serves
  a ruler.
- [v31](v31-host-teachings-stances-and-factions.md): section 7.2, with one new demand.

# Heads of the Jews, and the tribute

**In one line:** the leader who speaks for the Jews at court should be known for it, be used by his ruler, and have
something to lose there.

## 1. What is missing today

| | Today | Problem |
|---|---|---|
| **Greatness** | The office gives none. The head of a rite gives 80 | The Nagid's 40 Greatness and 20 Stability went with the old breakdown lines, and nothing replaced them |
| **Baghdad** | "The Exilarchs sit here", 200, at every start | It is wrong in 1066 and 1178, when the office has lapsed. It also stays if the office moves |
| **Contracts** | They don't know the Nagid | A ruler whose Nagid is his physician can ask for a physician as if he had none |
| **Crossing his ruler** | The same cost as for anyone | A man at court should have more to lose |
| **Favors** | None helps with either office | It is an obvious thing to spend one on |
| **The Nagid's fee** | Paid from the leader's own purse, and never more than is in it | The purse holds little more than his salary, so a ruler may confirm him for almost nothing |
| **Tribute** | 20% or 30% of the chest's income, and a quarter more on top while the realm has a Nagid | No pillar shows it |

**What already works and stays:**
- Capital communities are offered more work (55% a quarter instead of 40%).
- The Nagid shields his own community and the realm's others when violence comes.
- A ruler counts a Nagid in service as a Jew at his court, which warms his outlook.
- The Standing gates still fit: 700 for a ruler to found the office himself, 400 to hold it. No community starts at 700.
  In the session's latest test games, 7 to 16 of 60 had reached it some years in.

## 2. Being known for it

**Decided for the Exilarch and the Gaonate.** Daniel, 2026-12-24, to the pillar session: "Instead of making baghdad always
have the exilarch bonus as a static bonus, let's make it dynamic based on the ruler ACTUALLY holding the exilarchate.
Likewise for a gaonate (replacing the head of rite bonus with a slightly stronger bonus)."

- **The pillar session is building that part** and sets the amounts. This document no longer proposes any for them.
- **Baghdad's fixed 200 goes.** Its fame then comes from who really sits there.
- **Heads of rites keep their bonus.** Daniel, the same day: "I don't want to totally drop head of rite, just replace the bonus
  with the stronger gaon bonus if the community is a gaonate." So Rabbenu in Ashkenaz still counts.
- **An Exilarch counts from the day he holds the title,** confirmed or not. Daniel: removing it until then is "too
  complicated".

**Still proposed: the Nagid,** in the same way. One line on the Greatness record while the leader holds the office:

| Office | Greatness | The line |
|---|---|---|
| Nagid | 40 | "Our leader is Head of the Jews of [realm]", with the office's own name for that court |

- **An Exilarch doesn't get both.** He is also Nagid in his host's realm, so only the higher one counts.
- **It goes when the office goes.** That is a fall with a name, as the record requires.
- **No Stability.** Stability is now about the community's own life. Being dismissed still costs some, as today.

## 3. The ruler asks his own man first

**He doesn't ask for what he has. He asks more often for what his man does.** This applies only to the ruler who
confirmed him, and only while he serves.

| His service | No longer asked for | Asked for twice as often |
|---|---|---|
| Physician | A physician | Hebrew lessons, translations |
| Treasurer | A treasurer | Collecting taxes |
| Envoy | – | News of another lord, news of a distant realm |
| Vizier | A treasurer | Collecting taxes, news of another lord |
| None | – | – |

- **The number of offers doesn't change,** only which kind comes.
- **Leadership style still weighs** three times on top of this.
- **The text should know him.** Where the lord is his ruler, one line of the offer speaks to a man he sees every week,
  not to a stranger.

## 4. Something to lose

Working for an enemy or rival of the ruler he serves can cost him the office. It uses the existing event where the injured
lord hears of it (`kehillah_work.0190`), so there is no new one.

| His answer | Today, for anyone | Also, for this ruler's Nagid |
|---|---|---|
| "We work for whoever asks" | −25 opinion, and any favor is gone | Nothing more |
| A gift | −10 opinion | Nothing more |
| A denial that is believed | As today | Nothing more |
| **A denial that is caught** | −40 opinion, and any favor is gone | **He is dismissed** |

- **Lying to the man you serve is what ends it.** Honesty costs opinion and keeps the post.
- **A favor saves him.** If the ruler owed him one, it is spent and he keeps the office. The favor is lost in that case
  anyway, so this gives it a last use.
- **It must be said before accepting.** The offer names the ruler, says that he serves him, and says what is at stake. This
  is Daniel's rule for all contracts: "if helping one person will affect your relationship with your local lord or
  liege that should be clear as part of the contract offer before you accept."
- **AI rulers can then dismiss a man,** which today only a player ruler can do. This would be the one cause at first.
- **The Exilarch isn't dismissed,** because his office is inherited. He goes back to awaiting confirmation, which exists
  already: his powers sleep, and the office lapses after three years if no ruler confirms him.

## 5. Favors

| Spend it on | Whose favor | What it does |
|---|---|---|
| Founding the office of Nagid | The ruler's | He agrees. The conditions still hold: his capital's community, Standing 400, a qualified leader, a law that allows it |
| Confirming or restoring an Exilarch | The ruler's who would confirm him | He agrees. The cost and the other conditions stay |
| Keeping the office after a lie | The ruler's | Section 4 |

- **Spending is certain,** as everywhere else in contracts.
- **Both are new buttons on what exists,** the petition and the audience. The charter petition already works this way.
- **No new favor for tribute.** A favor can already change a term of the charter, and the tribute is one. Under a Muslim
  lord the jizya can be eased from Heavy but never waived, and that stays.

## 6. Who pays for the office

- **The Nagid's fee comes from the chest,** like contract stakes and ransoms since today. The amount stays, doubled under a
  Cold or Predator lord, and never more than the chest holds.
- **The Exilarch already works this way:** his gift and the cost of restoring the office come from the community's funds. The
  Nagid's fee can use the same effect (`kehillah_pay_communal_funds_effect`).

## 7. Tribute

**Show it on Affluence, without moving every community.** Nearly all charters start at the customary rate, and the
pillars were balanced with it. So Customary counts as nothing, and only a change from it shows:

| Tribute | Affluence | The line |
|---|---|---|
| None | +20 | "The lord asks no tribute" |
| Customary | 0 | Not shown |
| Heavy | −40 | "Heavy tribute to [lord]", or the jizya under a Muslim lord |

- **The tooltip** gives the gold paid in the last quarter, and the Nagid's extra where there is one.
- **What paying buys.** A ruler already counts a prosperous community as revenue when he reviews his policy on the Jews.
  Count the tribute too: the larger it is beside his own income, the less he wants to restrict or expel. Then paying more
  is also some protection, and a Heavy tribute is not only a loss.
- **Contract pay seems to go untaxed,** because the tribute is a share of regular income. Recommended: leave it so. Work
  for lords is then worth more than the same gold from trade.
- **No communal tax.** The pillar redesign recommends leaving it out (5.2), and this gives no reason to bring it back.

## 8. The barons (contracts stage 4)

Stage 4 is not built and still waits for its engine test. When it comes, it should know the Nagid:

- **A new demand, "Dismiss your Nagid",** after debt relief and before restriction. It is made only where a Nagid serves,
  and it is the cheapest thing for a ruler to give up.
- **Power draws envy, medicine doesn't.** A Vizier or Treasurer gives the barons a reason to join. An Envoy gives a small
  one, and a Physician none. So a safer post is a real choice.
- **Granada is the model.** Joseph ibn Naghrillah was a vizier. The authored 1066 chain stays as it is.

## 9. Jewish realms: a rule for now

Daniel, 2026-12-24: "I think we should avoid too much work for Jewish communities in a Jewish realm for now, since I think
the focus at that point should [be] the landed Jewish rulers."

- **Communities already in a Jewish realm stay and work as they do today.** None is removed.
- **Nothing new is built for them.** Contracts keep leaving out Jewish lords, and there is no "king against community" play.
- **The work goes to the landed Jewish ruler** instead (ROADMAP, Track B).

**Later, NOT APPROVED for building.** Daniel: "Maybe we could flavor counties as kehillot for landed Jewish rulers and have
communities convert to their landed version when under direct Jewish rule. But not sure we need to build that now."

- **Flavor:** a county held by a Jewish ruler is called a Kehillah, with fitting names for its holder.
- **Conversion:** the community becomes part of that county. Its library, yeshiva, court and record must move with it. A
  community's library belongs to its own title today, and a landed ruler's to a temple holding.
- **To settle then:** who leads when a Jewish count already holds the county (suggested: the count, with the old leader as
  his rabbi or judge), and whether a player may refuse (suggested: yes, and only AI communities convert by themselves).

## 10. Order of work

1. **Small repairs:** the Nagid's Greatness line and the fee from the chest. (The Exilarch's and the
   Gaonate's lines are already being built with the pillars.)
2. **Contracts know the Nagid:** sections 3 to 5, with the warning in the offer.
3. **Tribute on Affluence,** and as a reason to keep the Jews. Then a census, because it touches every community.
4. **The barons' demand,** with contracts stage 4.

**It works if** a Nagid player at Granada gets offers that fit his post, turns one down because of the ruler he serves, and
can say what the office is worth to him.

## 11. Questions for Daniel

1. **Is a caught lie the right way to lose the office?** Recommended: yes. The other way is that any work for his ruler's
   enemy risks it, which is harsher and may just teach players to refuse such work.
2. **Is 40 Greatness right for a Nagid?** Recommended: yes, as it was before the redesign, and below an Exilarch or a Gaon.
3. **Should a favor be enough to found the office of Nagid?** Recommended: yes, because only a capital community can ask.
   The other way is that it only helps, like the ruler's opinion does today.
4. **Should the tribute protect you?** Recommended: yes, a little. Otherwise the best tribute is always the lowest.
5. **Should an ordinary Nagid's powers grow too?** This proposal gives him no new ones. The Exilarchate spec lists ideas
   for the Exilarch in 11.7, such as pleading with foreign rulers, and some could suit both.
