# Audit: opinion of the leader, prestige and piety costs, decisions

**Status:** read-only audit of `master` at 565e3789, 28 December 2026. Nothing in the repo was changed. CK3, xTiger and the unit tests were not run. Facts come from reading the script; every opinion *total* and every *yearly income* is an estimate and is marked so.

Paths are inside the mod unless they start with "base:". File names without a folder are in the folder named at the head of the table.

---

# PART 1. What members think of their leader

## 1.1 In short

- Too many **permanent** bonuses stack, and the ones that are not permanent barely fade. The cap is 100, and an ordinary five-year leader is at about +75 to +100 before any choice he makes matters.
- The four biggest groups are (1) **religion**: the covenant tenet, the Rabbi trait, the Rabbi trait counted again as a virtue, and virtue traits (+35 to +55); (2) **offices, buildings and the tenure mark** (+20 to +40); (3) **the base game's devotion and fame levels** (0 to +50); (4) **thanks from everyday events**, which stack without limit and fade only 1.2 a year.
- Because the sum passes 100, a loss of 15 or 20 is often not even visible. The Worms journal says so directly ("-15 opinion costs nothing").

## 1.2 Standing sources (last as long as the thing they come from)

| Source | Size | Who feels it | Where |
|---|---|---|---|
| Tenet *Covenant Community* | +10 | everyone of the leader's faith | `common/religion/tenet_types/kehillah_covenant_community_tenet.txt:24`. In Ashkenaz, Yerushalmi, Talmud Torah, Baalei haMiqra and the Israelite rite; not in Sepharad |
| Rabbi trait | +5 | same faith | `common/traits/kehillah_traits.txt:142` |
| Rabbi trait, three tracks | +5 at 65 and +5 at 100, each track | same faith | same file :201-249. I assume the two steps add up (up to +30 in all); not tested |
| Rabbi trait as a **virtue** | +10 | same faith, where *Scholarly Study* is held | `kehillah_study_and_liturgy_tenets.txt:28` |
| Virtue traits | +10 each, *just* +15; sins the reverse | same faith | base: `religion_types/00_judaism.txt:48`; define `VIRTUOUS_TRAIT` |
| Devotion level | -10, 0, 5, 10, 20, 30... | same faith | base: `00_defines.txt:473` (`PIOUS`) |
| Fame level | -10, 0, 5, 10, 20, 30 | everyone | base: `00_defines.txt:474` (`PRESTIGIOUS`) |
| Diplomacy | about 1 per point above the average | everyone | base: `00_defines.txt:479` |
| Seat on the council | +10 | councillors | base: define `IS_ON_THE_COUNCIL` |
| Close family | +25 to +50 | spouse, parent, child, sibling | base: defines |
| Same dynasty; each shared or opposite trait | +5; +5 or -5 | | base: defines |
| Tenure mark | +15, +7, 0, -7, -15 | courtiers | `common/modifiers/kehillah_tenure_mark_modifiers.txt:8-23` |
| Gabbai Tzedakah | +2/3/5/7/10 by aptitude | courtiers and guests | `kehillah_minor_positions.txt:845-857` |
| Shammash, Shamash of the Kahal, Tov ha-Ir, Hostel Keeper, Bet Din Shamash | +1 to +5 **each** | courtiers | `kehillah_communal_offices.txt:182, 2321, 2558, 7061, 9195` |
| Hekdesh I / II / III | +5 / +5 / +10 | courtiers and guests | `kehillah_domicile_buildings.txt:1231, 1303, 3734` |
| Tamchui | +5 | courtiers and guests | same file :3840 |
| Student, rebbe, study partner, disciple | +10 to +30 | that person | `common/scripted_relations/kehillah_yeshiva_relations.txt` |
| Lifestyle perks | up to +10 each | courtiers or councillors | base-game perks |
| Overcrowded quarter | -5 | courtiers | `kehillah_modifiers.txt:82` |
| New leader | up to about -20, fading | everyone | base "Short Reign", halved by `kehillah_government.txt` (`short_reign_duration_mult = -0.5`); shifted by the new leader's welcome (`kehillah_new_leader_modifiers.txt`) |

## 1.3 Timed sources

| Source | Size | Lasts | Stacks? | How often |
|---|---|---|---|---|
| Everyday events ("Days of the Community") | 80 thanks of +10 to +25; 46 slights of -10 to -20 | fades **1.2 a year**, so +20 lasts about 16 years | **yes**: base-game grateful, pleased, disappointed, annoyed | one event a quarter for a player; 1 to 3 people each |
| Paid well / handsomely | +10 / +20 | 120 days, renewed each quarter | no | every quarter while the budget line is generous (`kehillah_budget_effects.txt:139-160`) |
| Paid poorly / not at all | -10 / -25 | 120 days | no | the same |
| Tzedakah given | +5 general | 2 years | no | every 2 years, so nearly permanent (`kehillah_modifiers.txt:31`) |
| Dispute settled | +10 courtiers | timed modifier | no | after a settlement (`kehillah_modifiers.txt:24`) |
| Holiday scenes | +5 to +8 general | 1 to 3 years | different ones add up | several a year |
| Books read | +5 same faith; readings before the court +10 | timed | different ones add up | with study |
| Hired rabbi, recruited newcomer | +30 | 5 or 10 years | no | once a person |
| Endorsed as successor | +15 | 20 years | no | once a person |
| Dispute over the seat: rallied, gift, won over, settled | +12, +15, +40, +25 | 3 to 5 years | no | during a dispute |
| Leader set over the community by the lord | -30 | 10 years | no | once |
| Ordinance | -15, all adult courtiers of the faith | 5 years | no | by choice |
| Bet Din rulings | see 1.7 | | | up to one sitting a year, three cases |

