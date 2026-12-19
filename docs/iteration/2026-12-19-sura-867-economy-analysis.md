# Why the 867 Sura start runs poor and unstable

**Status:** analysis, 2026-12-19, from reading script during the Shabbat playtest run; nothing here was run in the game and sizes are estimates from the formulas. Two plain fixes from it were built (the Rosh Yeshiva under a Gaon, the House of David law's display); the starting buildings and the Exilarch's dues are proposals for Daniel. Companion to `2026-12-19-long-game-analysis.md`; the measurements are pass 13 in `docs/testing/2026-12-18-shabbat-opus-playtest-log.md`.


**Status:** READ-ONLY SOURCE ANALYSIS, 2026-12-19. No mod file was changed. "Traced" = read in the
script at the cited line. "Inferred" = deduced from formulas plus the playtest numbers, not read from
a save. Paths are relative to the mod root unless they start with `vanilla/` (= the game folder).

# Sura 867: why the chest drains, the purse shows +0.0, and Stability sits under its baseline

## 0. The main finding (traced, then checked against the numbers)

**The 867 bookmark gives no starting buildings beyond the Quarter's defaults.** The eminence table
only covers 1066-1100 and 1150-1250 (`common/scripted_effects/kehillah_start_eminence_effects.txt:8,76-221`,
"867 is untouched"; also `docs/implementation/2026-11-14-lost-communities-and-start-eminence.md:93`).
So Sura's Quarter at start is:

- the domicile type's `initial_buildings`: Beit Midrash I, Kahal House (countinghouse) I, Hekdesh I,
  wall site (`common/domiciles/types/kehillah_domicile_types.txt:33-38`), plus the main slot's
  auto-built **Synagogue I** (same file, comment at :30-31);
- Beit Midrash II-III from `kehillah_establish_yeshiva_effect` (`kehillah_yeshiva_effects.txt:45-58`)
  and IV-V from `kehillah_seed_metivta_tier_effect` (`kehillah_yeshiva_effects.txt:130-155`), both
  called by the 867 Sura branch (`common/on_action/kehillah_on_actions.txt:247-257`).

Nothing else: no Synagogue II+, no Kahal House II, no trades, market, slaughterhouse or workshops.
Worms 1066 and Fustat 1178 are eminence 4 (`kehillah_start_eminence_effects.txt:83-93,152-164`) and
get Synagogue IV, Kahal House III, market, bankers, goldsmiths, dyers etc. (`:240-290`).
This one gap drives most of what the playtest saw (sections 1, 3, 4).

## 1. Stability: a soft ceiling, not drift (traced; numbers match exactly)

Model (`common/scripted_effects/kehillah_pillar_model_effects.txt:36-165`,
`common/script_values/kehillah_pillar_model_values.txt`):
- shown = soft_ceiling(baseline + deeds + cushion) (`pillar_model_effects.txt:137-161`).
- Deeds fade 5%/quarter, cushion (baseline falls only) 15%/quarter (`pillar_model_values.txt:49-58`).
- Above the ceiling, points count at 25% (`pillar_model_values.txt:70`, applied at `effects.txt:147-157`).
- **Stability's ceiling is the Synagogue tier: Synagogue I = 400** (`pillar_model_values.txt:78-82,89-107`).

Check against the playtest (400 + (raw - 400) x 0.25):

| Date | Baseline | Formula at raw = baseline | Seen | Implied deeds+cushion |
|---|---|---|---|---|
| 1 Jan 867 | 526 | 431.5 | 431 | 0 |
| 1 Mar 868 | 614 | 453.5 | 453 | 0 |
| 7 Jan 869 | 624 | 456 | 462 | ~+24 (e.g. Exilarch reshut +3/yr, other deeds) |
| 7 Feb 870 | 530 | 432.5 | 456 | ~+94 (cushion from the 624 -> 530 fall) |
| 16 Jan 871 | 581 | 445 | 462 | ~+67 (cushion still releasing) |

So the value is not "below its baseline and failing to converge": it is pinned at the Synagogue I
ceiling, and every swing of the baseline moves it by only a quarter. A 100-point baseline change
moves the shown value 25 points, which is why 431-462 looks frozen while the baseline swings 526-624.

Ruled out, with reasons:
- **Wrong title.** Tick and settle both write `primary_title` (`pillar_model_effects.txt:40,127`).
  Baselines and ceilings are character/domicile scope, so they would be the same on either title;
  the numbers alone cannot tell which title holds the pools. But at game start
  `kehillah_gaonate_on_gain_effect` (`kehillah_on_actions.txt:68`, defined
  `kehillah_gaonate_effects.txt:219-227`) sets primary to a title passing `is_kehillah_title_trigger`,
  which lists `d_kehillah_sura` and not the Gaonate (`kehillah_scripted_triggers.txt:58-89`), and it
  runs before the Sura setup at `:247`. `kehillah_gaonate_grant_effect` also re-sets the old primary
  (`kehillah_gaonate_effects.txt:51,63`). Inferred: pools are on `d_kehillah_sura`. A one-line
  probe confirms it (section 7).
- **Bet Din backlog, crisis, charter.** These lower the *baseline*; they cannot open a gap between
  baseline and shown value. The gap is all ceiling.
- **Synagogue II is reachable:** gated on Stability at Strained (150) (`kehillah_domicile_buildings.txt:265-296`),
  25 gold + 10 piety (`kehillah_script_values.txt:29,34`). Built, the ceiling becomes 550 and Sura's
  shown Stability would rise to roughly its baseline (530-624 -> ~545-570). Synagogue III (Healthy,
  50 gold) gives 700 and frees it fully.

Every 867 community has the same cap; it is not Sura-specific. Worms/Fustat start at Synagogue IV
(ceiling 950), which is why they track their baseline and reach 900+.

## 2. Affluence baseline ~330-380 (traced terms, inferred sizes)

`kehillah_prosperity_baseline_value` = `kehillah_employment_baseline_value` when employment is on
(`kehillah_script_values.txt:352-356`), which is (`kehillah_employment_values.txt:16244-16246`):

1. **Floor 250** (`kehillah_script_values.txt:321`).
2. **Staffed posts' Affluence** (`kehillah_employment_values.txt:14063ff`). Communal offices give a
   small fixed amount x job quality 0.5-1.25 (`:8607-8627`): Shammash 10, Neeman 10, Rosh Yeshiva 4,
   Resh Kallah / Resh Sidra / proctor / responsa clerk 6, Hekdesh keeper 3 (`:9313,13575,9227,13403,13489,9585`).
   **Trades give 100 x their monthly gold, capped at 60 each** (`:494-498` and the same pattern per trade).
   Sura has only communal offices and no trade buildings: inferred ~10 posts x ~6 x ~0.9 = **~50-65**.
   Worms has several trades at up to 60 each.
3. **Security** = 60 x occupied/workers x funding (`:16216-16221`): inferred ~40-50.
4. **Hardship** = 120 x (unemployed + unfunded)/workers (`:16227-16236`). Sura starts with seven
   historical rabbis (the future Geonim) at Amram's court (`history/characters/kehillah_sefer_haqabbalah_figures.txt:34-39`,
   `kehillah_gaonate_history.txt:11`, all `employer = 9000736`); they count as workers
   (`kehillah_business_triggers.txt:5-13`) and need posts or yeshiva enrolment to avoid it. Inferred **-15 to -45**.
