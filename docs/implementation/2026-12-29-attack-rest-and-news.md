# The rest between attacks, answers to unrest, and the news of an attack

**Status:** built on the branch `attack-news`, 2026-12-29. Checked by reading, brace count, BOM and line endings only. Nothing has been loaded, validated with xTiger, or played.

It answers Daniel's playtest in Spain (three attacks at once, nobody defused any, and news that said almost nothing) and the tester's reading of that game: a rising that took credit for another's host, and two struck communities on a sure course to dissolution.

## What was wrong

From the thirty-year unattended run (`soak/run10`, 1066 to 1096): 68 crises reached Agitation. One ended there. Of the 67 others, 48 broke in and 19 were beaten off, nearly all by the lord's soldiers. (68 hosts formed; the logs are cut into three files and the counts at the joins differ by one.)

- **Clustering.** Each community's gates read only its own title (`kehillah_crisis_intro_free_trigger`, the incident director, `kehillah_popular_rising_check_effect`). Nothing looked at its neighbours. The causes are shared: the ruler's outlook, his policy, war, and the incident pressure of the whole faith. 26 of the 68 hosts formed within three years of another under the same ruler, 17 within one.
- **No defusing.** Every 21 days a player gets a warning event with good answers. A computer community got +6 toward the Armed host and a 40% chance of a new follower, and could gain nothing. The race lasted about fifty days; it stood at a median of 34 of 100 toward Spared when the host rose. Its three preparation decisions have `ai_check_interval = 20` (months, by vanilla's usage), so they are seldom looked at within a crisis.

## What was built

1. **The rest.** A struck quarter marks its own title and its top liege's primary title (`kehillah_attack_rest`). While a mark stands, or a host is on the march, no other community of that realm, or within `squared_distance_medium`, can move from Agitation to an attack: the catalysts toward the Armed host give nothing and each month moves toward Spared (`kehillah_attack_rest_trigger`, `kehillah_crisis_rest_refresh_effect`). If two crowds are ready in the same days, the second preacher goes home (`kehillah_crisis_armed_start_effect`). A popular rising is held by the same rest. A player leader is told once, in the feed. Agitation can still begin.
2. **Answers.** At each warning a computer community now rolls `kehillah_crisis_ai_answer_chance_value`. Players are unaffected.
3. **The news** (`kehillah_grave_news.0001`): who came and why, the dead, the converts, the captives and the buildings in words, how the community stands, and what it asks for. It comes seven days after the attack, when the losses are counted, the ruler has usually answered and the appeal is open. Two options send money from the chest through mutual aid: to the community's appeal, or to a captive's ransom. A second attack in one realm within a year is a line in the feed, as is any attack within the sixty days that all grave news shares. Unrest that passes without an attack is a line too.
4. **Risings.** A rising does nothing, and sends no news, where a preacher is at work or a host is coming (`kehillah_rising_may_strike_trigger`). Three of the 25 risings in the soak had taken such credit.
5. **The death spiral.** See the numbers. The dissolution rule is unchanged.
6. **Log lines** `KEHILLAH_AI_TRY: <what>, chance N` and `... won`, for refuge with the lord or the priest, condemnation, hired defence, bribe, and answering unrest. A try with no "won" line after it failed.

## Every number

| Value | Old | New |
|---|---|---|
| `kehillah_attack_rest_years` | none | 3 |
| `kehillah_attack_rest_ease_points` (a month, toward Spared) | none | 25 |
| `kehillah_crisis_ai_answer_chance_value` | none (0) | 60; Flourishing Greatness 75; Legendary 85 |
| `kehillah_crisis_ai_answer_points` | none | 40 |
| `kehillah_crisis_ai_answer_calm` (agitation) | none | -20 |
| `kehillah_crisis_ai_follower_chance` | 40, every time | 20, only when no answer was found |
| `kehillah_pogrom_stability_per_severity` | 4 | 2.5 |
| `kehillah_crisis_recovery_failed_stability` | -200 | -100 |
| `kehillah_crisis_recovery_failed_stability_prominent` | -120 | -60 |
| `kehillah_crisis_stability_cap` (attack and failed Recovery together) | none | 250 |
| `kehillah_danger_incidents_weight` | 3 | 1.5 |
| `kehillah_danger_incidents_cap` | 30 | 15 |
| `kehillah_attack_news_many` | none | 3 |

The faith's incident pressure already fades by 35% a year (`kehillah_faith_pressure_yearly_keep` = 0.65), faster than a third, so it was left alone.

## What to expect (arithmetic, not play)

- A small simulation of the race, set so that the old numbers give no Spared result, a 52-day race and a median of 25 points at the loss, gives about 48% spared at a chance of 60, about two thirds at 75, and more than three quarters at 85.
- The soak's 68 hosts replayed with the rest and half of the preachers' crises defused: about 34 hosts and 26 break-ins in thirty years, against 48. This ignores the lower Danger, the neighbourhood rule and lighter losses. It is still about nine break-ins a decade over the whole map, so the pace of attacks may need another turn after a soak.
- Stability after a grade-4 attack and a failed Recovery, with the tester's figures for Lucena (baseline 268, cushion 215): before, under 25 for about 15 quarters; now it never falls under 25 and is lowest near 135. If waiting cases and other weights take a further 110 or more, it can still go under.

## Left out

- **A lord's own men as attackers.** The game has no such attack, so there is no line for it.
- **One host that moves on** to a second town (the crusading host) is the same host; the rest does not stop it.
- **Granada's night** is set by its own chain and is not stopped by the rest, though its race toward the host pauses like any other.
- Danger does not show the rest: a player may read a high Danger while no host can form.
- The accusation's opening still does not run `kehillah_mob_ai_answers_effect`; the community answers the accusation itself, and tries the rest when the host rises.
- The interval of the three preparation decisions was not changed.

## Test checklist

- [ ] Load: no new `error.log` lines naming these files; run xTiger first.
- [ ] `event kehillah_grave_news_debug.0011` to `.0016`: six variants, at once (use a test save: they lower that community's Stability). `.0011` and `.0012` must show "Send them money from our chest", with a gold cost and the gift's tooltip; click it and check the chest.
- [ ] `event kehillah_grave_news_debug.0001` twice: an event after seven days, then a line in the feed.
- [ ] `event kehillah_grave_news_debug.0021`, then `.0020`: the rest holds. In a crisis of your own, the next month moves toward Spared and "The Crowds Are Going Home" is in the feed.
- [ ] Spaces between the sentences of the news, and the captive's small portrait.
- [ ] `event kehillah_outlook_debug.3` while a host is coming: the log says the rising does nothing, and no news comes.
- [ ] A struck community whose Recovery fails: Stability loses no more than 250 in all.
- [ ] Soak: count `KEHILLAH_AI_TRY`, `Spared phase entered`, `Armed host phase entered`, `kehillah_attack_rest`, and communities dissolved, by decade.

## Addendum, 2026-12-29: first thirty-year run on this build

Run on `fe86b235`, 1066 to May 1096 (one run; run of 28 Dec in brackets): crises begun 31 (68), hosts formed 13 (68), broke in 9 (48), communities lost 4 (22), founded 4 (10). 17 crises calmed before a host formed. Computer communities answered the unrest 32 times of 48; refuge with the lord 7 of 11.

One gap found and closed: a host that was beaten off left no rest, so Tudela and Saragossa each saw a host ten weeks apart under one ruler. `kehillah_mob_dispersed_effect` now sets the same mark as a break-in.

Still open: growth is flat (4 founded, 4 lost; invitations dry up after the first decade), and two of the four lost were prominent (Fustat and Jerusalem, both by expulsion after an attack). The new news of an attack and the debug events have not been seen on screen.

## Addendum, 2026-12-29: growth and prominent communities

Daniel approved both after the run above ("It feels weird having Fustat expelled or Jerusalem without truly bad antisemitism").

- `kehillah_invitation_review_chance`: base 2 -> 4, each motive 3 -> 5. Invitations had fallen from nine in the first decade to three and two.
- `kehillah_town_edict_allowed_trigger`: a computer ruler may send a prominent community (Greatness 700 or more) away only if he is Hostile. This covers the lord's request, the answer to a crisis and the failed messiah. A player ruler is not limited, and a town taken in a holy war keeps its own rule.

Not loaded or played. To check in the next long run: invitations and foundings per decade, and that no prominent community is expelled by a ruler who is not Hostile except after a holy war.

## Addendum, 2026-12-29: the news is also the neighbours' report

The news of an attack comes on the ninth day, not the seventh, and a neighbour always gets it. It has replaced *Word from X* for a struck quarter, and can take in those who fled: see [neighbouring community crisis aid](../spec/2026-11-12-neighbouring-community-crisis-aid.md), second addendum.

## Addendum, 2026-12-31: Granada answers less often

In two starts on 31 December a computer-led Granada was spared by late November 1066 (once after two good answers, once after one), which closed its chain before the December night. Daniel: lower Granada only.

`kehillah_crisis_ai_answer_chance_value` is now 20 for Granada while `kehillah_granada_chain_reserved_trigger` holds (its night has not come, it has not been spared, and it is before March 1067). Prominence does not raise it. Every other community keeps 60, 75 or 85, and a good answer still gives 40 points everywhere. A player leading Granada is unaffected.

Not played. To check: `KEHILLAH_AI_TRY: answers the unrest, chance 20` in the log for a computer-led Granada.