Counts across the mod of the slow-fading base-game types: grateful 116, pleased 116, respect 79, friendliness 12, against disappointed 132, angry 46, annoyed 13. Many of the unhappy ones fall on lords and contract people, not on members, which is why the balance *inside* the community is so positive.

## 1.4 Worked examples (estimates)

An ordinary householder of the leader's own rite in Ashkenaz, no family tie.

| | (a) average new leader | (b) five years, a few buildings | (c) Worms 1066, two to three years in |
|---|---|---|---|
| Covenant tenet | +10 | +10 | +10 |
| Rabbi trait, and tracks | +5 | +10 | +15 |
| Rabbi as virtue | +10 | +10 | +10 |
| Virtue traits | +10 (one) | +10 | +25 (*just*, *patient*) |
| Devotion and fame | 0 | +10 | +20 to +30 |
| Offices (three or four filled) | +5 | +12 | +15 |
| Hekdesh, Tamchui | 0 | +5 | +10 |
| Tenure mark | 0 | +7 | +15 |
| Tzedakah, holidays, readings | 0 | +10 | +15 |
| Pay (if on the budget, and generous) | 0 | 0 to +10 | +10 |
| Event thanks | 0 | +5 to +15 | +10 to +20 |
| New leader | -10 to -20 | 0 | 0 to -5 |
| **Householder** | **about +25** | **about +90 to +100** | **about +145 to +170, shown as +100** |
| **Councillor (+10)** | **about +35** | **+100** | **+100, with 50 or more to spare** |

The Worms leader starts with four traits that feed this (`history/characters/worms_1066.txt`: learning education 4, theologian, just, patient, plus the Rabbi trait). Column (b) shows the problem does not depend on him.

## 1.5 Proposed tuning

Principle: cut what is **counted twice or never fades**, leave the base game's own terms alone (they are shared with every other ruler), and let events move people for a few years.

| Source | Now | Proposed | Why |
|---|---|---|---|
| Covenant tenet | +10 | **+5** | also makes Ashkenaz less different from Sepharad |
| Rabbi trait's own bonus | +5 | **0** | he already counts as virtuous |
| Rabbi tracks | +5 at 65, +5 at 100 | **+5 at 100 only** | rewards mastery, not routine study |
| Tenure mark | +15 / +7 / -7 / -15 | **+10 / +5 / -10 / -20** | losing ground should hurt more than gaining it helps |
| Gabbai Tzedakah | +2 to +10 | **+1 to +5** | |
| The five other offices | +1 to +5 each | **0**, except the Hostel Keeper, for guests only | five small bonuses make one big one; they have other effects |
| Hekdesh I / II / III | +5 / +5 / +10 | **+2 / +3 / +5** | |
| Tamchui | +5 | **+2** | |
| Tzedakah given | +5 general | **+5, courtiers only** | "general" also reaches lords |
| Dispute settled | +10 | **+5** | |
| Pay | +20 / +10 | **+10 / +5**; keep -10 / -25 | |
| Event thanks | base-game types, stack, 16 years | **one mod opinion, "Helped us": +20, 4 years, decaying, does not stack** | the largest single fix |
| Event slights | base-game types | **"Turned us away": -25, 5 years, decaying, does not stack** | slightly larger and longer than thanks |

Expected result (same method as 1.4):

| | (a) new | (b) five years | (c) Worms |
|---|---|---|---|
| After the cuts | about +5 to +15 | about +50 to +60 | about +90 |
| With a further standing **-15** for every Kehillah leader | about -10 to 0 | **about +35 to +45** | **about +75** |

The -15 would be one line, `courtier_opinion = -15`, in the leader's `character_modifier` (`common/governments/kehillah_government.txt:163`). In the world: he is a neighbour who taxes them, not a prince. **I recommend making the cuts first, reading real numbers in a game, and adding the -15 only if five-year leaders still sit above +50.**

## 1.6 What reads opinion and would shift

