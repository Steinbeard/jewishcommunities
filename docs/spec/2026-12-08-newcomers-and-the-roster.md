**Status:** APPROVED BY DANIEL 2026-12-09 ("This sounds good!"), with his additions the same day: the roster never turns anyone away (section 2), and refugees go door to door (section 10, approved in outline; its details are proposed here). **All phases SOURCE BUILT 2026-12-09 (phase 3 replaced by best fit)**; live checks pending. Revised 2026-12-08 after Daniel kept the household system: promotion stays on its own roll (section 4), and section 6a explains households in game. This is step 6 of
[idle families and sending away](2026-12-07-idle-families-and-sending-away.md), its other half.
That spec answers "too many people, too few posts"; this one answers "posts and no one to fill them".
Supersedes the **outside arrival** branch of `kehillah_household_yearly_effect` (the yearly
`kehillah_household_arrival_chance_value` roll), first specified in
[court pressure and population](2026-11-29-court-pressure-and-population.md) and amended by idle
families step 1. Departure and growth from within are unchanged.

**Numbers changed 2026-12-28:** Recruiting is now x2 with a floor of 25% (was x2.5, 50%), the chance falls
while members look for work or the Quarter is full, and departures follow the Quarter's comfortable size
([balance pass](../implementation/2026-12-28-balance-buildings-size-disputes.md), section C).

# Newcomers: a setting, a roster, and sending for a worker

## The problem

Daniel, 2026-12-08, after a playtest: "built a new building, but then realized I didn't know how to
invite more people to come to my community to work the vineyard I just built!" He also asked whether
it should be "part of some dynamic guest arrival system", with "policies of whether you're looking
for more people", while worrying that "maybe that isn't proactive enough".

How it works today:
- Once a year, a community that isn't crowded and has an open post rolls
  `kehillah_household_arrival_chance_value`. That's 15–30% from Prosperity, plus buildings, the
  leader's style and the host's policy.
- A successful roll first **promotes a man already at court** to head a household, if one
  qualifies. Only failing that does a family come from another community or from nowhere.
- So a new vineyard may wait years for a worker, and nothing the player can do changes that.
  The roll and its odds are never shown.

## The design in one paragraph

Each community has a **Newcomers** setting (Closed / Open / Recruiting) in the Employment window.
While a post stands empty, the setting decides how fast **families seeking a place** appear on a
short **roster**, at most three, in the same window. Each entry shows the family's head, where they come
from, how many they are and their best skill. The player takes in the ones they want, paying their fare.
Entries the player passes over leave after a while. For a specific empty post, a **Send for a
worker** button on that post's row puts a family suited to it at the top of the roster within weeks,
at a higher price. The roster draws first on people the world already has to spare: families on the
road (idle families step 4), then idle families of crowded communities nearby. So one community's
surplus becomes another's workers. The AI uses the same setting and roster.

## 1. The Newcomers setting

A variable on the community title, `kehillah_newcomers_policy`: `flag:closed`, `flag:open` or
`flag:recruiting`. It's unset at first, which reads as Open. It's set by a three-state control in the
Employment window header, next to the existing auto-staffing switch (`kehillah_employment_auto_staffing`).

| Setting | The roster fills | Costs | For |
| --- | --- | --- | --- |
| **Closed** | Never | Nothing | A community that wants no outsiders. Growth from within carries on. |
| **Open** | Slowly, while a post stands empty | Nothing | The default. About today's rate, but now visible and the player's choice. |
| **Recruiting** | Quickly, while a post stands empty, with families matched to the empty posts | A monthly expense from communal funds | A community that has just built and wants hands now. |

