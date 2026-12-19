# Charter petition, kept terms and succession notices

**Status: FIRST PASS RUN LIVE 2026-12-18 (commit ccdf869a, 0 errors); the second pass below is source only.** Fixes for items
60 and 62 (and 22, 29) of [the 2026-12-18 playtest log](../testing/2026-12-18-shabbat-opus-playtest-log.md).
Corrects [v15-host-charter.md](../spec/v15-host-charter.md) §3 and
[v16](../spec/v16-jewish-settlement-policy-and-charters.md) §"Inheritance" on one point: vanilla's
`tributary_heir_succession` does **not** carry a Kehillah's charter to the next leader. Adds
acceptance factors that [v15](../spec/v15-host-charter.md) §1 left to vanilla.

## What was wrong

1. **The charter cache followed the contract only once a quarter.** CK3 has no on_action for a
   subject-contract change, so an accepted Petition to Revise reached
   `kehillah_charter_cache_*` at the next `kehillah_quarterly_pulse`. The Laws panel, the pillars
   and the news all read the cache.
2. **Every succession re-sealed the realm policy's defaults.** The engine ends the tributary
   contract when the community's leader changes (the "Tributary Invalidated" toast; the group
   already sets `tributary_heir_succession = yes`, and the engine applies it only "if they can be,
   e.g. they are independent", which an appointed successor is not at that moment).
   `kehillah_on_title_gain` then calls `kehillah_maintain_host_charter_effect`, which finds no
   contract and starts a fresh one, and `kehillah_apply_fresh_charter_policy_effect` writes the
   policy defaults. Any term won by petition, favour or crisis was lost.
3. **"A Charter Revised" gave a reason that did not match the change.** The reason is recorded by
   the script that meant to change one term; the news reports everything that differs since the
   last read.
4. **Other communities' revisions were realm news on every changed read.** One policy change
   re-applies the defaults to every charter in the realm, and each community's own quarterly read
   then reported it to every player in the realm.

## What changed

- **Kept terms.** Each read of a live contract copies the cache to `kehillah_charter_kept_*` on the
  title, with `kehillah_charter_kept_realm` (the suzerain's primary title). When
  `kehillah_start_fresh_host_charter_effect` seals a charter for a host whose primary title is that
  realm, it sets `kehillah_charter_carry_terms`; the day-one writer then writes the kept terms
  (tribute included) and not the policy defaults. The basic charter (hosts neither Christian nor
  Muslim) does the same through `kehillah_charter_revision.0002`. A different realm gets a fresh
  offer as before. A realm policy change still re-applies defaults to existing charters (V34).
  **Assumption:** a new leader keeps the old terms exactly; the Shtadlan's sealing bonus in
  `kehillah_charter_rungs_effect` applies only to a truly fresh charter.
- **Petition re-read.** `common/character_interactions/kehillah_charter_petition_interactions.txt`
  overrides vanilla's `subject_modify_tributary_contract_interaction` (verbatim but for two marked
  blocks). `on_accept` queues `kehillah_charter_revision.0001` for the next day, which re-reads the
  contract. The host's side (`suzerain_modify_tributary_contract_interaction`) is not overridden.
- **Acceptance factors** (same override, Kehillah petitioners only): the lord's outlook band
  (Protective +20, Well-disposed +10, Cold -10, Hostile -20), the Shtadlan's Diplomacy (2 for each
  point above 8, -10 to +20), and +10 while he performs Petition the Host. Numbers are in
  `kehillah_charter_revision_values.txt`. **Assumption:** these are first values, not tuned.
- **News.** The notice's styling and reason follow `kehillah_charter_terms_net_change_value`.
  A worse charter under a protection reason reads "The danger has passed, but the lord's protection
  now comes on harder terms." Other players in the realm hear of a community's revision only when
  the lord forced or granted it, at most once in three years for each community. A community's own
  player still hears of every change, except his own accepted petition and the re-sealing for a
  new leader.
- **Succession wording.** "Tributary Invalidated" and "No Player Heir!" are replaced through
  conditional custom locs that return vanilla's text for everyone else.
- **Confidence toast.** `kehillah_on_title_gain` has always added 50 Stability for a new leader.
  `kehillah_succession_notice.0001` now tells the player ("Stability: Major bonus").

## Not changed here, with the patch