| Reads it | How | Effect of the tuning |
|---|---|---|
| Candidate score for the succession | the board's opinion x 0.2 (`kehillah_candidacy_values.txt:20, 190-210`; `kehillah_leadership.txt:434`) | a candidate at +100 has +20 points, at +40 has +8. Candidates are compared with each other, so the order changes little |
| **Dispute over the seat** | officers: difference x 0.2, limit 20; householders: x 0.25, limit 25 (`kehillah_dispute_values.txt:78-135`) | **largest shift.** A head at +100 against a claimant at +20 starts about 36 ahead; at +40 about 9 ahead. Claimants were made stronger on 28 December, so check the balance again. If heads fall too often, use 0.25 and 0.3 |
| House of David and Sanhedrin elections | steps at 25, 60 and -25 | fewer automatic supporters: good |
| Response of the losing party in court | +15 to accept at 25 or more; +10 to refuse below -25 (`kehillah_court_response_effects.txt`) | more refusals, as intended |
| "A member who likes us" in jobs | 25 or more (`kehillah_job_triggers.txt:93`) | fewer people qualify; lower to 15 if jobs dry up |
| Sanhedrin founder and assents | 40 or more; 0 or more (`kehillah_sanhedrin_road_triggers.txt:193`) | mostly outsiders; the founder test may bite |
| Complaints about a ruling | -30 or worse (`kehillah_bet_din_benches_values.txt:54`) | will at last happen |
| Study partner | -10 or better | almost none |
| **Holiday forgiveness scenes** | look for *named* opinions such as shamed, resentful, unpaid (`jewish_holiday_scene_triggers.txt:134-212`) | **do not rename or remove those names.** Add any new grievance to the list |
| Base-game interactions, schemes, courtiers leaving | opinion directly | refusals become possible |

## 1.7 Bet Din rulings today

Two systems live side by side.

**The 40 rewritten cases** (`kehillah_din_outcome_effects.txt`), drawn first:

| Outcome | Who | Opinion of the judge |
|---|---|---|
| Won | that party | +20, 5 years, fading |
| Lost | that party | -20, 5 years, fading |
| Lost a little (compromise) | both | -10, 3 years |
| Shamed | that party | -30, 8 years, and he loses 75 prestige |
| Weak ruling | both parties | a further -10, 3 years (:29-30) |
| Strict or lenient ruling | zealous courtiers | +10 or -10, 5 years |
| A group helped or hurt | matching courtiers | +20 or -10 |
| The lord pleased or displeased | the lord | +10 or -10, 5 years |
| Ordinance | every adult courtier of the faith | -15, 5 years; 150 prestige |
| **Family of either side** | | **nothing** |
| **Officers, as officers** | | **nothing** |

Across the 40 cases: 77 gains, 71 losses, 28 small losses, 7 shamings. **Opinion is not scaled by how strong the ruling was**, although piety, prestige and pillars are.

**The older cases** (`kehillah_bet_din_sources_effects.txt:33`): favoured +25 / +20 / +5, against -5 / -10 / -25, by strong / fair / weak ruling, 4 years. These do scale.

**A gap.** After an older case the loser may accept, bear a grudge, refuse the ruling or appeal to the lord (`kehillah_court_party_response_effect`). That effect is called from one place, the older cases' effect. **The rewritten cases never call it.** They are drawn first, so refusals and appeals are nearly dormant until they run out.

**Do losers resent the judge enough to matter? No.** -20 fading over 5 years averages about -10. Against a sum of 120 or more it does not even move the number on screen.

### Proposed numbers

| | Strong ruling | Sound ruling | Weak ruling |
|---|---|---|---|
| Winner | +20, 5 years | +20, 5 years | +10, 3 years |
| Loser | **-20, 8 years** | **-30, 8 years** | **-40, 8 years** |
| Loser's close family at this court (adults) | **-5, 5 years** | **-10, 5 years** | **-15, 5 years** |
| Winner's close family | +5, 3 years | +5, 3 years | 0 |
| Shamed (instead of loser) | -40, 10 years; family -15 | the same | the same |
| Compromise | -5 each, 3 years | -10 each | -15 each |

- These replace the flat -20 and the extra -10 for a weak ruling. The strength of the argument becomes the way to soften the cost, which gives preparation a purpose.
- Call the response effect from the rewritten **civil** cases. `kehillah_court_civil_case_trigger` already lists several of them; the "who was favoured" marks must be set first, because the effect reads them.
- Why a sitting is not a net loss: three cases touch about three winners and three losers and their households, while the Stability, piety and prestige gains and a strong close (250 piety, against a cost of 100) reach the whole community.
- To make grievances last in play and not only in numbers: a household that has lost **twice** in ten years could join the pool for a challenge to the seat.

---

# PART 2. Prestige and piety

## 2.1 What they can be spent on

Base-game yardsticks (base: `script_values/00_basic_values.txt:1050-1055, 1181-1186`):

| | tiny | minor | medium | major | massive | monumental |
|---|---|---|---|---|---|---|
| Prestige | 35 | 75 | 150 | 350 | 750 | 1500 |
| Piety | 25 | 50 | 100 | 250 | 500 | 1000 |

**Piety**