5. **Context** (-100..100, `:16237-16245`): charter lending 0/20/45, construction -10..15, market access
   0..40 (`kehillah_breakdown_values.txt:530-571,645-659`); **war -25** if the host's top liege is at
   war (`kehillah_pressure_values.txt:174-192`, x host protection); servants' decree -60, purse < 0 -60
   (`:122-152`). Inferred: the 379 -> 327 fall in 869-871 fits the caliph being at war (Zanj revolt,
   869+) or fewer funded posts; a live breakdown tooltip settles it.

Sum ~250 + 55 + 45 - 30 + 0 ~= 320-380, as seen. The Kahal House I ceiling is 700
(`pillar_model_values.txt:138-152`), so Affluence is not capped; it is simply low because there is
no trade. (`kehillah_prosperity_ceiling_value` defaults to 400 with no Kahal House, but Kahal House I
is an initial building.)

## 3. The chest (traced flows, inferred sizes)

### Inflow: native income only
- Government: `monthly_treasury_from_non_vassals = 0.95` (`common/governments/kehillah_government.txt:163-165`).
  95% of native income goes to the Treasury, 5% stays in the leader's purse
  (`kehillah_treasury_values.txt:2-3`; spec `docs/spec/2026-12-05-community-treasury-and-leadership-salary.md:5`).
