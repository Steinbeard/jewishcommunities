# The case flow is how the Bet Din hears its cases

**Status: built 2026-12-31 on the branch `bet-din-default`, Daniel's request. Not played, and not linted. Needs a full restart.**

Daniel: "Let's make this the default system. And honestly we can probably rip the old one out."

[The case flow](2026-12-30-bet-din-argument-flow.md) was a prototype behind a console command. Now every sitting uses it, and the old screens are gone. [The windows](2026-12-30-court-large-windows.md) are unchanged.

## Who hears a case, and how

| Situation | Before, switch off | Before, switch on | Now |
|---|---|---|---|
| The player convenes and heads the court | Old screens: answer, source, vote, verdict | Judgment, Bench, Verdict | Judgment, Bench, Verdict |
| The player convenes, but his Dayyan heads the court | Old screens | Old screens | He is still the head of the sitting, in the first seat: the same three screens |
| The player sits as an ordinary judge | Old co-judge screens | Old screens | Judgment, then Verdict |
| The player is the Guest Judge elsewhere | Old co-judge screens, then the guest's verdict | Old screens | The same as an ordinary judge |
| The player attends without a seat | Asked what he would rule, told the verdict | The same | Unchanged; the verdict is told in the case flow's words |
| The player is a party who is away | Told the verdict | The same | The same |
| Two or more players on a bench | Old screens in turn | Old screens | Each answers on Judgment. The head, or the last to answer, has the rest. The others are told the verdict |
| Only computer-led judges | Old events, each judge arguing | The same | One hidden event a case |
| A computer-led community that holds no sitting | Settled off screen | The same | Unchanged (`kehillah_court_settle_offscreen_effect`) |

The host always has the first seat, so a host who is not a judge does not occur. No tutorial, story or decision fired an old case. She'elot, the letters that ask a leader about a case, are separate and unchanged.

**An ordinary judge** chooses an answer and a book, as the head does. Arguing is automatic: if a colleague disagrees, he argues once from the book he cited. The arrangement, standing firm and yielding belong to the head. His Verdict says how the bench divided, what was ruled, and what his study did. The court is the head's, so what Pesak adds goes to that court's authority. Only the head may make a rule for the town.

**A court without a player** is lighter than it was. Each judge leans to an answer by his traits and what he has studied, in one weighted choice, and one judge's shelf is looked through for the book cited. The strength follows the votes: a split bench gives a weak ruling, two votes a sound one, three a strong one. It is one step lower if the head was outvoted, and one lower if no book was cited.

## The chain of events

`<n>` is the case number; case 2 is `kehillah_din_flow.21` to `.24`.

1. The sitting opens with `kehillah_bet_din_benches.0002` or `.0003`, then `.0012` draws the first case. The second and third phases draw theirs.
2. `kehillah_din_flow_draw_effect` picks one of the forty that this sitting has not heard and fires `<n>4`, hidden, for the head.
3. `<n>4` casts the people, and the computer-led judges settle what they would rule. Then:
   - **Player head:** `<n>1` Judgment, `<n>2` Bench unless everyone agrees, `<n>3` Verdict.
   - **Player judge, computer-led head:** `<n>1` for him, back to `<n>4`, which argues, rules and opens `<n>3` for him.
   - **Several players:** `<n>1` for the second seat, then the third, then the head as above. Those who only answered get `kehillah_din_guest_verdict.0001`.
   - **No player:** `<n>4` again a day later, so that guests can choose first, then the ruling.
4. The sitting goes on. After the third case, `kehillah_bet_din.0099` closes it.

## What was a shortcut, and is not any more

- **The wait.** A community waits a year between sittings again.
- **The charter's limit** on the court's authority applies again: 49 in the lord's courts, 74 with royal appeal or arbitration.
- **At the limit** the screens show what was really gained. The Verdict says "our charter lets the court's authority rise no higher", the closing has a line with the limit, and the Court square's hover says how high the charter allows it to go. A ruling's gain is measured before and after the limit is applied, so the lines add up to the bar.
- **The three fixed cases** are gone. All forty can be drawn.