| Spend | Cost | Who | Where |
|---|---|---|---|
| Learn Torah; a new course from the library window | 10 | any Jewish scholar | `kehillah_script_values.txt:1275`; typed again as `-10` in `kehillah_library_effects.txt:1200` |
| **Write a Sefer** | **75** | any writer | `kehillah_script_values.txt:146` |
| Host a Bet Din | 100 | leader | `kehillah_bet_din_overdue_values.txt:23` |
| Judge a Book | 100 | head of rite, great scholar | decision |
| Announce a Revelation | 100 | mystic | decision |
| Bring a Matter | 100 | leader | interaction |
| Pronounce a cherem | 150; answering a refusal, half that | leader | `kehillah_cherem_values.txt:52` |
| Do Teshuvah | 200 | man under cherem | `kehillah_cherem_values.txt:55` |
| Proclaim the Messiah | 250, or 150 when hopes are feverish | leader, landed | `kehillah_messiah_values.txt:69` |
| Restore the Sanhedrin | 1000, and 750 prestige | Rabbinic ruler | `kehillah_sanhedrin_values.txt:7-8` |
| Join the Jewish People | 50 or 200 | convert | decision |
| Permit or Forbid a Tenet | 100 | head of faith | base-game decision |
| Raise the settlement law | 100, free for a Jewish ruler | host ruler | `kehillah_settlement_policy_values.txt:11` |
| Synagogue and religious buildings | 4 to 50 | leader | buildings |

**Prestige**

| Spend | Cost | Who | Where |
|---|---|---|---|
| Seek Endorsement | 50 | candidate | `kehillah_candidacy_interactions.txt:61` |
| Ask Around for Work; Seek an Approbation; ask a she'elah | 75 | leader; author | decisions; `kehillah_sheelah_values.txt:20` |
| Endorse a Successor | 100 | leader | `kehillah_script_values.txt:1524` |
| Join the Local Jewish People | 100 | leader | decision |
| **Stand for a seat** | **100, plus 10 for each community ranked below it; half if invited** | player | `kehillah_candidacy_values.txt:115` |
| **Press a claim on a seat** | **150** | Jewish adventurer | `kehillah_seat_claim_interactions.txt:13` |
| Exilarch's licence; call a Synod; make an ordinance; Raise the Banner | 150 | leader | `kehillah_synod_values.txt:8`; `kehillah_bet_din_sources_values.txt:69` |
| Change the style of leadership | 300 | leader | `kehillah_leadership_style_values.txt:24` |
| Petition for Land | 500 | leader in the Land | `kehillah_sanhedrin_values.txt:12` |
| Restore the Exilarchate | 500, less for the seat's holder, with 300 gold | House of David | `kehillah_exilarch_values.txt:7-17` |
| Office of the Gaon | 1000, and 500 piety | nobody: the decision is dead | |

**The pattern:** what a leader does often costs 10 to 100. Everything above 300 happens once in a life or never.

## 2.2 Income (rough)

- **Monthly trickle is small.** Synagogue 0.25 to 0.5 piety, study house 0.25 to 0.5 prestige, offices 0.03 to 0.15 each, Rabbi trait 0.1 plus up to about 0.9 with all tracks. About 10 to 25 of each a year.
- **Events and finished work bring nearly all of it**, in lumps of 50 to 350: holidays (38 piety gains in scene options, mostly 50 and 100), everyday events (22), sermons (25 plus hidden rewards), study (25 for each step of depth), contracts (75 to 150 prestige), answers to she'elot (75 to 150), a strong Bet Din (250 piety), a finished book (100 to 500 piety and 150 to 750 prestige).

| | Piety a year | Prestige a year |
|---|---|---|
| Ordinary leader, moderate play | 150 to 300 | 100 to 250 |
| Active scholar (Worms playtest) | 500 to 900 | 700 to 900 |

The Worms figures come from the journal: 1,270 piety after about nine months; 550 piety and 900 prestige unspent in September 1069; 3,123 prestige unspent in May 1070. The "ordinary" row is my estimate and needs a real run.

## 2.3 Daniel's four ideas

### Writing a book costs a lot of piety

- **Today:** 75, taken when writing begins. A finished book pays back 100, 250 or 500 piety and 150, 350 or 750 prestige, plus a language bonus of 100 piety or 150 prestige. **Every finished book earns more than it cost.**
- **A flat 1000:** the active scholar could afford one every year or two, an ordinary leader one in four to six years, so the first book would come very late. Even an illustrious one would not return its piety, which is fine. It is the *first* book that suffers.
- **The AI:** `kehillah_writing_start_effect` and the decision both test for the piety. Below the cost an AI author **does not write**. A flat 1000 would stop most AI books, including the historical ones.

**Proposal: the price rises with the author's own finished books.**

| Author's books so far | Cost |
|---|---|
| none | 250 (major) |
| one | 500 (massive) |
| two or more | **1000 (monumental)** |
| AI author, any | 75, as now |
| Historical author's own work | 75 for the AI; half price for a player |

**Files, so as not to collide with the writing session.** Every check reads the one value `kehillah_rabbi_book_piety_cost`, so the change can be **one block in `common/script_values/kehillah_script_values.txt:146`**. These only read it and need no edit: `kehillah_rabbi_book_decisions.txt:54`, `kehillah_writing_effects.txt:120-163`, `kehillah_spark_actions.txt:17`, `kehillah_writing_events.txt:22`, and `kehillah_spark_generated_gui.txt`, which is generated by `scripts/kehillah_writing_sparks.py:1224`. To check: a count of the author's finished books must exist or be added (the writing session's ground), and the comment at :1269 names the old 75. Agree it with that session or let them make it.

### Reading costs a little more