- **Death text "rarely leaving his castle".** `KehillahSuccessionText` and
  `KehillahSuccessionHeirMotion` (`common/customizable_localization/kehillah_death_screen_custom_loc.txt`)
  test `has_character_flag = kehillah_leader_flag` on the dead leader. The live result says an
  ordinary flag is not read on the dead. Change each of the three triggers to
  `OR = { has_character_flag = kehillah_leader_flag has_dead_character_flag = kehillah_leader_flag }`;
  `kehillah_flag_dead_past_leaders_effect` already writes the dead flag at the title change.
- **"Preferred by these Vassal Stances".** `gui/window_my_realm.gui` lines 5537 and 5552: add
  `Not( GetPlayer.GetGovernment.HasGovernmentFlag( 'government_is_kehillah' ) )` to both `visible`
  conditions.

## Second pass, 2026-12-18 (after the live run of ccdf869a)

- **Acceptance lines show their value** (`: $VALUE|=+0$` in the loc, as vanilla's do).
- **The petition is paid from the chest** for a Kehillah (`treasury_or_gold`, `pay_treasury_or_gold`
  in the override).
- **No petition while a charter is being sealed.** `kehillah_start_fresh_host_charter_effect` sets
  `kehillah_charter_sealing` for three days; the interaction is invalid meanwhile, and the Laws
  button's tooltip gives the reason. Until the terms are written the contract holds the engine's
  default (worst) levels, which is what the contract window showed on day one.
- **Succession tab.** `MY_REALM_WINDOW_NO_HEIR_FLAVOR` ("You have no heir. The game will end...")
  is hidden for a Kehillah player; two new lines name the title's heir or say none is named.
- **Death screen warning** shortened to "No successor yet".
- **Renewal letter** "why" lines shortened to the fresh letter's length. The cause of the missing
  Tribute line is not established; see the session report.
- **Stability baseline at succession (-130), by arithmetic, not a live breakdown:** the Shtadlan
  seat empty (`kehillah_bd_shtadlan_in_post_value`, 90 to 0) and the host's opinion of the new
  leader (`kehillah_bd_host_attitude_value`, +10 band to -30 band). Both are terms working as
  written.

## Third pass, 2026-12-19 (after the live run of ff284ff5; source only)

- **Charter letter.** The closing sentence and the outlook footer were separate desc parts after
  the terms and were never renamed or gated; live, the body showed about eleven lines and no more,
  so they were never seen. The sanction now ends the opening paragraph, before the terms; the
  footer is one line (the outlook); the advice on revising is the option's tooltip.
  **Assumption:** the letter body does not scroll in practice. Not established from source.
- **Succession tab.** For a Kehillah player the empty "Player Heir" header and the "Titles lost
  on succession" block are hidden.
- **Domain tab host line.** It reads `kehillah_host_ref` on the leader, written only by the
  quarterly `kehillah_host_outlook_watch_effect`. `kehillah_succession_set_host_ref_effect` now
  writes it at the title gain and again a day later.

## Fourth pass, 2026-12-19 (playtest pass 12, Fustat 1178; source only)

- **Jizya.** Under a Muslim host the tribute term is a contract of its own, `kehillah_charter_jizya`
  (in `kehillah_host_charter_tribute_contracts.txt`), listed in the Muslim charter group in place
  of `kehillah_charter_tribute`. Its rungs carry the tribute's flags, so the cache and the rate
  read both alike. Its first rung, Jizya Waived, is never valid (reason in the tooltip), so
  neither the player nor the AI can petition the jizya away. A kept "none" is written back as
  Customary. **Saves:** a charter sealed under the old Muslim group has no jizya row until it is
  re-sealed; not tested.
- **Names.** The Laws tab, the letter, the Domain income row and its tooltip read Jizya under a
  Muslim host (`KehillahCharterLabelTribute`, `KehillahCharterNoticeTribute`).
- **"A Charter Revised"** names the host by title and name, and its term labels match the Laws tab.

## Fifth pass, 2026-12-19 (playtest pass 13; source only)

- **Tribute in the news.** The tribute (jizya) rung is part of `kehillah_charter_terms_signature_value`
  and of the net-change value, and "A Charter Revised" has a line for it
  (`KehillahCharterChangeTribute`). The community's own accepted petition stays quiet, as before.
- **Re-read the next day.** `kehillah_charter_change_reason_effect` (every scripted revision calls
  it) and the two tribute debug events queue `kehillah_charter_revision.0001` a day later. A
  change the host makes through vanilla's own window still waits for the quarterly read.

## Live checks

See the session report; in short: petition and read the Laws panel two days later; kill the
leader and read the successor's letter; read the two toasts; watch a quarter of realm news.
