**Status:** BUILT 2026-12-24 at Daniel's request ("please build all steps, playtest and ... iterate until the system
feels solid"). Records what stage 1b of [Kehillah contracts](../spec/2026-12-24-kehillah-contracts.md) (its section 9)
and the giving rules of the [pillar redesign](../spec/2026-12-24-three-pillars-three-behaviours.md) (its section 5.3)
really do, and where they depart from the specs. Supersedes [Mutual aid](../spec/2026-11-20-mutual-aid.md) wherever that
speaks of shares, reputation, the "Name for Giving", letters to the player or reminders. Seen in game,
and soaked for four and a half years as an observer: of ten needs that opened among sixty communities five were met, one
ended by itself, two lapsed and two were still open. Two were small ransoms that nobody gave to.

# Appeals for help, and giving: what is built

## An appeal is a pin on the map

- **When another community is in need, its appeal stands on your map,** with a message and the notice "An Appeal Is
  Waiting". One at a time, whatever is on the lords' board. It waits a year.
- **Taking it up asks one question first:** what do we send, and who pays for it?
- **Before the gold goes, news comes that changes the picture:**

| The need | The news | The choice |
|---|---|---|
| A captive | The captor wants a third more, because the Jews are collecting | Pay; hold to the old price, as the Mishnah rules; or send your spokesman to bargain |
| Poverty, where the leader is a doubtful man | Someone there writes behind his back: the last gold never reached the poor | Send it to him; hand it out in the street; or ask him |
| Poverty | Flour costs three times as much there | Silver; a cart of flour; or sell it to them at half price |
| A struck town, exiles, refugees | One of them wants to come to you | Take them in; pay their road to a third town; or tell them to stay |
| A young community | None of them can read from the scroll | Send someone of yours; teach two of their boys; or only the gold |
| Nothing fits | The purse goes | Write everyone's names, or apologize that it isn't more |

- **Refusing costs you with the one who asked,** and stress if you are generous or compassionate. Never answering costs the
  same grudge, a little deeper. Nobody else hears of it.
- **If the need ends another way,** or our leader dies on the way, the gold that the chest paid comes home.

## Who gives, and who pays

- **A usual gift** is 10, 25, 50 or 75 gold by Affluence (Struggling to Wealthy), and grows with the era.
- **Two ways to pay:** from the chest, or a collection. The families cover a third at Modest, two thirds at Comfortable
  and all of it at Wealthy. The second collection in a year brings half as much, and the third nothing.
- **Every gift gives Piety,** three for each gold, and twice that from a poor community. Greatness is no longer given.
- **Who is asked:** communities at Modest or better. A Comfortable one is asked from twice as far, a Wealthy one from anywhere.
- **Who answers us:** each community weighs what its leader thinks of ours, and those we helped in the last 20 years come
  first. Refugees also go first to a town they once helped.
- **Young communities ask too:** in their first 15 years, while Struggling or Destitute. A gift brings an ally.

## At our own door

- **Someone hungry** at the door, more often in a rich town. Feed him, send him on with silver, or not. A guest you ask in
  may turn out to be somebody, and stay.
- **Yissachar and Zevulun:** one of ours wants to learn for three years. Pay, and he comes back with a book that has your
  name on its first leaf.
- **The emissary from the Land of Israel** comes once in ten years or so, twice as often to a rich town. Half as much Piety
  again as any other gift, and sometimes a book.

## Gone

The "Name for Giving" with its four modifiers and its concept; the shares and weights; the letter event and the yearly
reminder; Greatness for giving.

## Departures from the specs

- **The poor give too.** The spec has Destitute and Struggling communities asked only at the door. They can still answer
  an appeal through the Send Aid interaction, with a small gift and double Piety.
- **AI communities collect too,** by the same shares, with no event. Their chests hold about ten gold, so the chest adds at
  most half of what is in it. When they gave from the chest alone, ten of twenty-six needs were met.
- **Relief still gives the needy community Affluence points** (`kehillah_aid_relief_prosperity`). Step 2 of the pillar
  redesign takes them out with all the others.

## For whoever builds next

- **Tests:** `event kehillah_aid_debug.11` to `.16` open one need of each kind near by, `.20` sends someone to the door,
  `.21` a learner, `.5` the emissary, and `.8` writes the sums to debug.log.
- **People travel as variables on the contract,** as in stage 1a. The town names are scopes of provinces, so a text says
  Speyer and not Kehillah of Speyer.
- **The gift's sum lives in** `scope:kehillah_gift_sum` until it is gathered, and in `kehillah_ct_sum` on the contract after.
