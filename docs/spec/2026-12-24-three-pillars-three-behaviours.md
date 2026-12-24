**Status:** PROPOSAL, 2026-12-24, written up at Daniel's request; nothing here is built. Step 1 (section 4)
is detailed enough to build. Steps 2 and 3 are direction, and each needs its own review before building.
Every number is a first guess for the balance pass in 4.7. Facts about the build were read from source on
2026-12-24, not live-tested. ROADMAP stays authoritative for what is built.

**Would supersede, once built:**
- [Pillar ceilings, deeds and founding](2026-11-26-pillar-ceilings-deeds-and-founding.md): the soft ceiling
  in section 2, all of section 3 (gate tracks), and section 7's risks about ceilings. Its deeds, its cushion
  and its rule that a community is founded at its baseline all stay.
- [The Quarter building tracks](2026-11-20-kehillah-quarter-building-tracks.md): the pillar level each
  building tier asks for.
- [Pillars as opportunities and expectations](2026-11-19-pillars-as-opportunities-and-expectations.md): the
  one set of level names, and the percentage effects of each level. Its design rule is kept (section 2).
- [The court and its pressure](2026-11-29-court-pressure-and-population.md), section 1: "offices, protection"
  leave Stability's list, and the +90 for a Shtadlan becomes a term for the whole council. The court itself
  does not change.
- [The Domain dashboard](../implementation/2026-11-25-domain-dashboard.md): the driver icons, "Settles at",
  the limit marks, and the pillar rows in the income boxes.
- With step 2 only: the wealth score and assessment in
  [household wealth](2026-11-27-household-wealth-and-affluence.md).

# Three pillars, three behaviours

## 1. What is wrong

Daniel, 2026-12-24: the pillars give a sense of how a community is doing, and let communities specialise.
But their factors are "extremely unintuitive", their impact is "very minimal", and they feel disconnected
from what goes on in the community. Affluence seems to duplicate the simulated economy. The building gates
are "maybe a failed experiment". The Domain tab is "overwhelming and confusing", though the UI itself is
good.

What the source shows:

| Problem | Where it comes from |
|---|---|
| **Too many inputs.** | Stability adds 27 terms and Greatness 22. On top sit fading deeds, a cushion for losses and a ceiling. |
| **Stability mostly measures the neighbours.** | An occupied town is −200, a hostile teaching −200, a ban on settlement −300, a crusade −150. A leader can't act on those through his own community. |
| **Threats count twice.** | War, crusade, teaching and the lord's outlook are already in Danger. They lower Stability too, and low Stability raises Danger again. |
| **Affluence repeats job income.** | Its main term is each trade's gold, rescaled. The tzedakah a community is expected to give comes from the treasury, not from Affluence. |
| **Being small reads as failing.** | A young community has "Crisis" Greatness, in red, and loses 20% of its Prestige. |
| **Gate buildings do three jobs.** | A Synagogue adds points, sets the limit, and is locked by the pillar it raises. Three quarters of any gain above the limit vanishes. |
| **The effects are invisible.** | The levels give ±10–20% income, stress or Prestige. Nothing happens in the world. |

## 2. The idea

All three pillars work the same way today: a sum, fading deeds, five levels. **Give each its own question
and its own way of moving.**

| Pillar | Question | How it moves | What it changes |
|---|---|---|---|
| **Affluence** | How well do our families live? | A **live reading**. It follows work, earnings and the communal tax, and nothing is stored. | The tzedakah expected of us, whether families come, what lords want from us |
| **Stability** | Do we hold together? | A **tug of war**. The court, the council and care for the poor pull up; unheard cases and bad events pull down. | Whether rulings are obeyed, whether families leave, how much warning we get of trouble |
| **Greatness** | What are we known for? | A **lasting record** of named achievements. It rises slowly and rarely falls. | Who seeks us out: questions, students, judges, scholars |

**Danger** stays the fourth reading, and the only home for outside threats. It answers "who means us harm?"

Rules for everything below:
1. **Three reasons are enough.** If a pillar can't be explained by its three strongest reasons, it has too
   many inputs. Cut inputs before adding UI.
2. **One home per input.** Nothing is a term in two pillars, or in a pillar and in Danger. (Danger still
   reads the three pillar totals, as now.)