- **Today:** 10 to begin a course. Each step of depth returns 25, so reading always earns piety.
- **Proposal: 50 (minor) for a player, 10 for the AI.** Two steps still repay it, so it asks for some piety in hand without punishing study.
- **Where:** `kehillah_script_values.txt:1275`, **and** the typed `add_piety = -10` in `kehillah_library_effects.txt:1200`, which must read the value or the library button stays cheap. The refund in `kehillah_study_torah_events.txt:539` already reads it.
- **The AI:** the decision charges the cost directly, so poor AI scholars would study less at 50. Hence the exemption.

### Spending prestige in a dispute over the seat

- **Today:** nothing can be bought with prestige. The options are a speech, winning an officer, giving to the poor (gold), calling in a debt, or answering. The end pays or costs 75 to 150 prestige.
- **Proposal:** one new option for each side, once in a dispute: **"I remind them who I am."** No roll. It moves the leaning by **6**; a won speech gives 12 and an officer 4 to 6.

| Rank of the community | Cost |
|---|---|
| lower half | 75 |
| upper half | 150 |
| among the ten first | 350 |

- **Where:** a new option in `events/kehillah_dispute_events.txt`, in .0010 (claimant) and .0020 (head), and one value in `kehillah_dispute_values.txt`.
- **The AI:** `ai_chance` about 15, and 0 unless it has twice the cost.

### Claiming or standing for a seat costs more

- **Standing** already grows with rank, but from a low base. **The AI never stands** (`kehillah_candidacy_interactions.txt:6-9`: players only), so the price can rise freely. Proposal: **base 250 in place of 100, keep +10 for each community below it, keep half price when invited.** A small seat costs about 250; a great one 600 or more where some forty communities are ranked.
- **Pressing a claim:** proposal **150 / 350 / 750** by the same three ranks as above. The AI does not use this interaction; its residents open disputes free through a yearly check (`kehillah_dispute_on_actions.txt`), which would not change.
- **Endorsement:** 50 to **150**, since it buys real points in the score.

## 2.4 Five other sinks

| Sink | Cost | Why it fits |
|---|---|---|
| **Stand behind a ruling** when a loser refuses or appeals | 150 prestige: the refusal roll is made again | works with 1.7; the refusal event exists |
| **Host the holiday openly**, a larger table in the holiday scenes | 100 piety and gold for the *open table* bonus | today the scenes only pay out |
| **Write on another community's behalf** to its lord, through the existing aid letters | 150 prestige | a reason for a great name to matter abroad |
| **Dedicate a building** when a synagogue or study house tier is finished | 250 piety: a lasting Greatness gain, once a tier | a sink that grows with the quarter |
| **Release from an ordinance or cherem** made earlier | 150 prestige or 100 piety | pairs with the approved repeal of decrees |

---
# PART 3. Decisions

## 3.1 In short

- There are **84** decision blocks: 79 are the mod's, 5 replace base-game ones.
- **Two are dead** (`is_shown = { always = no }`): *Establish the Office of the Gaon* and *Name the Messiah*. A third, *Ask for a Head of the Jews*, is for the AI only; players use an interaction.
- For the rest I found something in the script that can make them appear. I read triggers; I did not see them in a running game.
- **The "nameless" Major decision is not nameless.** It is *Rebuild the Temple / The Temple in Jerusalem* (`kehillah_temple_decision`), whose title is chosen by a trigger, so a simple search finds no name. Both texts exist.
- The clutter is mostly **danger and recovery**: 15 decisions, nearly all of which only open an event. Up to three show during a warning, four when a host is armed, and seven or eight in recovery, on top of the everyday list.

## 3.2 Every decision

Pictures: **M** = the mod's own, B = base game. Group: K = Kehillah, S = Study, Maj = Major, Rel = Religious, Rea = Realm, Adv = Adventurer, "-" = none.

### Everyday community

| Decision | Group | Seen by, and when | Picture | Verdict |
|---|---|---|---|---|
| Convene the Bet Din | K | adult leader, always | M bet_din | keep |
| Deliver a Sermon | K | leader, always | M sermon | keep |
| Distribute Tzedakah | K | leader, always | M tzedakah | keep |
| Ask Around for Work | K | leader with the adventurer DLC, always | B merchant | keep |
| Invest in a Voyage | K | has a Funduq or a merchant style | B spend_money | keep |
| Secure Construction Permission | K | charter requires permission | B spend_money | keep |
| Seek a Rabbi | K | no Dayyan in office | M bet_din | keep |
| Take Up the Community's Ways | K | not new in the seat, most members of another Jewish culture | B tale | **merge** with the next |
| Take Up the Community's Custom | K | the same, for rite | B tale | **merge** |
| Send Out Settlers | K | quarter overcrowded | M settlers | **merge** with the next |
| Ask Families to Leave | K | quarter overcrowded | M settlers | **merge** |
| Appeal for Communal Aid | K | Prosperity below Healthy, not in recovery | B misc | keep, and let it cover recovery |
| Write the Memorbuch | - | community remembers a pogrom | M scribe | keep, move to K |

### The seat

