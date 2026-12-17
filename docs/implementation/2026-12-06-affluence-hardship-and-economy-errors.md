**Status:** SOURCE FIX 2026-12-06; live recheck UNRUN. Responds to part 3 of the [Exilarchate 50-year soak](../testing/2026-12-06-exilarchate-soak.md) (867-917; that report was on local `master` only, not yet on `origin/master`, when this was written). **Supersedes** the hardship rate in [work beyond jobs, hardship and experience](../spec/2026-12-01-work-beyond-jobs-hardship-and-experience.md) ("each counted person costs 6 Affluence"). Keeps Daniel's 2026-12-01 decision in [the community economy and vanilla goods](../spec/2026-12-01-community-economy-goods.md): hardship counts from the start, with no grace and no tolerated share. Includes the quarterly payment fix from the [2026-12-04 income audit](2026-12-04-community-economy-income-audit.md) (PR #93), cherry-picked unchanged.

**2026-12-16 integration:** The bounded hardship rule, guarded one-off charges and mutual-aid life checks were carried forward onto current master. The quarterly payment changes came through the Treasury implementation and are already part of the base. Live recheck remains pending.

# Affluence hardship and the soak's economy errors

## 1. What the soak reported, and what the save shows

The soak found Affluence (`kehillah_var_prosperity`) collapsing: 22 of 56 communities below Strained (150), average 264. It blamed 56,005 errors from `add_gold` with a negative value in `kehillah_employment_quarter_effect`, reading them as leaders who could not cover upkeep and wages.

The final autosave (917.1.1) does not support that reading:

- **Every community was fully funded.** `kehillah_employment_funding` was 1 in all 56. Leaders held 3.5-1,546 gold. The whole quarterly bill (wages, upkeep and relief, from `kehillah_employment_last_*`) had a median of 1.7 gold and a maximum of 8.3.
- **The error fires on the sign, not on the purse.** The three deductions were written `add_gold = { value = X multiply = -1 }`, so every call was negative. The 47,176 errors at the wage line are one per wage payment, not one per shortfall.
- **No gold ever left the leader.** The [2026-09-26 live finding](../testing/2026-09-26-s0-restitution-and-s2-tooltip-log.md) established that the engine refuses a negative `add_gold` outright. Workers were credited their wages; nothing was taken from the employer. Upkeep and relief cost nothing either.

The collapse has a different cause: **hardship had no bound.** The employment baseline is

`150 + trades + security − hardship + context`, clamped to 0-1000,

and hardship was 6 per able adult without funded work. In 917, 20 of 56 communities had a baseline of exactly 0. In 19 of them the court had swollen to 46-230 able Jewish adults against 6-35 filled posts, so hardship reached 240-1,284. The 16 communities at Healthy or above had 6-49 able adults.

| Community | Able adults | Occupied | Idle | Hardship, old | Hardship, new | Affluence in soak | Model, new rule |
|---|---|---|---|---|---|---|---|
| Lucca | 163 | 28 | 135 | 810 | 99 | 0 | 393* |
| laamp_1550 | 230 | 16 | 214 | 1,284 | 112 | 0 | 232* |
| laamp_1845 | 156 | 6 | 150 | 900 | 115 | 0 | 108* |
| laamp_1890 | 135 | 6 | 129 | 774 | 115 | 7 | 116* |
| Cordoba | 83 | 24 | 59 | 354 | 85 | 80 | 349 |
| Rome | 39 | 14 | 25 | 150 | 77 | 189 | 262 |
| laamp_2207 | 12 | 0 | 12 | 72 | 120 | 131 | 161* (old rule modelled at 209) |
| Damascus | 37 | 37 | 0 | 0 | 0 | 862 | 862 |

\* The baseline was clamped at 0, so the trades-and-context part cannot be read from the save. The model fills it from a fit on the other 36 communities: about 11.9 per occupied worker, residual standard deviation 69.

Where the bloat comes from is open; see section 4.

## 2. Changes

### 2a. Hardship is a share, not a headcount

