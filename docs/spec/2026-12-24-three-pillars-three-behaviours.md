**Status:** STEP 1 BUILT 2026-12-24 (section 4); the giving rules of section 5.3 BUILT the same day
with [the appeals](../implementation/2026-12-24-kehillah-contracts-stage-1b-appeals.md); the rest of STEP 2 BUILT too
([the record](../implementation/2026-12-24-three-pillars-step-2.md)); STEP 3 BUILT the same day ([the record](../implementation/2026-12-24-three-pillars-step-3.md)).
Only the informers of section 4.11 are left for later. **What changed after this text was written is in
[section 9](#9-what-changed-after-this-was-written), and that section wins over the older ones.** The whole system on one
page: [as built](../implementation/2026-12-24-pillars-and-contracts-as-built.md).
Written up and revised at Daniel's request that day; the revision changed what each pillar is for (section 2),
refused rulings and new leaders (4.9, 4.10), Affluence and giving (5), Greatness (6) and added contracts (7).
What step 1 really does, and where it departs from this text: [the record](../implementation/2026-12-24-three-pillars-step-1.md);
the balance pass in 4.7: [the census](../testing/2026-12-24-pillar-census.md). Informers (4.11) are for later.
Daniel asked for all steps to be built without answering section 8, so the recommended answers stand.
ROADMAP stays authoritative for what is built.

**Supersedes (each line as its step is built):**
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
- With the giving rules (5.3) only: the shares, the "name for giving" and the Greatness for gifts in
  [mutual aid](2026-11-20-mutual-aid.md). Its needs, its letters and its reach stay.
- With 6.2 only: whom a community may ask, in [she'elot](2026-11-22-sheelot.md).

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
| **Affluence** | How much can we do for others? | A **live reading** of the whole community's wealth. Nothing is stored. | Who asks us for help, how much, and how much of it our families pay |
| **Stability** | Do our own people follow us? | A **tug of war**. The court, the council and care for the poor pull up; unheard cases and bad events pull down. | Whether rulings are obeyed, whether families leave, how a new leader is received |
| **Greatness** | How far does our word carry? | A **lasting record** of named achievements. It rises slowly and rarely falls. | Who writes, visits and studies here, and who listens to us elsewhere |

All three also decide **who brings us contracts** (section 7).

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
2. **Affluence** as a live reading of the community's whole wealth (section 5).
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

- **Changed 2026-12-28:** Synagogue IV and V now ask for 7 and 10 families, and for a Beit Midrash II and a
  Yeshiva beside them ([balance pass](../implementation/2026-12-28-balance-buildings-size-disputes.md)).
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
| The Tax Assessors | +5, or −20 while Affluence is low | – | Dropped, because it reads another pillar. |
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
| **Affluence** | May ask others for help; none expected of us | The same; a few families come | Expected to give; more families come | Appeals reach us from twice as far | Appeals reach us from anywhere |
| **Stability** | Families leave; **losers often refuse rulings**; less warning of a mob | **Some families leave; refusals more likely** | Families stay; a yeshiva may be founded; more warning | **Losers bear fewer grudges; a new leader settles in sooner**; more warning still | **Hardly anyone bears a grudge; a new leader is accepted at once**; the most warning |
| **Greatness** | – | – | She'elot begin to arrive | More she'elot | The most |

**Bold is new;** the rest exists already. The new parts are small:
- **Families leaving:** the second level adds 10 to `kehillah_household_departure_chance_value`. The lowest
  already adds 30.
- **How a loser takes it:** the weights in `kehillah_court_response_effects.txt` change by level:

  | | Falling Apart | Divided | Settled | United | Steadfast |
  |---|---|---|---|---|---|
  | Accepts | – | – | – | +15 | +25 |
  | Accepts, with a grievance (30 today) | – | – | – | −12 | −23 |
  | Refuses | +20 | +10 | – | – | – |

  For a sound ruling by a court of middling authority, that makes about 16% refuse when Falling Apart, 9%
  when Divided and 1% from Settled up. Losers who resent the winner go from about 28% when Settled to 17%
  when United and 6% when Steadfast. **High Stability therefore shows as peace between families,** since
  refusals are already rare. A rich, stubborn or hostile loser refuses more often at every level.
- **A new leader:** section 4.10.

**Giving doesn't change in step 1.** Its new rules (5.3) come next, together with the first contracts.
Greatness gains little in step 1, which is honest: its real consequences belong to step 3.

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

Five commits, each checked with xTiger:
- **1a.** The debug event and the "before" table.
- **1b.** Limits and locks out (4.1, 4.2).
- **1c.** Threats to Danger, and the new consequences (4.3, 4.5).
- **1d.** Names, cards and balance (4.4, 4.6, 4.7).
- **1e.** The refused ruling and the new leader (4.9, 4.10).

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
8. By debug event, have a loser refuse a ruling. The event comes after the sitting, once, and each of its four
   choices does what its tooltip says.
9. Let a leader die in a United community. The new one's Short Reign penalty is smaller than in a Settled one.

### 4.9 When a ruling is refused

**Today a refusal hardly exists.** It is one red sentence in the verdict and a toast. The case's relief goes
back to pressure, and nothing else follows. The mark it leaves for ten years (`kehillah_court_defied`) is read
by nothing.

**Proposed:** after the sitting, the leader decides what to do about it. At most one refusal a sitting; if
there were two, the graver one comes. It follows the appeal that already comes after a sitting
(`kehillah_court.0001`).

| Choice | If it works | If it doesn't, or the price |
|---|---|---|
| **Reason with him** (a skill check) | He obeys, with a grievance | He holds a grudge against you, and the ruling isn't carried out |
| **Settle for less** | The matter ends | The winner gets part, and thinks less of you |
| **Put him under a ban** | He repents and obeys | He leaves, and takes his family and its work with him |
| **Let it go** | Nobody is angry with you | The court loses authority: the only choice that costs it |

- **Authority:** Daniel removed the automatic loss for a refusal on 2026-12-21. This doesn't bring it back; it
  is the price of one choice.
- **The ban:** only heads of a rite or faith, or the Nasi, can declare one today
  (`kehillah_cherem_authority_trigger`). A community's leader would gain it for one case: someone who defied
  his own court.
- **The grudge is vanilla's own relation** (`grudge`, −60 opinion, one-way, shown on the portrait). The mod has
  no grudge system and never uses this one. It has rivals, a −15 opinion for a loser who resents the winner,
  and three grievances from tax collecting that are marks on the community, not on a person.
- **The mark starts to count:** he refuses more readily next time, unless he made peace.
- **AI courts** settle it without an event, as today.

### 4.10 When a new leader takes over

Daniel, 2026-12-24: "a good idea". **A united community accepts a new leader sooner.**

| | Falling Apart | Divided | Settled | United | Steadfast |
|---|---|---|---|---|---|
| Short Reign lasts (10 years in vanilla) | 7.5 | 6 | 5, as today | 2.5 | Not at all |
| Court authority lost (10 today) | 20 | 15 | 10 | 5 | 0 |

- **Short Reign** is vanilla's fading opinion penalty with a new ruler. Both of our governments already halve
  it (`short_reign_duration_mult = -0.5`), and vanilla uses the same modifier in traits, laws and artifacts.
  A character modifier by level would add to it. Check in the game that the two do add.
- **The level is the one he inherits,** fixed on the day he takes over. Otherwise a good first year would
  shorten a penalty he is already living through.
- **Authority** is `kehillah_court_authority_succession`, one number today.

### 4.11 Later: informers

Daniel likes them but fears the work. **They don't need a system of their own.** A Cold or Hostile lord already
makes Demands, with a chance each quarter and five years between them. An accusation he was once paid to drop
already adds to that chance, even under a kinder lord. An informer would be one more such reason:
- **When:** the community is Divided or worse, and someone in it has a grudge or rivalry with the leader.
- **What changes:** a demand may come, its text names the informer, and one more choice deals with him
  first. The demand itself, its costs and its cooldown stay as they are.
- **Order:** after 4.9, since that is where the grudges come from. Not part of step 1.

## 5. Step 2: Affluence as a live reading

**The point:** the treasury is what the leader can spend; Affluence is the wealth of everyone in the
community. Today it repeats the income of the trades and asks nothing of the player.

### 5.1 What it reads

1. **Earnings:** what all the trades bring in, **in total**. Daniel, 2026-12-24: "the total wealth of the
   community rather than just average". The first draft read it per family. It is close to a total already,
   except that each trade is capped at 60, so the cap goes.
2. **Families without work:** the main thing that pulls it down.
3. **The times:** charter, war, decrees and debts, as one input (`kehillah_employment_context_value`).

**A bigger community is therefore richer,** and is asked for more. To keep size from winning everything, the
number of families stops counting toward Greatness in step 3, and a family without work costs more than it
adds.

### 5.2 The communal tax: not settled

The first draft added a Light, Ordinary or Heavy tax, which moves money between the families and the
treasury. The collection in 5.3 now joins the two in a way the player can see, so the tax may not be needed.
**Recommended: leave it out,** and take the hidden assessment out of the script with it
(`kehillah_economy_assess_light` / `ordinary` / `heavy`). No window shows that assessment and the jobs economy
ignores its result.

### 5.3 Giving

Daniel's model, 2026-12-24: every community is asked for help. A richer one is asked more often, and its
families help to pay.

**What goes away:**
- **The "name for giving"** (`kehillah_giving_reputation`), a hidden number from −100 to 100. Daniel:
  "extraneous".
- **The shares.** The tooltip says one, two or three shares by Affluence. The script uses the treasury's
  yearly surplus instead, and with six givers or more everyone gives the same 25 gold.
- **Greatness for giving.** Every gift gives Piety instead, which answering a letter doesn't do today.
- **Any yearly sum.** You are asked by someone, for a reason.

**What is asked, and who pays:**

| Affluence | Asked by | A usual gift | The families cover |
|---|---|---|---|
| Destitute, Struggling | Beggars at the door. We may ask others. | Small | Nothing |
| Modest | Neighbors too | One share (25 gold, by era) | A third |
| Comfortable | Twice as far | Two shares | Two thirds |
| Wealthy | Anywhere | Three shares | All of it |

- **Two ways to pay:** from the chest, or **take up a collection**, where the families cover the part above.
- **They tire:** the second collection in a year covers half as much, and a third covers nothing. So the first is
  a gift from everyone, and the question is **whom to help with it.**
- **Refusing** costs you with the one who asked, and nobody else. A generous or compassionate leader takes stress.
- **When you need help,** what others think of you decides who sends it, and those you helped come first.

**Who asks, and what comes of it.** Every gift gives Piety. On top of that:

| Who | What may come of it | Built today |
|---|---|---|
| **A community struck by disaster,** or with a captive | Its leader's friendship; a favor if you gave the most; refuge for your people later | Needs, opinion, favor and a grateful captive |
| **A young, starving community** | An ally for life, and a place for your families without work | – |
| **The poor of the Land of Israel** | The most Piety; sometimes a book, or news | The emissary's visit and a decision |
| **Beggars** | A little Piety. Sometimes one stays, and turns out to be somebody. | – |
| **Torah learners** | A share in their merit, as Zevulun had in Yissachar's: more Piety when they finish, and a book dedicated to you | – |

The first two arrive as pins on the map, the rest as events (section 7).

**AI communities** follow the same sums, pay without a collection, and choose by opinion and nearness. Mutual
aid must keep working among them, because contracts are for players only. Check in a soak that struck
communities still get enough.

### 5.4 Events

**Events stop adding Affluence points.** There are 62 calls to the pillar effect and up to 51 direct writes
to go through. Each becomes something Affluence then reads:

| Event today | Becomes |
|---|---|
| A small gain or loss | Gold to or from the treasury |
| A trade does well or badly | That trade earns more or less for a while |
| A pogrom or a fire | Damaged buildings and lost posts (pogroms already wreck buildings), and "The Quarter was plundered" for five years |
| A sermon or council task on Affluence | A trade earns more, or the families give more to the next collection |

**Also to settle in step 2:**
- **The Commercial style and the perks** that boost Affluence gains need a new effect. Contracts give the style
  one (section 7). The perks could make collections cover more.
- **The old wealth score** (0–100 a family) still runs, though the jobs economy bypasses it. Recommended:
  retire it, so a family has one economic story.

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
  Prestige, Piety or Learning experience instead. That includes four in contracts and lending: the two rewards
  for a translation (20, or 15 for a stolen book), the bonus for bargaining over a loan, and a loan repaid.
  They stay until this step, because there is no record to write to before it.
- **The card names the achievement** in its reasons, and its tooltip lists the record.
- **What stops counting:** buildings, the number of families, the community's age, and who your people know at
  court. They are not things you are known for.

### 6.1 What it does

| Effect | How | Daniel, 2026-12-24 |
|---|---|---|
| **Greater people bring contracts** | Section 7 | "I like the idea" |
| **Travelers and pilgrims** | From Well Known up, events with a guest who has a reason to come here: a merchant with news, a pilgrim on his way to the Land of Israel, a scholar with a book. He leaves gold, news or a copy. | "Could be cool" |
| **More weight at synods and the Sanhedrin** | Delegates who are undecided lean the way of the more famous community. Its rabbi also stands better when a Nasi is chosen, which today counts learning and Piety. | "An interesting idea" |
| **Students prefer greater yeshivot** | Below | Good, "even if it's not the main effect" |

- **Synods:** each delegate has one vote, and that stays, so the count is easy to follow. Fame changes minds,
  not arithmetic. Communities that follow the host's rulings already vote with him in the same way.
- **Students:** the students who arrive on their own don't choose among yeshivot today. Each yeshiva rolls for its own newcomers, by its
  rank, its former students and its followers. Greatness would add to that roll, and to where AI leaders go to
  study, which counts a yeshiva's fame and its distance.
- **Places at the yeshiva are out of scale:** one for every 5 points, so 500 Greatness gives 100 places. It
  should be about one for every 50. This is a small fix that needn't wait for step 3.

**Not effects of Greatness.** A lord who wants your experts, and your weight with a lord, are things that
happen to you and that you can use (Daniel: "more like an input"). They belong to contracts and favors.

**Parked: marriages.** Families elsewhere could seek a match with a famous community. Daniel finds it "kind of
thin, but worth exploring", and it may repeat what a dynasty's prestige does. It would need to be about the
community and not the house, such as a scholar sought as a son-in-law for his learning.

### 6.2 Who sends she'elot

Two rules exist today. A question about a passage goes to a teacher, a former teacher, or the head of the rite. A
case sent by another community goes to anyone whose Greatness is 400 or more, or who heads a Geonic rite.

**Proposed: one rule for both,** and no Greatness requirement. They write to:
1. their leader's teacher or former teacher;
2. the head of their rite, then of the main rite;
3. the community whose rulings they already follow.

**Answering builds Greatness instead of needing it.** People write to someone they know, which is how it
should feel. The risk is silence: if few AI leaders have a recorded teacher, few letters come. Count them in a
soak before removing the old rule.

### 6.3 Watch for a loop

Greatness brings students and scholarly contracts, and both bring Greatness. It is slow, because a student
counts only once he leads elsewhere, and each further achievement of a kind counts for less. Check it in the
soak.

## 7. Contracts

Worked out on 2026-12-24, at Daniel's request, between the two sessions writing this spec and
[Kehillah contracts](2026-12-24-kehillah-contracts.md). Daniel hasn't approved the details. That spec owns the
contracts, their pins and their pace. This one owns the pillars and the giving rules.

**Your leadership style decides what kind of work comes most. Your pillars decide who asks and how large it
is.** Daniel, 2026-12-24: "Greater, wealthier, more stable communities get different kinds of requests from more
prominent people."

| The pillar that decides | Contracts |
|---|---|
| **Affluence** | A loan, rare goods |
| **Stability** | A person for his court, news of another lord, news of a distant realm, collecting his taxes |
| **Greatness** | A translation, Hebrew lessons, the empty post (including one that asks for your own scholar by name) |

| Rung | Level of that pillar | Who comes |
|---|---|---|
| **Local** | Below the middle | Your overlord, the county's lord and neighbors, with small jobs |
| **Regional** | Middle | The same people, with larger ones |
| **Great** | Fourth and top | They still come. So does **one great ruler from far away,** with work nobody else offers |

- **Your overlord can ask at any level.** Weak communities need his favor most.
- **At most one of the three offers is a Great one,** so the people you know keep coming.
- **Divided or worse,** someone at home objects before you take work that reads Stability.
- **Pillars don't make contracts more frequent.** Appeals for help are the exception: they come because
  something happened, they don't use up the places for contracts, and a richer community hears more of them.
- **No contract gives pillar points,** once step 3 has replaced those that do today. It leaves something the
  pillar already reads: gold or a trade (Affluence), an empty post or a case for your court (Stability), a book, a
  student in a post or a community that follows you (Greatness).
- **Appeals:** a struck community, a captive and a young, starving community are pins on the map. Accepting one
  opens the choice in 5.3. Letting it lapse costs only the asker's opinion. Beggars, Torah learners and the
  emissary are events.
- **One favor for giving:** mutual aid already gives one to whoever gave the most. Contracts add no second one.
- **A summons to a disputation** stays an event, because you can't refuse it.
- **Small communities:** Affluence is now a total, so a small one may never be Comfortable. Its way to great
  askers is Greatness or Stability.

**Order across both specs** (recommended; Daniel hasn't answered yet):
1. Pillars, step 1 (section 4). It moves the threats that make a lord's favor worth having.
2. Contracts, stage 1a: the board, its first six types, and favors.
3. Contracts, stage 1b, with the giving rules (5.3).
4. Pillars, steps 2 and 3, with contracts' stage 3.

**Balance Danger once, over both:** lending and tax collecting raise it, a lord who likes you lowers it, and
step 1 moves more threats into it.

## 8. Questions for Daniel

1. **The level names** (4.4). Do any sound wrong? "A Light to the Diaspora" is the boldest.
2. **Families for the Synagogue** (4.2): 2, 3, 5 and 7. A community usually has 2 to 9 families. Recommended:
   start there and check against the "before" table.
3. **The percentages** (4.5). Recommended: remove them in step 1, though Greatness then does little until
   step 3. The alternative is to keep only its Prestige bonus until then.
4. **The Shtadlan** (4.3). He now protects against Danger, and is one council seat among five. Is that enough
   for him?
5. **The communal tax** (5.2). Recommended: leave it out, now that families pay through collections.
6. **The order** (section 7). Recommended: pillars step 1, then the first contracts.

## 9. What changed after this was written

Added 2026-12-24, after building and playing. Where this and an earlier section disagree, this is right.

**Greatness (section 6)**

| Earlier text | Now | Why |
|---|---|---|
| Five kinds of achievement | Also: accusations and trials withstood, work done for rulers, communities we founded, a yeshiva, and great teachers who lived and died here | Built with step 3; the teachers were Daniel's idea |
| Nothing about offices | Who sits here **now** counts: an Exilarch 200, a Gaon 100, the head of a rite 80, a Nagid 40. A Gaon replaces the rite head's line, and an Exilarch the Nagid's | Daniel: "let's make it dynamic based on the ruler ACTUALLY holding the exilarchate. Likewise for a gaonate". The Nagid's 40 is the [draft](2026-12-24-heads-of-the-jews-and-tribute.md)'s recommendation |
| "It never fades" | True of achievements. An office's line goes the day the office does | The same |
| The number of families stops counting | Families of scholars count a little | Their texts promise it |
| Letters go to teachers, rite heads and followed communities | Also to a greater yeshiva nearby | A leader who never studied anywhere had nobody to ask |
| A ruling can be overturned | It can't | No court in the game does that |
| No limit but the end of the scale | Beyond 700 a point counts for half | After twenty years without a player three communities stood at the very top, and only one of them had a Gaon |

**Stability (section 4).** Set from what the test worlds did, twice:

| Earlier text | Now |
|---|---|
| Footing 250 | 170 |
| Court authority up to +200, cases down to −200 | Three points for each point of standing above 40, four off for each case waiting |
| Care, a gathering place and the council at their old size | 1.4 times as much; a filled council seat is 21, not 18 |
| Every tier of the Synagogue and the Hekdesh adds about the same | The later tiers add less, because in twenty years every community builds them |
| – | Good years use up the cushion that bad ones filled |

**Affluence (section 5).** Trade beyond 250 counts for 0.6. Events change what the trades earn, not the chest.

**Still open:** when a pillar is low, its card can show three good reasons and not what is missing (Sura in 867: "Struggling" above
three green arrows).