| Decision | Group | Seen by, and when | Picture | Verdict |
|---|---|---|---|---|
| Seek a Seat | K | player leader or Jewish adventurer | M seek_seat | keep |
| Stay with My Community | K | leader who has not said so | M quarter | **move into** Seek a Seat |
| Answer Other Communities Again | K | leader who has | M quarter | **move into** Seek a Seat |
| The Dispute Over the Seat | K | player in a running dispute | M quarter | keep |
| Step Down and Take to the Road | K | leader with the adventurer DLC, always | B decision_city | keep |

### Danger, decree, trial, edict

| Decision | Group | Seen when | Picture | Verdict |
|---|---|---|---|---|
| Steady the Kehillah | K | warning | M quarter | **merge** into *Meet the Danger* |
| Call for Restraint | K | warning | M quarter | **merge** |
| Make Our Case | K | warning | B realm | **merge** |
| Seek Protection (danger) | K | host is armed | M quarter | **merge** into *The Host Is Coming* |
| Defend the Quarter | K | host is armed | M quarter | **merge** |
| Parley with the Host | K | host is armed | B realm | **merge** |
| Contribute Gold | K | host is armed; may be repeated | B golden_age | keep: its price changes with each use |
| After the Danger | K | any outcome | B golden_age | keep |
| Take Stock at the Gate | K | the quarter was held | B siege | **merge** into After the Danger |
| Seek Relief | K | recovery, with dead or lost buildings | B golden_age | **merge** into *Rebuild the Community* |
| Settle the Reckoning | K | recovery | B realm | **merge** |
| Ask Another Kehillah for Books | K | recovery, books lost | B realm | **merge** |
| Demand Justice | K | recovery, attackers unpunished | B realm | **merge** |
| Redeem the Captives | K | recovery, captives held | B realm | **merge** |
| Speak for the Forced Converts | K | recovery, forced converts alive | B realm | **merge** |
| Appeal for Rebuilding Aid | K | recovery | B misc | **merge**: opens the same event as Appeal for Communal Aid (`kehillah_mutual_aid.0010`) |
| Answer the Decree | K | decree proclaimed | M quarter | keep |
| After the Decree | K | decree enforced, suspended or withdrawn | B golden_age | keep; a natural home for repeal |
| Prepare the Defence | K | Talmud trial, denunciation or seizure | B assembly | **merge** into *The Trial of the Talmud* |
| Seek Protection (trial) | K | trial, until the verdict | B kneeling | **merge** |
| Save the Books | K | trial, until the verdict | B golden_age | **merge** |
| After the Verdict | K | trial over | B assembly | keep |
| Answer the Edict | K | expulsion ordered, not defied | M quarter | keep |
| Leave in Good Order | K | expulsion ordered | M settlers | keep: still needed after defying |
| Warn a Community | K | player leader who has answered a claimant and does not support him | M quarter | keep |

### Learning

| Decision | Group | Seen by, and when | Picture | Verdict |
|---|---|---|---|---|
| Learn Torah | S | any Jewish ruler, adventurer or scholar near a library | M study_hall | keep |
| Seek New Books | S | leader with a library | M book_search | keep |
| Redeem Seized Books | S | seized books are for sale | B misc | **move into** Seek New Books |
| Plan a Yeshiva Visit | S | any adult Jew | M yeshiva_visit | keep |
| Leave the Yeshiva | S | player enrolled | B misc | keep |
| Write a Sefer | S | any Jewish leader, landed ruler or reader | M scribe | keep |
| Collect My Travel Notes | K | Petahiah, notes ready | M scribe | **make an event** when the notes are ready |
| Gather the Responsa | S | community has answered she'elot | M scribe | keep, show only when enough are gathered |
| Seek an Approbation | S | has written a book | M scribe | keep |
| Judge a Book | S | head of rite, or Learning 22 with a famous yeshiva | B misc | keep; the journal says its options read "No immediate effects" |
| Endow a Beit Midrash | S | Jewish landed ruler, county or more | M study_hall | keep |
| Found a Yeshiva | S | Jewish landed ruler, library, no yeshiva | M study_hall | keep |
| Invite a Great Teacher | S | the same | M study_hall | keep |

### Religion

| Decision | Group | Seen by, and when | Picture | Verdict |
|---|---|---|---|---|
| Do Teshuvah | Rel | under cherem | B misc | keep |
| Compose or Perform Sacred Verse | Rel | *Sacred Liturgy* tenet (Sepharad and others) | B misc | keep |
| Remember Those Who Endured | Rel | *Kiddush haShem* tenet, by rite or personally | B misc | keep |
| Send Alms to a Sacred Site | Rel | *Mourners of Zion* tenet (Yerushalmi and others) | M tzedakah | keep |
| Preach as a Maggid | Adv | Jewish adventurer | M sermon | keep |
| Announce a Revelation | Maj | possessed, or a mystic | B major_religion | keep, **not Major**: move to Rel |
| Proclaim the Messiah | Maj | leader or landed, hopes stirring | B major_religion | keep |
| Name the Messiah | Maj | **never** | B major_religion | **remove** |
| Join the Jewish People | - | covenantal rite, not of a Jewish culture | B realm | keep, move to Rel |
| Join the Local Jewish People | - | lives among another Jewish people | B realm | keep, move to Rel |

### Great undertakings and rulers