3. **An outside threat reaches Stability only when something happens:** a pogrom, a mob, an expulsion edict.
4. **A pillar never locks the building that raises it.**
5. **An effect is something that happens in the world,** not a percentage. (Kept from the November spec.)

**Assumption:** Daniel's note on the building gates broke off at "maybe it would feel more intuitive". This
spec takes the idea to be that you can't be a great seat of learning without a house of study. It keeps that
through what buildings let you do: no Beit Midrash, no students. It does not cap the number.

## 3. Order

1. **Clear the ground** (section 4). Remove the limits and locks, move threats to Danger, name the levels,
   redraw the cards, rebalance the starts.
2. **Affluence** as a live reading, with a communal tax the player sets (section 5).
3. **Greatness** as a record (section 6).

Each step can ship alone. Step 1 comes first because it moves every community's starting numbers, and
steps 2 and 3 should be tuned only once.

## 4. Step 1: clear the ground

### 4.1 Remove the limits

`shown = baseline + deeds + cushion`, held between 0 and 1000. Every building counts in full.

| Remove | File |
|---|---|
| `kehillah_ceiling_*`, `kehillah_<pillar>_ceiling_value`, the overflow rate | `common/script_values/kehillah_pillar_model_values.txt` |
| The ceiling branch in the settle effect, and the saved ceiling in the tick | `common/scripted_effects/kehillah_pillar_model_effects.txt` |
| The whole file | `common/script_values/kehillah_pillar_ceiling_held_values.txt` |
| The whole file | `common/customizable_localization/kehillah_domain_limit_custom_loc.txt` |
| The limit and "held back" rows | `kehillah_breakdown_custom_loc.txt`, `kehillah_breakdown_l_english.yml` |
| The limit and "settles at" positions | `common/script_values/kehillah_domain_view_values.txt` |
| The `kehillah_ceiling_<pillar>_<n>` building parameters and their text | `kehillah_domicile_buildings.txt`, `kehillah_domicile_parameters_l_english.yml` |
| The ceiling in the debug log | `events/kehillah_pillar_model_debug_events.txt` |

Old saves need no migration: the next quarterly tick recomputes the shown value from the same stored pools.

### 4.2 Replace the locks

24 building tiers carry 25 requirements that read a pillar level: 24 in `kehillah_domicile_buildings.txt` and
one in `kehillah_employment_buildings.txt`. **24 go and one stays.** In their place, each track asks for one
thing the player can see:

| Track | Replaces | New requirement |
|---|---|---|
| **Synagogue** II / III / IV / V | Stability | 2 / 3 / 5 / 7 families besides the leader's (`kehillah_household_count_value`) |
| **Beit Midrash** II | Greatness | The Study-house Tutor's post is filled |
| **Beit Midrash** III (found a yeshiva) | Greatness | Nothing new. A qualified head and a complete Shas are already required. **The Stability requirement stays** (below). |
| **Beit Midrash** IV / V | Greatness | Nothing new. The yeshiva's fame is already required. |
| **Kahal House** II / III | Affluence | The post of Keeper of the Communal Chest / Shamash of the Kahal is filled |
| **Market** II / III | Affluence | The post of Market Steward / Inspector of Weights is filled |
| **Bankers' Row** II / III | Affluence | The post of Communal Banker / Assayer is filled |
| **Funduq** II / III | Affluence | The post of Factor / Keeper of the Funduq is filled |
| **Workshops** II / III | Affluence | One / two crafts in the row have a master (the row has no post of its own until III) |
| **Hekdesh** II / III | Stability | The post of Gabbai Tzedakah / Hospice Keeper is filled |
| **Wall** II / III | Stability | The post of Gatekeeper / Captain of the Watch is filled. The lord's licence and the arms clause stay. |
| **Sofer's Workshop** II (both versions) | Greatness | The Sofer's post is filled |

**One rule for the player: fill the post you have before you build the next tier.** Only the Synagogue
(families) and the upper Beit Midrash (head, books, fame) differ, and each for a reason that explains itself.

- **The lock that stays:** a yeshiva still needs a settled community, and the Stability card says so. That is
  one pillar opening something for another, not a loop.
- **Nothing standing loses its effect.** An empty post never switches off a building, as the
  [communal offices](2026-11-29-communal-offices.md) spec requires. It only delays the next tier.
