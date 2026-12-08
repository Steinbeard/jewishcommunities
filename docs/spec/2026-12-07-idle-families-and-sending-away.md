**Status:** APPROVED BY DANIEL 2026-12-07; steps 1-4 SOURCE BUILT 2026-12-07 (live test pending), step 5 not built.
Supersedes the room and crowding parts of
[court pressure and population](2026-11-29-court-pressure-and-population.md) §2.3 (room from the
Synagogue) and the V33 headcount ceiling. Adopts the tolerated-share rule from
[work beyond jobs](2026-12-01-work-beyond-jobs-hardship-and-experience.md) §2 **for crowding only**;
that spec's change to hardship (dropping the grace period) is still waiting for review.

# Idle families: one population limit, and sending people away

## The problem

Daniel, 2026-12-07: AI communities with too many people and too few jobs neither build jobs nor send
anyone away, and the player is never told. The source also had three numbers for "how many people
fit":

- **Synagogue room:** 2 families, +1 per Synagogue tier.
- **A headcount ceiling:** 12 + 6 per family of room (left over from V33's courtier capacity).
- **Jobs:** the staffed positions of the Quarter's buildings.

Room was shown only in the Synagogue's building tooltip and two breakdown lines. Families still
matter (Greatness, court pressure, council candidates); room did not.

## Step 1: jobs are the only limit (SOURCE BUILT 2026-12-07)

**Crowded** now means more adults without work than the community can carry:

- `kehillah_idle_tolerated_value` = a quarter of able adults (`kehillah_employment_workers_value`),
  at least 2.
- `kehillah_idle_excess_value` = unemployed (`kehillah_employment_unemployed_value`) minus that,
  at least 0. Students and traders count as occupied, as they already do.
- `kehillah_community_crowded_trigger` (leader) = excess above 0. The older names
  `kehillah_household_crowded_trigger` (title) and `kehillah_quarter_has_room_trigger` (leader) now
  read it, so every caller follows without edits.

What changed for each former use of room:

| Former use | Now |
|---|---|
| Outside families arriving (yearly) | The community is not crowded **and** has an open job (`kehillah_business_has_vacancy_trigger`) |
| Where a departing family goes | A community that would take newcomers by the same rule |
| Grown son heading his own household | Always allowed at the normal chance. He was already a resident, so it adds no one |
| Births, travelling yeshiva students | Stop while crowded (unchanged triggers) |
| Overcrowded modifier and its court pressure | Applied while crowded. Shown as "Too Many Without Work" |
| Send Out Settlers: gate, AI weight, party size | Gate and AI weight read crowding; the party is the excess (at least 1), and prefers people without work |
| Invitation letter's crowded line, AI answer chance | Read crowding |

Removed: `kehillah_household_cap_value`, `kehillah_household_room_base`, the crowded allowance,
limit and promotion chance, `kehillah_courtier_ceiling_value`, the two overflow helpers, and the
Synagogue's `kehillah_room_family` parameter. The Synagogue keeps its Stability ceiling and posts.

**Decision recorded:** no flat engine-safety headcount replaces the ceiling. Jobs are bounded by
building slots, arrivals now wait for open jobs, births stop while crowded, and step 2 removes
the excess. If a soak shows runaway courts, add a hidden flat guard then.

**Known gap until step 2:** the automatic yearly departure still picks the poorest household, not
the idle one.

## Step 2: the alert and the decision (SOURCE BUILT 2026-12-07)

- **Alert** "Struggling to Support Unemployed Families" while crowded. It opens the decision.
- **Decision** "Ask Families to Leave" sends exactly the excess, chosen automatically. Never chosen:
  - the spouse or young children of anyone employed;
  - the leader's close family and the player heir;
  - anyone a player has pinned (`any_pinning_character`).
- **With each person:** an unemployed spouse and young children go too.
- **Cost:** travel money per family. Relatives left behind lose opinion of the leader.
- **Where they go:**
  - a community with open jobs within reach (the household migration code);
  - otherwise the pool, and onto a global "wanderers" list (step 4).
- **AI:** builds first if it can. It takes the decision only after two quarterly checks in a row
  while crowded, with no affordable job building to start.

**As built (2026-12-07):**

| Piece | Where |
|---|---|
| Alert `action_kehillah_unemployed_families`, opens the decision | `common/important_actions/kehillah_leave_actions.txt` |
| Decision `kehillah_ask_families_to_leave_decision` | `common/decisions/kehillah_leave_decisions.txt` |
| Who may go, who is protected, who follows | `common/scripted_triggers/kehillah_leave_triggers.txt` |
| Choosing, sending, the road | `common/scripted_effects/kehillah_leave_effects.txt` |
| Order, fares, AI weight | `common/script_values/kehillah_leave_values.txt` |
| The player's confirmation, `kehillah_leave.0001` | `events/kehillah_leave_events.txt` |
| Console probes `kehillah_leave_debug.1` (report, sends no one) and `.2` (send) | `events/kehillah_leave_debug_events.txt` |

Details settled while building:
- **Who counts:** each adult who could work counts against the number to send, so an unemployed
  spouse who goes along counts too. Children don't count.
- **Order:** the least skilled go first. A family's head goes last.
- **"Your family"** means the leader's house and close family, and their spouses. This is a broader
  reading than close family alone, the conservative choice.
- **Also protected:** anyone with any court position, councillors and students.
- **Fare:** half of vanilla's `tiny_gold_value` for each adult, at least 2. The player pays it in the
  confirmation event; the AI pays it when it decides.
- **No Stability cost.** Kin who stay behind get "Sent my kin away" (-10 opinion of the leader,
  fading over 5 years).
- **Destinations:** another registered community within large distance that would take newcomers,
  nearer ones likelier. Otherwise the person is moved to the pool at the Quarter's province, gets
  `kehillah_wanderer_from`, and joins the global list `kehillah_wanderers`.
- **The AI's counter:** the quarterly pulse keeps `kehillah_crowded_quarters` on the title and
  clears it once the community is no longer crowded, or after sending people away.
- **Still not done:** automatic yearly departures still pick the poorest household. That stays as
  background drift.

## Step 3: AI weights (SOURCE BUILT 2026-12-07)

- **Job buildings:** a bonus scaled by the excess, and a penalty while posts sit empty.
- **Send Out Settlers:** the excess feeds its AI weight. Step 1 already did this: the settlers'
  overflow is now the excess.
- **Debug probe:** reports buildings, jobs and idle people per AI community, so a soak can confirm
  the AI builds at all.

**As built:**
- **The weight.** Once a quarter, the pillar pulse stores `kehillah_ai_post_weight` on each AI
  leader (`kehillah_ai_jobs_values.txt`), so the AI's many `ai_value` reads don't walk the court:
  - when crowded: 6 + 4 per adult over the line, at most 40;
  - when posts stand empty and no one is over the line: -3;
  - otherwise: 0.
- **Which buildings read it.** `add = kehillah_ai_new_posts_bonus_value` is in the `ai_value` of 98
  buildings:
  - every hand-written building whose role parameter names a post its predecessor lacks;
  - Craft Row tiers 1-2, whose slots hold the trades;
  - the two Sofer study rooms;
  - all 22 generated trade annexes. Here the template in `scripts/kehillah_trades.py` changed too,
    so a rerun keeps it.
- **Known overreach (fixed the same day).** Three generated second tiers (Olive Press II, Dairy II,
  Parchment Makers II) raised output without a new post, yet still got the bonus. Mikvah II, the
  Slaughterhouse I and the Wall Site don't get it. Fixed by giving each its own specialist post, like the other
  trades' second tiers:
  - Olive Press II opens the Oil Merchant (Oil Store, sells oil);
  - Dairy II opens the Butter Maker (Butter Churns, cattle and salt);
  - Parchment Makers II opens the Ink Maker (Ink Works, dyes).

  They were added to `scripts/kehillah_trades_catalog.json`, and the generator chain was rerun.
- **Scale.** The base values run 5-12, and 100 for the Synagogue, so a crowded community's job
  buildings can outweigh its other choices several times over.
- **Untested.** Nothing yet shows the AI builds Quarter buildings by `ai_value` at all. That is
  what the probe is for.
- **Probe** `event kehillah_leave_debug.3`. For each AI community it logs:
  - buildings now, and at the last run;
  - whether construction is under way;
  - employed, idle, supported and excess adults;
  - the post weight, the crowded quarters and the leave weight;
  - funds.

  Run it, play 5-10 years, then run it again.

## Step 4: wanderers (built 2026-12-07)

Those sent to the pool go on a global list, `kehillah_wanderers`, so the pool itself is never
scanned. Each carries `kehillah_wanderer_from` (the community that sent them) and `kehillah_wanderer`,
which lapses after 15 years. Vanilla's guest system already takes them to gentile courts. Once a year
(`yearly_global_pulse`, `kehillah_wanderers_yearly_effect`) three things happen:

1. **Cleanup.** The list drops the dead, anyone in a court or holding a title, anyone no longer
   Jewish, and those whose 15 years have run out. A guest at a gentile court is still on the road.
2. **Rejoining.** Each adult still on the road picks a community within `squared_distance_large`
   that would take newcomers (`kehillah_household_can_take_newcomers_trigger`: not crowded, with an
   open post), weighted toward nearer ones. The adult joins with any spouse and children also on
   the road. A community takes **one family a year**. A newcomer does not fill a post at once, so
   without this rule one community with a single open post could take the whole road.
3. **Founding.** The ablest adult man (Stewardship + Diplomacy + Learning) with at least **6 adults
   on the road** within `squared_distance_medium`, himself counted, looks for a county within the
   same distance that passes `kehillah_founding_site_trigger`. That's the same site rule as Send
   Out Settlers. If he finds one, he founds there through `kehillah_found_with_founder_effect`,
   taking up to **8 adults**, ablest first, and their spouses and children. The community he came
   from counts as the mother in the news, if it still has a holder. At most one founding a year.
   The title is marked `kehillah_founded_by_wanderers`.

**Decisions made here.**
- Founders are men, like every other founding route (`kehillah_settlers_leader_candidate_trigger`).
- The party cap keeps a new community from starting crowded and sending them straight back out.
- No cost or pillar change: the families were already sent away.
- A player leader gets a message when a family on the road joins them. A founding uses the existing
  founding news.

**Probes** (`events/kehillah_wanderer_debug_events.txt`): `.1` lists the road, `.2` runs the yearly
pass, `.3` puts 7 adults on the road at the current community.

**Not live-tested.** Founding goes through the same `create_adventurer_title` scaffold as Send Out
Settlers and the merchant's factor; this route's founder is a pool character or a guest.

## Step 5: Grant a Jewish Charter (not built)

A landed ruler's interaction with a Jewish adult courtier: the courtier founds a community in a
county of the ruler's domain, holding that ruler's charter. The ruler gains the founder's opinion
and a better outlook on Jews. AI rulers weigh policy, greed or Stewardship, and outlook. An AI
Jewish courtier may also petition through an event. This sits alongside Send Out Settlers.

**Risk:** the founding passes through title creation, the riskiest area of this mod. It needs a
V13-style live test before it counts as done.

## Step 6: newcomers (proposed 2026-12-08)

The other half: posts with no one to fill them. A Newcomers setting, a roster of families seeking
a place, and Send for a worker, all in the Employment window. It replaces the yearly outside-arrival
roll. See [newcomers and the roster](2026-12-08-newcomers-and-the-roster.md); not approved, not built.
