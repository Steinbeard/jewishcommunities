# The Bet Din argument flow: a prototype for three cases

**Status: built 2026-12-30, linted (no new xTiger reports), NOT played. On the branch `bet-din-argument-flow`, not in master, and not to be merged until Daniel has played it. Reached only from the console.**

Built for Daniel, who had played a clickable wireframe of this flow and liked it. The feel is specified by [the wireframe](../spec/bet-din-flow-wireframe-v2.html) and [the paper test](../spec/2026-12-30-bet-din-interventions-paper-test.md); today's flow is described in [ways of arguing](2026-12-29-bet-din-ways-of-arguing.md).

## How to play it

Use a **test save**: the second and third commands change your character, and the third changes one book for your whole rite. A full game restart is needed first (new texts). You must be the head of the court, the one who convenes, and the other two judges must not be players.

1. `event kehillah_din_flow_debug.1` turns the flow on. A toast confirms it. It also lifts the community's wait between sittings.
2. `event kehillah_din_flow_debug.2` makes you a judge like yours: Learning 31, Minhag Ashkenaz, Iyyun V on Talmud Bavli Nezikin, Moed and Nashim, Pesak closed. The Mishnah is added as read only, because none of the three volumes covers the first two answers of the funeral. Skip this if you play your own judge.
3. Convene a sitting as usual and take the head's seat. Its three cases are the refugees, the missing scroll and the funeral, in any order.
4. For another kind of judge, `event kehillah_din_flow_debug.3` adds Halakhot Gedolot (a code, Pesak III) and the Tosefta (Iyyun III), and lowers the Tosefta to Obscure in your rite. No book of the catalogue is Obscure at the start in a Rabbanite rite.
5. `event kehillah_din_flow_debug.4` turns the flow off. What 2 and 3 gave stays.

The engine's own wait on the convener (one year) cannot be lifted by script. If the activity is greyed out after `.1`, load a save from before your last sitting.

## The six screens

1. **Judgment.** The case and its three answers, as today. Each hover says what the ruling would do. Stress is shown here and charged at the verdict, so thinking again costs nothing.
2. **Doubt.** Each colleague either stands with you or speaks his doubt. You answer one of them, speak to the one who must live with the ruling, or give no reasons, which goes straight to the verdict.
3. **Source.** Up to three books, or none.
4. **Argument.** Read what is written, settle it as the rule, draw a distinction, or bring the hearer to accept it. Resting on no book skips this screen: there is nothing to open.
5. **Close.** The reply, then one last act: press the point (Learning), speak alone (Diplomacy), make it good (Stewardship), stand, or yield. With the listener already won, Learning writes down the reasons and Diplomacy walks the loser home.
6. **Verdict.** The story, then what it did.

You can step back from the second, third and fourth screens. Nothing is rolled before the fifth.

## The rules and their numbers

All numbers are in `common/script_values/kehillah_din_flow_values.txt`.

**Which books are offered.** Of the books you have mastered that cover the topic and stand at Obscure or higher in your rite:
- the *best known*. Authoritative and above count as equal, since everyone accepts them; among those the game offers the one whose technique answers the doubt, then the one you know most deeply;
- the *least known* below Authoritative;
- a *personal* one: mastered by your teacher, present or former, or written by you.

**The chance that the listener comes over:**

| What feeds it | Points |
|---|---|
| An argument from a book / from no book | 10 / 5 |
| Learning: half of what it gives in today's cases (31 gives 13) | 0 to 15 |
| Preparation, or not being ordained | as today |
| The technique answers the doubt | 30, and 5 for each depth of that reading |
| Your teacher's book, or your own | 10 |
| The listener has not read the book: Obscure / Popular to Esteemed | 20 / 10 |

It stays between 5 and 90. A rule answers "On whose authority?", a distinction "Is this case like the others?", a tale "Will they live by it?". Your own book is no authority for your own answer.

**The spread.** When he does not come over he either wavers, or is not moved and is 20 points harder to win at the close. Of the misses, 70 in 100 waver with an Authoritative book or one he has read, 40 with a Popular to Esteemed book or none, 10 with an Obscure one. For Learning 31:

| Argument | Comes over | Wavers | Not moved |
|---|---|---|---|
| Authoritative book, fitting, depth V | 78 | 15 | 7 |
| Authoritative book, not fitting | 23 | 54 | 23 |
| Popular to Esteemed, not fitting, unread by him | 33 | 27 | 40 |
| Obscure, not fitting, unread by him | 43 | 6 | 51 |
| Obscure, fitting, depth III, unread by him | 88 | 1 | 11 |
| No book | 18 | 33 | 49 |

**Techniques.** The rule needs Pesak at depth II in the book, or a code of law at depth I. A distinction needs Iyyun II, a tale Aggadah II.

**The close.** 10, and twice the skill's points as today's cases count them (Learning 31: 62 in 100). Its prices: pressing or writing clears fewer cases; speaking alone gives that colleague a favor; walking the loser home makes the winner like you a little less; making it good costs the chest a small sum. A rule cannot be paid for, and more learning does not answer "Will they live by it?". Yielding pleases that colleague, and costs prestige if you had called your answer the rule.

**The strength of the ruling** comes from the vote, not from how many judges persuaded: one voice is strong, two to one sound, two against you narrow, three ways weak. If your answer is the ruling and you rested on an Authoritative book or higher, it is one step stronger. That is where a well-known book's legitimacy lies: strength decides how many waiting cases are cleared and how the court's standing moves.

