**Status:** PROPOSAL, 2026-11-29, Daniel's request after reviewing
[Stability and the court](2026-11-27-stability-and-the-court.md). One part is SOURCE BUILT the same day as a
test, live test pending: the Bet Din's first planner option, **Length of the Sitting** (§8). Everything else
here is unbuilt, and its numbers are first-pass targets for the calibration script in
[pillar ceilings](2026-11-26-pillar-ceilings-deeds-and-founding.md) §7. ROADMAP stays authoritative for what
is built.

**Supersedes** [Stability and the court](2026-11-27-stability-and-the-court.md) as a whole. That spec's
computed quarrels, quarrel rows, neglect factor, escalation into rivalry, newcomer rule, small-community
docket, quarrel-based takkanot and settlers' compact are **dropped**. Kept from it, and restated here so this
document stands alone:
- §0, the hearing doesn't change;
- the pillar separation;
- court authority;
- compliance and defiance;
- jurisdiction as court effectiveness;
- the floor and Synagogue changes;
- the mother community's court.

**Why the quarrel system was dropped (Daniel, 2026-11-29):**
- **It relied too much on the player's own actions.** Its main source, two families sharing a dye works,
  can't happen: workshop slots are separate.
- **The pool was too small.** A community has only 2–5 households, so few conditions would fire.
- **Newcomer quarrels would be repetitive.**

**Would also supersede, once built:**
- [Bet Din overdue](2026-11-08-bet-din-overdue-and-crisis-hosting.md) §1, the flat "No Bet Din for N years"
  term. §3 (no hosting in a crisis) and §4 (the Piety cost) stay.
- The Bet Din's Stability deeds (`kehillah_bet_din_case*_stability_*`, `kehillah_bet_din_session_stability_*`).
- The Prosperity-based household cap (`kehillah_household_cap_value`), replaced by room (§2.3).
- [Pillar ceilings](2026-11-26-pillar-ceilings-deeds-and-founding.md) §4's fading +50 founding deed.

# The court, its pressure, and the community's size

## 0. What does not change

The hearing is the part of the Bet Din that works. This spec leaves alone:
- **The three positions** each judge chooses between, with chances from skill and personality, shown in the
  native preview.
- **The citation screen and the Sefer system:** reliability, rarity, bans and library hooks.
- **The rolls and the verdict:** per-judge rolls, the weighted panel vote, the tie-break and the case result
  (poor, good or great).
- **The session:** its score, thresholds and progress bar, and the conclusion screen's existing content.
- **The bench:** selection, invitations and the cooldown.

The changes sit **before** the hearing (who the litigants are) and **after** it (how the parties respond,
and what the result does to the community).

## 1. Keeping the three pillars apart

| Pillar | Question | Made of |
|---|---|---|
| **Affluence** | What do the households *have*? | Household wealth, livelihoods, businesses, the Kahal House |
| **Stability** | Does the community *govern itself*? | The court's authority, the pressure of unheard matters, offices, protection |
| **Greatness** | What is the community *known for* abroad? | Learning, books, the yeshiva, followers, alumni |

**Rule:** one source may affect two pillars through different channels, but no input is a term in two
pillars. A money ruling moves household wealth (Affluence); its *quality* moves the court's authority
(Stability). The Kahal House's Stability points move to Affluence.

## 2. The community's size

### 2.1 What exists today (checked in source and the 1.21 game files, 2026-11-29)

**Two separate headcounts:**
- **Households** (`kehillah_households`): dynasty houses with a householder, meaning a Jewish man who is
  married or at least 25.
  - **The cap:** 2, plus 1 each at Healthy, Flourishing and Legendary *Prosperity* (Affluence), so 2–5
    besides the leader's.
  - **Yearly growth:** below the cap, an outside family may arrive (15% at Strained, 30% at Healthy, +20%
    with fewer than two families). It comes from another community, more likely a nearby or troubled one.
    Otherwise a grown son may head his own household (40%).
  - **Departures:** low Stability or a hostile host makes families leave.
