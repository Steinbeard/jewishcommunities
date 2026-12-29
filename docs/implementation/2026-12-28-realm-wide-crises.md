**Status:** built 2026-12-28 by reading only. The validator shows no new error or warning. **Not played: nothing here has been seen in the game.** Builds stages A, B and C of [the proposal](../spec/2026-12-28-realm-wide-crises.md) as [the evaluation](../spec/2026-12-28-realm-crises-evaluation.md) recommended and Daniel approved. What is not built is listed at the end. The last two sections, the lord of the town and refuge, were added the same day, after stages A to C had reached master; they are read, not linted and not played.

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

## Stage B: expulsion

**The realm's ban** works as before: one edict for each community, one hearing, one answer. Two changes: it now stirs messianic hopes once a year at most for a ruler, not once for each community, and a community can buy leave to stay.

**One town alone** is expelled only when two things hold:
- **Its own lord wants it.** A computer lord who is at least cold to the Jews, or the sovereign himself where he holds the town.
- **There is a story behind it**: two causes, or one cause and a hostile lord of the town. The causes are a crisis that brought a host to the gates, a Messiah the community followed, an accusation nobody exposed as a lie (each remembered for ten years), a debt the lord owes the community, and the grievance against its tax collector.

Three roads lead there, and all three check this (`kehillah_town_edict_allowed_trigger`):
1. **New:** each year the lord of a town with a story may take it to the sovereign (`kehillah_town_edict.0001`). A computer sovereign answers by his outlook; a player chooses. If he refuses, the community hears who asked.
2. The ruler's judgement after a crisis (`kehillah_crisis.0200`). The option to revoke residence was open to any cold ruler before.
3. The lord of Jerusalem and a Messiah's followers (`kehillah_ms_rulers.0011`). The edict falls only on the communities that meet the test, and the option hides when none does.

The edict is the old one-town edict, with its hearing and its year. Its text names the lord who asked.

**Leave to stay** (*Buy Leave to Stay*, a decision). It appears once the ruler has heard the common plea and let the edict stand, never for an edict on one town, and once under each edict. The chest pays the ruler; the community's edict is cleared for ten years or until that ruler no longer rules there. Two communities in a realm at most. A computer ruler sells unless he is hostile and not greedy; a player ruler gets an event. When the leave ends, the quarterly pass brings a new edict. A new ban by the same ruler voids it.

## Stage C: Danger in four pressures and the lord

No Danger number changed. Every term of `kehillah_danger_value` now stands on exactly one card (`kehillah_safety_view_values.txt`), so the cards add up to the score before its floor at zero. Before, six terms were on no card. The old *Hard times* card is gone.

| Card | Terms |
|---|---|
| The street | local agitation, incidents, plague, war, talk of poisoned wells, bitterness after fighting, soldiers in the town, the badge, the servants' decree, the sermon against the tax farm |
| The church | teaching, crusade, what its preachers left behind, a Messiah; less a cleric's assurance |
| Jewish power | Greatness, the seat, a vizier, court rivals, envy of favour, a dispute taken to the lord |
| Debts and trade | Affluence, lords in our debt, collecting taxes, the collector's and distraint grievances, sales to the town |
| The lord (either way) | outlook, feelings toward the leader, settlement law, defiance, royal protection, charter, Shtadlan, goodwill |
| Walls and watch; Inner strength | the community's own shields: walls, watch; Stability, the lull |

The total now stands beside the yearly chance. Each card's tooltip lists its own terms. The four-pip meters of the street and the church have a longer scale (60 and 45, were 40 and 35), since they hold more. The approved picture had four pressures, the lord and a total; the shields stay as two cards, because their buttons (walls, watch, Bet Din) are there.

**When this is merged with master of 28 December:** master has a new Danger term, `kehillah_danger_own_people_value`. Add its `if` block from `kehillah_danger_value` to `kehillah_safety_cat_street_value`, or the cards no longer add up.

## Choices and departures

