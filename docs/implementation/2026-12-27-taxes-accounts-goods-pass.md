# Taxes, accounts and goods: a tuning pass

**Status:** built 2026-12-27 to 28 by reading only. Not linted, not played. It follows
[the contracts, rebuilt](2026-12-27-contracts-rebuilt.md) and uses the principle of
[the scholarly contracts](2026-12-27-scholarly-contracts-redesign.md).

A tester played the three kinds by hand as a leader strong in learning and stewardship. Five of eleven
scenes had one plain answer, every martial and intrigue option stood at 15 to 25 percent for the same reward,
squeezing a town had no consequence, and towns did not remember.

**The principle.** Each option pays in a different coin and gains a different thing: gold from the chest,
weeks, the fee, the lord's or a person's opinion, a favor, the memory of a town, Stability, stress by trait.
An option with a skill gains something the others do not (a larger fee, time, fear, a friend, a clue). For most
martial and intrigue options the leader sends whoever of his people is better at it than he is; if nobody is,
he does it himself. Wounds fall on whoever stood there.

## The scenes

"Well" and "badly" are steps of how the work goes. "Time" is 20 to 30 days, a smaller fee and a little of the
lord's opinion (more in a war). "Squeezed" and "spared" are explained below.

### Goods (6 scenes reworked, 1 kept)

| Scene | What was wrong | Now |
|---|---|---|
| 1111 the sample | supper was free; three rolls, one best | look: roll, a failure costs gold. Supper: gold, roll, a friend. The community's leader chooses: certain, he holds a favor over us. Look at night: roll, larger fee, or an angry host and an enemy |
| 1112 the price goes up | paying too much was free | walk away: roll, larger fee, or gold. Ask why: roll, a friend, or trouble. Wait: certain, time. Pay: certain, much gold, early |
| 1121 packed without me | one best | open them: time, roll without risk. Make him sign: roll, or trouble. Load as they are: early, perhaps trouble. Frighten him: the host's opinion; fear, or an enemy. New text if the bales were already wet |
| 1122 the gate | one best | the letter: small toll, roll. The lie: roll, free and early, or trouble. Pay: gold, certain. The ford: time, certain, perhaps trouble |
| 1131 the steward inspects | the truth was free | the truth: smaller fee, certain. Compare: roll, larger fee. A present: gold, certain, his good will |
| 1132 a cheaper seller | paying was a loss in prose | teach him: roll, his opinion. A false offer: roll, larger fee, or caught. Take the low price: much smaller fee, certain, his opinion |
| 1191 wet bales | nothing | unchanged, except the picture |

### Taxes (6 reworked, 1 kept, 2 new)

| Scene | Now |
|---|---|
| 1211 the wet roll | count the houses: time, roll. The inn: gold, roll, a clue about the clerk. Believe them: smaller fee, town spared. Full tax: certain, early, town squeezed |
| 1212 paid already | after the thief: roll, very well, or time lost. Compare seals: time, roll. Pay for them: gold, spared. Pay twice: squeezed |
| 1221 the mill | unchanged, except that the town remembers |
| 1222 every door is shut | talk: roll, or trouble. Wait: certain, time. Break a door: squeezed. A fifth less: much smaller fee, spared |
| 1231 the ruined harvest | wool: roll. A year's delay: roll on the lord. Pay for them: gold, piety, spared. The seed: squeezed, Prosperity, stress. "This summer" only from August; else "last summer" |
| 1232 the clerk's bag | look at night: roll (better with the clue), a friend or an enemy. Count before witnesses: time, roll, he is proved a thief. Half for us: gold, and he may talk. Until morning: he is grateful, nothing gained |
| 1291 the narrow road | names the town, the squeezed one if there is one. Stand there: roll, fear, or a wound. Talk: roll, or a wound to the leader. Give it back: badly, but the town is at peace with us |
| 1213 new | a town we squeezed. Repay it: gold. Find the animals: roll. Break doors again. Take half and make peace: smaller fee |
| 1214 new | a town we treated fairly has the money ready, less a fifth. Accept it, pay the fifth, ask for it, or take it |

