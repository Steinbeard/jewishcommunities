**Status:** BUILT 2026-12-27 at Daniel's request ("Please implement all of that"). Checked by reading only: not run through xTiger, no unit tests run, not played.
It changes [the quarter as a place](2026-12-27-the-quarter-as-a-place.md) and [the home community](../spec/2026-11-23-home-community.md).

# Fewer choices, fair rewards, a greeting, and an offer of a home

## 1. At most four choices

Refused choices that still show, and the way out, are counted.

| Event | What can show | Most |
|---|---|---|
| .0001 the street | house, synagogue, market, leave | 4 |
| .0002 the households | teacher, merchant, guard, back | 4 |
| .0004 the table | story, argument, listen | 3 |
| .0005 a household joins | one answer | 1 |
| .0006 the leader's house | the table, a household, a place for me, leave | 4 |
| .0007 the synagogue | what is going on today, pray quietly, leave | 3 |
| .0008 the market | what is going on today, provisions, ask about an errand, leave | 4 |
| .0009 a place for me (new) | who leads after him, make it my home, back | 3 |
| .0010 the errand (new) | letters, wool, back | 3 |
| kehillah_home.0001 the offer (new) | accept, decline, keep the old home | 3 |

- **Synagogue:** being called to the Torah, the sermon and the women's bench are now things that may be going on, not choices that are always there. The sermon needs Learning 8.
- **Market:** paying and haggling are one act. Something brought for this community takes the place of buying provisions. A traveller carries one errand at a time.
- **Eldad and Petahiah:** their own lines moved from the street to the leader's house. Each takes the place of asking for a household until it is done.

## 2. Rewards

**The gate was already shared.** The quarter is opened only from the town square of the base game's Visit Local Settlement. That decision has no cooldown of its own: the base game puts one on each thing done there, usually 90 days. So the acts share those, both ways:

| In the quarter | Shares the base game's cooldown for |
|---|---|
| an evening at the leader's table | the tavern's storyteller (`1031_has_storied_recently`) |
| anything in the synagogue | an hour in the church garden (`1045_contemplated_garden_recently`) |
| arguing about the price | persuading the supply merchant (`1010_has_convinced_recently`) |
| a scene in the market | nothing similar there, so its own of the same 90 days (`kehillah_visit_market_recently`) |

While one runs, the page can still be played, but it gives no Prestige, Piety or lifestyle experience. Opinions, losses and the talk in the street stay. Paying the stranded man's fare always gives its Piety, because it costs gold. The limits of one year for each community stay.

| Reward | Was | Is |
|---|---|---|
| Story at the table, won | medium Prestige | minor |
| Argument at the table, won | medium experience, minor Prestige | medium experience, the leader's respect |
| Tenth man; reading the Torah, won | medium Piety | minor |
| The fare (10 gold) | medium Piety | minor |
| Sermon, won | medium Prestige and Piety | minor of each (and lost: minor, was medium) |
| Scroll, won | medium Prestige | minor |
| Women's bench, won | minor Prestige, medium experience | medium experience |
| Quiet prayer | minor Piety | miniscule |
| Letters delivered | 25 gold, minor Prestige | `minor_gold_laamps_value` (15 early on), as a harvest in the church garden |
| Wool, cost 40 | 90 or 25 | cost plus or minus `minor_gold_laamps_value` |
| False silk found out | 20 gold | `minor_gold_laamps_value` |
| Provisions | 0.018 a point; won 0.6 of it, lost 1.3 | 0.02 a point as in the town; won the full price, lost 1.3 |
| Provisions, won, where he ate within the year or is at home | | 0.75 of the price |

Not changed: a household still costs minor gold, once in three years for each community. Eldad's and Petahiah's stories keep their rewards.

**Changed 2026-12-30, Daniel's request (too cheap). Not played.**

| Price | Was | Is |
|---|---|---|
| A household | `minor_gold_value`: 10 gold for nearly every camp, because it follows income | `major_gold_laamps_value` x 2.5: 60 in the tribal era, then 75, 95, 135. One good recruit in the base game's tavern costs about 50 to 75 |
| Provisions | 0.02 a point: 500 for 10 gold | 0.04 a point: 500 for 20, 15 for a guest they know, 26 after a lost argument |

