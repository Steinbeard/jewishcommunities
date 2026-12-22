**Status:** live test 2026-12-22, two runs. Run 1: one sitting (cases 44, 7, 18). Run 2: one sitting (cases 2, 16, 117); casting of 2, 16 and 117 verified, case 117 answer 2 (the marriage) not reached, case 33 not reached. Run 2 found one visible `ERROR:[kbd_litigant_a.GetFirstName]` in case 16 (ruling screen).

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

## Run 2: cases 2, 16 and 117

### Method
- xTiger MCP, CK3 PID 2032 (started 10:33:36, closed by PID at the end). Mod loaded alone, same bookmark and play title. error.log line count after load: 6,155.
- `kehillah_din_argument_debug.5` ran first; debug.log: `KEHILLAH_DIN_DEBUG docket limited to cases 2 16 117`.
- Piety, prestige and gold by `add_*`, planner opened with `open_view_data`, Worms, Start Sitting. Two unrelated events (a Dayyan household and the royal charter) were dismissed. The sitting heard 2, 16, 117 in that order, then the conclusion ("The Docket Is Closed", adequate).
- State was read with `ck3_script` `debug_log` probes through the activity's saved cast (`involved_activity.var:kehillah_din_cast_*`, `kehillah_bet_din_litigant_a/b`). Screenshots are in `screenshots/2026-12-22-ruling-rework/` (1546 to 1600 px wide).
- Answers chosen: case 2 answer 1, case 16 answer 2, case 117 answer 2. In 16 and 117 the other two judges outvoted me (answer 3 in both), so the ruling was answer 3. The case 117 marriage (answer 2) was therefore not reached.

### Case 2, The Agunah's Plea
| Check | Result | Files |
|---|---|---|
| Opening names husband and calls the second party "her husband's brother" | PASS. "Ada's husband, Azarya, fell from a ferry two years ago ... Chanoch, her husband's brother". Ada Landau (your courtier) and Chanoch Mose have portraits; pronouns right; no blank names. The first screen is the generic "Hear the case." text. | 20 |
| Brother really is the husband's brother | PASS (probe). Chanoch (id 78997) and Azarya (`kehillah_din_cast_husband`, id 78995) both have father Hillel (id 78996, dead). Azarya's spouse is Ada (id 78994). | probe `RUN2 C2`, `C4` |
| Answer tooltip | PASS. Answer 1: 28% holds (Stewardship 14 = +18, Dayyan prepared +10), 72% unpersuasive, flavor "The court accepts the boatman's word. Ada marries again before the court rises." | 21 |
| Citation tooltip | PASS. 28 / 72, "No source cited". | 22 |
| Ruling screen | PASS. "a sound traditional ruling", Yevamot 122a quote, judges' votes with Bezalel and Isaac. | 23 |
| Ruling option tooltip | PASS. "Ada marries a man of the community before the court rises. If Azarya is alive after all, he comes home, both of Ada's marriages end ...", Ada gains 20 Opinion. | 24 |
| After the ruling: remarriage and the husband | PASS for remarriage. A toast "A Wedding Before the Court Rises: Ada marries Itamar" fired when I chose the answer (before "Record the judgment"). Probe: Ada's spouse is Itamar (id 56895, an existing character); Azarya is dead. The 20% roll gave "not returned" this time (single sample, so the return branch is not reached). | probe `RUN2 C2` |