### Accounts (3 reworked, 1 tuned)

| Scene | Now |
|---|---|
| 1911, 1921 | the books: time, and what is found is proof (larger fee). The servants: a few coins, roll, early, or trouble. Supper: gold, roll without risk, the steward's good will. 1921 also has "I have seen enough" with a clue (early), or a bluff without one |
| 1931 who took the silver | the choice is unchanged. Accusing the steward costs his opinion; the cellarer accused wrongly stays our enemy; naming the thief with proof from the books adds to the fee |
| 1991 the stolen page | write it again: time. A bluff at breakfast: roll. Ask for a locked room: the lord's opinion |

## Consequence

- **Squeezing** (kehillah_job_county_squeezed_effect): the county modifier as before; the town remembers for 25
  years; its own lord likes us less; Stability falls; trouble on the road is even odds the first time and certain
  the second (once in a job). "The Narrow Road" then names that town. In "What Is Owed" the lord speaks of the
  complaints: greedy, callous or sadistic lords are pleased; compassionate, just or generous ones mind much; others mind
  if it was two towns.
- **The clerk.** Proved a thief, he stands between two guards in "What Is Owed", has lost his post, and is gone
  afterwards. If we took half, he may (35 percent) have told the lord, who then holds it against us.
- **The fee** moves between 0.5 and 1.6 of what it was: how well the work went, what was given away or gained,
  weeks lost or saved. The tooltip of the answer says why. Other kinds of work pay as before.

## Memory

On the county, for 25 years: kehillah_job_tax_memory (flag town_squeezed, town_spared or town_fair),
kehillah_job_tax_who (the community's title), kehillah_job_tax_year. Every town scene ends by setting it. Every
town scene has a line for it, different within three years, and rolls against a town are easier or harder by it.
The lord's three towns are now drawn by weight (near us, near each other, and towns that know us are likelier)
instead of always the nearest three.

People made for a job stay if we made a friend or an enemy of them (kehillah_job_knows_us on him,
kehillah_job_known_goods, _taxes and _audit on our title). A clerk or cellarer joins the lord's court. The next
job of that kind for that lord, or in that town, meets him again.

On the contract: listed at the head of common/scripted_effects/kehillah_job_coin_effects.txt.

## Costs now charged

The supper, the wine at the inn, the coins for the servants, the tolls, the bad bargain, the steward's present.
An overcharge comes out of the fee if the chest is empty. The goods themselves are bought with silver that the
lord's messenger brings, and "Who Goes?" now says so.

## Also

- "A Dealer in Books" waits until the buyer is at home and at no activity (kehillah_book_merchant.0002), and so
  does the lord's third-job letter (kehillah_job.0911).
- "Who Goes?" no longer shows a person whom the text does not name, nor a season for the taxes. The seller of the
  goods no longer stands in the lord's hall.

## For tests

Console, with the job in hand (offers: kehillah_work_debug.32 goods, .35 accounts, .37 taxes):

- kehillah_work_debug.70 squeezed, .71 spared, .72 fair, .73 forgotten: the three towns and the one he stands in.
- .74 the clerk proved, .75 he told of our half, .76 one town squeezed, .77 two: "What Is Owed".
- kehillah_work_debug.<scene>, for instance .1213: that scene, for all twenty of these kinds.

## Look at first

- The odds with a courtier sent, and whether the names of options with two texts show.
- That "What Is Owed" does not grow too long after a squeezed town and a talking clerk.
- That the three towns drawn are within a sensible journey.

## Left

- The steward found guilty does not lose his seat on the lord's council; only the text says so.
- An innocent cellarer whom the lord put out on our word returns to that court, so that we can meet him again.
- A person who was sent in our place leaves no memory in a town.
- "A letter from home" (kehillah_learned.0130) belongs to the scholarly contracts and was not touched.
- kehillah_arrival.1 also comes to a leader who is on the road; it is not one of these files.
- The half fee for work that went only fairly is still 40 percent.
