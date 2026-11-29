**Status:** LIVE TEST LOG, 2026-11-29, at Daniel's request ("run a live test with Sonnet and look for issues with anything you or other sessions have built... iterate autonomously"). Six rounds. Every bug found in the new or changed UI was fixed and then re-verified live. The remaining items are listed at the end.

# Live sweep: offices, posts and the day's other work

Method: Opus orchestrated and fixed; a Sonnet subagent tested. In each round it booted its own CK3 1.21 debug game (`bm_1066_kehillah_worms`, playing `d_kehillah_worms`) through the xTiger MCP tools, then probed with `ck3_script` and debug events. It drove the UI with `ck3_click`, ran 1.5 to 1.8 in-game years at speed, and closed only its own PID. No mod file was edited while a game ran. Downscaled screenshots are in [screenshots/2026-11-29-live-sweep](screenshots/2026-11-29-live-sweep/). Each file name ends in PASS or FAIL where it shows a verdict.

**Assumption.** Daniel's idle launcher game (PID 24956, started 02:09) was closed before round 1. He chose that over the other options offered.

## Round 1 (base: 464a2c60)

The checklists were [communal offices](2026-11-29-communal-offices-test-checklist.md), [posts open to all courtiers](../spec/2026-11-29-posts-open-to-all-courtiers.md), [community pane](2026-11-29-community-pane-and-posts-text.md), [household posts](2026-11-29-household-posts-and-experience.md) and [births](2026-11-29-household-births-test-checklist.md).

**Passed:**
- Offices:
  - Only built offices are listed.
  - Real icons and text.
  - A non-householder can be appointed.
  - Filling the Shammash adds Stability +3; vacating it removes it.
  - No `kehillah_office` errors.
- Posts:
  - A lowborn holder runs a post with no house errors and no household livelihood.
  - A post and an office can be held together.
- Community pane:
  - The Households tab fits.
  - The household tooltip's sum matches its total (30 + 7.5 + 0 + 9.6 = 47).
  - The Beit Midrash and Hekdesh rows show sizes rather than numbers.
  - The Kosher Market panel shows its holder, income and practice.
- Debug probes: `kehillah_posts_debug.1`–`.5` all pass.
- Births: `make_pregnant` is *not* blocked by the living-child count. A forced call on a mother of 3 set `is_pregnant = yes`. The birth itself was not observed.

**Found, then fixed in ca922fae:**
1. Posts tab: Appoint/Replace/Dismiss sat mid-row over the text ([r1 FAIL](screenshots/2026-11-29-live-sweep/r1-posts-buttons-over-text-FAIL.jpg)).
2. The "Requires the …" line in office and Sofer tooltips was red (`#N`) even when the building stood. It is now neutral and adds "One communal office per person".
3. Event `kehillah_mutual_aid.0001` showed the raw key `kehillah_mutual_aid.0001.a`, because of a missing space after `:0` ([r1 FAIL](screenshots/2026-11-29-live-sweep/r1-mutual-aid-raw-key-FAIL.jpg)). Five more keys had the same typo, all fixed.
4. Building tooltips did not say which offices a building opens. Each tier now lists "Opens communal office: … (court positions)", including the offices kept from lower tiers.
5. Runtime error groups over 1.5 years, all fixed:
   - 28× `change_variable` on an unset variable (writing-spark deed counters; generator fixed).
   - 15 + 5 + 10 loc errors from a merchant-factor founding with no mother community. It now gets its own news text.
   - 2× "should be in utf8-bom", plus 52 more files without a BOM.
6. Family cards were inconsistent ("Rav Isaac of Kehillah of Worms, 66" against "Rav Zerubavel, 34"). They now use the titled first name.
7. Debug probe `kehillah_business_debug.1`/`.3` errored on holders with no house.

## Round 2 (ca922fae)

**Passed:**
- The neutral "Requires" lines ([Shammash](screenshots/2026-11-29-live-sweep/r2-court-shammash-requires-PASS.jpg), [Sofer](screenshots/2026-11-29-live-sweep/r2-court-sofer-requires-PASS.jpg)).
- Building tooltips with offices ([synagogue](screenshots/2026-11-29-live-sweep/r2-synagogue-tooltip-offices-PASS.jpg), [council hall](screenshots/2026-11-29-live-sweep/r2-council-hall-tooltip-offices-PASS.jpg), [yeshiva](screenshots/2026-11-29-live-sweep/r2-yeshiva-tooltip-office-PASS.jpg)).
- [Card names](screenshots/2026-11-29-live-sweep/r2-households-card-names-PASS.jpg) and the [mutual-aid option](screenshots/2026-11-29-live-sweep/r2-mutual-aid-option-PASS.jpg).
- The debug probes, with seat isolation passing.
- The BOM, `change_variable` and mother-title error groups: all at 0.

**Still failing, then fixed in 26231a23:**
1. Posts: the buttons now sat at the right, but the columns drifted between rows, because the hbox centred each text to its own width. The last row was also still cut at the bottom ([r2 bottom FAIL](screenshots/2026-11-29-live-sweep/r2-posts-scrolled-bottom-FAIL.jpg), [cut row](screenshots/2026-11-29-live-sweep/r2-posts-last-row-cut-FAIL.jpg)). Rows are now absolutely positioned and the scrollboxes are 390 tall.
2. 178× "Event target link 'cp' returned an unset scope" in the two danger values. The `is_ruler` guard did not help, so the values now iterate councillors.
3. Found on the contact sheet: the advice line said "A household is free to take a vacant post" beside "Available households: 0". Posts are open to all courtiers, so the advice now names anyone at court, and the count reads "Households without a post".