| Decision | Group | Seen by, and when | Picture | Verdict |
|---|---|---|---|---|
| Restore the Sanhedrin | Maj | **any** Rabbinic ruler until it exists | M restore_sanhedrin | keep; show only at devotion level 3 or more, or once begun |
| Petition for Land | Maj | leader in the Land, road begun | M petition_for_land | keep, **not Major**: move to K |
| Restore the Exilarchate | Maj | male leader of the House of David, no Exilarch | B major_religion | keep |
| Establish the Office of the Gaon | Maj | **never** | M gaon_academy | **remove** |
| The Temple in Jerusalem | Maj | Jewish holder of Jerusalem, something lacking | M jerusalem, temple_hall, temple_altar | keep |
| Raise the Banner | K | leader where the county is Jewish | B misc | keep |
| Prepare the Rising | K | the same | B misc | **merge** into Raise the Banner |
| Found a Jewish Community | Adv | Jewish adventurer | M settlers | keep |
| Establish a Head of the Jews | Rea | host ruler who favours Jews | B realm | keep |
| Abolish the Head of the Jews | Rea | host ruler with that office | B realm | keep; an earlier playthrough saw a blank office name |
| Ask for a Head of the Jews | K | **AI only** | B realm | keep as it is; players never see it |
| Invite Jewish Settlers | Rea | ruler with the encouraging law | M settlers | keep |
| Invite Jewish Settlers to England | Maj | King of England after the conquest, for a time | M settlers | keep, **not Major**: move to Rea |
| Permit a Tenet; Forbid a Tenet | Maj | head of faith | B | base-game override, leave |
| Withdraw Funds from Treasury | admin | rulers with a treasury | B | base-game override, leave |
| Convert to Local Culture | - | ruler above baron | B realm | base-game override, leave |
| Proclaim the Living Word | Maj | non-Jews only | B | base-game override, leave |

## 3.3 Proposed cuts