- **Triggers:** each post already has `kehillah_employment_<role>_staffed_trigger`.
- **Waiver:** every requirement is waived under `kehillah_quarter_seeding`, so starts and successions still
  restore the Quarter in full.
- **AI:** AI communities with people out of work already favour buildings that open posts
  (`kehillah_ai_new_posts_bonus_value`). The soak must confirm that they still climb the tiers.

### 4.3 Move threats out of Stability

Stability keeps eight inputs. All but the footing can be a reason on the card:

| Input | Size today | Note |
|---|---|---|
| Footing | +250 | Every community's; never shown as a reason |
| The court's authority | 0 to +200 | Unchanged |
| Cases waiting | 0 to −200 | Unchanged. Rival and hard-natured families already feed it. |
| Care for the poor and sick | up to about +190 | The Hekdesh |
| A gathering place | up to +215 | The Synagogue and the matzah bakery |
| The council and officers | up to +120, plus officers and council moments | 18 for each of the five seats filled, in place of +90 for the Shtadlan alone. A leader who is a rabbi fills an empty Dayyan's seat himself, as he already does for Greatness. The Pinkas (+20) and the Archive of Privileges (+10) belong here. |
| The leading families | up to +100 | Unchanged |
| Recent events | varies | Deeds and cushion. Reads "The community still mourns its dead" for as long as a pogrom is remembered. |

Everything else leaves the Stability baseline:

| Term | In Stability today | In Danger today | In Danger after |
|---|---|---|---|
| The lord's outlook on Jews | 1.5 × outlook | −outlook / 3 | Unchanged |
| The lord's opinion of the leader | −80 to +30 | – | +5 hated, +2 disliked, −2 liked |
| Settlement policy | +40 / −150 / −300 | – | −2 encouraged, +8 discouraged, +15 banned |
| Town occupied / raided / realm at war | −200 / −120 / −40 | +10 for war; resentment afterwards | Occupied +10 or raided +6, added to war's +10 |
| Crusade or jihad | −150 | +15; resentment afterwards | Unchanged |
| The host faith's teaching | +30 / −80 / −200 | 0 / +10 / +20, and part of the outlook | Unchanged |
| Living in defiance of an expulsion edict | −250 | – | +15. The one-time loss of 150 Stability stays. |
| The badge / the servants' decree | −40 / −15 | +10 / – | Unchanged / +3 |
| The charter's walls and security | +25 / up to +25 | – | −2 / −2 |
| The Quarter's own wall | up to about +120 | −5 to −25 | Unchanged |
| The Shtadlan in office | +90 | – | −5. He also fills a council seat: the one deliberate exception to rule 2 (question 4). |
| The year of the decrees | −20 | −15 | Unchanged |
| A mob gathering | −50 | It is the danger | Dropped; the crisis has its own losses |
| Memory of a pogrom | up to half its severity | – | Dropped; the attack already takes 4 × its severity as a fading loss |
| The local faith's hostility | −10 to −30 | – | Dropped; almost every community has it |
| Debts | −30 | – | Stays in Affluence only |
| The Tax Assessors | +5, or −20 while Affluence is low | – | Dropped, because it reads another pillar. Step 2's tax replaces it. |
| City size, nearby communities, the lord's own Jews, the Nagid's seat | −8 to +46 in all | – | Dropped; too small to notice |

How the new Danger numbers were chosen: Danger already counts Stability at one twentieth, so a −150 term was
adding about 8 to Danger by the back door. The new term adds it openly.

**The same rule for Greatness:** the lord's settlement policy (−40 / −100), the badge (−25) and the year of
the decrees (+15) leave Greatness. A lord's dislike doesn't make a community less known. Its other inputs
wait for step 3.

**Clean-up:** delete the two dead chips' values, the retired leadership bonuses (already 0), and the old
branch of `kehillah_prosperity_baseline_value` that the jobs economy made unreachable.

### 4.4 Name the levels

The thresholds (150, 400, 700, 950) don't change, so every trigger that reads a level keeps working. Only the
words and colours do.

| From | Affluence | Stability | Greatness |
|---|---|---|---|
| 0 | Destitute | Falling Apart | Unheard Of |
| 150 | Struggling | Divided | Little Known |
| 400 | Modest | Settled | Well Known |
| 700 | Comfortable | United | Far-Famed |
| 950 | Wealthy | Steadfast | A Light to the Diaspora |

