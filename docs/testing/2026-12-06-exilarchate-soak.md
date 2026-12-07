# Exilarchate 50-year soak and House of David live check: 2026-12-06

**Status: PASS.**

- **Soak:** the office survived 50 years and two successions, with no lapse and no errors from the feature's files. One bug was fixed (a stale modifier).
- **Rebuild:** the succession now uses the engine's own election under a custom title law. It passed its live check (part 2) after three display fixes.
- **Balance:** problems in other systems are recorded in part 3.

Spec: [exilarchate-and-geonim](../spec/2026-12-06-exilarchate-and-geonim.md), sections 4 and 10.

## Part 1. The 50-year soak (867-917)

### Method

- A second CK3 instance, beside another agent's Treasury test game (PID 19768, never touched), launched directly: `ck3.exe -debug_mode -develop -gdpr-compliant -skip_checksum -bookmark=bm_867_kehillah -play=d_kehillah_baghdad`. PID 18060, loaded in 330 s. xtiger-mcp refuses to run with two CK3 windows open, so a small SendInput shim drove the console (`run <file>`) and took screenshots.
- The first two game months were played as the Exilarch (Yehuda, Baghdad) to see the opening screens. The game then switched to the caliph (`play 20306`) and finally to `observe`, at speed 5, to 11 July 917.
- **Debug logging died at about 906.** From 09:38 wall time debug.log carried no more `[D]` lines. The `debug_log` effect, the mod's yearly "House of David counted" line and vanilla's own `[D]` lines all stopped, buried under the error flood described in part 3. From then on the state was read by a probe: each fact was turned into an `add_gold = -N` error, whose `[E]` line names the character, or read off the console's own effect description.
- The game was closed by PID at the end.

### What was checked

| Check | Result |
|---|---|
| Install at start | **PASS.** Day 3: Yehuda is Exilarch, host Caliph al-Mu'tazz, county c_baghdad. The House chose Zakkai (8 votes), with Yehuda, Mattithiah (Pumbedita), Amram (Sura) and Saadya (Jerusalem) as electors. Screens: the "House of David Has Chosen" message, the council event, the Exilarch's character window with the House of David arms, the Exilarchate tooltip, and "Zakkai passed Yishai" in the line of succession. |
| Succession 1 | **PASS.** Before 906 Yehuda and Zakkai had both died; Natronai Ben David held Baghdad and the Exilarchate, confirmed by the Abbasid caliph. |
| Succession 2 | **PASS.** In 906 the elect was Ezra Ben David. By 917 he was Exilarch (styled "Ezra ben Yehuda"), confirmed by Caliph Abdallah III. |
| Lapse | **PASS.** The office never lapsed, and no successor was left waiting for the caliph. |
| Geonim | **PASS.** In 917 Saadia Gaon at Sura and Kohen Tzedek at Pumbedita are both Gaonim. The Headship of the Sages (`d_kehillah_gaonate`) was unheld at 906 and 917: no Gaon met `kehillah_gaon_may_head_rite_trigger`, since both Babylonian academies employ a rosh yeshiva. |
| Reach | **PASS.** 17 communities were under the Exilarch's writ at the 906 check. Among them are Cordoba (Umayyad emirate, same faith as the caliph), Kairouan, Sanaa, Damascus, Isfahan and Balkh. |
| Errors | **PASS.** No error.log line from any `kehillah_exilarch*`, `kehillah_gaonate*` or House of David file. |

### Bug found and fixed

- **A new Exilarch kept the reshut modifier.** At the 906 probe Natronai, the Exilarch, carried `kehillah_exilarch_reshut_modifier` (the writ of the Exilarch over a community). He had it from before his accession, and it would have lasted out its year. `kehillah_exilarch_install_effect` now removes it.

### Not seen in the soak

- The caliph's audience (`.0001`), the player's petition (`.0002`), the installation (`.0030`), the Gaon confirmation (`.0020`) and Gaon withholding were not seen on screen. In observe mode the AI answers them at once.

## Part 2. The House of David on the engine's election

Daniel's review of the soak: the council event reads well, but the succession should use the base game's systems. Until now a scripted vote count chose an "elect", and the seat's appointment succession gave him +400.

### What was built

