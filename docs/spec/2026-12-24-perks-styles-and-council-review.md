**Status:** AGREED, BUILT, MERGED AND PLAYED 2026-12-24 ([test record](../testing/2026-12-24-styles-council-perks-live-test.md)). **Read
[section 7](#7-as-built-2026-12-24) first:** it says what was built, and it replaces section 2 and parts of sections 3 and 4.
Sections 1 to 6 are the proposal as first written. Daniel asked for a review of the perks, the leadership styles and the council
tasks against the last month's changes. Section 1 lists faults found by reading the code (not seen in game). Sections 2 to 4 are
recommendations for Daniel to accept, change or drop. Numbers are first drafts. Corrected the same evening, after the pace of
work became a game rule and favors were kept to work of two and three stars (contracts spec, sections 13 and 14): the Foreign
Affairs row and the note on AI communities.

**Would revise, once agreed:** [lifestyle perks](2026-11-24-kehillah-lifestyle-perks.md) sections 7 and 8,
[council tasks](2026-11-24-council-tasks-redesign.md) sections 3 and 8, and the style benefits in
[leadership styles](../implementation/2026-11-15-community-leadership-styles.md).
**Measured against:** [pillars and contracts as built](../implementation/2026-12-24-pillars-and-contracts-as-built.md).

# Perks, leadership styles and council tasks: a review

All three were last designed in late November. Since then Affluence and Greatness stopped taking points from events, threats from
outside moved to Danger, lords post work on the map, favors can be spent, giving has its own rules, and study was rebuilt.
Today's pillar work rewired the styles, four perks, the fairs and the teaching task. The rest still follows the November game.

## 1. Broken or untrue now

| # | Where | Fault | Fix |
|---|---|---|---|
| 1 | Oversee Construction | **Slows building by up to 25%.** `domicile_build_speed` is building *time*, so a positive number is slower. The tooltip promises faster | Make it −0.25 |
| 2 | The Quarter's Carpenters (`kehillah_business_carpenters_position`) | The same: 3 to 15% slower, and worse the better the carpenter | Make them negative |
| 3 | Learn in Chavruta | "The Dayyan is your study partner": nothing reads the task any more (`kehillah_chavruta_task_active_value` has no reader) | See section 3 |
| 4 | Learn in Chavruta | Promises a bonus to examining the Miqra, retired 2026-12-22 | Drop the words |
| 5 | Manage Tzedakah | "Struggling households recover wealth faster": household wealth was removed today | See section 3 |
| 6 | Defend the Quarter | "Threats come less often, and the watch answers them": those events were removed 2026-12-22 | Drop the line. Danger and Spared still work |
| 7 | Merchants' tooltip | A Profit Route "without a Factor's House or Market Hall": routes have come from Affluence since 2026-11-26 | Say "one more Profit Route" |
| 8 | Scholars, and two perks | They multiply the living part of Greatness, but its limit of 330 applies afterwards. From 275 up, part of the Scholars' fifth is lost; at 330, all of it | Apply the limit first, then the bonus |
| 9 | No style chosen | The tooltip says no benefits apply, but the board gives scholarly work three times the weight | Read the chosen style only |
| 10 | Prepare the Bet Din | The Forty Cases doc says +10 when the Dayyan prepared the court. The build gives 0 to 10 by his Learning | The doc wins: flat +10, or suggest a change there |

**To check in play:**
- Meritocracy and Positions of Power give Prestige and Piety for each court position. They were set when a community had a few
  officers. Every worker in the Quarter now holds one, so a town with 35 filled posts could get 1.75 of each a month.
- The Stability perks (Defensive Negotiations, Absolute Control) do work: events still add to Stability. Section 4 changes them for fit.
- Three perks add 5% to the leader's income. Since the Treasury, he keeps 5% of the community's. They may be worth almost nothing.

## 2. Leadership styles

**What a style now does most is choose the work lords offer: three times the weight, about six offers in ten. No tooltip says so.**
Say it first, with the kinds of work named.

| Style | Pillar benefit now | Problem | Proposed |
|---|---|---|---|
| Scholars | The living part of Greatness counts a fifth more | Fault 8 | Keep, with the limit fixed |
| Merchants | The trades earn 5% more, in gold too | None | Keep |
| Parnasim | Stability from the leader's deeds is a fifth larger | It works, but it is the only style still paid by events. It never shows on the Stability card, and a quiet decade gives nothing | **The council and officers count a fifth more toward Stability,** 21 with every seat filled and more with officers in post |

The change is about consistency, not strength: 21 is about what 20 points of Stability gains a year are worth to the Parnasim now.
Then all three styles work the same way: each makes what its pillar already reads count for more, and the card can say so.

**AI communities nearly all become Scholars.** They pick the style of their weakest pillar. Greatness starts lowest almost
everywhere (the middle town had 318, against 436 and 456) and stayed lowest in the fifteen-year census. Proposed: in real danger,
the Parnasim; otherwise the style that fits the leader's best skill. Successors then differ from town to town too. It matters more
since these communities began to work for lords: their style weighs their work three times as well, so most would translate and teach.

## 3. Council tasks

| Seat | Task | Verdict | Proposed |
|---|---|---|---|
| Shtadlan | Petition the Host | Fits | Keep |
| | **Cultivate Goodwill** | **Wrong pillar.** The bishop, the steward, the town and the neighbors speak up for us, and Stability rises. Since today, outsiders count in Danger | Each good year **lowers Danger** for ten years instead. Same four stories |
| | Foreign Affairs | Vanilla; no tie to the board | **Lords bring larger work.** How often they ask is a game rule now (75% a quarter), so more offers is no longer the need. But only two and three stars can earn a favor, and where a community can get two stars, about four offers in ten are still one star. By Diplomacy, down to about one in six. The pillars still set the largest size |
| Gabbai | Raise Communal Revenue | Works | Keep |
| | Oversee Construction | Fault 1 | Fix |
| | Trade at the Fairs | Rebuilt today | Keep; remove the old Prosperity moments behind it |
| | Manage Tzedakah | Half its text is gone | Replace the dead line: **the families cover more of each collection,** by Stewardship |
| Rosh ha-Shmirah | Defend the Quarter | Works | Fix the text |
| | Escort the Travelers | Works | Keep |
| | **Farm the Lord's Revenues** | **Overlaps the new tax contract.** Same job, same Danger, no choices, and it blocks the contract | Question 1 |
| Ne'eman | Disrupt Schemes, Find Secrets | Vanilla | Keep |
| | Support Schemes | Helps hostile schemes only, which a community hardly uses | Replace with **Keep Our Counsel:** a lord is less likely to hear that we served his rival (45% now), by Intrigue. The informers can join it later |
| | Keep the Pledge Chest | Works | Keep. Check that it doesn't collect a contract loan before it can become a favor |
| Dayyan | Prepare the Bet Din | Works | Fault 10 |
| | Teach the Community | Rebuilt today | Keep |
| | Learn in Chavruta | Its main promise is dead | **With no chavruta of your own, the Dayyan becomes yours,** the lasting partner of 2026-12-23. Keep the writing bonus and cheaper books |

## 4. Lifestyle perks

The switch that removes landed bonuses is right, and the four study perks fit (Open-Minded, Planned Cultivation, Scientific,
Scholarly Circles). But most of the rest are small flat numbers, and **no perk touches contracts, favors, giving, refused
rulings or sermons.** Six changes, one clear effect each:

| Perk (tree) | Now | Proposed | Why it fits |
|---|---|---|---|
| Defensive Negotiations (Foreign Affairs) | Stability from deeds +10% | A lord who hears that we served his rival holds it against us half as much | Standing between two lords |
| Absolute Control (Authority) | Stability from deeds +10% | Losers refuse a ruling less often, as much as a Bet Din Chamber gives (8) | The perk was chosen for enforcing ordinances |
| Clerical Justifications (Theology) | Living Greatness +10% | Your sermons are heard more often (+10) | Preaching is now its own system. Sanctioned Loopholes keeps the Greatness |
| War Profiteer (Wealth) | Independent rulers' opinion +5 | Lords pay a fifth more for work | Supplying lords at war |
| Fearful Troops (Wealth) | Quarter gold +10% | New interest-bearing loans: 10% more owed, beside the Pledge Chest's | Hard dealing |
| Popular Figurehead (Domain) | General opinion +5 | The families cover more of a collection | They give to a leader they like |

**Names.** A communal leader still buys War Profiteer, Fearful Troops and Large Levies. The game can name a perk by
government, and already has traders' names for several: Safe Conducts, Crisis Markets, Hard Dealing. Use those where they fit and
write our own for the rest.

**Left alone:** ruling odds, because the Forty Cases doc governs them; synods and the Sanhedrin, until they have been played.

## 5. Order

1. Section 1: small, and right whatever else is decided.
2. Styles: the Parnasim's benefit, the tooltips, the AI's choice.
3. Council: Goodwill to Danger, Tzedakah, the Dayyan as chavruta, Foreign Affairs, Keep Our Counsel.
4. Perks and their names, through `scripts/kehillah_lifestyle_perk_overrides.py`.

## 6. Questions for Daniel

1. **Farm the Lord's Revenues:** make it how a tax contract is carried out (shown only while you hold one; his Martial brings in more
   and causes fewer grievances), or keep it as steady income beside the contract? Recommended: the first.