- **Fill rate.** It's checked quarterly. Open: a chance of `kehillah_household_arrival_chance_value
  ÷ 4`, so the same modifiers that pull families now still apply (Prosperity, Kollel, Students'
  Hall, Diaspora Network, an encouraging host, a scholarly leader). Recruiting: that chance ×2.5,
  at least 50%. Both need an empty post, a community that isn't crowded, and a host that allows
  settlement. A host that bans or discourages Jews empties the roster, as it stops arrivals today.
- **Recruiting's cost** goes into `kehillah_institutional_upkeep_value`, like the Kollel's 0.2. The
  proposal is 0.3 a month, as a script value. It shows on the ledger line the Kollel already uses.
- **No pillar effect** from the setting itself.
- **Switching** has no cooldown. A switch to Closed clears the roster.

## 2. The roster

### What an entry is

An entry is always a **real character**, so the window can show a portrait and the family is the same
people whether or not they are taken in. Three fixed slots on the title, `kehillah_roster_1..3`,
each a character (the family's head), with `kehillah_roster_1_until` etc. holding the expiry date.
This follows the fixed-slot pattern of the book merchants' stock (`kehillah_bm_*_1`), which the GUI
can read without variable-list datamodels. The head carries `kehillah_roster_for = <title>`, so no two
communities list the same family.

### Where families come from, in order

1. **Wanderers** (`kehillah_wanderers`, step 4) within `squared_distance_large`: an adult anchor,
   and the family follows as in `kehillah_wanderer_join_effect`.
2. **A crowded community nearby** (`kehillah_community_crowded_trigger`, within
   `squared_distance_large`, AI leader only): one of the people its Ask Families to Leave would
   choose (`kehillah_leave_select_effect`'s candidate rules: idle, not protected). The family stays
   at its court until taken in. Players' courts are never a source, as with household moves today.
3. **An idle household at any community nearby** with an AI leader, through
   `kehillah_household_save_lowest_effect`, as today's arrival does.
4. **A new family**, if nothing above exists: created in the pool at the community's location, as
   today's "new family with no origin" arrival does. Created only when the entry is listed, so the
   portrait is real. If the player passes it over, it stays in the pool, listed as wanderers (step
   4), so the road can absorb it.

### Taking a family in

**Take them in**, on an entry's row:
- **Cost:** a fare per adult, `kehillah_leave_cost_per_adult_value`, the same fare a family is given
  to leave. It's paid from communal funds or the leader's gold (`remove_treasury_or_gold`).
- **Valid** while the family is still where it was listed, a post still stands empty, and the
  community isn't crowded.
- **Effect:** the family joins the court.
  - A household moves whole through `kehillah_household_migrate_effect`, the proven path.
  - Wanderers and new families join through `add_courtier`, with the migrating flag.
  - The household register refreshes, and the single "A New Householder Family" notice is the
    announcement; no second message.
  - With auto-staffing on, the existing auto-staffing pass gives the head the empty post. With it
    off, the player appoints the head as usual.
- **No fare when they come from a crowded community.** That community pays them to go, and the
  player pays nothing. Its leader gains a small opinion of the player, and it loses an idle family
  without spending a fare. That's the incentive for the two halves to meet.

### Expiry and messages

- An entry lasts **9 months** (script value). It leaves when it expires, or earlier if the family
  goes elsewhere, dies or is taken in by another community.
- A **feed notice** goes out when an entry appears, as a household-news message
  (`msg_kehillah_household_joined` style, filter `kehillah_household_news`): "A family from Speyer
  seeks a place in the community." There's no popup event and no alert; the roster is something
  the player looks at when they choose to.

### The roster never turns anyone away (Daniel, 2026-12-09)

Daniel: "make sure the flavor isn't turning away desperate families if you're recruiting, that would
feel bad as a kind community leader". So the roster has no Refuse button, and no text says or hints
that the player sent a family off. Rules for the roster's text:
- **Who is on the roster:** families **looking for a better livelihood** ("seeks a place", "hopes for
  work at your vineyard"), never families in need. Desperate people come through refugees
  (section 10), which is a real choice with real weight, and never through this list.
- **When an entry leaves**, the text says where it went, never that it was refused: "has found a
  place in Speyer", "has gone on to the communities along the Rhine", "stayed in Mainz after all".
  A wanderer who leaves the roster is still on the road (step 4) and may yet settle somewhere,
  which is true.
- **Closed** reads as "not seeking newcomers just now", not "closed to them". Its tooltip says
  families in need still come to the door (section 10).
- **Under Recruiting**, the families are better off ("a skilled family", "come with their tools"),
  so passing one over costs nothing in feeling.

## 3. Send for a worker

**DROPPED 2026-12-09 (Daniel):** "Maybe just having the one recruitment path is enough. Maybe we could say in the new kehillah member arrival events what open posts each candidate would be best at, listing their aptitude." The roster is the only way families come. Instead, each listed family shows the empty post its head would fill best, with his aptitude (see phase 3 in section 7). The design below is kept for the record.

A button on each **empty** post's row in the Employment window, beside Appoint.
- **Cost:** a fixed sum, proposed as 3× a single adult's fare, plus the fare for the family when taken in.
  The point is speed and a match, not a discount.
- **Valid** while the post is empty, the community isn't crowded, the host allows settlement, and no
  worker has already been sent for that post.
- **Effect:** within **15–45 days**, a family arrives at the **top** of the roster. If the roster is
  full, it displaces the soonest to expire. Its head's skill matches that post's skill: the catalogue's
  `skill` field, the same one the Businesses window shows. The sources are searched in the order
  above, best in that skill first. A new family's head gets that skill raised to at least the
  post's "good" level.
- **Works under any setting, even Closed.** Sending for one family is a choice the setting doesn't
  override.
- **The family is not taken in automatically.** It sits on the roster like any other until the
  player clicks Take them in, so the player sees who came before paying the fare.

Because the buttons are per post, they come from the generator (`scripts/kehillah_employment.py`),
one scripted GUI with the post and skill as parameters, emitted for every post. It is not
hand-written per post.

## 4. Changes to existing rules

- **The yearly outside-arrival roll goes.** In `kehillah_household_yearly_effect`, the `else_if` branch
  that calls `kehillah_household_recruit_effect = { EXTERNAL = yes }` is removed. The roster
  replaces it.
- **Promotion stays, on its own roll.** Daniel, 2026-12-08: the household system stays as it is,
  including promotion and its spread across Greatness, Stability and Prosperity. "It's just
  confusing that it can take an arrival slot." Growth from within (`EXTERNAL = no`, 40% a year)
  keeps promoting a councillor or notable courtier to head a household. It's checked every year
  on its own, whether or not a family arrives or leaves that year. Today it runs only in years with
  no departure roll and no arrival roll. The roster never promotes anyone; it only brings people.
- **Departure is unchanged.**
- **Crowding wins.** A crowded community's roster stops filling and its Take them in buttons are
  invalid. Already-listed entries stay until they expire, in case work opens up again.

## 5. The AI

Quarterly, in the block that stores `kehillah_ai_post_weight` (idle families step 3):
- **The setting:** Recruiting when it has an empty post, isn't crowded, and has more than
  `kehillah_business_craft_reserve_value` in funds; Closed when crowded; Open otherwise.
- **Taking in:** it takes the first entry while a post stands empty and it can pay the fare. With
  auto-staffing, the AI appoints as it already does.
- **No Send for a worker** for the AI at first; its Recruiting is enough. Adding it later is cheap.

## 6. The window

In the Employment window (`gui/kehillah_employment.gui`, generated):
- **Header:** the three-state Newcomers control, with a tooltip giving the current fill chance in
  the vanilla breakdown style (`compare_modifier`-like lines, not prose; see the
  no-odds-in-loc rule), and Recruiting's monthly cost.
- **A "Seeking a Place" block** above the post list: up to three fixed-size rows, each with a portrait, the head's
  name, "from Speyer" or "from the road", the number of adults and children, best skill, time left,
  and **Take them in** (cost in the tooltip). It's hidden when empty. When there's an empty post and
  nobody is listed, one line says why: "No families are seeking a place" (Open), "Closed to
  newcomers" (Closed), or "The community is crowded".
- **Post rows:** Send for a worker (cost in the tooltip) on empty rows, beside Appoint.

The GUI follows the recorded lessons: fixed-size rows, absolute fixed-size text, no `expand` in
fixed-width boxes, padding at scrollbox ends, and a tooltip-error check in `error.log` after hovering.

## 6a. Explaining households (added 2026-12-08)

Daniel, 2026-12-08: the household system "is poorly communicated in game right now". He found
the arrivals and the householder register hard to tell apart. Today the Households tab
(`gui/kehillah_household_economy.gui`) shows each family's wealth, earners and money. Nothing in
game says what a household is, how a family becomes one, or what it gives the community. The
pillar it feeds appears only in the notice when it is first counted. No game rules change in this
section; it only explains them.

- **A short explanation at the top of the Households tab.** One line: "Householder families: N.
  Each adds to the community by its calling." A **?** tooltip explains the rest in plain words:
  - a household is a family with its own head at court: a man who is married or 25 or older;
  - a family becomes one when a man sets up on his own (the yearly growth from within, for a
    councillor or a notable courtier), when a family arrives, or when a man already at court comes
    of age or marries;
  - it stops being one when the family dies out, leaves, or leaves the faith;
  - each family follows a calling, scholar, merchant or advocate, and adds to Greatness,
    Prosperity or Stability through it. Your own family adds nothing; it leads.
- **The calling on each family's row**, with the pillar it feeds. The pillar shows as a size
  (minor, moderate and so on), never a number, per the pillar-sizes rule. The breakdown tooltip
  shows the vanilla-style lines.
- **The pillar breakdowns** already list household contributions. Their line names the households
  ("Householder families: scholars"), so the two places read the same.
- **Notices that say what happened.** Today all three cases arrive under one title, "A New
  Householder Family". Each gets its own:
  - **A Household of His Own**: a promotion;
  - **A Family Arrives**: someone taken in from the roster or moving in;
  - **Counted Among the Householders**: a man already at court comes of age or marries.

  The descriptions keep their current text. The leaving notice is unchanged.
- **The Employment window links to the Households tab** from the roster's text. Who works and
  who counts as a household are separate, so each window says where the other one is.

## 7. Build order

Each phase is committed on its own and tested before the next.

0. **Explaining households (6a), and promotion on its own roll.** This phase stands alone, has no
   risk and doesn't wait for the roster. It covers the tab's explanation line and tooltip, the
   calling on each row, the breakdown wording and the three notice titles. It also moves growth
   from within out of the `else` branch of `kehillah_household_yearly_effect`, so it's rolled every
   year.
1. **Script, no GUI:**
   - the setting variable (unset reads as Open);
   - roster slots and quarterly filling from the four sources;
   - Take them in as a scripted effect;
   - expiry and the feed notice;
   - removing the yearly arrival roll.

   Console probes in `events/kehillah_newcomers_debug_events.txt`: `.1` reports the setting, fill
   chance and slots; `.2` fills one slot now; `.3` takes in slot 1; `.4` cycles the setting.

   **As built (2026-12-09):**
   - `kehillah_newcomers_*` values, triggers, effects, on_action and opinion; `.5` runs the
     quarterly pass now.
   - An entry counts its quarters down on the title (`kehillah_roster_N_left`, 3 quarters) instead
     of using a timed variable. That way the expiry can act: a new family passed over is put on
     the road (step 4).
   - The fare covers the head and a living adult spouse; a new family counts as two, since he is
     given a wife when he settles. Children travel free.
   - **Interim until phase 2:** AI communities take in the first family they can each quarter
     (phase 4 adds their setting) and no longer use the yearly arrival roll. A **player keeps the
     old yearly roll** until phase 2 gives him the window, so arrivals never stop in between.
     Phase 2 removes it for players too.
   - Step 4's rejoin pass still sends wanderers straight into communities with open posts, player
     ones included. Phase 2 limits it to AI communities, so a player's families come only through
     the roster.
   - The setting has no control yet, except the `.4` probe. Switching to Closed clearing the roster
     comes with the control in phase 2.
2. **The window:** the header control and the roster block, through the generator.

   **As built (2026-12-09):**
   - `scripts/kehillah_newcomers_ui.py` writes `gui/kehillah_newcomers.gui` (two types), its scripted
     GUIs, custom loc and `kehillah_newcomers_ui_l_english.yml`. The Employment template places
     them: the Newcomers row under the auto-staffing switch (the top block grows 159 → 191 px), and
     the roster first in the post list. The Employment generator itself is unchanged.
   - The Newcomers row: "Newcomers: N%" with the chance's breakdown as its tooltip, then three
     buttons, Closed / Open / Recruiting, the current one pressed. Recruiting's tooltip gives the
     monthly cost. Closed releases every listed family.
   - The roster: a "Seeking a Place" heading, then up to three 56 px rows (portrait, name, origin,
     adults and children, best skill, months left, Take them in). With nobody listed, one line
     says why: Closed, the host bars settlement, crowded, every post filled, or simply none yet.
   - Take them in's tooltip gives the fare (or "paid by" the crowded community) and, when it can't
     be pressed, which requirement fails.
   - **The interim rules are retired.** The yearly outside-arrival roll is removed for everyone,
     and step 4's rejoin pass only fills AI communities. A player's families come only through
     the roster.
   - Not done here: the AI's own setting (phase 4).
   - **Revised the same day after Daniel's playtest:** "Maybe we could use adjectives with a tooltip instead of a raw percentage? And it feels too much like just a line of text." The setting is now a card at the top of the roster section, headed "Newcomers". It says "Families come: Often" (Never, Rarely, Now and then, Often, Very often, from the quarterly chance), with the breakdown on hover, and the three buttons sit on the card. The header row under the auto-staffing switch is gone, so the window's top block is its old height again.
3. ~~**Send for a worker:** the per-post buttons, through the generator.~~ **Replaced 2026-12-09 by best fit, SOURCE BUILT.** When a family is listed, and each quarter after, `kehillah_roster_fit_effect` records the empty post its head would fill best (highest personal aptitude among the community's vacant posts). The roster row says "Best fit: Market Steward, Good" (the court-position aptitude levels), and its tooltip lists every empty post with his aptitude for it. The "A Family Seeks a Place" notice ends with the same line.
4. **The AI:** the setting and taking in. The step 3 soak probe (`kehillah_leave_debug.3`) gains the
   setting and roster columns.

   **As built (2026-12-09):** `kehillah_newcomers_ai_policy_effect` runs at the start of the quarterly
   pass, before the roll. The settings follow section 5: Closed while crowded; Recruiting while a post
   stands empty, the quarter is not crowded, the host allows settlement, and communal funds exceed
   `kehillah_business_craft_reserve_value`; Open otherwise. An AI that closes for crowding keeps the
   families already listed (section 4), unlike the player's Closed button. Taking in now tries the
   three slots in order and takes the first family it can take in and pay for, not just slot 1.
   `kehillah_leave_debug.3` logs each AI community's setting and how many families are listed.

## 8. Decisions made here (Daniel to confirm or change)

- **The roster is offers, not arrivals.** Under Open, a family the player passes over does **not**
  come anyway. This is a change: today arrivals need no player action. The feed notice keeps the
  roster from being missed. (Alternative: under Open, an unanswered entry comes by itself when it
  would expire, if a post is still empty. That's closer to today, but less of a choice.)
- **One family per Take them in**, not one per post. A family brings its spouse and grown children,
  who may fill more than one post or none.
- **Fares from the crowded side, not the receiving side**, when the family comes from a crowded
  community.
- **Closed doesn't stop Send for a worker.**
- **Numbers** (all script values): Open = today's chance ÷ 4 per quarter; Recruiting ×2.5, at least 50%;
  Recruiting costs 0.3 a month; entries last 9 months; Send for a worker costs 3× a fare and
  arrives in 15–45 days.

## 9. Risks

- **No title creation.** Every move is a court change through paths already in use
  (`kehillah_household_migrate_effect`, `add_courtier`), not the succession or title code with the
  crash history.
- **Reserving another court's family.** A listed family that leaves its court by another route
  (departure, Ask Families to Leave, death) must drop off the roster. The quarterly pass checks every
  slot, and Take them in re-checks before moving anyone.
- **Generated GUI.** Errors show only on hover. Each phase's live check hovers every new control and
  reads `error.log`.

## 10. Refugees: families in need knock on the door (added 2026-12-09)

Daniel, 2026-12-09: "maybe there will be some cases where refugees from a crisis come but you need
to turn them away. ... They don't necessarily need to be part of the recruitment system, but can be
another source of settlers that happens dynamically. Maybe they approach nearby communities and
communities can tell them if they have space or not."

**Today (V39 section 8 / V41, `kehillah_refugee_effects.txt`):** after a pogrom of at least
`kehillah_refugee_min_severity`, a band of up to three adults from the struck community walks to the
**single nearest** safe community (`kehillah_refugee_haven_trigger`: not under mob threat or still
mourning, within `squared_distance_huge`). That leader gets `kehillah_refugee.0001`:
- **Take them in:** a Prosperity cost now, Greatness, and repayment years later (`.0002`);
- **Give them silver for the road;**
- **Close the gate.**

Each choice carries the giving-reputation cost or reward already built. If refused, the band stays
at the court it fled. Nothing more happens to them, and no second community is asked.

**The revision.** Refugees stay outside the Newcomers setting and the roster; they come
whatever the setting.

1. **They go door to door.** The band asks the nearest safe community first. If it is refused
   (silver for the road, or close the gate), it walks on to the next nearest one not yet asked:
   at most three doors, 10–30 days apart. If no one takes them in, the band takes to the road and joins
   the wanderers (step 4), still able to find a place or found one. Before setting out, they leave
   the court they fled; they don't wait at it.
2. **The door says whether there's room.** The `.0001` description gets one line, in words and not
   numbers: "The quarter has work waiting for X more hands", "The quarter has no work for them; they
   would add to those without it", or "The quarter is already crowded". Turning a band away when
   there's room reads harder; taking them in when there isn't is the generous choice. The options'
   effects are unchanged, and the outcomes stay in the vanilla tooltips.
3. **Taking them in is always possible**, even when crowded. Mercy can override the arithmetic.
   The taken-in refugees are **protected from Ask Families to Leave for 5 years**
   (`kehillah_sheltered_refugee` with a 5-year timeout, added to `kehillah_leave_protected_trigger`).
   A leader who sheltered them can't then pay them to go. They do count toward crowding, so the
   alert may follow, and the answer is to build work.
4. **Silver for the road helps them reach the next door.** The next leader's description says they
   came with silver from you ("The elders of Worms sent them on with silver for the road"), and
   Close the gate says so too ("Worms closed its gate to them"). Both are names, not judgements;
   the existing reputation costs carry the judgement.
5. **The AI weighs room.** The existing `ai_chance` for taking them in gains +30 when the haven has
   open posts and isn't crowded, and −20 when it's crowded. Generosity traits still dominate.
6. **More crises later, same path.** The door-to-door band is a general effect taking any band and
   origin. Pogroms use it now; expulsions' ordinary members, war devastation or famine can use it
   later, each in its own spec. Expulsion exiles keep their own path (V34 section 6), which follows
   a leader who founds anew.

**Phase:** after the roster's phase 4, as phase 5. It touches events with existing live history, so
its live check fires a pogrom with `kehillah_refugee.0003` (the existing debug event, which can name
the haven) and walks the band through three refusals to the road.

**As built (2026-12-09):**
- `kehillah_refugees_next_door_effect = { ANSWER = road|gate }` runs from options b and c. It sends the
  band to the next door, or to the road (`kehillah_refugees_to_road_effect`). The band leaves the
  court it fled at once (`move_to_pool_at`).
- `kehillah_refugee_band_free_trigger` keeps a band member who was taken in elsewhere meanwhile
  out of the band. It also accepts members still at the fled court, for bands from older saves.
- If the haven no longer qualifies when `.0001` fires, the band takes to the road (on_trigger_fail).
- Debug: `kehillah_refugee.0004` toggles a global variable that makes every AI haven close its gate,
  so `.0003` can walk a band through three doors to the road.
- Section 10.6 (a general band effect for other crises) is left for those crises' own specs; the
  next-door effect already takes any band set up on a haven in this form.