The other console commands of [the older note](2026-12-30-bet-din-argument-flow.md) stay as tools for testing. `.1` is now a cheat that only lifts the community's wait. The game keeps a wait of its own for the host, which no script can lift. `.4` is gone. `.7` to `.10` stop at the charter's limit.

## Balance

`python scripts/kehillah_court_pressure_sim.py`, which now works out the strength of rulings from the case flow's own rules. Out of a hundred rulings:

| Who presides | Weak | Narrow | Sound | Strong | Excellent | Authority a ruling |
|---|---|---|---|---|---|---|
| Learning 8, no book to cite | 24 | 24 | 31 | 21 | 0 | 1.9 |
| Lightly read: Learning 10, one grade | 5 | 21 | 5 | 39 | 29 | 4.3 |
| Learning 14, two grades | 5 | 18 | 5 | 40 | 33 | 4.6 |
| Learning 22, five grades | 2 | 10 | 2 | 42 | 43 | 5.3 |
| Computer-led, ordinary | 33 | 33 | 28 | 6 | 0 | 1.2 |
| Computer-led, learned | 24 | 24 | 41 | 10 | 0 | 1.6 |

Those with a book cite one that the public knows, which is worth a step. Pesak's own gain is not counted.

- A lightly read judge runs a small court easily. Ten adults at a Respected court add 7 a year: a sitting every second year keeps the pressure at 14 before each sitting, every third year at 21.
- A large community (45 adults) in the lord's courts adds 16.8 a year. Every second year is enough for him (34 before each sitting). Every third year is not: 70, 76, 81.
- With no book at all, a large community in the lord's courts needs a sitting every year.
- Computer-led courts bring about what they did: authority 1.2 and 1.6 a ruling, against 1.1 and 1.9 in the old arithmetic.

No value was changed. The one to watch is a player's authority. At more than 4 a ruling, a court founded at 30 can meet its charter's limit in two to four sittings.

## What was removed

- **576 events**, in 112 files that are gone and in others that stay: the four screens of each of the forty cases, and the 77 undrawn cases.
- 302 effects, 24 triggers, 124 script values, 101 custom texts, 146 effect texts and about 3,850 text keys.
- 233 files in all: 112 of events, 16 in `common`, 75 of texts, 30 of scripts.
- The generators and tests of the old screens, and the simulations of the old odds.

The names are in `scripts/kehillah_din_removed_names.txt`, and `test_kehillah_din_flow.Removed` fails if the mod mentions one again.

**What remains of the old path**

- **The older source picker, unused,** in the files that the library catalog's generator writes (`kehillah_din_citation_generated_effects.txt`, `kehillah_din_citation_custom_loc.txt` and their neighbors), with a few small helpers. The same files hold effects in daily use, so it has to come out through `kehillah_library_catalog.py`, the next time that is run.
- **Opinions** that only the old screens gave, because people in saved games still hold them.
- **Refusals and appeals** (`kehillah_court.0001` to `.0003`). Nothing starts them. This is older than the change: only the undrawn cases ever rolled for a refusal, so none has happened since the docket was cut to forty. Four places still promise fewer refusals: the council task Carry Out the Rulings, the perk Respect for the Court, the Bet Din chamber, and the levels of Stability.

Three lines of the old screens have no place in the new ones: what most guests favored, a colleague's quoted words with his vote, and why these two people were cast.

**Two faults found on the way.** The case flow never recorded a ruling's topics, so ruling on taxes or offices could not move a judge to write a law about them. It does now. And a rule for the town asked for an exceptional argument, which the flow does not have. It is now offered to the head after a strong or excellent ruling.

## The 77 undrawn cases

Their titles, descriptions and answers are in `scripts/kehillah_din_undrawn_cases.py`, with what each answer did, and the source for 49 of them. To bring one back, write it as an entry in `kehillah_din_ruling_cases_data*.py` with its `flow` text.

