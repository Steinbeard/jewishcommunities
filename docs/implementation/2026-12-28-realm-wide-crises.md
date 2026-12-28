**Status:** built 2026-12-28 by reading only. The validator shows no new error or warning. **Not played: nothing here has been seen in the game.** Builds stage A of [the proposal](../spec/2026-12-28-realm-wide-crises.md) as [the evaluation](../spec/2026-12-28-realm-crises-evaluation.md) recommended and Daniel approved. What is not built is listed at the end.

# Crises of a whole realm

## Stage A: one decree, one plea, one answer

The badge (the ghiyar under Islam) and the servants' decree are laws of a realm. A single town no longer has one of its own. One `kehillah_decree` situation holds every community under the ruler; a realm with one community plays the same crisis alone.

### How it begins

- **A computer ruler** rolls once a year (`kehillah_realm_act.0001`), when a community lives in his realm, no decree is being answered, and ten years have passed since the last one was settled.
- **A player ruler** never rolls. He passes the law under *Decrees Against the Jews* on his laws tab. The law proclaims the decree; the communities then answer it. The old event that offered him a drafted decree (`kehillah_decree.0100`) is gone.

### How it runs

1. **Proclaimed.** Every community signs one common plea. One community speaks for them: the Nagid's, or the one in the ruler's capital, or the one with the best Shtadlan. A leader may promise silver, let the ruler hear that his people would leave, or (for the mark) buy his own household free. Computer leaders choose at once.
2. **The hearing**, at the first month's end after 60 days. A computer ruler draws one answer for the realm. The points in the three bars are the weights, and his own mind is added. A player ruler decides in `kehillah_decree.0110`.
3. **The verdict**, one for all: enforced, laid aside for a price, or withdrawn. Promised silver leaves each chest only if the decree is laid aside.
4. **Closed**, thirty days later.

### How it ends

A repeal, a new lord's review and a refused petition now each count once and reach every community of the realm. A player ruler returns the law to *No Decree*. A community that leaves the realm, or whose years run out, is still freed alone.

### What one act does once

The faith's pressure, the realm's record, the news to players elsewhere, the stirring of messianic hopes, the chance that the settlement law hardens, and every change in the ruler's outlook. Each used to happen once per community.

## Choices and departures

- **The hearing runs for every realm**, also where no player lives. The evaluation suggested a hidden roll there. One path is simpler to test.
- **The bars do not decide by themselves.** Their points weigh in the ruler's answer, and the answer fills one bar. Before, the first full bar won.
- **A community in a crisis of its own** when the decree is read is bound by the verdict but cannot answer. Its player gets a line in the feed, and the verdict event.
- **A community founded or moved in later** is not under a standing decree.
- **The year of quiet after a crisis** goes only to communities led by a player. Otherwise one decree would still every other crisis in the realm for a year.
- **The two decrees have one law group** with four laws: none, servants, the mark, both. For a computer ruler the law only shows what is enforced; script keeps it in step (`kehillah_decree_law_sync_effect`).
- **"No Decree" must stay the first law** (index 0): in an older save, a ruler gets the first law of a new group.
- **A promise of silver is not checked again until it is collected.** A chest that has emptied by then pays nothing, and the decree is laid aside all the same.
- **Goodwill can still lift a decree through any one leader**, so a realm with many communities has more chances.
- **The town's quarterly roll** lost both decrees; their weight went to "only talk", so the other incidents come no oftener.
- **Law icons** are copies of the settlement law's.
- **Older saves:** a decree under way becomes a realm decree with one community. A reserved one is dropped.

## Every number

| What | Value | Where |
|---|---|---|
| Base chance a year | 1.5% | `kehillah_realm_act_values.txt` |
| Church pressure (average Danger from teaching and crusade) | a tenth of it is added | same |
| Head of the ruler's faith | hostile +2, cold +1 | same |
| Ruler's outlook | hostile x2, cold x1.5, well-disposed or better x0.5 | same |
| Highest chance | 8% | same |
| Christian badge from | 1215 (was 1110) | same |
| Which decree | ghiyar 10; badge 20 and servants 10 | `kehillah_realm_act_effects.txt` |
| Rest after a verdict or a repeal | 10 years | `kehillah_decree_values.txt`, `kehillah_decree_repeal_values.txt` |
| Hearing, backstop, verdict | 60, 120, 30 days | `kehillah_decree_values.txt` |
| Toward Enforced | 15 at the start; 4 to 24 a month from the clerks | same |
| Toward Withdrawn | 20, +3 a community (15 at most); the speaker 1 to 25 | same |
| Toward Laid aside | 15 a share (four count), 10 a warning (two count); alone 40 and 25 | same |
| The ruler's mind | enforced: hostile +20, cold +10, zealous +15, stubborn +10, his own idea +15, his chaplain's +5. Laid aside: greedy +20, in debt +15, merchants' idea +15. Withdrawn: protective +20, well-disposed +10, cold -10, hostile -20, just +10, compassionate +10, zealous -10 | same |
| A share of silver | the small bribe; alone, the full bribe | same |
| Outlook | withdrawn +3; enforced after a warning -5 | same |

**Expected frequency** (reckoned, not counted): about 1.5 to 2.5% a year for an ordinary Christian ruler, less than 1% for a friendly one, 5 to 8% for a hostile one with a hostile head of faith. With the ten years' rest, that is about one decree in a realm every 40 to 60 years, and one every 20 to 30 under hostile rulers.

## What a tester should look at

Console: `event kehillah_realm_crisis_debug.N <character id>`, on a ruler or on a leader under him. **.1** the mark, **.2** servants, **.3** the hearing now, **.4 .5 .6** enforced, laid aside, withdrawn, **.7** close, **.8** state in `debug.log`, **.9** the yearly roll with its chance, **.10** ends the rest.

1. `.1` in a realm with several communities: one situation, named for the realm, with every leader in it; each player leader gets the opening event. No new lines in `error.log`.
2. The same in a realm with one community: the text says we are alone, and the promised silver is the larger sum.
3. The option tooltips show catalysts and the sum of silver, and nothing blank.
4. `.3`, then each of `.4` to `.6`: one verdict for all. After "laid aside", each chest that promised has paid, once. After "enforced", every community wears the mark.
5. The verdict event names the one who spoke.
6. `.7`: the situation is gone a day later, without a crash, and nobody still has its alert.
7. As a Christian or Muslim ruler: the law group is on the laws tab, starts at *No Decree*, and a Christian cannot pass the mark before 1215. Passing one starts the crisis a day later. The hearing event has three options, or two when nobody offered anything.
8. Withdraw it: the law returns to *No Decree* by itself.
9. Enforce it, then pass *No Decree*: every community is freed, and each player leader is told once.
10. Let the ruler die with a decree standing: his heir decides once for the realm.
11. Give one community an attack first, then `.1`: it stays in its own crisis, and still receives the verdict.
12. Leave the game running for 30 years without a player and count decrees.
13. Load an older save with a decree under way.

## Not built

- The head of a faith issues nothing himself; he only raises the chance (Daniel's choice).
- Decrees do not reach communities that arrive later.
- The purse does not take different sums from rich and poor communities.