| Change | Fewer |
|---|---|
| Remove the two dead decisions | 2 |
| Warning: three into **Meet the Danger** | 2 |
| Armed host: three into **The Host Is Coming** (Contribute stays) | 2 |
| Recovery: seven into **Rebuild the Community** | 6 |
| Take Stock into After the Danger | 1 |
| Trial: three into **The Trial of the Talmud** | 2 |
| Stay and Answer Again into **Seek a Seat** | 2 |
| Ways and Custom into **Take Up the Community's Ways** | 1 |
| Send Out Settlers and Ask Families to Leave into **The Quarter Is Too Full** | 1 |
| Prepare the Rising into **Raise the Banner** | 1 |
| Redeem Seized Books into **Seek New Books** | 1 |
| Collect My Travel Notes becomes an event | 1 |
| **Total: 84 to 62 (the mod's own: 79 to 57)** | **22** |

This also ends the double name "Seek Protection". A merged decision opens one event that lists the actions, each keeping its own "already used" mark and reason for being unavailable.

**What the merges touch:** the situation windows name these decisions (`kehillah_crisis_situation.txt`, `kehillah_trial_situation.txt`), as do the alerts (`kehillah_crisis_action_alerts.txt` and others in `common/important_actions`), `kehillah_crisis_act_events.txt` and `kehillah_talmud_trial_events.txt`. The AI weighs each decision separately today, so the merged events need `ai_chance` values that keep those weights. *Raise the Banner* costs 150 prestige and *Prepare* costs gold, so the costs must move into the options.

**What is lost:** the danger window's own list of actions is built from these same decisions (`situation_decisions`, `kehillah_crisis_situation.txt:104`). After a merge it would show one entry for each phase, and the player opens it to see the separate actions. If you would rather keep the actions listed there, merge only the recovery and trial groups, which are the longer ones.

## 3.4 Grouping

- **Kehillah:** community, seat, danger. Order: anything urgent first, then Bet Din, Sermon, Tzedakah, Work, Seat, Step Down last.
- **Study:** all books and learning.
- **Religious (base-game tab):** Teshuvah, Verse, Remember, Alms, Revelation, the two Join decisions.
- **Major:** only Sanhedrin, Exilarchate, Temple, Proclaim the Messiah, and the base game's own.

## 3.5 How many a leader sees at once

The mod's decisions only; base-game ones come on top (the Worms journal counted 15 in all at the start).

| Situation | Now | After |
|---|---|---|
| Ordinary leader in Ashkenaz, quiet year | **12** | **10** |
| The same in Sepharad (adds Sacred Verse) | 13 | 11 |
| The same, crowded, poor and of another custom | 16 to 17 | 13 |
| Warning of danger | 15 | 11 |
| Armed host | 16 | 12 |
| Recovery, all losses present | up to 20 | 12 |

The quiet twelve: Bet Din, Sermon, Tzedakah, Work, Seek a Seat, Stay, Step Down, Learn Torah, Seek Books, Plan a Visit, Write a Sefer, Restore the Sanhedrin. The last and *Stay* go.

## 3.6 Art

**Decision pictures in the game** (`gfx/interface/illustrations/decisions/`, 26 files). In a European and a Middle Eastern version: bet_din, book_search, **quarter**, scribe, seek_seat, sermon, settlers, study_hall, tzedakah, yeshiva_visit. Single: gaon_academy, jerusalem, petition_for_land, restore_sanhedrin, temple_altar, temple_hall.

**The gates-barred picture is `kehillah_decision_quarter`**: people push the great doors of the quarter shut, by torchlight in Europe and under a dust-yellow sky in the Middle East. The contact sheet calls it "Quarter in danger". It is right for danger, but it is **also used for *Stay with My Community*, *Answer Other Communities Again*, *The Dispute Over the Seat* and *Warn a Community*,** where nobody is at the gates. The first two go; the third should use seek_seat (an empty chair before the board), the fourth scribe (it is a letter).

**Painted but not used by any decision** (`scripts/decision_art_sources`): yeshiva_door (European and Middle Eastern: a traveller at the door of a study hall), closer versions of yeshiva_visit, earlier versions of the others. **Empty rooms painted for events** (`gfx/interface/illustrations/event_scenes/`): two synagogue interiors, the Bet Din room, the Mount of Olives, the Kallah courtyard, the Synod hall, the Sanhedrin seats, three of the Temple.

### Decisions that stay and now use a base-game picture

| Decision | Use |
|---|---|
| Meet the Danger; The Host Is Coming; Contribute Gold | **have:** quarter |
| Raise the Banner | **have:** quarter |
| The Trial of the Talmud; After the Verdict | **new 1:** books on a cart |
| After the Danger; Rebuild the Community; After the Decree | **new 2:** the morning after |
| Head of the Jews: Establish, Abolish, Ask; Secure Construction Permission | **new 3:** a sealed charter |
| Invest in a Voyage; Ask Around for Work | **new 4:** a loaded quay |
| Do Teshuvah; Sacred Verse; Remember Those Who Endured; Announce a Revelation | **have:** the synagogue interiors, cropped to the decision shape |
| Appeal for Communal Aid | **have:** scribe (a letter) |
| Judge a Book | **have:** the Bet Din room, cropped |
| Take Up the Community's Ways | **have:** sermon |
| Join the Jewish People; Join the Local Jewish People | **have:** yeshiva_door (welcomed at a door), from the sources |
| Step Down and Take to the Road | **have:** yeshiva_visit (travellers on the road), or its closer version |
| Leave the Yeshiva | **have:** yeshiva_door or yeshiva_visit |
| Restore the Exilarchate | **have:** gaon_academy (a Babylonian courtyard with an empty seat), free once the dead decision goes |
| Proclaim the Messiah | **have:** jerusalem, or the Mount of Olives cropped |
| Base-game overrides | leave the base game's pictures |

### The smallest set of new pictures: four

No faces, and nothing tied to one region, so one version of each may do.

1. **Books on a cart.** Heavy volumes roped on a handcart in a wet city square, early light.
2. **The morning after.** A quiet lane in the quarter: a mended door, new timber against a wall, a broom, a lamp still burning.
3. **A sealed charter.** Parchment with a hanging wax seal on a plain table, writing tools, a high window behind.
4. **A loaded quay.** Bales, jars and a ledger on a stone quay, a moored ship.

---

# SUMMARY: proposals in priority order

1. **Stop thanks from piling up.** Replace the base-game opinions in the everyday events with one +20 and one -25 that fade in 4 to 5 years and do not stack. It lives almost wholly in `kehillah_days_events.txt`.
2. **Trim the standing bonuses.** Covenant tenet to +5, the Rabbi trait's own bonus to 0 and its tracks to +5 at 100 only, small offices to 0, Hekdesh to +2/+3/+5, pay to +10/+5. Aim: a five-year leader near +50. Measure, then add a standing -15 if needed.
3. **Make rulings cost something.** Loser -20 / -30 / -40 by strength for 8 years; his family -5 / -10 / -15 for 5 years. Reconnect "the loser refuses or appeals", which the 40 rewritten cases never call.
4. **Raise the price of a book by the author's record:** 250, 500, then 1000 piety; the AI pays 75. One value in one file; agree it with the writing session.
5. **Clean the decision list, 84 to 62.** First the two dead ones, then the danger, recovery and trial groups, then *Stay* into *Seek a Seat*. Show *Restore the Sanhedrin* only when it is near.
6. **Prestige for the seat.** Standing from 250; pressing a claim 150 / 350 / 750 by rank; a new dispute option at 75 / 150 / 350.
7. **Study costs 50** for a player, 10 for the AI. Fix the typed `-10` in the library effect.
8. **Pictures:** reassign what exists, then paint four new ones.
9. **Then the extra sinks**, beginning with "stand behind a ruling".

**Do 1 to 3 together and test the dispute over the seat afterwards.** A lower opinion of the head makes every challenge stronger, and claimants were strengthened on 28 December.

**Not determined**
- Real totals in a game. The estimates should be checked by reading opinion tooltips on three leaders.
- Whether the Rabbi tracks' bonuses at 65 and 100 add up.
- Income of an ordinary leader; the only record is of a scholar.
- Whether *Convert to Local Culture* shows for a leader who holds no land.
- The case design in the shared Claude doc, which I could not open. Check the numbers in 1.7 against it.