**What is left behind:**

| | Waiting cases (0 to 100) | Also |
|---|---|---|
| The rule, if it carries | 8 more cleared | The topic is settled here for 10 years: no distinctions on it |
| A distinction | 4 fewer | If it wins the listener, 40 in 100 for an idea for a book |
| A tale that lands | | The loser holds no grudge |
| No reasons | 4 more | |
| Pressing, or writing the reasons | 4 fewer | |

| The book you rested on | If the listener comes over and the ruling carries | If not |
|---|---|---|
| Obscure | its reception +10, 150 prestige | -10, -100 |
| Popular to Esteemed | +5, 75 | -5, -50 |
| No book | 50 | -50 |

## What the three cases offer

A and B are the parties in the order of the case data. All nine answers have a rule, a distinction, a tale and an aggrieved party. The generator also accepts an answer without a distinction or a party, and then greys that choice out with the reason; no answer here needs it.

**32. The Community That Refuses Its Refugees**

| Answer | Topic | Most often doubted for | Who must live with it, and their doubt |
|---|---|---|---|
| 1. “Open the gate. We will all eat less.” | Communal Funds | On whose authority? | B: Will they live by it? |
| 2. “Our own poor eat first. Give them bread, and shut the gate.” | Communal Funds | Is this case like the others? | A: On whose authority? |
| 3. “Whoever has a bed and a loaf to spare takes in a family.” | Communal Funds | Will they live by it? | B: On whose authority? |

**61. The Missing Torah Scroll**

| Answer | Topic | Most often doubted for | Who must live with it, and their doubt |
|---|---|---|---|
| 1. “It was stolen from them. It goes home, for the price we paid.” | Damages | Is this case like the others? | A: Is this case like the others? |
| 2. “They gave it up for lost. It stays in our ark.” | Lost Property | Is this case like the others? | B: Will they live by it? |
| 3. “It is read here one year, and there the next.” | Sacred Scrolls | On whose authority? | the keeper of the chest: Is this case like the others? |

**116. The Funeral Under the Priest’s Window**

| Answer | Topic | Most often doubted for | Who must live with it, and their doubt |
|---|---|---|---|
| 1. “The short way. B leaves his house for the hour.” | Impurity | Will they live by it? | B: On whose authority? |
| 2. “The long way, and the court asks the market’s warden to let it pass.” | Impurity | Is this case like the others? | A: Will they live by it? |
| 3. “Take up the boards over the lane, and the community pays to lay them again.” | Neighbors | On whose authority? | the keeper of the chest: On whose authority? |

A colleague's doubt is drawn when the case opens: the kind this answer most often meets weighs 30, the others 10, and a fitting trait adds 20 (authority: zealous, stubborn, arrogant; likeness: cynical, patient, paranoid; living by it: compassionate, gregarious, trusting, forgiving, craven). Two colleagues never raise the same doubt. Their answers are weighed as an AI head's are today.

Four rulings leave the grudge they leave today (61.1, 61.2, 116.1, 32.1), now lifted if the loser accepts. The other five leave a new small one, only in this flow: the keeper of the chest (61.3, 116.3), the burial society's gabbai (116.2), the refugee (32.2) and the flour-keeper (32.3).

## Where it is

- By hand: `common/scripted_effects/kehillah_din_flow_effects.txt` (the rules), `common/scripted_triggers/kehillah_din_flow_triggers.txt`, `common/script_values/kehillah_din_flow_values.txt`, `events/kehillah_din_flow_debug_events.txt`, and one guarded branch in `kehillah_bet_din_draw_fresh_case_effect`.
- The texts of a case: `flow=dict(...)` on each answer in `scripts/kehillah_din_ruling_cases_data_{d,e,f}.py`. To add a case, write its nine sets of texts and run `scripts/kehillah_generate_din_flow.py`, then `scripts/kehillah_din_headings.py`.
- Tests: `scripts/test_kehillah_din_flow.py`.

## What is left out

- Seats two and three. If another player sits on the bench, the sitting plays today's screens.
- The other 37 cases and the older ones. They are unchanged.
- Ordinances and the second-seat "following" of an earlier judge.
- A debug command that gives a teacher's book. The third place on the shelf shows its reason unless your judge has one.
- It departs from the canonical "Forty Bet Din cases" document in the odds and in what a book does, on Daniel's word.

## What Daniel should look at

1. Is each screen short enough? The argument's hovers are the longest: a chance, what feeds it, what follows.
2. Do the obscure and the well-known book feel different? The first wins more often and fails worse; the second makes the ruling stronger.
3. Is "best known" the right book when several are Authoritative? The game picks the one that answers the doubt, which is generous.
4. Is the close too strong for a learned judge? Learning 31 presses at 62 in 100 after a waver.
5. Do the doubts and replies sound like people?

## Checked, and not checked

- xTiger: no new reports against the same tree before the change.
- The generated script was run outside the game, by a small interpreter written for this check and not kept: 4,500 cases with random choices. No screen was a dead end, no variable was read before it was set, and none was left behind. It stood in for the engine and for the shared count, so it proves the logic, not the game's behavior.
- **Not seen in game:** the layout of the screens, greyed buttons and their reasons, book names in the texts, and how the count, the log and the docket behave with these votes.