`kehillah_employment_hardship_value` (`common/script_values/kehillah_employment_values.txt`, generated from `scripts/templates/kehillah_employment_values.txt`):

```
hardship = min(1, (idle + (1 − funding) × employed) / able adults) × kehillah_employment_hardship_rate
kehillah_employment_hardship_rate = 120
```

- **Bounded:** employment now runs from +60 (all at funded work, the existing security term) to −120 (none). A community with no posts filled sits at 150 − 120 + context, near Strained, instead of being pinned at 0 for decades.
- **Same at small size:** with 20 able adults the share rule equals the old 6 per idle adult.
- **Harsher on small, fully idle communities:** 12 idle of 12 now costs 120, not 72. The rule measures how much of the community lacks work, not how many people do.
- **Present from the start**, as Daniel decided on 2026-12-01: no grace and no tolerated share.

The hover and the domain view print the value itself (`kehillah_domain_view_values.txt`, the employment loc), so no text changed.

Rules modelled on the 917 save (shown Affluence after ceilings, deeds and cushions; funding held at 1):

| Rule | Average | Median | <150 | 150-400 | 400-700 | 700-950 | 950+ |
|---|---|---|---|---|---|---|---|
| Soak, actual (917.1.1) | 260 | | 23 | | | | |
| Old rule, modelled | 261 | 215 | 22 | 18 | 14 | 2 | 0 |
| Cap: min(6 × idle, 120) | 368 | 343 | 2 | 33 | 19 | 2 | 0 |
| Cap: min(6 × idle, 150) | 352 | 334 | 5 | 31 | 18 | 2 | 0 |
| Share × 90 | 397 | 382 | 2 | 29 | 23 | 2 | 0 |
| **Share × 120 (chosen)** | **382** | **360** | **2** | **31** | **21** | **2** | **0** |
| Share × 150 | 367 | 340 | 5 | 30 | 19 | 2 | 0 |

The share was chosen over a cap because it does not depend on court size and mirrors the security term. 120 leaves the median just under Healthy (400), as the pillar model intends for an untended community. Communities whose people are nearly all idle stay Strained: laamp_1845 and laamp_1890, about 96% idle with 6 posts each.

### 2b. No negative `add_gold` left in play code