- **The hearing runs for every realm**, also where no player lives. The evaluation suggested a hidden roll there. One path is simpler to test.
- **The bars do not decide by themselves.** Their points weigh in the ruler's answer, and the answer fills one bar. Before, the first full bar won.
- **A community in a crisis of its own** when the decree is read is bound by the verdict but cannot answer. Its player gets a line in the feed, and the verdict event.
- **A community founded or moved in later** is not under a standing decree.
- **The year of quiet after a crisis** goes only to communities led by a player. Otherwise one decree would still every other crisis in the realm for a year.
- *(Changed the same day: see "two laws, each on or off" at the end.)* **The two decrees have one law group** with four laws: none, servants, the mark, both. For a computer ruler the law only shows what is enforced; script keeps it in step (`kehillah_decree_law_sync_effect`).
- **"No Decree" must stay the first law** (index 0): in an older save, a ruler gets the first law of a new group.
- **A promise of silver is not checked again until it is collected.** A chest that has emptied by then pays nothing, and the decree is laid aside all the same.
- **Goodwill can still lift a decree through any one leader**, so a realm with many communities has more chances.
- **The town's quarterly roll** lost both decrees; their weight went to "only talk", so the other incidents come no oftener.
- **Law icons** are copies of the settlement law's.
- **Older saves:** a decree under way becomes a realm decree with one community. A reserved one is dropped.

- **A player who holds a town cannot ask** the sovereign to expel its Jews. The proposal does not say he should.
- **Two of the evaluation's causes are left out:** rivals in trade (only the tax grievance is read) and a quarrel over a convert, which leaves no lasting mark.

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
| A cause is remembered; the same lord asks again after | 10 years each | `kehillah_town_edict_values.txt` |
| A lord with a story asks | 15% a year | same |
| The sovereign's answer (computer) | refuse 60; grant 20, cold +20, hostile +50, zealous +15, just x0.5, well-disposed x0.3, protective never | `kehillah_town_edict_events.txt` |
| Leave to stay | 1.5 times the ransom, 10 years, 2 communities in a realm | `kehillah_town_edict_values.txt` |
| A computer leader asks for leave | 40 of 100 every three months; stubborn +20, greedy -20 | `kehillah_expulsion_decisions.txt` |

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
14. **One town:** `.11` on a leader whose town has its own lord: the sovereign gets the event, and the edict that follows names that lord. `.14` shows the causes. Check that the sovereign's other communities have no edict.
15. After a real crisis, the judgement offers to revoke residence only when the test holds (`.12` writes two causes first).
16. **Leave to stay:** ban the Jews, plead, be refused (or `.13`), take the decision. The chest pays the sum shown, the edict ends, and no new one starts at the next quarter. Kill the ruler: an edict comes within a quarter if the heir keeps the ban. A third community cannot buy.
17. **Military, Community Safety:** seven cards, no gaps or overlapping text at the usual window sizes. Add up the terms in the seven tooltips: the sum is the Danger shown, unless it is below zero. A hostile ruler shows red on the balance.

## Not built

