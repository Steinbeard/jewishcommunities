**Status:** live test run 2026-12-22. One sitting held (three cases: 44, 7, 18). Cases 2, 33 and 117 were not reached.

# Bet Din ruling rework: live test, 2026-12-22

## Method
- xTiger MCP, CK3 PID 16480 (started 10:22:23, closed by PID at the end). Mod loaded alone, bookmark `bm_1066_kehillah_worms`, playing `d_kehillah_worms`. error.log baseline after load: 6,154 lines.
- `kehillah_din_argument_debug.3` ran first; debug.log showed `KEHILLAH_DIN_DEBUG docket limited to cases 2 7 18 33 44 117`.
- Gave piety, prestige and gold with `add_*`, opened the planner with `open_view_data` (the decision's own effect), planned at Worms, started the sitting (13 guests were already invited). Ran at speed 3 until the court convened.
- Tooltips: hovered by moving the mouse with a small script (`SetCursorPos`), then a screenshot. Screenshots are 1597 px wide, in `screenshots/2026-12-22-ruling-rework/`.
- The sitting heard three cases in this order: 44, 7, 18, then the conclusion screen. I stopped after one sitting: the activity cooldown is three years (about 18 minutes of real time at speed 5, with event interruptions) and there is no script to clear it.

## Case 44, The Reader's Disputed Accent
| Check | Result | Files |
|---|---|---|
| Opening text, names (Shem, Chevel, Chizkiyahu), pronouns | PASS. No ERROR, no blank names. Shem and Chevel have portraits. Chizkiyahu (the reader, "his own teacher") is named and linked but has no portrait. | 01 |
| Answer tooltip: skill line and chance | PASS. Answer 1: Learning Skill 33 = +41, preparation +10, 51% holds / 49% unpersuasive (two outcomes before a book). | 02 |
| Citation screen | PASS. "I need no book", "The law is settled.", "There is another way to read this." | 03 |
| Citation tooltip, "The law is settled." | PASS. 61 + 39 = 100. Only two outcomes (no exceptional). Book +10, "Has not studied Pesak on …". | 04 |
| Ruling screen: outcome, judges' votes, quoted line, strength | PASS. "a weak ruling", the judges' votes (two judges voted for another answer, majority decided), "From the benches" quoted line. | 05 |
| Option tooltip gains/costs | PASS. "A weak ruling: half the gain, the full cost…", Stability minor bonus, Chizkiyahu grateful, Rav Shem loses 20 Opinion for 5 years. | 06 |

## Case 7, A Captive's Ransom
| Check | Result | Files |
|---|---|---|
| Opening: Matityahu (captive), Gavriel (family), Atara (other community) | PASS for text. The opening screen shows only "You" (the three names are links). The Atara and Gavriel portraits appear on the later screens. | 07 |
| Skills on answers | PASS (old mapping, as built): 1 Diplomacy 5 = +6 (16%), 2 Learning 33 = +41 (51%), 3 Stewardship 17 = +21 (31%). Shy judge: 16 Stress shown on answers 1 and 3. | 07, 08, 09 |
| Citation tooltips | PASS. "Settled": 61 + 39 = 100. "Another way": 15 exceptional + 76 holds + 9 unpersuasive = 100, with 20% chance of an inspiration. | 10, 11 |
| Ruling screen | PASS. "a sound innovative ruling", quoted Gittin 45a line, judges' votes, "From the benches". Toast "The Captors Sail" says the agent refuses and Matityahu stays in their hands. | 12 |
| Option tooltip | PASS. "A sound ruling: the full gain and the full cost", you gain 10 gold, Matityahu may not come home, Gavriel blames you. | 12 |

Not checked: the toast says the captors refused while the court's ruling was "a sound ruling"; this may be intended (a roll in the follow-up event).

## Case 18, The Aid Refused to a Stranger
| Check | Result | Files |
|---|---|---|
| Opening: Tzipora, Hillel named, Hekdesh Provisioner post-holder | **FAIL, probable cast bug.** The text calls Tzipora "a poor traveler" and Hillel the keeper of the fund who "has come from another community". The portrait captioned "Your Hekdesh Provisioner" is Tzipora, the traveler. The post-holder is cast in the traveler's seat. The fund's keeper is the outsider. | 13 |
| Skills on answers (doc: 1 Learning, 2 Stewardship, 3 Diplomacy) | PASS. 1 Learning 33 = +41 (51%), 2 Stewardship 17 = +21 (31%), 3 Diplomacy 5 = +6 (16%). Stress for a Shy judge on answer 3. | 13, 14, 15 |
| Citation screen ("no book" tooltip) | PASS. 51 + 49 = 100. | 16 |
| Ruling screen | PASS. "a weak ruling". "How it counts" says the docket now stands at 1 and fails below 1. | 17 |
| Option tooltip | PASS. "A weak ruling: half the gain…", you gain 27 piety, Affluence minor penalty. | 18 |

## Conclusion screen
"The Docket Is Closed", an adequate docket. The Close the court tooltip lists the visiting judges' Greatness, Stability, and Rabbi Experience. Screenshot 19.

## Not reached
- Cases 2, 33 and 117 (not drawn in this sitting). Their casting (the missing husband, the tanner, the marriages) is untested.
- Exceptional ruling screen, lesser-book citation, ordinance offer ("Make this the rule of the town.", case 7/18), the judges' reward lines, and a docket failure were not seen.

## error.log (new lines after the baseline, all from this sitting)
All are "Script system error!" lines raised while building tooltips or descriptions (they repeat every frame while the screen is open). Counts are of file-reference lines.

| Message | Where | Count |
|---|---|---|
| Event target link 'var' returned an unset scope | `kehillah_bet_din.0062`, `0063`, `0064`, `0065` (`events/kehillah_bet_din_events.txt` ~2665-2841); `0442`-`0445` (case 44, `kehillah_bet_din_reader_accent_events.txt`); `0182`-`0185` (case 18) | 20 each for 0062-0065 and 0442-0445 (about 60 in the after-blocks of 0065 and 0445), 12 each for 0182-0185 |
| Failed to fetch variable `kehillah_din_panel_winner` due to not being set | `0182`-`0185` (case 18), via `kehillah_din_reward_seats_effect` (argument_effects.txt 365-367) | 12 |
| Failed to fetch variable `kehillah_din_ruling_quote_style` (not set); `kehillah_din_panel_winning_exc` (not set) | `kehillah_din_ruling_quote_seat_effect` (line 718), `kehillah_din_count_argument_panel_effect` (463-470), `KehillahDinRulingQuote` custom loc (lines 850, 926, 945-946) | 6 and 3 (the file references 27, 52 and 18) |
| Invalid left/right side during comparison 'var' | case 18 events | 10 and 12 |
| `kehillah_din_seat_reward_effect` got a value of type 'none' | argument_effects.txt line 318 | 13 |

Totals: about 70 blank lines and 52 "while building tooltip/description" headers, 18 plain "Script system error!" headers, from about 5,100 new lines. I did not separate startup noise (about 450 `kehillah_initialize_historical_pillars_from_baseline_effect` lines are known from earlier runs) from these; the bet-din lines above appeared only after the sitting started. Case 7 (`ransom`) events did not appear in the reference list; cases 44 and 18 and the shared `0062`-`0065` events did.

## Bugs
1. **Case 18 cast mismatch.** The Hekdesh Provisioner (a post-holder) is the poor traveler, and the keeper of the fund is the visitor from another community. Screenshot 13. Expected the provisioner as the keeper of the fund.
2. **Tooltip/description errors in the after-blocks of the ruling events** (0062-0065 shared, 0182-0185 case 18, 0442-0445 case 44): unset `var` scopes and unset variables `kehillah_din_panel_winner`, `kehillah_din_ruling_quote_style`, `kehillah_din_panel_winning_exc`. They repeat while the ruling screen is open, so they flood error.log. They did not stop the screens from rendering correctly.
3. Minor: Chizkiyahu in case 44 and Matityahu in case 7 have no portrait on the opening screen. Probably intended (not in the room); recorded for review.