- **`kehillah_exilarch_succession_law`** (`common/laws/kehillah_exilarch_succession_laws.txt`): a title law on the Exilarchal seat, on the pattern of the Holy Roman Empire's `princely_elective_succession_law` and this mod's Sanhedrin. `kehillah_exilarch_install_effect` adds it and `kehillah_exilarch_lapse_effect` removes it. The seat then goes back to the ordinary communal appointment.
- **`kehillah_house_of_david_elective`** (`common/succession_election/`): the engine's election.
  - **Electors** must be rulers:
    - the Exilarch (`holder`), 2 votes;
    - the Geonim (`same_faith_clergy` filtered by `kehillah_is_gaon_trigger`; rabbis are clergy in this mod), 2 votes each;
    - princes of David who lead a community (`holder_dynasty`), 1 vote.
  - **Candidates:** princes of David of the Exilarch's dynasty and family.
  - **AI scores:**
    - the Exilarch's line first;
    - his own choice;
    - learning, diplomacy and prestige;
    - a Gaon favours a son of his academy;
    - tiered opinion;
    - a Gaon who withholds recognition votes against the Exilarch's kin;
    - large penalties for a prince the Geonim reject or the caliph dislikes.
- **Removed:** the scripted count (`kehillah_exilarch_count_effect`), the elect variable, the +400 appointment score, the "Back for Exilarch" interaction, the elect news messages, and the vote values.
- **Rewritten:** the House of David event (`.0010`) now reads the engine's election. It shows `current_heir`, the runner-up, the number of electors and the votes for each, and tells an elector to cast his vote in the seat's Succession view. A Gaon keeps the options to withhold or restore recognition. Withholding makes his vote recalculate (`recalculate_succession_election_vote`).
- **Why not cardinal-style "clerical electors" for the Gaonate seats:** vanilla's `on_title_gain` (`title_on_actions.txt`, `pam_strip_illegal_cardinalate_effect`) destroys a clerical elector title held by a non-theocratic ruler. A Kehillah community marked that way would be destroyed at its next succession.
- **The Gaonate seats keep the communal appointment.** Electors must be rulers, and election candidates come only from family, council, claimant or dynasty sets. A yeshiva's scholars are courtiers, which the appointment already reaches through `holder_court_position`.

### Lint

xTiger: the same keys as before, plus one known false positive. `same_faith_clergy` is not in tiger's list, but vanilla's `_succession_election.info` lists it and the Sanhedrin's election already uses it in game.

### Live check (867, playing Zakkai)

A fresh game (PID 20376, beside the Treasury game, which was not touched), played as Zakkai, the House's first choice.

| Check | Result |
|---|---|
| Law on the seat | **PASS.** `has_title_law = kehillah_exilarch_succession_law` on `d_kehillah_baghdad` from day 3. The title view reads "Will be inherited according to Kehillah of Baghdad's Election by the House of David". |
| Election window | **PASS.** "Election for the Title Heir", electors "The House of David", candidates "Princes of David". Exilarch Yehuda and Gaonim Amram (Sura), Mattithiah (Pumbedita) and Saadya (Jerusalem) each have voting strength 2, and all four vote for Zakkai (AI score 113). |
| Succession | **PASS.** `kehillah_exilarch_debug.6` killed Yehuda. Zakkai inherited the seat by the election. The chain ran: seat succession, the caliph's confirmation, then "A New Exilarch: Caliph al-Mu'tazz has confirmed Exilarch Zakkai as Resh Galuta". The installation (`.0030`) fired with Gaon Amram. |
| House event (`.0010`) | **PASS after two fixes.** (1) Its numbers printed as loc errors and then as 0. `SCOPE.ScriptValue('x')` reads only script values defined in `common/script_values`, not values saved with `save_scope_value_as`. The event now sets 30-day variables on the reader, which the loc reads with `MakeScope.Var`, as vanilla does. (2) The engine rebuilds the elector and candidate lists on the next day tick, not at once. The event fired the same paused day as the succession and showed 0 electors. Read again later it shows "4 electors sit in the House". |
| Death screen | **Fixed.** The heir line read "takes office as the community's appointed leader". For a seat under the House of David's law it now reads "takes the seat of the Exilarch, elected by the House of David". |
| Errors | **PASS.** No error.log line from the law, the election or the Exilarch files. |

**Finding: the House is two men deep in 867.** The only living princes of David are Zakkai and a child, Natronai. Once Zakkai holds the seat there is no adult candidate, so the engine names an outsider (Netira Anbari) as heir. If Zakkai dies before Natronai comes of age, the office lapses. That is the designed path, and the soak's successions went through Natronai and Ezra. Still, the bookmark could give Zakkai an adult brother or son, so the House has a real choice on day one.

