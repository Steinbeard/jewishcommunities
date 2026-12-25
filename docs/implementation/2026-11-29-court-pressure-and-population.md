**Status:** SOURCE BUILT 2026-11-29 (slices 1–6 of the spec, except limited livelihoods), xTiger-clean, **not live-tested**. Daniel approved the design and asked for it to be built. Spec: [court pressure and population](../spec/2026-11-29-court-pressure-and-population.md). This document records what the code actually does, where it departs from the spec and why, every UI element added, and the live checklist.

# Court pressure and population: implementation

## Commits

| Commit | Slice |
|---|---|
| `b20e55c0` | 1: pressure and authority replace the Bet Din's Stability deeds |
| `fde6c002` | 1b: Stability floor 250, the Synagogue moves to Stability, households in Greatness, founding |
| `1912ba00` | 2: room for families from the Synagogue; crowding (the five Synagogue tier parameters landed in `f485e621`, swept into the posts session's commit) |
| `1cda4161` | 3: litigant casting |
| `1b29915c` | 4–5: party responses; jurisdiction as court effectiveness; the lord's court |
| `55060eac` | 6: the mother community's court; settlers bring a rabbi |

## Files

**New:**
- `common/script_values/kehillah_court_values.txt`: every number, the cap, the growth value, the Stability terms.
- `common/scripted_triggers/kehillah_court_triggers.txt`
- Effects:
  - `common/scripted_effects/kehillah_court_effects.txt`: quarterly tick, rulings, sessions, founding;
  - `common/scripted_effects/kehillah_court_casting_effects.txt`
  - `common/scripted_effects/kehillah_court_response_effects.txt`: responses, refusal, appeal.
- `common/customizable_localization/kehillah_court_custom_loc.txt`
- `localization/english/kehillah_court_l_english.yml`
- Events:
  - `events/kehillah_court_events.txt`: the lord's court;
  - `events/kehillah_court_debug_events.txt`: `kehillah_court_debug.1`–`.6`.

**Hooks into existing code** (each marked `2026-11-29` in place):
- **Quarterly tick:** `kehillah_quarterly_pillars_effect` runs the court tick before the pillar model tick.
- **New communities:** `kehillah_init_pillars_effect` gives a community its court values before any settle or day-three snapshot reads the baseline.
- **Founding:** both founding paths call `kehillah_court_found_effect`.
- **The Bet Din:**
  - `kehillah_bet_din_open_docket_effect`: the sitting's record;
  - `kehillah_bet_din_record_case_result_effect`: every verdict, by its existing `TIER`;
  - `kehillah_bet_din.0099`: session results and the closing summary;
  - `kehillah_bet_din_advance_docket_effect`: clears the per-case lines.
- **Casting:** `kehillah_bet_din_pick_litigants_effect`'s body is now the casting effect; 118 cases use it.
- **Responses:** `kehillah_din_case_party_response_effect`, which already decided who each ruling favoured, now also rolls the response.
- **Room:**
  - `kehillah_household_cap_value` is room from the Synagogue;
  - `kehillah_quarter_has_room_trigger` is "not crowded and under a headcount ceiling";
  - the overcrowded modifier reads crowding;
  - `kehillah_settlers_overflow_value` counts families over room.
- **The mother community's court:** `kehillah_bet_din_may_attend_trigger` and the targeted-sages invite rule.

**Retired:**
- the Bet Din overdue term, its trigger and its custom loc;
- the charter's flat jurisdiction Stability term (its Greatness term stays);
- the tier-based Stability deed in every case event (341 writes in 104 files plus case 3's great ruling; their Greatness halves stay), and the session Stability deeds;
- the fading +50 founding deed (`kehillah_founding_hope_stability` = 0);
- V33 courtier capacity, in play (kept defined for the debug probes).

## Departures from the spec, and why

1. **Limited local livelihoods (spec 2.4) are not built.** The posts session (`f485e621`, [household posts](../spec/2026-11-29-household-posts-and-experience.md)) was reworking household income and posts in the same files at the same time. Building on top of uncommitted changes would have collided. It waits for that slice to settle; it is the only unbuilt part of the approved design.
2. **Pressure grows at half rate while the court cannot sit** for reasons outside the leader's control: a crisis forbids hosting, or no panel can be seated. Otherwise a community that cannot convene would be driven to the full −200 with no way to relieve it.
3. **"Neglect" authority loss** (the old quarrel-age idea) became −2 a quarter while pressure is above 75: a court that cannot keep up.
4. **Crowding needs internal growth.** Outside arrivals stop at room as before, but grown sons can still head households up to two past room (20% a year). Without this, crowding would almost never happen and the soft limit would never bite.
5. **Headcount ceiling.** "Has room" also requires the court to be under 12 + 6 × room people. That keeps births and arrivals bounded for engine safety. It is not a gameplay limit and has no modifier.
6. **Breakdown rows now match the baselines.** The Stability baseline counted only the Hekdesh, while its Buildings row also listed the wall, matzah bakery, Kahal House and its annexes. Greatness never counted the synagogue's study annexes. Both baselines now add exactly what their rows show. The Kahal House (countinghouse) left the Stability row, since it already counts in Affluence.
   - **Not fixed:** Affluence has the same gap for the Bankers' Row, funduq and trades. That pillar belongs to the household-economy work, so it's left to it.
7. **The lord's courts.** "Money rulings cannot be enforced" is modelled as relief at 50% plus a higher chance (+10) that the loser refuses, not as a separate great-counts-as-good rule.
8. **Invented parties** are created in the pool at the community's town, not into the court. There is no hard per-sitting cap. Each case invents at most two, and only when the pool is empty.
9. **Not built from the spec's AI section:** the small-community cherem cost and the AI cherem rule. The cherem system is unchanged.
   - Defiance is recorded on the loser for ten years (`var:kehillah_court_defied`), ready for that rule.
   - The AI answers the lord's court through the event's AI weights (pay 60, Shtadlan 30, let it decide 10). That roughly matches the spec.

## Mechanical review

- **Circularity:**
  - Room comes from the Synagogue (gated on Stability).
  - Families feed Affluence (livelihoods) and Greatness (8 each), and add pressure (Stability).
  - No pillar raises its own input. Families feed Stability only negatively (pressure), which is a cost, not a loop.
- **Calibration has not been run.**
  - **Worms:** roughly a wash. It loses 150 floor, 22 jurisdiction and some pressure, and gains about 100 from authority and the Synagogue and building points.
  - **A founded community:** starts near the Healthy line (about 380–400), authority 30.
  - Run the pillar-ceilings calibration script before trusting the numbers.
- **Weak benches only chip away.** Good rulings relieve 10 and great 20, so a growing community needs great rulings, or more sittings, to keep the backlog down.

## UI added or changed

| Where | What |
|---|---|
| Stability breakdown tooltip | "The Bet Din is Respected: +N"; "Cases awaiting the Bet Din (mounting): −N"; the charter row now says what the jurisdiction does to rulings and how high the court can rise; "Crowded: N families, room for M" |
| Domain view, Communal life group | The same two court rows, in place of the overdue row; its total includes all Stability buildings |
| Domain view, Host and charter group | The charter row, in place of the flat jurisdiction term |
| Greatness breakdown tooltip and the domain view's Prominence group | "Families of the community (N, room for M): +X" |
| Domain view, Greatness | "Synagogue and books" is now "Study and books" (the Synagogue moved to Stability) |
| Top bar | "Cases Await the Bet Din" alert, shown while the backlog is mounting (30+) and the court can sit; replaces "The Bet Din Is Overdue" |
| Docket closing screen (`kehillah_bet_din.0099`) | A "The court" block: whether its standing rose, fell or held; its label; the Stability the settled cases bring, as a size; cases still waiting, as a size. Session tooltips reworded |
| Every case's opening text | One line on why these two litigants (rivals, bad blood, from another community, different customs, a hard nature), through the shared `kehillah_din_bench_desc` key |
| Every civil case's resolution text | One line naming the loser's response, through the shared `kehillah_din_argument_panel_votes` key |
| Toast | "A Ruling Refused" |
| Event `kehillah_court.0001` | "An Appeal to the Lord's Court" / "An Appeal to the Qadi" |
| Each Synagogue tier's tooltip | "Room for one more family in the community" |
| Prepare the Bet Din (Dayyan task) | "Fewer cases build up for the Bet Din…" replaces the overdue-grace line |
| Send Out Settlers | Requirement reworded to families and room |

**Not surfaced yet:**
- **Room on the Households panel.** That GUI was being edited by the posts session. Room shows in the families and crowded rows and on the Synagogue instead.
- **Authority has no bar of its own.** It is a breakdown row and a closing-screen line, as agreed.

## First live test (Daniel, 2026-11-29)

The game was booted at 02:09, during the build, so it ran on hot-reloaded files. Most court lines in that `error.log` come from half-written files (unknown triggers, missing loc keys) and do not recur after a full restart. Found and fixed:
- **Blank names in the response line** ("ERROR:[kbd_response_loser.GetFirstName]"). Custom loc cannot see the event's saved scopes. The loser and winner, and the two cast litigants, are now also kept as variables on the leader (`kehillah_court_response_loser`/`_winner`, `kehillah_court_cast_a`/`_b`), and the lines read those.
- **The alert stayed up after a sitting.** It now hides while the Bet Din is on cooldown, since the planner can do nothing then.
- **The Shtadlan was the appellant** and was offered to argue against himself. That option is now hidden when the two are the same person. Debug `.6` no longer picks a councillor.
- **`kehillah_court_debug.1` printed blank numbers,** because `debug_log` does not fill in bracketed values. It is now a popup showing the numbers.

**Pressure against the cooldown.** The Bet Din sits every 3 years (1 under Scholarly leadership), with 3 cases a sitting. Growth of 1 + 0.5 a family is 36+ over one cooldown for five families, while a sitting of three good rulings relieves 30. The backlog ratchets up between sittings unless most rulings are great. **Resolved the same day (Daniel): all growth at two-thirds** (`kehillah_court_pressure_growth_scale` = 0.67), so five families add about 24–28 between sittings, about what three good rulings relieve.

## Live checklist (for Daniel; a test save)

1. **Boot and baseline.** Boot `bm_1066_kehillah_worms`, play `d_kehillah_worms`, and hover Stability.
   - Rows: "The Bet Din is Respected: +100"; a light "Cases awaiting the Bet Din" (after the first quarter); the charter row; Buildings including the Synagogue.
   - The band should be about where it was before. Note the number for calibration.
2. **Greatness.** Hover it: the families row shows the count and room, and Synagogue points are gone from Buildings. Open the domain view: "Study and books", and the Communal life group lists the court rows.
3. **Report.** Run `event kehillah_court_debug.1` and read `debug.log` (pressure, growth, authority, cap, terms, baseline).
4. **High pressure.** Run `event kehillah_court_debug.2`: the alert "Cases Await the Bet Din" appears, and the pressure row reads heavy.
5. **A sitting.**
   - **Opening text:** some cases show a "why these two" line; none shows a blank name.
   - **Litigants:** none is you, your spouse or your child.
   - **Resolution text:** civil cases end with a response line.
   - **Closing screen:** shows "The court" block.
   - **Afterwards:** pressure is lower and authority has moved (`.1`).
6. **The lord's court.** Run `event kehillah_court_debug.6` under a royal-appeal charter. All three options work, the Shtadlan option shows its odds, and "let the court decide" fines the community and lowers authority (`.1`).
7. **Untested court.** Run `event kehillah_court_debug.3` (authority 20, untested), then hold a sitting with a weak bench: poor rulings cost little.
8. **Room.** Check the Synagogue tier tooltips for the room line. Debug-add households past room: the crowded row appears and Send Out Settlers becomes valid.
9. **Founding.** Found a daughter community (`kehillah_founding_debug.1`). It starts with authority 30 or more and no pressure, and its planner can seat the mother community's leader.
10. **Errors.** Check `error.log` for new `kehillah` lines after hovering the breakdowns, the planner, the closing screen and the appeal event.

## Addendum 2026-12-22: travel hires and gentile courtiers are not litigants

Vanilla's travel options (Hire Forest Guide and the like) take the hire from the local pool without
asking his faith, and he is the leader's courtier until the trip ends. The litigant pool took any
courtier of the convening leader, so a Christian guide could be a party in an ordinary case.

`kehillah_court_own_litigant_trigger` (Jewish, and without vanilla's `travel_option_added_character`
flag) is now part of `kehillah_court_castable_trigger` and `kehillah_court_widow_party_trigger`. The
cases that need a gentile, 47 (the carter) and 68 (the partner), use their own triggers and are
unchanged. The travel options themselves are left as vanilla has them. Not live-tested.

## Addendum 2026-12-22: the Pressure button and one notice (Daniel's request)

**Status:** BUILT, not live-tested.

- **Pressure button.** My Realm > Domain, in the Standing box, left of Danger (`kehillah_dom_pressure_chip`, `gui/kehillah_domain_dashboard.gui`). A dial fills with `kehillah_court_pressure` and turns green (Light), gold (Mounting), red (Heavy and above), with the size and percent beside it. A click opens the Bet Din's planner.
- **Its tooltip** gives the Stability cost, the loss of standing above 75, what brings cases (families, crowding, the Dayyan's relief, and by name each household head with a hard nature or a rival who heads another household), and whether the court can sit. After a sitting it says "around" a year: the year the court last closed plus the wait.
- **Layout.** After Daniel's first look (same day), Pressure and Danger are two 72 px squares, 8 px apart, at the right of the box and clear of the text column: name, icon with percent, size word. The world rank moved from above Danger to below both. The top size reads "Severe", since "Overwhelming" does not fit a square. The emblem and the Standing text are where they were.
- **One notice.** The suggestion `action_kehillah_convene_bet_din`, which showed from game start whenever a sitting was possible, is removed. The remaining alert, "Cases Await the Bet Din", appears at 50 (Heavy) instead of 30, and still only when the court can sit. The AI's chance to convene never read this threshold, so it is unchanged.

**Live checklist:**
1. A new game shows no Bet Din notice, and the dial is green and low (pressure starts at 15).
2. The two buttons do not touch the Standing name or description, also for a community with a long description. "Severe" with 100%, and "Dangerous", fit their squares.
3. `event kehillah_court_debug.2` (pressure 60): the dial is red, and the notice appears if the court can sit.
4. The tooltip lists the right household heads, with no blank rows, and the year reads without a separator.
5. A click opens the planner. Danger and the world rank still open their own windows.
6. `error.log` has no new lines after hovering both buttons.

## Addendum 2026-12-25: the Pressure tooltip shows how fast cases come (Daniel's request)

**Status:** BUILT, xTiger-clean. Daniel saw the first version in the game; the families' hover is not yet looked at. Growth itself is unchanged.

- **The rate.** Under the size and percent: "Growing: +2.7% a year", from the value the quarterly tick uses, times four. While a crisis or a lack of judges keeps the court from sitting, it adds that growth is halved. At 100% the line is not shown.
- **Each cause's yearly amount.** Everyday disputes (the fixed base, not listed before), the families, crowding and the Dayyan's relief. These are shown before the halving; the rate already includes it.
- **The families are one line** (Daniel, after his first look the same day). Hovering it shows their number, and each household head who adds to it: "Samuel ben Samuel, head of House ..., is Stubborn", with the trait linked, or a rival of another family's head. "Slow to give way" stood for any of five traits and said none of them. With two such traits the first is named, since they do not add up.
- **Colours and rounding.** The rate is neutral; the causes stay red and green. Amounts are rounded to one decimal in the value, because the text format `|1` cuts the rest off (2.68 showed as 2.6).
- **Where.** The `kehillah_court_pressure_yearly_*` values in `common/script_values/kehillah_court_values.txt`. The families' and the Dayyan's parts are now values of their own that `kehillah_court_pressure_growth_value` adds, so the tooltip cannot drift from them. A new growth term still needs a value and a tooltip line. The halving's test is one trigger, `kehillah_court_blocked_trigger`, read by both.
- **An empty Dayyan's office** no longer logs an error when the interface reads the growth: the check goes through `every_councillor`, not `cp:councillor_court_chaplain ?=`.
- **Open question: is pressure now too easy to clear?** Growth was set (two-thirds, above) for a court that sits every 3 years. The wait between sittings is now 1 year, and one good ruling settles at least 10 points under full jurisdiction, against 2.7 to 13 points of growth a year for one to eight families.

**Live checklist:** the four lines add up to the rate, give or take 0.1; Worms in 1066 with the Dayyan preparing and one stubborn head reads +2.7% a year, neutral in colour; the families' hover opens, stays open while the mouse moves into it, and names the head, his house and his trait; without the Dayyan's task his line is gone; no amount is blank; after a restart, `error.log` has no new lines after hovering (it stops recording at 100,000 lines).