- 1. A Dowry Beyond Reach
- 3. The Second Wife
- 6. The Silversmiths' Quarrel
- 8. The Charity Chest
- 9. A Shared Courtyard
- 10. The Schoolroom Next Door
- 12. The Shabbat Passage
- 17. The Rented House of the Orphans
- 19. The Baker's Missing Capital
- 20. The Taxpayer Between Two Communities
- 22. The Synagogue Roof and the Sacred Fund
- 24. The Caravan That Returned Empty
- 25. The Wife's Goods
- 26. The Uncle Who Controls the Estate
- 30. The Scholar's Unpaid Salary
- 34. The Rumor Against the Slaughterer
- 35. The Estate's Hidden Vineyard
- 36. The Promise to a Cousin
- 38. The Mended Pearl
- 39. The Salt Monopoly
- 40. The Broken Olive Press
- 41. The Shared Well
- 42. The Smoke From the Bakery
- 43. The Poor Man's Wedding Contribution
- 45. The Physician's Tax Relief
- 46. The Restricted Relief Fund
- 48. The Elders' Secret Assessment
- 49. The Envoy's Expenses
- 50. The Tax Demanded Twice
- 51. The Newcomer's Stall
- 52. The Burned Ledger
- 53. The Vote to Close the School
- 54. The Appointment by Hereditary Claim
- 55. The Rival Charitable Societies
- 56. The Ransom Subscription
- 57. The Courtier's Sealed Privilege
- 58. The Outsider's Appeal
- 59. The Community That Divided
- 60. The Drought Assessment
- 62. The Ruined Mezuzot
- 63. The Ritual Slaughterer's Apprentice
- 64. The Community's Divided Eruv
- 65. The Inherited Seat
- 70. The Torah Reader's Wage
- 71. The Doubtful Fowl
- 73. The Ownerless Prayer Book
- 77. The Scholar's Ban
- 78. The Widow's Pledge
- 81. The Missing Witness Across the Border
- 82. The Signed Confession
- 83. The False Oath Allegation
- 84. The Missing Court Seal
- 85. The Shopkeeper's Son as Witness
- 86. The Witness Who Cannot Hear
- 87. The Unavailable Defendant
- 88. The Unqualified Third Judge
- 89. The Written Confession
- 90. The Partners' Oath
- 91. The Two Courts' Opposing Rulings
- 92. The Unopened Letter
- 93. The Witness Who Benefited
- 94. The Poor Litigant's Hearing
- 95. The Communal Officer on Trial
- 96. The Oath in an Unfamiliar Language
- 97. The Judge Who Heard One Side
- 98. The Disputed Court Fee
- 99. The Captives from a Border Raid
- 101. The Christian Lord's Debt Claim
- 102. The Converted Husband's Property
- 103. The Refugee's Unfinished Loan
- 104. The Prisoner's Uncertain Release
- 107. The Refugees' Wedding Contracts
- 108. The Sold Property After an Expulsion
- 110. The Unredeemed Captive
- 111. The Widow Against the Tax Farmer
- 112. The Wounded Traveler
- 113. The Christian Court's Property Judgment

## Saved games

- The first sitting to open after loading removes the old switch and its short list of cases (`kehillah_din_flow_old_save_effect`).
- A sitting saved in the middle of a case loses that case. Its open screen no longer exists, and the sitting goes on when the phase's thirty days are up.
- Other variables of the old screens lie unread on people and communities and do no harm.

This is from reading the script; no old save has been loaded.

## How to test

A full restart first.

1. Convene a sitting as head, and play three cases. The cases should differ from the last sitting's.
2. Look at the closing: do the authority lines add up to the bar?
3. In a community in the lord's courts, `event kehillah_din_flow_debug.8`, then rule well. The Verdict and the closing should name the charter's limit once authority reaches 49.
4. Travel to another community's sitting as a Guest Judge. You should get Judgment and Verdict, and no Bench.
5. Rule strongly on a case with a rule for the town, such as the captive's ransom, and look for *Make this the rule of the town*.
6. Let a few years pass and look at error.log for `kehillah_din_flow`.