## Round 3 (26231a23)

**Passed:**
- Columns now line up on every row, with the buttons in one right-hand column ([r3](screenshots/2026-11-29-live-sweep/r3-posts-aligned-PASS.jpg)).
- The new advice text and the "Households without a post" count.
- **0** `cp:` errors over 1.8 years (148 and 178 in earlier rounds).

**Found:**
- The last row was still half-cut at full scroll ([r3 FAIL](screenshots/2026-11-29-live-sweep/r3-posts-last-row-cut-FAIL.jpg)).
- The Beit Midrash "When staffed" line shrank to a smaller font and ended in "…".
- The Community pane's header moved between tabs. A click aimed at the old position once closed the Quarter.
- A dyer's card still said "Keeps a market stall" ([r3 FAIL](screenshots/2026-11-29-live-sweep/r3-households-flavour-mismatch-FAIL.jpg)).

**Fix:**
- Padding after the last row (60).
- A taller third line.
- A trailing `expand` pins the pane's content to the top.
- The modest-wealth flavour line no longer names a trade.

## Round 4 (UI only)

**Passed:** the last row is fully visible, and the header stays at the same height on all three tabs.

**Found:**
- An 80-unit empty band under the list.
- The Beit Midrash line wrapped but kept the smaller font.
- The new flavour line was clipped at the card edge ([r4 FAIL](screenshots/2026-11-29-live-sweep/r4-households-flavour-clipped-FAIL.jpg)).

**Fix:** the scrollbox goes back to 450, the third line auto-sizes instead of shrinking its font, and the flavour line is shorter.

## Round 5 (UI only)

**Passed:**
- Posts bottom.
- The Beit Midrash line at normal size on two lines ([r5](screenshots/2026-11-29-live-sweep/r5-posts-beit-midrash-wrap-PASS.jpg)).
- The flavour line fits ([r5](screenshots/2026-11-29-live-sweep/r5-households-flavour-PASS.jpg)).

**Found:**
- The Plan sub-tab's last card (Factor) was cut, with its buttons unreachable ([r5 FAIL](screenshots/2026-11-29-live-sweep/r5-plan-last-card-cut-FAIL.jpg)).
- Plan cards were content-sized, so the Copyist card was wider than the rest.

**Fix:** padding after the last card (120), and a 468-unit strut gives every card 484.

## Round 6 (Plan only)

All passed, with no regression:
- [Plan cards](screenshots/2026-11-29-live-sweep/r6-plan-cards-PASS.jpg) are all the same width.
- The [Plan bottom](screenshots/2026-11-29-live-sweep/r6-plan-bottom-PASS.jpg) shows the last card whole.
- The [Posts top](screenshots/2026-11-29-live-sweep/r6-posts-top-PASS.jpg) and [Posts bottom](screenshots/2026-11-29-live-sweep/r6-posts-bottom-PASS.jpg) are unchanged.
- No kehillah errors from the panes.

## Left for Daniel (not changed, with reasons)

- **Notification flood.** In the first winter there are dozens of regional "An Invitation to Settle", "A Charter Revised", "New Community" and "Invitation Answered" toasts. These are `msg_kehillah_community_news`, sent to players in diplomatic range. The player can filter them (`message_filter_type = kehillah_community_news`), but by default the start is noisy. Options: a monthly digest, only same-realm news, or a lower-priority feed type. This is a design call.
- **Court window clutter.** At Worms, 18 empty office slots sit in a 3-column grid. With the Quarter fully built there would be about 51, roughly 17 rows. A Community → Offices pane, as the offices spec suggests, is the natural next step.
- **Pre-existing errors, not fixed:**
  - 1× crisis situation: `kehillah_crisis_struck_start_effect` reads `phase_takeover_points:kehillah_crisis_held` after the held phase has ended. The value must be captured before the transition, in situation code with crash history.
  - 2× a year: rival credit (`kehillah_banking_effects.txt` line 43) calls `has_variable` on "weak" characters far away.
  - 4×: `add_known_tenet` on "not playable" lowborn students in the yeshiva chain, although `is_playable_character` is checked.
  - 1×: an heir/adopt error on a merchant family.
- **Not tested:**
  - The native picker's blocking lines. Scripted `appoint_court_position` bypasses them.
  - The synagogue upgrade, because Worms starts at tier 5.
  - Council seating.
  - Non-Jewish exclusion.
  - An actual birth.
- **Plan cards mix alignments.** The title is left-aligned while the other lines and the buttons are centred. This is cosmetic and was left alone, because left-aligning the multi-line text in a layout box is what broke the Posts rows in round 2.
- **Startup and debug-event errors in rounds 4 to 6, not from today's work:**
  - 13× `learn_language` "Already knows language".
  - An `add_opinion` "with monthly_change cannot have a specified duration" (disappointed/respect opinion).
  - A `trigger_else_if` with no `trigger_else`.
  - A missing texture, `phase_kehillah_handoff_probe.dds` (a debug activity).
  - A loc data error in `kehillah_study_torah_desc_general`.
- **Old checklist items** marked NOT RUN in the round reports stay unrun.
- **Pre-existing test failures**, which also fail on a clean tree: `test_kehillah_leadership_styles.py` (2) and `test_kehillah_catalyst_notices.py` (2).