| Site | Charge | Guard |
|---|---|---|
| `kehillah_employment_quarter_effect` (template and output; from PR #93) | upkeep, staff pay, relief | capped at cash (`kehillah_employment_available_cash_value`), wages scaled by funding |
| `kehillah_resident_support_settle_effect` (and its generator, `scripts/kehillah_resident_work.py`) | resident stipend | `gold >= kehillah_resident_support_due_value` |
| `kehillah_complete_sacrifice_intent_effect` | the offering | `gold >= minor_gold_value` |
| `kehillah_synod_effects.txt` | captives' ransom, synod levy | `gold >=` the same value |
| `kehillah_revival.0002` | the messianic pledge | option trigger `gold >= minor_gold_value` |
| `kehillah_visit.0002` a-c | the family's travel | option trigger `gold >= kehillah_visit_family_cost_value` |
| `kehillah_sermon.0022` b ("Send a gift, and wait.") | a gift to the lord | **new:** option trigger `gold >= minor_gold_value`. Option c stays open. |

Each is now `remove_short_term_gold` with a positive amount. Because the engine refused the old form, **every one of these was free until now**: those charges begin with this change. The sermon gift had no guard at all; with a working charge it could have put a player into debt.

Console probes in `events/kehillah_debug_events.txt` still use negative `add_gold` to empty a purse for test setup; they are left alone.

### 2c. Mutual aid and dead characters

The soak logged variable reads on dead characters at `kehillah_mutual_aid_effects.txt:615`. A character on the `kehillah_aid_needs` list can die between yearly sweeps, and a dead character holds no variables.

- Both quarterly scans of the list (the AI answer and the player reminder) now test `is_alive = yes` before any variable.
- `kehillah_aid_lapse_effect` tests life before the ransom refund check.
- `kehillah_aid_close_effect` always removes the list entry, and clears the need's variables only for the living. That work moved to a new `kehillah_aid_clear_need_variables_effect`.

## 3. Verification

- **Source tests:** `scripts/test_kehillah_economy_soak_fixes.py` (new) checks:
  - no negative `add_gold` in `common/` or `events/` outside debug files;
  - each converted one-off charge has a `gold >=` check in its own block;
  - the mutual-aid life guards.

  `test_kehillah_employment.py` adds a bounded-share test with an oracle (Lucca ≤ 120, monotonic, equal to the old rate at 20). The resident-work and revival tests now pin the positive charges.
- **All 22 suites,** on `origin/master` (6b34fcb7) and on this branch: the same 25 failures in 9 suites on both, so none comes from this change. One failure is `test_regeneration_is_idempotent_including_shared_hooks`, which hashes bytes and fails on any CRLF checkout.
- **Generator line endings:** running the suites rewrites about 30 generated files with LF line endings. The working-copy-only diff should be discarded, not committed.
- **xTiger:** 1,037 errors, 2,105 warnings, 37 untidy and 166 tips, identical to `origin/master`. No new findings and none gone.
- **Not run:** any live game.

## 4. Open findings

1. **Court bloat. Source unknown.**
   - What the bloat looks like: 90-96% of the surplus residents are lowborn and unmarried, of the leader's culture, and about 85% have `wants_to_leave_court = yes`.
   - How it arrived:
     - Lucca gained 149, one at a time, from 897 to 916.
     - laamp_1550 (`kehillah_founded_by_fallen_ruler`) gained 151 on 910.6.3; they are Kuzarite, rite 113.
     - laamp_1602 gained 80 on 904.6.12.
   - Ruled out:
     - vanilla guest arrival, which is capped at 12 by `MAX_COURTIERS_AND_GUESTS_PER_TIER`;
     - auto-staffing, which only takes existing courtiers;
     - the mod's generated litigants, which use `dynasty = generate`.

   The new rule stops bloat from zeroing Affluence, but the bloat remains a population and performance problem. It needs a trace of what moves characters into these courts.
2. **"Employee has already hired max amount" (`appoint_court_position`), 872 in 906-917. Not attributed.**
   - Every auto-staffed post has `max_available_positions = 1`, and the fill effect checks `employs_court_position` first.
   - The only archived occurrence is in a test script, `run/ktr_setup.txt`, where it fired on an already-filled slot.
   - The yeshiva appointments (`kehillah_yeshiva_effects.txt` lines 107 and 309) are a candidate, but that area is under other work, so nothing was changed speculatively.
   - Next step: capture the error's `Script location` line in a live run.
3. **Leaders now pay.** From the 917 purses, all 56 leaders could pay their bill for at least 2 quarters (laamp_2207: 3.5 gold against 1.77 a quarter), and 54 for 8 or more.
   - Their income was not measured, and a fresh 867 start has smaller purses. Watch `kehillah_employment_funding` in poor communities.
   - Below 1, funding lowers security and raises hardship together. The share rule bounds the combined loss at 180 (60 from security, 120 from hardship).
4. **Outside this change:** the soak's other items.
   - Stability runs past 1000.
   - Dead-character reads at `kehillah_study_torah_scheme.txt:128` (15,035) and `kehillah_writing_mastery_values.txt:269-271`.
   - The two Exilarch design calls.

## 5. Live recheck needed

Use the isolated profile (AGENTS.md). Load the 917 autosave or a fresh 867 start, and run at least one year.

1. `error.log` has no "add_gold with negative value" from mod files (the debug console probes excepted) and no variable reads on dead characters from `kehillah_mutual_aid_effects.txt`.
2. At the first quarterly pulse, the leader's gold falls by `kehillah_employment_last_due` + upkeep + relief, and the workers gain the wages, to the gold.
3. After a year, Affluence in the bloated communities rises towards the model figures in section 1. No community fully at funded work changes.
4. The hover's hardship line shows the share value, at most 120.
5. Record the `Script location` of any "Employee has already hired max amount".