- Native income is staffed-post work only (`docs/implementation/2026-12-04-staffed-quarter-income.md:5-9`),
  summed in `kehillah_employment_gold_value` (`kehillah_employment_values.txt:14220ff`).
  Sura's posts: Shammash 0.06+0.20 (Synagogue I) (`:15655-15662`), Neeman 0.06+0.30 (Kahal House I)
  (`:15732-15737`), each yeshiva post 0.02 (`:15714-15731,16070-16096`), Hekdesh posts 0 (`:15762,15913,16118`),
  all x quality 0.5-1.25. Inferred gross **~0.4-0.8 gold/month**, i.e. Treasury **~5-9/year**.
- Quarterly settlement never adds income ("Income has already accrued natively", `kehillah_employment_effects.txt:9262-9263`).

### Regular outflows
| Flow | Where | Rate | Sura, inferred per year |
|---|---|---|---|
| Host tribute | `kehillah_tribute_effects.txt:9-28`, `kehillah_tribute_values.txt:12,32-73,86-125` | 20% of native Treasury income, quarterly, capped at the chest | ~1-2 |
| Basic needs | `kehillah_employment_effects.txt:9269-9270`; `values.txt:3,16200-16202,16248` | 0.004/adult/month | ~0.7-0.8 (15-17 adults) |
| Officials' wages | `effects.txt:9273-9286`; `values.txt:2,16198,16250` | 0.015/salaried official/month, paid to them in gold | ~1.6-1.8 (9-10 posts) |
| Relief net of ma'aser | `effects.txt:9294-9297`; `values.txt:4,16205-16215` | 0.012/idle adult/month minus 30% of gross | ~0 |
| Institutional upkeep | `kehillah_treasury_values.txt:13-18` | Kollel 0.2/mo, Recruiting 0.3/mo | 0 unless built/active |
| **Exilarch dues** | `kehillah_exilarch_effects.txt:582-612`; `kehillah_exilarch_values.txt:113-150` | yearly: 5% of a year's income **+ a flat 1/2/4/6/8 by Greatness band**, rounded, capped at the chest | **~6-8** (Flourishing 6 in 867, Legendary 8 from 868) |
| Officer native salaries | `common/court_positions/types/kehillah_officers.txt:175-180,327-332` | Treasurer 0.4, Shtadlan 0.5/mo | 0: both positions are retired (`is_shown/valid_position = always no`, `:153-156`, `:305-308` region) |

Sura's dues apply because the 867 world has an Exilarch (`history/titles/kehillah_historical_office_titles.txt`,
`866.12.31` note: "867 installs Yehuda") and Sura's host is of the Exilarch's host's faith
(`kehillah_exilarch_triggers.txt:219-232`). **Worms pays none** (Christian host).

**Estimated regular net for Sura: inflow ~5-9, outflow ~10-12.5, net about -2 to -5 a year.**
That matches 867-869 (-4, then -6). It does not explain 869-871 (-43, then -34).

### The 869-871 drops (inferred; needs the ledger)
Candidates that are one-off but chest-paid:
- **A Kallah**: costs `2 x medium_gold_value` from the chest (`kehillah_kallah_values.txt:46-50`,
  `common/activities/activity_types/kehillah_kallah.txt:90-96`); vanilla's minimum is 20
  (`vanilla/common/script_values/00_basic_values.txt:82`), so **at least 40**, offset by donations
  (`events/kehillah_kallah_events.txt:69,279`). A Gaon hosting one a year fits -43 / -34 closely.