- **Courtier capacity** (V33): 20, plus 2 per building tier (25 tiers), plus 4–28 from the Prosperity band.
  - **Over capacity:** the overcrowded modifier (courtier opinion −5, stress), arrivals are turned away, and
    the overflow can be sent out as settlers.

**The engine never culls living courtiers.**
- `MAX_COURTIERS_AND_GUESTS_PER_TIER` only stops new *guests* arriving at or above the cap. Its own comment
  says "it won't throw anyone out".
- Courtiers leave on their own through vanilla's `courtier_management`: a base 2% a month, mostly when their
  opinion of the leader is low, lower for family and friends. The mod overrides neither.
- **The real limit is performance:** every character costs the simulation. Keep invented characters
  bounded (§5).

**What's wrong with it:**
- **It's circular.** The household cap comes from Affluence, and households make Affluence.
- **Two limits** measure the same thing differently.
- **Size costs nothing.** Every family has a livelihood, so more people is never a problem to solve.

### 2.2 Households are the population

A household stands for a family and its dependents; its courtiers are the named few. The community's size is
its household count, shown as a named size on the community card:

| Households (besides the leader's) | Size |
|---|---|
| 0–1 | A minyan's worth |
| 2–3 | A small community |
| 4–5 | An established community |
| 6 | A large community |
| 7+ | A great community (Synagogue V, or crowded) |

Size is never a pillar term (§2.5). It matters through room, work, pressure and the unlocks below.

### 2.3 Room: the Synagogue seats the community

**Room** replaces the Prosperity-based cap: 2 households, plus 1 per Synagogue tier (up to 7). A community
needs a bigger synagogue to hold more families, historically and in play.

- **A soft limit, not a hard one.** Above room the community is *crowded*:
  - outside arrivals stop (as now);
  - pressure grows faster (§3);
  - a family is more likely to leave;
  - the Send Out Settlers decision opens, measured in households over room.
- **Courtier capacity (V33) is retired.** Its building tiers and Prosperity bonus fold into room and work.
  The overcrowded modifier now reads households over room.

### 2.4 Work: everyone needs a livelihood

Today every family has an automatic local livelihood. Under this proposal, **local livelihoods are limited:**

```
local places = 2 + market-access term (0–2) + Craft Row tiers
```

- **A household with a place or an assignment** (workshop, venture, lending table) works as now.
- **A household with neither is without a livelihood:**
  - its sustainable wealth uses 10 instead of the ordinary livelihood's 30, so it drifts toward Struggling;
  - it pays no livelihood share to the community;
  - it draws a small monthly relief from the communal purse, which the Gabbai Tzedakah reduces.
- Assignments always pay more than a local place, so building workshops, rows and ventures is how a growing
  community puts its people to work.

This is your "each one costs a little, but a job pays back much more", in the household economy's own
terms. The Households panel already shows each family's livelihood, so one more state ("without a
livelihood") needs no new UI.

### 2.5 Growth without circularity

**Rule:** a pillar's score never raises the input that raises it. Instead, each pillar's buildings gate the
next step of another:

```
Stability ──gates──▶ Synagogue tiers ──room──▶ more households
   ▲                                              │
   │ the court relieves pressure                  ├──▶ more pressure (Stability must keep up)
   │                                              ├──▶ more livelihoods needed (Affluence buildings)
   │                                              └──▶ more learned people (Greatness, the bench)
Affluence ──gates──▶ Kahal House, Craft/Bankers' Rows ──work──▶ households stay out of poverty
Greatness ──gates──▶ Beit Midrash ──▶ scholars, a stronger bench of your own
```

**What more people gives you:**
- **Income:** more livelihood shares (Affluence), if they have work.
- **People:** more candidates for offices, more learned locals who can sit on your own bench (the bench
  lever in §9), more students.
- **Prerequisites:** Synagogue IV and V need 5 and 6 households (the room the tier below gives); Send Out Settlers needs crowding; the size
  name on the card.
- **What it doesn't give you:** a direct pillar score. More people are a reason to build, not a number.

**What more people costs:** pressure on the court, and the need for work. A big community is harder to run.

## 3. Pressure: what makes the Bet Din needed

One stored value on the title, `kehillah_court_pressure`, from 0 to 100: matters waiting for the court.

**It grows every quarter by:**
- 1;
- +0.5 per household;
- +0.5 per household head who is greedy, arrogant, stubborn, vengeful or wrathful;
- +1 per pair of household heads who are rivals;
- +1 while the community is crowded (§2.3);
- −1 while the Dayyan has the Prepare the Bet Din task. The Dayyan hears small matters between sittings,
  which replaces that task's current overdue grace.

**Its cost:** a Stability term of −2 × pressure, at most −200. It is shown as a size, like every pillar
change: Light, Mounting, Heavy or Overwhelming.

**The court relieves it:**

| Case result | Relief |
|---|---|
| Great | −20 |
| Good | −10 |
| Poor | −3 |
| A landmark session | −10 more |

**Rough check:**
- **A small community** (4 households, one stubborn head) gains about 14 a year, so about 42 after a
  three-year cooldown. That's a moderate Stability loss.
  - Three good rulings relieve 30, leaving 12 to carry over.
  - Three great rulings clear it.
- **A large community** (8 households, two hard natures, one rivalry) gains about 28 a year, so about 84.
  - Three good rulings leave 54.
  - It needs great rulings, a longer sitting (§8), or both.

That is the scaling: **a weak bench only chops away at the backlog, and the backlog grows with the
community.** The planner and the top-bar alert ("Matters await the Bet Din") show the pressure's size and
what drives it.

## 4. The court's authority

A lasting score from 0 to 100 on the title (`kehillah_court_authority`). It is the court's record, which
doesn't fade, unlike today's case deeds.

| Authority | Label | Stability term |
|---|---|---|
| 0–24 | Ignored | up to +48 |
| 25–49 | Heeded | up to +98 |
| 50–74 | Respected | up to +148 |
| 75–100 | Revered | up to +200 |

**What moves it:**
- **Each case:** great +5, good +2, poor −4.
- **A session:** a landmark +5; a failed session −10.
- **Defiance (§6):** −5.
- **Succession:** −10, unless the Dayyan stays in office.
- **High pressure:** −2 a quarter while pressure is above 75 (a court that can't keep up).

It never decays on its own.

**An untested court** (before its first sitting, or while Ignored) is forgiven: a poor ruling costs −1 and a
failed session −3, so the first sitting is always worth holding.

**Starting values:**
- pre-authored communities: 50;
- founded communities: §10.

**No new UI:** authority is one Stability breakdown row ("The court is Respected") and one line on the
conclusion screen. It changes in one place: every case resolution already goes through
`kehillah_bet_din_record_case_result_effect` (344 call sites, all inside the case events, each passing its
tier).

## 5. Litigants: real people, from nearby too

Cases stay random. Litigants are cast when a case is drawn, with weights:
- **rivals** are cast together;
- **hard natures** are likelier in disputes;
- **Struggling heads** are likelier in money cases;
- **pairs with low mutual opinion** are likelier;
- **parties of different cultures** are likelier in ritual cases, as conflicting customs (Ashkenazi and
  Sephardi practice).

The case text adds one triggered line saying why these two ("The two families have not spoken since the
betrothal failed").

**The pool, widest first:**
1. **This community's courtiers,** except the leading household.
2. **Courtiers of other communities in diplomatic range** of the same faith. Disputes between communities
   historically came before the larger community's court.
3. **Invented parties for the case:** a cloth merchant from the next town, a widow from a village, a gentile
   creditor where the case calls for one. They're created in the pool at their stated origin, at most two
   per sitting, and are left in the pool afterwards like any pool character.

Repeat litigants are avoided within a sitting where the pool allows. The current pickers stay as the fallback.

**Protected characters (Daniel, 2026-11-29):** never cast anyone who is, or could be, a player's
character, or a player's spouse or child:
- no ruler or adventurer (all playable);
- no player, and no spouse, child or `player_heir` of any player.

This applies to every litigant from outside the convener's own court. In the player's own court, the leader
and his household are already excluded. Merchants who are courtiers of other communities are fine.

**Not built yet:** the case generator scripts add the weights and the wider pool to each case's picker. Each
case's prose is audited for role and gender assumptions as its picker changes.

## 6. Parties respond: the human end of a civil case

In **civil cases** (money, property, contracts, inheritance, marriage terms), the losing party's response is
rolled and shown in the resolution event, so the people stay present all the way to the end instead of the
case closing on the vote.

| Response | When it's likelier | Effect |
|---|---|---|
| **Accepts** | high authority, a great ruling, good opinion of the leader, humble or just | as now |
| **Accepts with bad grace** | an ordinary case | as now, plus the loser's opinion of the winner falls |
| **Refuses** | low authority, a poor ruling, greedy, arrogant, stubborn or vengeful, a Wealthy loser | the case's pressure relief is lost, authority −5, and cherem can follow through the existing system |
| **Appeals to the lord** | only under royal appeal or arbitration jurisdiction (§7) | the lord's court event (§7) |

**Text:** one extra triggered sentence in the resolution, about 25 words, written per response with the
parties' names, so the event doesn't scroll. The response is a weighted roll with the native preview, and a
toast in the vanilla format.

**Implementation path, which leaves the flow alone:**
1. The case generator marks civil cases and records which litigant each winning position rules against.
   Whether every case already knows its loser needs checking.
2. The resolution event's `immediate` rolls the response (`kehillah_bet_din_roll_response_effect`) before
   its text renders, and stores it on the activity.
3. One shared triggered description line reads that variable.
4. The response's effects apply after `kehillah_bet_din_record_case_result_effect`.

The arguments, the citations and the Sefer hooks run earlier in the chain and are untouched.

## 7. The charter: how far the court's rulings reach

Jurisdiction (`var:kehillah_charter_cache_jurisdiction`) stops being a flat Stability term (+22/+12/+10)
and becomes a **static effect on the court's effectiveness**, plus real appeals:

| Jurisdiction | Authority cap | Pressure relief | Responses |
|---|---|---|---|
| **2: Bet Din jurisdiction** | 100 | full | refusal less likely |
| **1: royal appeal** (Christian host) **or arbitration** (Muslim host) | 74 | 75% | a loser may appeal to the lord or the qadi |
| **0: the lord's courts** | 49 | 50% | refusal more likely; money rulings can't be enforced |

**The lord's court**, after an appeal. At most one appeal per sitting. The leader chooses:
- **Pay the lord's fee:** gold, the ruling stands, the lord's opinion is unchanged.
- **Send the Shtadlan to argue it:** a Diplomacy check with the native preview. Success: the ruling stands
  and the lord's opinion rises. Failure: as below.
- **Accept the lord's judgment:** the ruling is overturned, its relief is lost, authority −5. The lord may
  also fine the community and side with the appellant.

This makes royal appeal a material problem (gold, the lord's opinion, overturned rulings) and makes
jurisdiction a term worth winning in a charter revision.

## 8. Planner options and Piety (one option BUILT as a test, 2026-11-29)

Vanilla activities offer planner options in an `options` block, each with its own cost, read back with
`has_activity_option` (debate.txt's `debate_option_books` is the model). The Bet Din now has one:

**Length of the Sitting** (`kehillah_bet_din_option_length`):

| Option | Cases | Extra Piety (on top of the base 100) |
|---|---|---|
| A Single Court Day (default) | 3 | none |
| Monday and Thursday | 4 | 75 |
| A Full Week of Sittings | 5 | 175 |

**How it's built:**
- **The extra cases are new phases** (`phase_bet_din_case_4`, `phase_bet_din_case_5`), each shaped like case
  2. Vanilla's `blocked_phases` removes them unless the longer sitting is chosen.
- **Scaled scoring:** each case's session score is multiplied by 3 ÷ cases in the sitting
  (`kehillah_bet_din_case_score_scale_value`, read through the activity variable
  `kehillah_bet_din_docket_length`). The session thresholds and the progress bar therefore judge a longer
  sitting on its *average* ruling, and stay unchanged. Per-case effects are not scaled, so a longer sitting
  gives more rulings, more pressure relief once §3 exists, and more rabbi XP.
- **Synods and the Sanhedrin** keep their three-phase shape: the longer options block their intents.
- **A stand-in planner** (not a Kehillah government) may only choose a single day, because its Piety is paid
  by the leader at the handoff.
- **The AI** chooses longer sittings only with Piety to spare (400 or 700).
- **Flavor:** Ezra's enactment had courts sit on Mondays and Thursdays, the market days. The phase "The Final
  Matter" is renamed "The Third Matter", since it is no longer always last.
- **Files:**
  - `common/activities/activity_types/kehillah_bet_din_conference.txt` (options, phases 4–5);
  - `common/script_values/kehillah_bet_din_option_values.txt` (costs, AI thresholds, scale);
  - `common/scripted_effects/kehillah_bet_din_scripted_effects.txt` (the scaled score);
  - `localization/english/kehillah_l_english.yml`;
  - three icons: vanilla's travel-length icon for the category, and the case 2 and case 3 icons reused for
    cases 4 and 5.

**Piety:** the base 100 may be cheap for a rabbi-leader. Measure a typical leader's Piety income before
raising it.

**Further options** wait for Daniel. Each should change one clear number in the existing flow, as this one
does. Daniel rejected the earlier ideas as clumsy and mechanically vague. A guaranteed renowned judge was
liked for its flavor but is hard to build.

## 9. Bench quality

Invitations go out to every eligible leader, scholar and learned courtier in range. The best two who accept
sit, so a strong bench today is mostly geography and luck, not something the player achieved. This spec adds
no new lever. The natural one is **growing your own learned people**: your courtiers can sit, so a community
that attracts and raises scholars fields its own strong bench. That belongs to a separate proposal on
finding skilled people (scholars sent by other communities, learned sons-in-law, wandering scholars, yeshiva
graduates), not started.

## 10. Founding

- **No fading founding deed and no settlers' compact.** A new community starts at baseline with no deed.
  Starting authority keeps it in Healthy:
  - **settlers from a mother community:** half the mother's authority, at least 30;
  - **a founder on his own:** 30.
- **New communities start with no pressure,** and with few households it grows slowly. No special rule is
  needed for the first sitting.
- **The mother community's court:** for its first 10 years (`kehillah_settlers_new_community_years`), a
  daughter community counts the mother community's leader (`var:kehillah_mother_community`) as a co-judge
  it can seat at any distance.
- **A rabbi among the settlers:** the settlers' pick prefers one ordained or Learning-12+ courtier (weight
  +3, first one only). The mother keeps its councillors, as now.
- **Greatness keeps its start:** when the Synagogue's points move to Stability (§11), Synagogue I's 40 goes
  onto the Greatness floor (30 → 70).
- **Settlers are counted in households:** Send Out Settlers measures households over room (§2.3), not
  courtiers over capacity.

**Rough check:**
- **Daughter community** (mother at 50): 250 + authority 30 (+60) + Synagogue I +40 + network +20 + a modest
  charter about +20 = about 390.
- **Lone founder:** about 380.

Both are at the edge of Healthy. Calibration decides whether the start needs about 10 more (authority 35).
That replaces the first draft's slide, where a fading deed took 50 away by year 2.

**Open question:** household wealth is stored on the dynasty house. A house split between a mother and a
daughter community may share one wealth score across both registers. Check this in the register code first.

## 11. Floor and Synagogue changes

- **The Stability floor drops from 400 to 250,** so the court and offices lift a community into Healthy.
- **The Synagogue's points move from Greatness to Stability,** matching the ceiling it already sets.
  - Synagogue I's 40 Greatness goes onto the Greatness floor.
  - Tiers II–V (160) go onto the Beit Midrash tiers.
- **Rough check, pre-authored** (Worms-like): 250 + authority 50 (+100) + offices +130 + charter about +50 +
  Synagogue III about +110 + network +20 − some pressure about −40 = about 620. That's high Healthy.

Each change sits behind one script value, and the calibration script confirms all of it before slice 1
merges.

## 12. AI

- **Convening:** AI communities convene when pressure is above 30.
- **Sitting length:** they choose longer sittings with Piety to spare (built).
- **Cherem:** they use it only against a head who has refused twice, and never with fewer than four
  households.
- **Appeals:** they answer the lord's court by paying the fee if they can afford it, otherwise by sending the
  Shtadlan.

## 13. Build slices

0. **Length of the Sitting:** SOURCE BUILT 2026-11-29, xTiger-clean, live test pending (checklist §15, items
   1–4).
1. **Pressure and authority:**
   - the terms and their breakdown rows;
   - retire the case and session Stability deeds and the overdue term;
   - the floor and Synagogue changes, the Greatness floor, and founding authority;
   - debug events `kehillah_court_debug.1` (report), `.2` (set pressure), `.3` (set authority).
2. **Population:** room from the Synagogue, local places and "without a livelihood", the crowded state;
   retire V33 courtier capacity; size names; Settlers by households.
3. **Litigant casting:** weights, nearby courtiers and invented parties, the protected-character rule, the
   case text lines.
4. **Responses:** civil-case tags, the response roll and line, refusal and cherem.
5. **Charter:** authority caps, relief scaling, the lord's court event.
6. **Founding:** the mother court as co-judge, and the settlers' rabbi preference.
7. **Calibration,** then a 20-year soak: pressure by community size, sitting frequency, authority spread,
   households with and without livelihoods.

## 14. Risks

- **The five-stage chain carries state across characters** (v5 §8). Cast litigants must still exist at the
  ruling; otherwise use the fallback picker and apply no response.
- **Invented parties** add characters. Keep them to at most two per sitting, in the pool, and never
  re-cast across communities in a loop.
- **The protected-character rule** must run on every outside candidate, including at the ruling stage
  (someone may have become a player's spouse in the meantime).
- **Fewer local places** make existing saves poorer overnight. Migrate by granting a place to every
  current household until it next changes assignment.
- **Room from the Synagogue** may leave a pre-authored community above room at load. Treat that as crowded,
  but don't force departures in the first five years.

## 15. Live checklist (for Daniel; test save)

**Built now: Length of the Sitting.**
1. Boot `bm_1066_kehillah_worms`, play `d_kehillah_worms`, and open Convene the Bet Din.
   - The planner shows "Length of the Sitting" with three options and their Piety costs, and the default is
     a single day.
   - Hover each option: its description shows the case count.
2. Choose **Monday and Thursday** and hold the sitting. Four cases come up (the fourth phase is "The Fourth
   Case"), and the hearing behaves as before. On the conclusion screen, the verdict matches the average
   ruling: four good rulings make a strong session, not a landmark.
3. Choose **A Full Week**: five cases, and the bar fills no faster than for three (five good rulings make a
   strong session). Choose **a single day**: three cases, scored exactly as before.
4. Check that the Synod and Sanhedrin intents can't be combined with the longer options, and check
   `error.log` for new `kehillah` lines after hovering the planner.

**After slices 1–6:** pressure grows and shows as a size; rulings relieve it by result; authority moves and
shows as a row; a crowded or unemployed household shows on the Households panel; civil cases end with a
response line that fits without scrolling; an appeal opens the lord's court under royal appeal; a daughter
community can seat its mother's leader.