- The Safety tab does not show the realm's yearly chance of a decree.
- The kinds of trouble in a town are still chosen as before; the evaluation would let each pressure favour its own kinds.
- The head of a faith issues nothing himself; he only raises the chance (Daniel's choice).
- Decrees do not reach communities that arrive later.
- The purse does not take different sums from rich and poor communities.

## 2026-12-28, later: the lord of the town

Daniel asked that a community under a decree may also turn to its own lord. Files: `kehillah_town_lord_*` (triggers, values, effects, events, text).

**What it is.** In the crisis window, beside the common plea: *Turn to the Lord of the Town*. It is offered while the decree is proclaimed or enforced, once for each decree, and only where the holder of the county is not the ruler himself. The leader asks him to speak at court, asks him to look away, or sends silver from the chest first. He answers after some days: he speaks, he looks away, he refuses, he keeps the silver and does nothing, or he goes to court and presses for the decree. A hostile lord never agrees.

**One answer still holds for the realm.** A lord who speaks adds weight to the common plea and no more. Looking away is a separate, local layer (`kehillah_tl_shield` on the community title): the community stays under the decree, but its fines and its mark are lifted and it feels less Danger, Stability and Prosperity loss from it. It ends when the county changes hands or the lord turns hostile, and everything comes back. A lord who promised before the answer keeps the promise only if the decree is enforced; one already looking away from an older decree covers a new one too.

**Who sees what.** A computer leader asks by a roll. A player who is the lord gets the request with four answers (speak, look away, take the purse and do nothing, refuse). A player ruler has news of each vassal who speaks for or against, and may notice a lord who looks away.

**A mistake of stage B, corrected.** A ruler who refused to expel one town was given the record for standing by while the Quarter was struck; he now has the one for keeping his word (`kehillah_town_edict.0003`).

| Number | Value |
|---|---|
| Days until he answers | 5 |
| Chance he speaks / looks away, before his mind | 20 / 30, held between 3 and 90 |
| His mind | outlook +30, +15, −15; just or compassionate +10; zealous or callous −10; opinion up to ±15; the Shtadlan up to 20, or the leader up to 10; a debt of his +15; a hook +20 |
| Silver | +20, greedy +15 more, at most 95; the price is `kehillah_incident_small_bribe_cost_value` |
| Of refusals, the share who press for the decree | friend 0, neutral 10%, cold 30%, hostile 60% |
| Weight of his voice in the plea | 8, +5 a direct vassal, +7 a powerful one, ±5 by the ruler's opinion; half after three voices; against: 12 |
| The ruler's opinion of him | −10 for speaking; −15 if he notices the looking away (25%) |
| Under his cover | Danger from the mark 10 to 4, from the servants' decree 3 to 1; Stability −30 to −12 and −20 to −8; Prosperity −60 to −25 |
| Computer communities that ask | 40% |

**To test** (root a community leader, a decree running; `kehillah_realm_crisis_debug`): `.20` he speaks, `.21` looks away, `.22` both, `.23` refuses, `.24` presses for the decree, `.25` keeps the silver, `.26` the request as a player lord sees it, `.27` the state and every chance, `.28` the cover ends.
- The action shows only where the lord is not the ruler; the option tooltips show chances and sizes, and error.log stays clean while they are open.
- After `.21` and an enforced decree (`.4`), the fines and the mark are gone, the portrait has no badge, and the Danger card is lower. After `.28` they are back, with news.
- `.20` moves the plea's bar; a player ruler has the news.

**Limits.** A player lord cannot take back his cover. A new lord is not asked afterward: the action closes with the decree's crisis, about a month after the answer. A community held by another crisis does not ask.

## 2026-12-28, later: refuge

Daniel asked for shelter in a lord's castle or a church during a pogrom. Files: `kehillah_refuge_*` (triggers, values, effects, events, debug events, text).

**What was already there, and is unchanged.** Every armed host gives the plea for the lord's castle: the popular crusade, a host raised in the town, the host that Holy Week, a claim over bonds or an accusation can bring, and the host a rising sends. The player asks in the crisis window (*protection*, then *refuge*), or calls in a neighbouring lord's favor. A lord who agrees slows the assault, may give the community up, and if the castle falls the attack comes through its gate. The chronicle tells it. Hiding people in the stone houses and the synagogue, and the Refuge Tower, are separate and also remain.

**An accusation has no riot of its own any more.** Since 2026-11-01 it opens the crisis, and only an armed host brings violence. `kehillah_accusation_violence_effect`, `kehillah_accusation_riot_effect` and events `.0002` and `.0003` are still in the files, but nothing calls them, so they were left alone and given no refuge.

**What was missing.** One attack fell without a choice: a popular rising that reaches the Quarter when no host can form. And no one could ask a priest.

**The priest.** He is the priest on the council of the county's holder, in any religion, if he shares the religion of the county. Under *refuge* there is now a third door: *Go to the lord's priest instead* (`kehillah_refuge.0001`). The leader asks, or brings a gift. He opens, turns us away, or asks that those who come in take his faith (`.0002`). That price can be refused, left to each person, or bargained down with silver. If it is left to them, one or two grown members of the community, never an officer, the heir or the leader's spouse, become forced converts as after a pogrom. A priest of a pluralist faith never asks it.

He stands where the lord's refuge stands (`kehillah_mob_refuge`), with `kehillah_sr_priest` beside it, so the race, the attack, the losses and the chronicle count him the same way. The differences: his house holds for less time, slows the assault less, and at each step of the siege the crowd may break his doors, however well he means. The siege, the report that it is lost, the attack scene and the chronicle have their own words for a house.

**The rising in the street.** The player now chooses before the blow (`.0020`): the lord's castle, the priest's house, or his own doors. The blow follows (`.0021`), smaller if the refuge holds and larger if it does not, and then someone may be killed. The report says whose door it was.

**Computer communities** ask the lord as before; where he is cold or hostile they ask the priest. They refuse his price.

| Number | Value |
|---|---|
| Chance he opens, before his character | 30, held between 3 and 85 |
| His outlook (it counts his faith's teaching) | +30, +15, −10, −25 |
| Character | compassionate +15, brave +10, just +5; callous −15, zealous −10, craven −10 |
| Opinion; the Shtadlan, or the leader | up to ±15; up to +10, or +7 |
| A gift (minor gold) | +15, greedy +10 more |
| Of those who do not open, the share who ask the price | 40%; zealous +30, cynical −20, friend −20 |
| Silver in its place (medium gold) | 50%; greedy +20, compassionate +10, zealous −25 |
| The price | one convert, a second at 50%; Stability −30, medium piety, stress |
| Race: he opens / turns us away | 12 toward Quarter held / 8 toward Quarter struck |
| Assault at each step | 12 (castle 6, open town 25) |
| Siege where no race runs | 30 days (castle 60, +20 for each fort level) |
| Doors broken, each step | 4%; brave ×0.6, craven ×1.5, cold ×1.5 |
| Rising: the blow if refuge holds / fails | ×0.4 / ×1.2, and 40% that one adult is killed |
| Rising: refuge fails | castle 10%, priest 30%; friend −10, cold or hostile +15, brave −5, craven +10 |

**To test** (root a community leader; `kehillah_refuge_debug`): `.1` the state and chances, `.2` `.3` `.4` the priest opens, asks his price, refuses (first `kehillah_mob_debug.1` for a host), `.5` a rising in the street, `.6` his doors are broken at the next step.
- Under *refuge* the third option names the priest properly, in a Christian town and in a Muslim one, and is absent where the lord keeps no such priest. *Back* returns to the category without using it up.
- Look at the first use of the action by hand: the debug answers skip `.0001` and do not use the category up.
- After `.3`, leaving it to each person makes adult forced converts only. Silver and gifts leave the chest, not the leader's purse.
- `.2`, then `kehillah_mob_debug.4` and `.5`: the siege text, the attack scene and the chronicle speak of a house and not a castle. `.2` and `.6`: *The Doors Broken*, and the chronicle says so.
- `.5` in turn with each choice: one report each, the right door named, and smaller losses when it held.
- No new lines in error.log while the options are open.

**Limits.** There is one plea for refuge in a crisis, so a community turned away by its lord cannot then try the priest. Where the county's holder is himself a prince of the Church, the castle plea is to him. The old help hub (`kehillah_mob.0101`), which the crisis window replaced, has no priest option. If a player leaves the rising's event open and the leader dies, the blow does not fall.

## 2026-12-28, later: two laws, each on or off

Daniel: the ladder of none, servants, mark and both is odd, since the measures have nothing to do with each other. **Built by reading. Not linted, not played.**

**The laws tab** now has two groups of two laws in place of one group of four: *No Distinguishing Mark* / *The Distinguishing Mark*, and *No Servants' Decree* / *The Servants' Decree* (`kehillah_jewish_mark_off`, `_on`, `kehillah_jewish_servants_off`, `_on`). They are in the same files as before.

- **Turning one on** while the other stands starts one crisis, about the new decree only. The verdict sets each law from what is enforced: if the ruler gives way, the new law goes off and the older stays on.
- **The rest is the realm's, for both.** After any verdict or repeal, neither law can be turned on for ten years. So a ruler who wants both waits ten years between them.
- **Turning one off** lifts that decree alone from every community and leaves the other. This is new: before, a repeal always lifted both. Fines go with the decree that set them (`kehillah_dr_fines`). The player leaders are told which was lifted, and that the other stands.
- **A petition, a new ruler and a ruler's lasting goodwill** still keep or lift both together, as before.
- **The two laws are changed a day apart**, since a change is carried out a day later. The tooltip says so.
- **The badge from 1215**, the piety (a little gained for turning on, a little lost for turning off) and the computer's yearly roll are as they were.
- The local lord's cover and the Safety cards read what is enforced on the community, not the law, and needed no change, except that a lifted decree is no longer remembered under his cover.

**Older saves.** The four old laws are gone. The game should drop a law it does not know when it loads (it may note it in `error.log`), and give each ruler the first law of the two new groups, which is "off". What is enforced was never kept in the law but on the communities, so nothing is lost: the yearly pass finds the realm's decree standing and turns on the law or laws that belong (`kehillah_decree_law_sync_effect`), and a computer ruler's roll does so first. Until then, for up to a year, a player ruler's tab can show a standing decree as off. No old key is kept. The loading itself has not been tried. One gap: an older save does not say which decree set the fines, so if one of two is struck out there, the fines last until the other ends.

**To test** (`kehillah_realm_crisis_debug`, on a ruler): `.30` strikes out the mark only, `.31` the servants' decree only, `.32` turns both laws off and leaves the communities as they were, as after loading an older save; `.8` logs both laws; `.10` ends the rest.
1. The tab has two rows of two, both off, each with its name, tooltip and picture.
2. Before 1215 a Christian can turn on only the servants' decree.
3. Turn on one; the other cannot be changed until the crisis is over, and says why.
4. Enforce it (`.4`), close (`.7`), end the rest (`.10`), turn on the other: one crisis, about that one. Withdraw it (`.6`): the first law is still on, the second off.
5. The same, but enforce the second: both are on, and each community has both.
6. Turn off one: only that one is lifted. The mark, the dress and the modifier go with the mark; the fines go only if that decree set them. The event names one decree and says the other stands.
7. Turn off the last: everything goes.
8. `.32`, then a year: the laws are right again.
9. Load a save made before this change with a decree standing.

## 2026-12-28, later: a town taken in a holy war

Daniel: the crusader states should be able to expel communities, as they did historically in the Land of Israel. **Built by reading. Not linted, not played.** The rule is general: any faith, any town. Files: `kehillah_town_edict_*`, one hook in `kehillah_realm_act_on_actions.txt`.

**What happens.** When a holy war brings a community's town under a ruler of another religion, who is no Jew, the community's title carries a new cause, `kehillah_town_cause_conquest`. That cause is a full story by itself. One to two months later the new ruler decides, once, whether or not anybody asked him and also where he holds the town himself:
- **A computer ruler** rolls. If he sends them away, the usual edict on one town follows: the hearing, the year, the plea, the ransom, the news. (*Buy Leave to Stay* stays closed for an edict on one town, as before.)
- **A player ruler** gets `kehillah_town_edict.0004`. The lord of the town asks him; where he holds it himself, his marshal asks, or else a knight, or else his officers without a portrait.
- **If a crisis is running in the town** the decision waits, and the leader's yearly pass brings it back while the cause lasts.

After that, for as long as the cause lasts, the lord of the town, if he is cold, may still ask in the ordinary way (after two years' rest), and the judgement after a crisis may revoke residence. The community's edict says that the town was taken in a war for the ruler's faith.

**How a holy war is recognised.** `on_title_gain` gives `scope:transfer_type`. In 1.21 the value `flag:conquest_holy_war` is set by exactly five casus belli, all in `00_religious_war.txt` (the holy wars for a county, a duchy and a kingdom, and the directed and undirected great holy wars) and by one Almohad story event. This is certain from the vanilla files, and vanilla's own `on_title_gain` reads the same flag for great holy wars. The new ruler's religion is read three days later, when lieges and grants have settled, and compared with the religion of the old holder's top liege on the day of the loss.

**A great holy war** is recognised when the taker's faith is fighting one and the county lies in its target. This rests on the great holy war still existing while the titles change hands. The order of vanilla's victory effect says so; it has not been seen. If it is wrong, only the extra chance is lost.

**Not counted:** a town whose lord keeps it and only changes his liege (holy wars leave some lords in place); plain conquests, invasions and claim wars, even across religions; a holy war within one religion.

| Number (`kehillah_town_edict_values.txt`) | Value |
|---|---|
| The cause lasts; it counts as | 5 years; two causes |
| The ruler decides after | 3 days, then 30 to 60 |
| Chance a computer ruler expels | protective 2, well-disposed 10, indifferent 25, cold 45, hostile 70 |
| A great holy war; a zealous ruler | +20; +10 |
| Well-disposed or better, and his faith teaches protection | x0.3 |
| Afterward the lord of the town does not ask for | 2 years |

`kehillah_town_cause_years` is now one value for each cause (`kehillah_town_cause_crisis_years` and so on); the three old ones are still 10.

**To test** (root a community leader; `kehillah_realm_crisis_debug`): `.15` marks the town and has the ruler decide at once, `.16` the same after a great holy war, `.17` expels without a roll. Each logs a line with `RESULT`; the computer's chance is in the scopes logged just before it (`kehillah_town_conquest_chance`). `.14` shows the causes.
1. `.15` and `.16` under a computer ruler: the chance fits his outlook, and `.16` is higher by 20 (by 6 under a friendly ruler whose faith teaches protection).
2. `.17` where the ruler holds the town himself: the community has the edict, which names no lord and gives the war as the reason. His other communities have none.
3. Play the ruler and run `.15` on the leader: once where the town has its own lord, once where you hold it. The right person is in the portrait, both tooltips are filled, no new lines in error.log.
4. "They may stay": the community has the message, and no edict.
5. A real holy war: win one over a county with a community. `debug.log` says "taken in a holy war" within three days. Then a crusade: it also says "a great holy war".
6. Retake the town by a holy war: the community is marked again under the new ruler.

**Limits.** If the community's leader dies in the weeks before the decision, the decision is lost; the cause remains. The roll has no other brake on how many communities fall in one great war.