- **Colours:** Affluence and Stability keep red and orange for their two lowest levels. **Greatness never uses
  red.** It runs from grey to gold, like the Sefarim ledger's scale, because a small community isn't a
  failing one.
- **Clashes avoided:** *Obscure*, *Renowned* and *Illustrious* already grade books and yeshivot. The
  Affluence words deliberately echo the names of a family's wealth, which step 2 retires.
- **Standing** (the three averaged) keeps the old five words, so those words mean one thing.
- **Text to update:** the band names in `kehillah_pillar_band_custom_loc.txt` split by pillar. Pillar text
  that names a level by its old word appears in 14 localization files, mostly the breakdown, main and
  building-parameter files. The 125 inspector descriptions are written per combination and need only a read.

### 4.5 Give each level a consequence

The twelve band modifiers in `common/modifiers/kehillah_modifiers.txt` (income, stress, courtier opinion,
Prestige, Learning) are removed. In their place:

| | Lowest | Second | Middle | Fourth | Top |
|---|---|---|---|---|---|
| **Affluence** | May ask others for help; none expected of us | The same; a few families come | **Expected to give**; more families come | **Expected to give half again as much**; appeals reach us from twice as far | **Expected to give double**; appeals reach us from anywhere |
| **Stability** | Families leave; **losers often refuse rulings**; less warning of a mob | **Some families leave; refusals more likely** | Families stay; a yeshiva may be founded; more warning | **Rulings are usually accepted**; more warning still | **Rulings are rarely refused**; the most warning |
| **Greatness** | – | – | She'elot begin to arrive | More she'elot | The most |

**Bold is new;** the rest exists already. The new parts are small:
- **Tzedakah:** multiply `kehillah_employment_aid_budget_value` by 0 / 0 / 1 / 1.5 / 2. Today it reads only the
  treasury. This gives Affluence the job Daniel likes it for.
- **Families leaving:** the second level adds 10 to `kehillah_household_departure_chance_value`. The lowest
  already adds 30.
- **Refusals:** in `kehillah_court_response_effects.txt`, the loser's weight to refuse gains 20 / 10 / 0 / 0 / 0,
  and to accept 0 / 0 / 0 / 15 / 25.

Places at the yeshiva already grow with Greatness, and wealth and fame already raise Danger. Greatness gains
little in step 1, which is honest: its real consequences belong to step 3.

### 4.6 Redraw the cards

The frame, the art and the three cards stay. Each card says three things:

```
  [art]  Stability                 the name, in the pillar's colour
         Settled                   the level, large
  [#####|#####|##   |     |     ] five steps, no marks
   ▲ The court is respected        up to three reasons,
   ▲ The council is full           strongest first
   ▼ No one tends the sick
  ─────────────────────────────
   Families stay                   one consequence
```

| Goes | Where it goes |
|---|---|
| The score | The card's tooltip, beside the level |
| "Settles at", the pale tick, the red limit mark | Gone with the limits |
| The four driver icons and arrows | Replaced by the three reasons |
| The two lines of effects | Replaced by one consequence; its tooltip lists all five levels |
| The Affluence, Greatness and "Pillars" rows in the income boxes | Gone with the percentages |

**Pressure and Danger don't change.** Each already shows one word and one number.

**The card tooltip** lists every input that isn't zero, strongest first, as sizes (minor, moderate, major),
then the score and how far the next level is. That is at most eight rows, against Stability's 27 today.

**The reasons.** Each input has a line for when it helps and one for when it hurts:

| Pillar | Input | Up | Down |
|---|---|---|---|
| Affluence | Trades | Our trades are thriving | – |
| | Work | – | Many families have no work |
| | Charter | The charter favours our trade | The charter hems us in |
| | War | – | War has closed the roads |
| | Decrees | – | The lord's decrees keep us from trade |
| | Debts | – | The community is in debt |
| | Recent events | We have had good years | We have had hard years |
| Stability | Court | The court is respected | – |
| | Cases | – | Cases wait unheard |
| | Care | The poor and sick are cared for | No one tends the sick |
| | Gathering | Our synagogue draws us together | – |
| | Council | The council is full | Seats on the council stand empty |
| | Families | The leading families stand with us | – |
| | Recent events | The community pulled together | The community is shaken |
| Greatness | Teachers | We have learned rabbis | – |
| | Houses of study | Our house of study is well known | – |
| | Books | Our shelves are the envy of others | Essential books are missing |
| | Students | Our students lead other communities | – |
| | Followers | Others follow our rulings | – |
| | Families and age | We are an old and large community | – |
| | At court | Our people stand high at court | – |
| | Charter | The charter leaves our books alone | The charter forbids us our books |
| | Recent events | We are talked of far away | Our name has suffered |

- **"No one tends the sick" and "Seats stand empty"** show when the input is 0, because the absence is the
  news. They rank as if worth −60.
- **An input under 25 is never a reason.** If none passes, the card says "Nothing stands out."
- Every term in a line that has a concept or tooltip gets its link.

**How to pick three.** Script values can't sort, so a new effect does it and stores the answer on the title:
`kehillah_pillar_reasons_effect = { P = stability }` makes three passes over the inputs. Each pass keeps the
largest size not yet taken, and writes `kehillah_reason_<pillar>_<1–3>` as a flag with its direction. Custom
localization turns the flag into the line, so the card reads variables and computes nothing per frame. It runs
at the quarterly tick and when the Domain tab opens. Confirm at build time that the tab's `_show` state can
execute a scripted GUI.

**GUI:** in `gui/kehillah_domain_dashboard.gui`, `kehillah_dom_pillar_card` loses `card_heading`,
`card_drivers`, `card_effect` and the perk row, and gains three `kehillah_dom_reason_row`s and one consequence
line. `kehillah_dom_driver_chip` and the bar's tick and limit layers are deleted. The card keeps its fixed
size, so the three still line up.

### 4.7 Rebalance the starts

Removing the limits and moving terms shifts every community. Measure first, then tune:

1. **Before building:** a debug event walks `kehillah_registered_communities` and logs, for each one, the
   three shown values, every Stability input (kept and leaving) and Danger. Run it on day four of the 1066 and
   867 starts and keep the table in `docs/testing/`.
2. **After building:** run it again and compare.
3. **Tune in this order:** the footings, then the building points, then single inputs.
4. **Soak:** 20 years, AI only.

| Check | Target |
|---|---|
| Affluence at the start | Most are Modest, a few Comfortable, one or two Wealthy, none Destitute |
| Stability at the start | Most are Settled, a few United. A hostile lord alone never makes a community Divided. |
| Greatness at the start | Most are Unheard Of to Well Known. Only the famous centres are Far-Famed; at most one stands higher. |
| Any one community | Never at the top level in two pillars at the start |
| Danger | Within 5 points of its value before the change, unless the table says why |
| 20 years on | Levels have moved both ways. No pillar sits at the top throughout, as Worms' Greatness did in the October soak. |
| AI building | AI communities still reach tier II and III |

**The main risk:** the limits are the only thing holding strong communities down. Without them, Greatness in
particular may climb to the top and stay there until step 3. If the soak shows that, lower the points for
upper building tiers rather than bringing a limit back.

### 4.8 Building it

Four commits, each checked with xTiger:
- **1a.** The debug event and the "before" table.
- **1b.** Limits and locks out (4.1, 4.2).
- **1c.** Threats to Danger, and the new consequences (4.3, 4.5).
- **1d.** Names, cards and balance (4.4, 4.6, 4.7).

**Live checklist (Daniel, on a test save):**
1. Open Worms' and Troyes' Domain tabs. Each card shows a level, up to three reasons and one consequence, and
   nothing else.
2. Hover each card: the score, at most eight rows, no limit line, and no blank names.
3. Fill the Study-house Tutor's post. Beit Midrash II becomes available, and its tooltip names the post rather than
   Greatness.
4. Leave a council seat empty for a quarter. The Stability card says so.
5. Send an army to occupy the town. Danger rises and Stability doesn't.
6. Load an old save and let one quarter pass. The pillars change once, then hold.
7. `error.log` stays clean after hovering all three cards and opening the Community inspector.

## 5. Step 2: Affluence as a live reading