### Case 16, The Brother and His Half-Sisters
| Check | Result | Files |
|---|---|---|
| Names, ages, father dead | PASS. Zev Wolf (50, dead, id 78999), Zelig (19, litigant a, "Zelig Mose", Wandering), Hadassah (12) and Shulamit (9), all with father id 78999, no blank names. Text agrees: "has died", "twelve and nine", "nineteen". | 25, probe `RUN2 C16` |
| Cast oddity | NOTE. The second party Itamar ("their mother's brother") is the same character (id 56895, age 32, no father) who married Ada in case 2 minutes before. The text's kinship claim is not backed by any link. | 25, 28 |
| Answer tooltip | PASS. Answer 1: 46% holds (Learning 29 = +36), 54% unpersuasive; flavor "Zelig leaves the house to find work." | 26 |
| Citation tooltip, "The law is settled." | PASS. 34 / 66, Talmud Bavli: Nashim +10, "Has not studied Pesak on Inheritance and estates and Maintenance and custody". | 27 |
| Ruling screen | **FAIL (text).** Two judges' answers print `ERROR:[kbd_litigant_a.GetFirstName]` ("ERROR:[kbd_litigant_a.GetFirstName] inherits, and feeds his sisters from it."; "half for ERROR:[...]"). Ruling was "a weak ruling" (answer 3, the sale), with the bench majority deciding. | 28 |
| Ruling option tooltip | PASS. "A weak ruling ...", price divided: half to Zelig, half to Hadassah's and Shulamit's dowries; Zelig and Itamar lose 10 Opinion for 3 years. | 29 |
| After: where the estate and girls went | Answer 3 (divide) was the ruling: probe after recording shows Hadassah gold 2.5 (was 0), so the dowry share was paid. Answer 2 (girls join Zelig's court) was not the ruling, so not exercised. Zelig has no employer. | probe `RUN2 C16 post` |

### Case 117, The Priest's Bride
| Check | Result | Files |
|---|---|---|
| Both named, groom a kohen | PASS. Groom Yoel Rapoport (litigant b, age 21, `has_trait = kohen` yes). Bride Shulamit (`kehillah_din_cast_bride`, id 56898, age 24, female), named in the text; the bride has no portrait on the screens (an extra, only linked). Party a is Feigie (36, Parnasit). | 30, probe `RUN2 C117` |
| Cast oddity | NOTE. The bride has no father in the game (existing character), so "her father ... is dead" passes the casting check by absence. | probe `RUN2 C117b` |
| Answer tooltip | PASS. Answer 1: 46% holds (Learning 29 = +36); flavor "The betrothal is ended, and Shulamit is free to marry another man." (answer 3's tooltip, 28% holds, also seen in 30). | 31, 30 |
| Citation tooltip | PASS. 34 / 66, "Has not studied Pesak on Lineage ... and Betrothal ...". | 32 |
| Ruling screen | PASS. "a sound ruling": the messenger to Shulamit's father; judges' votes and "From the benches" lines. | 33 |
| Ruling option tooltip | PASS. Stability minor bonus, you lose 10 gold, Yoel and Shulamit lose 10 Opinion for 3 years. | 34 |
| Answer 2: they marry | **Not reached.** The other judges carried answer 3, so `kehillah_din_case117_marry_effect` did not run. | |

### Conclusion screen
"The Docket Is Closed", an adequate docket; tooltip lists the judges' Greatness, Stability (Major bonus from next season) and Rabbi Experience. Screenshot 35.

### error.log
Baseline after load: 6,155 lines. After the sitting: 32,719 lines (26,564 new). 26,400 of these are load-time "Variable ... is set but is never used / used but is never set" lines (12 repeats each) and 20 "dynasty had no founder" lines, none from the Bet Din casting. Everything else (113 lines, 5 of them from my own probes with bad tokens):

| Message | Where | Count |
|---|---|---|
| Failed to find type `kbd_litigant_a` in `kbd_litigant_a.GetFirstName`; Data error in loc string `kehillah_bet_din.0161.b` (3) and `.c` (2 or 3) | case 16's answer lines on the ruling screen (`kehillah_bet_din.0161.*`, 10:39:08) | 3 + 3 + 3 groups |
| Failed to read key reference `: ,` in file `start_activity_command` | the activity start (the game's own command, nothing named from the mod) | 2 |
| Referencing non-existent character in script link `character:N` | my probe (`character:78995`), not the mod | 4 |
| IsMarried, GetLocation tokens, `debug_log` invalid scope | my probes | 5 |

No line names `kehillah_din_casting`, `kehillah_din_ruling_cases_extra`, `kehillah_din_argument_effects` or `KehillahDinRulingQuote`. The unset-`var` and `kehillah_din_panel_winner` floods of run 1 did not appear in this sitting.

### Bugs and notes
1. **`ERROR:[kbd_litigant_a.GetFirstName]` on case 16's ruling screen** (screenshot 28). Loc `kehillah_bet_din.0161.b/.c` (the answer text quoted in "How the judges argued") uses `[kbd_litigant_a...]`, which is not a scope there. Fix: put the answer text under the saved-scope form the ruling event provides, or use the litigant's name from the activity variable.
2. The same character (Itamar, id 56895) was Ada's new husband in case 2 and "the girls' mother's brother" in case 16, within one sitting. The casting reused an existing character as party b without checking that he had just been used, and nothing backs the kinship claim.
3. Case 2's marriage is created when the answer is chosen, so the toast appears on the ruling screen before "Record the judgment". Probably fine; recorded.
4. Not reached: case 2 husband's return (20% roll came out "not returned"), case 16 answer 2 (girls join Zelig's court) and case 117 answer 2 (the marriage). The vote of two judges decides, so these need a seeded or debug path to reach.