The town's own supply merchant (base game) still asks 0.02 a point, 30% less in a city. The rest of the visit was looked at and left: wool wins or loses 15 on 40, letters pay 15, and the table and the synagogue give minor rewards behind the base game's cooldowns.

## 3. The greeting

`kehillah_visit_know_visitor_effect` finds out once in a visit who the visitor is and saves `scope:kehillah_visit_greet`. The first that holds:

1. **A claimant whose movement runs** (`kehillah_ms_claimant_trigger`): under a ban; this community supports him; refused him; was warned off or withdrew; waits; has not answered (`kms_in`, `kms_answer`, `kms_warned`, `kms_withdrew`).
2. **Under a ban:** Niddui, or the full ban.
3. **The leader's tie to him:** rival; spouse, child, parent, sibling, kin; the family of his spouse; teacher, pupil, study partner, fellow student, friend (`kehillah_tie_effect`); an opinion of at least 50, or at most -40.
4. **Another rite:** a Karaite among Rabbanites; a Rabbanite among Karaites; a near rite (same faith, divergence under 45); a far one.
5. **The House of David:** the trait `ben_david`.
6. **A sage:** the author of a book in this community's library, named; an ordained rabbi; Learning 16.
7. **Fame:** Prestige level 3 or more; or 1 or less, with a dynasty below level 3.

Points 4 to 7 are left out where he has eaten within the year: they know him.

- **Opinion:** once in a year the leader takes to him (+10, "Welcome Guest") or against him (-10, "Unwelcome Guest") for three years. Near rites, ties, a waiting community and an unknown man change nothing.
- **The table** is refused, with the reason, to a rival, to a man under a ban, and to a claimant this community refused. The closing words at the gate and the welcome in the house follow it.

## 4. The home community is offered

- **When:** each season, as before: a merchant's seat is in the community's county, or an adventurer has spent four seasons there. A player gets `kehillah_home.0001`. The computer's travellers still join by themselves.
- **Not** in prison, at war, on a visit to a town or its quarter, or with the offer still open. The next season tries again.
- **Declined:** that community does not ask for five years. He can still ask for it himself in the leader's house.
- Homes in old saves are not touched.

## Left out

- **Landmark works.** The author line knows only books written in play as objects. The famous works that the mod knows by name keep their authors in a variable for each work, and asking all of them at the gate is too much.
- **Merchants** cannot open the quarter: Visit Local Settlement is for adventurers. The home offer does reach them.

## Console

As an adventurer, in a save you can throw away: `event kehillah_visit_debug.<n>`. All use the nearest community.

- **.10** supported claimant, **.11** refused, **.12** waiting, **.13** warned off, **.14** banned. **.15** under a ban and no claimant.
- **.16** friend, **.17** rival, **.18** teacher, **.19** pupil, **.20** liked, **.21** disliked.
- **.22** same rite, **.23** Karaite, **.24** Minhag Yerushalmi. **.25** House of David, **.26** rabbi, **.27** author, **.28** learned, **.29** famous.
- **.30** logs the greeting.
- **.35** the offer of a home, **.36** the same with a home elsewhere.
- **.40** clears the cooldowns, the marks, and most of the facts. The rite, the House of David, ordination, Learning, fame and teachers stay.

Facts add up, and the first in the list wins: run **.40** between two of them.

## To look at in the game

1. Each greeting once: does it read well after the first sentence, for a woman leader too? Is the opinion in the leader's list?
2. **.11, .15, .17:** is the table greyed out, with one plain reason?
3. The synagogue and the market on several days: never more than four choices?
4. Hear the storyteller in the tavern, then sit at the leader's table: the story shows no Prestige. And the other way round: the storyteller is on cooldown.
5. **.35 and .36:** do the tooltips say what a home means? Decline, and run `event kehillah_home_debug.2`: nothing should come.
6. Is `error.log` quiet while each page is open?