- Gaon's petition for confirmation, 50 (`kehillah_exilarch_values.txt:161`, `kehillah_exilarch_interactions.txt:193,220`).
- Building purchases, crisis measures, sofer commissions, mutual aid (all chest-paid; see the
  `kehillah_spend_communal_funds_effect` callers).
`kehillah_treasury_debug.1` and the Kallah history settle it.

### Why Sura and not Worms
1. Income: Worms has trades, market, bankers, slaughterhouse (eminence 4); Sura has two real earners.
2. Exilarch dues: a flat 6-8 a year is more than Sura's whole yearly income; Worms pays nothing.
3. Tribute is the same rate (20%) and is proportional, so it is not the cause.
4. Number of posts barely matters: wages are 0.18/post/year.

## 4. Purse +0.0 (traced; Worms comparison inferred)

The leader's only regular income is the native 5% share (`kehillah_government.txt:164-165`,
`kehillah_leader_salary_monthly_value` at `kehillah_treasury_values.txt:4`). Rulers are not workers
(`is_ruler = no`, `kehillah_business_triggers.txt:9`), so he earns no post income, and no salary
budget is enabled (spec: "The governor budget machinery is not enabled"). 5% of ~0.4-0.8 is
0.02-0.04, which the top bar rounds to **+0.0**. Worms at 2-3 gold/month of native income gives
0.10-0.15, the "+0.1" earlier passes saw. Same rule, smaller base. Sura's purse growth (25 -> 52)
came from events, not income.

## 5. Other half-wired things in the Sura / Gaonate setup

1. **The auto-staffer appoints a Rosh Yeshiva under a rabbi-Gaon (traced).**
   `kehillah_employment_fill_vacancy_effect` fills `rosh_yeshiva_kehillah_position` whenever Beit
   Midrash III+ exists (`kehillah_employment_effects.txt:9180-9182`; trigger `kehillah_employment_triggers.txt:801-803`).
   The seeding deliberately avoids it for a leader who can head his own yeshiva
   (`kehillah_yeshiva_effects.txt:292-296`), but the auto-staffer has no such check.
   Consequences: `kehillah_gaon_may_head_rite_trigger` requires `NOT = { employs_court_position = rosh_yeshiva_kehillah_position }`
   (`kehillah_exilarch_triggers.txt:239-248`), so Amram stops qualifying as senior Gaon. In
   `kehillah_senior_gaon_yearly_effect` an unqualified holder keeps the title forever, because the
   transfer branch requires the holder to qualify (`kehillah_exilarch_effects.txt:1030-1053`). Pumbedita
   (also BM V) is probably in the same state, so nobody qualifies. The yeshiva events also pick the
   appointed Rosh as the teacher (`kehillah_yeshiva_effects.txt:20`, `kehillah_study_guidance_effects.txt:70`).
   The file is generated by `scripts/kehillah_employment.py`.
2. **"Election by the House of David" on the Gaonate (inferred).** The Gaonate's history sets no
   succession law (`history/titles/kehillah_gaonate_title_history.txt:5-12`). The only title law is
   `kehillah_exilarch_succession_law` with `should_show_for_title = { always = yes }`
   (`common/laws/kehillah_exilarch_succession_laws.txt:19-34`). Its `can_title_have` is the Exilarch
   seat only, so the Gaonate probably just *shows* the law rather than having it. Harmless in merit
   mode (`destroy_on_succession = yes`, `kehillah_sanhedrin_landed_titles.txt:66-82`), misleading in
   the UI. A `has_title_law` probe settles it.
3. **`d_kehillah_sura_academy` has a `867.1.2` holder entry** (`history/titles/kehillah_historical_gaonate_history.txt`,
   after `866.12.31 = { holder = 0 }`). Title history after the start date is not applied, so this is
   inert at the 867.1.1 start, but it contradicts the file header ("vacant at the playable bookmark").