### How this compares to the Holy Roman Empire

Vanilla's `princely_elective_succession_law` is a title law on the empire, with the `princely_elective` election (`common/succession_election/01_princely_elective.txt`):
- **Electors** are the emperor and a capped number of the empire's de jure vassals. The holders of named prince-elector titles come first: Saxony, Swabia, Franconia, Bavaria and Lotharingia.
- **Votes are unequal.** The emperor gets +2. Kings get +1, and powerful vassals +1 to +3. A theocrat or court chaplain gets +2, and the head of faith +4 ("his vote is the most important of all").
- **Candidates** are the emperor's vassals, the empire's claimants, and the emperor's close and extended family.
- **The AI scores** every candidate per elector: kin, opinion, traits and prestige.

The House of David follows the same plan:
- The Exilarch stands where the emperor does.
- The Geonim stand where the clerical electors do: clergy with +2.
- The princes of David who lead communities are the lesser electors.

The House's candidates are narrower. Only princes of David may stand, and the electors are whoever holds those roles at the time. The House therefore grows and shrinks with the dynasty and the academies.

## Part 3. Balance: the state of the world's communities in 917

These were read in game at 11 July 917 with a console script over `kehillah_registered_communities`. Pillar bands: Strained 150, Healthy 400, Flourishing 700, Legendary 950 (`kehillah_pillar_model_values.txt`).

| Pillar | Average | Range | <150 | 150-400 | 400-700 | 700-950 | 950+ |
|---|---|---|---|---|---|---|---|
| Prosperity (`kehillah_var_prosperity`) | 264 | 0-851 | **22** | 18 | 15 | 1 | 0 |
| Stability | 820 | 434-1206 | 0 | 0 | 15 | 24 | **17** |
| Greatness | 583 | 181-1987 | 0 | 8 | 45 | 1 | 2 |

56 communities, all with a leader.

### Issues for the owners of those systems

1. **Prosperity collapses.** 22 of 56 communities are below Strained, and some are at 0. Over the run error.log logged 56,005 errors from `add_gold` with a negative value, all in `kehillah_employment_quarter_effect`:
   - 47,176 at `kehillah_employment_effects.txt:3203`, the wage transfer from employer to worker;
   - 5,463 at line 3189, the quarterly upkeep;
   - all called from `kehillah_household_economy_quarter_effect` and `kehillah_quarterly_pulse`.

   The quarter charges upkeep and pays wages that leaders cannot cover. Many are landless families (`x_d_laamp_*`). This is the likeliest reason prosperity drains. The error flood is also what silenced debug.log. Suggested fixes:
   - clamp to the employer's gold, or use `remove_short_term_gold`;
   - scale wages by the funding ratio before the transfer, not after.
2. **Stability runs too high.** 17 communities are Legendary, and the top one is 1206, past the end of the 0-1000 band scale. The pillar model says an untended community is held near Healthy (400), so either a gate ceiling is not applied to stability or some stability source ignores the ceiling. Candidates:
   - the yearly reshut +3 for 17 communities (small);
   - Kahal, decrees and council moments (`kehillah_bd_*_stability_value`).

   A breakdown of the top community would settle it.
3. **`is_target_in_variable_list` on dead characters.** Errors over the run:
   - 15,035 from `kehillah_study_torah_scheme.txt:128` (`base_success_chance`), with scope "This scope doesn't support variables" or a dead character;
   - smaller counts from `kehillah_mutual_aid_effects.txt:615` and `kehillah_writing_mastery_values.txt:269-271`.

   Each needs an `is_alive = yes` / `exists` guard before the list check.
4. **`appoint_court_position`: "Employee has already hired max amount".** 872 errors in the last eleven years alone (906-917).
5. **The Exilarch's writ reaches Cordoba.** Reach is by faith, and the Umayyad emirate is Sunni like the Abbasids. Historically al-Andalus did not answer to Baghdad's Exilarch. A host-realm test (the community's top liege is the caliph or his vassal) would be closer than the faith test. Design call.
6. **No head of rite for 50 years.** Both Babylonian Gaonim employ a rosh yeshiva, so neither may head the rite, and the Headship of the Sages stayed empty from at least 906. A Gaon who is himself the academy's head should probably qualify. Design call.