**The point:** the treasury is what the community *has*; Affluence is how its families *live*. They must be
able to move apart, and today they can't. 95% of work income goes to the treasury at a fixed rate
(`kehillah_treasury_share`), so the player never chooses between them.

**The lever: a communal tax,** Light, Ordinary or Heavy. The choice, its cooldown and its three events exist
in script (`kehillah_economy_assess_light` / `ordinary` / `heavy`), but no window shows them, and the jobs
economy doesn't read the result. One everyday petition (`kehillah_days.0021`) already lowers the tax, so today
that choice changes little.

| Tax | Treasury's work income | Affluence |
|---|---|---|
| Light | × 0.75 | Major bonus |
| Ordinary | × 1 | – |
| Heavy | × 1.25 | Major penalty; more families leave |

**Four inputs:**
1. **Work:** the share of able adults with work.
2. **Earnings:** trade income *per family*, not in total. A big community with two rich trades isn't well off.
3. **The communal tax.**
4. **The times:** charter, war, decrees and debts, as one input (`kehillah_employment_context_value`).

**Events stop adding Affluence points.** There are 62 calls to the pillar effect and up to 51 direct writes
to go through. Each becomes something Affluence then reads:

| Event today | Becomes |
|---|---|
| A small gain or loss | Gold to or from the treasury |
| A trade does well or badly | That trade earns more or less for a while |
| A pogrom or a fire | Damaged buildings and lost posts (pogroms already wreck buildings), and "The Quarter was plundered" for five years |
| A sermon or council task on Affluence | The tax weighs less for a year, or a trade earns more |

**Also to settle in step 2:**
- **The Commercial style and the perks** that boost Affluence gains need a new effect. Suggested: the tax
  weighs less on families.
- **The old wealth score** (0–100 a family) still runs, though the jobs economy bypasses it. Recommended:
  retire it, so a family has one economic story.
- **What lords want:** [What the lords ask](2026-12-23-what-the-lord-asks.md) is still a proposal. If it is
  built, its requests for money should grow with Affluence.

## 6. Step 3: Greatness as a record

**The point:** Greatness should answer "known for *what*?" with names: Rashi's commentary, the student who
now judges in Mainz, the ruling others follow.

**The record** has a few kinds of achievement. Most are already tracked:

| Kind | Already tracked? |
|---|---|
| Books written here, by their standing | Yes, in the Sefarim ledger |
| Students who lead or judge elsewhere | Yes (`kehillah_bd_alumni_greatness_value`) |
| Communities that follow our rulings | Yes (`kehillah_bd_follower_greatness_value`) |
| Landmark rulings | The sitting is; the ruling needs a list on the title |
| Great gatherings: synods, kallot | Partly |

- **Each further one of a kind counts for less.** Ten middling books never equal a Rashi, and an old
  community doesn't drift to the top just by lasting. This replaces the "rising thresholds" discussed in chat,
  because all three pillars share one scale.
- **The living count too, but only while they are here:** the leader's and the Dayyan's learning, and the
  books on the shelf. Together they are at most about a third, enough to be Well Known and no more.
- **It falls only for a reason with a name:** a book is banned, a ruling is overturned, followers leave, the
  library burns. It never fades.
- **Events that give Greatness today** (108 calls and many direct writes) either add to the record or give
  Prestige, Piety or Learning experience instead.
- **The card names the achievement** in its reasons, and its tooltip lists the record.
- **It changes who seeks you out:** more she'elot and from farther away, more and better students, better
  guest judges, scholars asking to settle, and other communities calling your people to their seats. The last
  was proposed in November (D3) and never built.

**Watch for a loop:** Greatness brings students, and students bring Greatness. It is slow, because a student
counts only once he leads elsewhere, and each one counts for less. Check it in the soak.

## 7. Questions for Daniel

1. **The level names** (4.4). Do any sound wrong? "A Light to the Diaspora" is the boldest.
2. **Families for the Synagogue** (4.2): 2, 3, 5 and 7. A community usually has 2 to 9 families. Recommended:
   start there and check against the "before" table.
3. **The percentages** (4.5). Recommended: remove them in step 1, though Greatness then does little until
   step 3. The alternative is to keep only its Prestige bonus until then.
4. **The Shtadlan** (4.3). He now protects against Danger, and is one council seat among five. Is that enough
   for him?