4. **Exilarch dues ignore ability to pay.** A flat 8 for Legendary Greatness against ~7/year of
   income (`kehillah_exilarch_values.txt:122-150`). It is capped only at the chest, so the chest
   drains to zero over time.
5. **The 867 start gives no Synagogue tier to the three great academies** (Sura, Pumbedita, Baghdad),
   while giving them Beit Midrash V. Greatness is uncapped (ceiling open) while Stability is capped at
   400. That is why Greatness runs 1000+ and Stability stays at ~450.

## 6. Recommended minimal fixes, by confidence

1. **(High) Seed a Synagogue tier at 867 starts.** In `kehillah_start_eminence_effects.txt:76`, add a
   `current_date < 900.1.1` branch: Sura, Pumbedita and Baghdad at 3 or 4, others at 2. Smaller
   option: add Synagogue II-III to the Sura (and Pumbedita) 867 on_action branch via
   `kehillah_eminence_add_building_effect` (`kehillah_on_actions.txt:249-255`).
   Effect: the Stability ceiling becomes 700 and the shown value settles at the baseline (~530-620).
   Tier 3 also brings Kahal House II, dyers, slaughterhouse and workshops: Affluence +60-150 and
   several gold/month more income, which ends the deficit. This reverses the recorded "867 untouched"
   decision, so record it in a doc.
2. **(High) Don't auto-appoint a Rosh Yeshiva under a leader who can head the yeshiva.** In the
   generator (`scripts/kehillah_employment.py`), add `kehillah_can_head_own_yeshiva_trigger = no` to the
   limit emitted at `kehillah_employment_effects.txt:9180`. Effect: Amram stays qualified as senior
   Gaon, and the "separate Rosh Yeshiva under the Gaon" disappears. Existing saves keep the appointee
   until dismissed.
3. **(Medium) Scale the Exilarch's flat dues to income.** At `kehillah_exilarch_values.txt:122-150`,
   cap the flat part at, say, 50% of `kehillah_communal_native_income_value x 12`, or halve the band
   sums. Effect: Sura's regular net goes from about -3/yr to about break-even. Design call: Daniel's.
4. **(Medium-low) Hide the House of David law except on the seat.** At
   `kehillah_exilarch_succession_laws.txt:26-28`, use `should_show_for_title = { kehillah_is_exilarch_seat_trigger = yes }`.
5. **(Low, design) Purse visibility.** +0.0 is correct for 5% of a small income. If a visible
   stipend is wanted, raise `kehillah_leader_salary_share` / lower `monthly_treasury_from_non_vassals`
   together (`kehillah_treasury_values.txt:2-3`, `kehillah_government.txt:165`; they must stay in step).
6. **(Low) Tidy** the `867.1.2` line in `kehillah_historical_gaonate_history.txt`.

## 7. Only a live test can settle

- That `primary_title` is `d_kehillah_sura` for Amram, and the pools (`kehillah_deeds_stability`,
  `kehillah_cushion_stability`) sit on that title. Probe: `debug_log` of `primary_title` and
  `var:kehillah_cushion_stability`.
- Sura's real native Treasury income per month, and the quarterly ledger vars on the title
  (`kehillah_employment_last_upkeep/pay/giving`) via `kehillah_treasury_debug.1`.
- What took 43 and 34 gold in 869-871: a Kallah, the Gaon's petition, building, or crisis.
- The Exilarch dues actually charged each January (`var:kehillah_exilarch_dues_total` on the Exilarch).
- Whether a Rosh Yeshiva holds the post at Sura and Pumbedita, and who holds `d_kehillah_gaonate`
  after the first yearly senior-Gaon check.
- Whether `d_kehillah_gaonate` really has `kehillah_exilarch_succession_law` (`has_title_law`), or
  the UI only lists it.
- Which Stability and Affluence terms moved in 869-870 (war -40/-25? Bet Din backlog?), from the
  breakdown tooltips.