2. **Cultivate Goodwill** would leave no council task that raises Stability directly. Is that right? Recommended: yes. Stability is the
   court, the council and care for the poor.

## 7. As built, 2026-12-24

Built after four rounds with Daniel, on the branch `feature/styles-council-perks`, merged into master the same evening. No new xTiger errors (its four new reports are the
Silk and Silver name it doesn't know, which vanilla uses too); source tests as before. Played for three and a half years:
[what was seen, and what was not](../testing/2026-12-24-styles-council-perks-live-test.md).
[The checklist](../testing/2026-12-24-styles-council-perks-checklist.md).

### Leadership styles (replaces section 2)

Daniel asked for simpler styles, on the model of vanilla's camp purposes: a kind of work, and one thing of its own. The old bonuses
to the pillars, the building speed, the extra following community, the scholars drawn in and the lower danger are all gone.

| | Lords offer more | One thing of its own | Successor chosen for |
|---|---|---|---|
| Scholars | Translations, Hebrew lessons, posts elsewhere | Study a book and write one at the same time | Learning, then Stewardship |
| Parnasim | People for a court, news of a lord or a realm | Two personal schemes at once | Diplomacy |
| Merchants | Loans, rare goods, collecting taxes | One more Profit Route. **Without Silk and Silver:** voyages need no Funduq, and two can be at sea | Stewardship |

- **Study and writing are a group of their own for every Jew.** They stand beside the one personal scheme, so anyone can Sway a duke
  and study. Everybody has one place in the group, the Scholars two. In script the group is vanilla's `political`, which no Kehillah
  uses for anything else; the Intrigue window calls it Scholarly Schemes (first Study and Writing; renamed the same night at Daniel's wish). A Jewish *lord in an administrative realm* shares that one
  place with his government's own political schemes.
- You still can't study the same book twice at once: there is one course of study at a time, and one book being written.
- **A community the computer leads** follows the Parnasim when it is in danger. Otherwise it follows the style that fits its
  leader's best skill. Before, nearly all became Scholars.
- With no style chosen, no kind of work is favored. Before, the board favored scholarly work without saying so.
- A leader's tenure no longer counts the chosen style's pillar twice. Nothing in the game said that it did.
- **Voyages.** Daniel finds the decision thin, but good enough as a substitute. One fault mended: when the leader who sent a
  voyage died, the community could never send another.

**Addendum 2026-12-25, choosing a style** (Daniel: closer to how camps and companies do it). Replaces the ten-year term.

- The first choice is free. **A change costs 300 prestige**, whichever style. A company pays 500 and a camp 1,000, but a communal leader earns
  far less.
- **The same leader waits five years** before he can change again, as a company does. Before, it was ten, and it bound his successor too.
- **A new leader doesn't wait.** The style stays until he pays to change it.
- **The game asks first**, with the price and what the style brings. Before, one click bound the community for ten years.
- **A community the computer leads keeps its style.** It chooses its first by danger or its leader's best skill, and afterwards pays to turn to
  the Parnasim only when it is in danger.
- Checked in source, not yet played. The numbers are in `common/script_values/kehillah_leadership_style_values.txt`.

### The Bet Din and building times (Daniel, the same day)

- **Every community may sit once a year.** It was three years, and one for the Scholars. A sitting now relieves the cases that have
  piled up, so sitting often brings little relief by itself. The memory of a litigant "seen lately" is three years of days, as before.
- **To watch:** a good sitting still raises the court's standing by a fixed amount, however few cases were waiting. A community that sits
  every year can raise it about three times as fast as before.
- Prepare the Bet Din gives a flat +10, as the Forty Cases doc says.
- **Building in the Quarter takes longer:** most buildings went from 54 days to 120 or from 72 to 180. The large ones went from 90 to 270,
  the largest from 110 to 365, and the smallest from 18 to 60.

### Council tasks (replaces the table in section 3 where they differ)

| Seat | Task | Now |
|---|---|---|
| Shtadlan | Cultivate Goodwill | Friends in the town lower Danger by 3 or 5 for ten years |
| | Foreign Affairs | Up to +20 points on the chance that an offer is worth two stars or more, by Diplomacy |
| Gabbai | Oversee Construction | Builds faster, not slower |
| | Manage Tzedakah | The families pay up to 20 points more of each collection, by Stewardship |
| Rosh ha-Shmirah | **Carry Out the Rulings** (new) | A minor or moderate rise in Stability, and losers refuse a ruling less often, by Martial |
| | Farm the Lord's Revenues | **Retired.** Too few tax contracts reach a community for a task to depend on them. Whoever held it moves to Carry Out the Rulings |
| Ne'eman | **Keep Our Counsel** (new) | A lord hears that we served his rival 15 to 45% of the time, by Intrigue; it was always 45% |
| | Support Schemes | Hidden for a Kehillah; its holder moves to Keep Our Counsel |
| Dayyan | **Seek Out Sefarim** (was Learn in Chavruta) | A bookseller comes more often, up to +15 points a year, and books cost up to 30% less |

Foreign Affairs and Support Schemes are now whole copies of vanilla 1.21.2's, so check them after a game update
([the list](../implementation/vanilla-overrides.md)). The Quarter's Carpenters build faster too.

### Lifestyle perks

**The names change with the government by themselves.** A feudal lord sees vanilla's name, a communal leader ours.

| Vanilla | For a Kehillah | Effect for a Kehillah |
|---|---|---|
| Defensive Negotiations | Trusted by Both Sides | A lord who hears that we served his rival holds it against us half as much |
| Absolute Control | Respect for the Court | Losers refuse a ruling less often, as much as with a Bet Din Chamber |
| Clerical Justifications | A Voice in the Synagogue | +10% that your sermon is heard |
| War Profiteer | Purveyor to Lords | Lords pay half again as much. A fifth, as first proposed, was lost in rounding on the small fees |
| Fearful Troops | Firm Terms | 10% more owed on a new loan at interest |
| Breadbasket | Open Hand | The families pay 20 points more of each collection |
| Large Levies, Heregeld, Defensive Measures | A Loyal Household, The Communal Purse, Wary of Informers | Unchanged; the name only |

### Left out

- The Dayyan as your chavruta: Daniel preferred a new task to a repaired one.
- The checks in play at the end of section 1 (Meritocracy, Positions of Power, and the income perks beside the Treasury).
- The informers in Keep Our Counsel.
