**Status:** built and linted 2026-12-29 (no new xTiger reports), not played. Approved by Daniel in conversation the same day. On the branch `bet-din-answer-topics-and-sway`. Changes the choice of sources in [the ruling rework](2026-12-22-bet-din-ruling-rework-plan.md) (phase 2) and how often the steps of [the five-step ruling](2026-12-28-five-step-ruling.md) come up; the steps, their points and their scaling stay. [Three ways of arguing](2026-12-29-bet-din-ways-of-arguing.md) replaces the line on what study adds, and an AI judge looks at his books. On the branch `bet-din-half-study` the forty cases have no source screen: the answer cites its own book.

# Answers with topics, persuasion that sways, and choices that show what they do

Daniel found that the best choice in a case was always obvious, and that his books and his choices did not matter enough. A book added the same points to all three answers, the other judges ignored what he argued, and an answer did not say what it would do.

## What a player sees

- **Each answer rests on a topic.** Its button's hover says "Rests on Divorce and the agunah. Your study adds +25.", or "You have read nothing on this." The source screen then offers the books that treat that topic. Another answer may rest on a matter he knows better.
- **Each answer says what it does.** The same hover lists the gains and costs under "If the court rules this way:", in full, and adds that a strong ruling lowers the cost and a weak one lowers the gain. A guest judge is told whose gains and costs they are.
- **A judge who persuades sways those who speak after him.** Nothing shows it until the verdict, where a judge of the computer's who gave the same answer is said to do so "following my argument" or "following Shlomo's argument".
- **A book keeps its record.** Its hover in the library and the ledger says "Has carried 5 rulings at court, 2 of them exceptional". Nothing shows before the first.

## The topics

An answer's topic is the `topic` field in `scripts/kehillah_din_ruling_cases_data*.py`, with a line of reason where it is not obvious. `CASE_TOPICS` in `scripts/kehillah_din_topics.py` is now made from them (one to three topics to a case) for the forty; the 77 older cases keep their pairs in `OLDER_CASE_TOPICS`. Books are tied to topics as before, so a book written in play needs nothing.

A star marks a topic from outside the case's former pair.

| Case | Answer 1 | Answer 2 | Answer 3 |
|---|---|---|---|
| 2 | divorce | divorce | marriage* |
| 4 | divorce | divorce | marriage* |
| 5 | scribal | sorcery | damages* |
| 7 | captives | captives | charity |
| 11 | kashrut | kashrut | kashrut |
| 13 | oaths | property | property |
| 14 | kashrut | kashrut | charity* |
| 15 | niddah | niddah | charity |
| 16 | maintenance | inheritance | procedure* |
| 18 | charity | charity | charity |
| 21 | prayer | prayer | prayer |
| 23 | maintenance | maintenance | divorce |
| 27 | loans | witnesses | charity* |
| 28 | taxes | kingdom* | taxes |
| 29 | charity | offices | charity |
| 31 | prayer | prayer | synagogue |
| 32 | charity | charity | charity |
| 33 | neighbours | neighbours | damages |
| 37 | oaths | damages* | trade |
| 44 | prayer | prayer | schools |
| 47 | synagogue | synagogue | synagogue |
| 61 | damages* | property | scribal |
| 66 | gentile_wine | festivals | gentile_wine |
| 67 | high_holy_days | high_holy_days | high_holy_days |
| 68 | trade | shabbat | charity* |
| 69 | cherem | cherem | prayer |
| 72 | pesach | pesach | damages* |
| 74 | wages | scribal | wages |
| 75 | festivals | neighbours | neighbours |
| 76 | fasts | prayer | synagogue* |
| 79 | witnesses | witnesses | procedure* |
| 80 | procedure | procedure | trade* |
| 100 | kingdom | procedure | loans* |
| 105 | witnesses | sorcery | sorcery |
| 106 | maintenance | captives | captives |
| 109 | converts | witnesses | captives* |
| 114 | converts | converts | marriage |
| 115 | kashrut | tithes | charity* |
| 116 | impurity | impurity | neighbours |
| 117 | lineage | marriage | witnesses* |

Six cases rest on one topic for all three answers (11, 18, 21, 32, 47, 67): there the choice of answer does not change what his books are worth.

A passage is shown only when the judge cited the volume it stands in. Twelve passages stand in a volume that does not treat their answer's topic, and cannot show. Eight could not before; the topics cost four more (16 answer 1 traditional, 44 answer 1 innovative and answer 3 traditional, 61 answer 3 innovative) and gave one back (100 answer 2). `test_kehillah_din_topics.py` lists them.

## The sway

In the options of the second and third judge, for each earlier judge who persuaded for that same answer:

| Script value | Weight | When |
|---|---|---|
| `kehillah_din_sway_held` | +30 | his argument held |
| `kehillah_din_sway_exceptional` | +60 instead | it was exceptional |
| `kehillah_din_sway_unread` | +15 more | from a book the judge choosing has not read |

An answer starts at 30, with 20 more for each trait that favors it. The sway comes after those and before the x0.25 of each trait against it. The game's own notes do not say that it applies the modifiers in the order written; a comment in one vanilla event (`laamp_base_contract_scheme_events.txt`, "Place this after the factor") relies on it. If it does not hold, the trait against an answer would weigh less on a swayed judge, and nothing else would change.

`scripts/kehillah_din_sway_sim.py` plays 40,000 sittings of three cases with the game's own numbers and the forty cases' traits. How skilled and well read the judges are is assumed (`BENCHES`). Percent:

| | Weak | Narrow | Sound | Strong | Excellent | Failed | Adequate | Strong | Landmark | The head's answer wins |
|---|---|---|---|---|---|---|---|---|---|---|
| Ordinary judges, before | 58.0 | 11.7 | 22.4 | 7.1 | 0.9 | 32.2 | 61.1 | 5.9 | 0.8 | 71.2 |
| after | 55.7 | 11.0 | 23.3 | 8.5 | 1.6 | 28.2 | 62.9 | 7.5 | 1.4 | 71.7 |
| Ordinary judges, a player presides, before | 52.5 | 9.8 | 27.4 | 9.0 | 1.3 | 23.7 | 65.2 | 9.4 | 1.7 | 72.0 |
| after | 49.8 | 9.0 | 28.2 | 10.8 | 2.1 | 20.1 | 65.4 | 11.8 | 2.8 | 73.8 |
| Learned judges, a player presides, before | 34.4 | 5.1 | 38.0 | 18.0 | 4.5 | 6.4 | 58.6 | 25.2 | 9.8 | 71.7 |
| after | 31.9 | 4.5 | 36.2 | 20.0 | 7.3 | 4.9 | 53.1 | 27.4 | 14.6 | 73.8 |
| A great scholar plays with learned judges and a prepared court, before | 18.8 | 5.0 | 43.2 | 25.4 | 7.7 | 1.3 | 38.6 | 36.9 | 23.3 | 73.2 |
| after | 15.9 | 4.2 | 39.1 | 28.3 | 12.6 | 0.7 | 29.7 | 35.3 | 34.3 | 77.4 |

With ordinary judges a landmark docket is about one point likelier, well inside the ten that were allowed, so the numbers stand. The strongest court gains eleven. There 20, 40 and 10 instead would give 31.7 percent landmarks.

"Before" is the same court without the sway. It already has the topics, so the table does not measure change 1.

## How it is built

- **The pick.** `kehillah_din_case_<N>_pick_effect` reads the answer just given and picks among the books on its topic. The points on the answer screen come from the same effects as those on the source screen (`kehillah_din_study_preview_effect`), before the limits of 5 and 95. They are kept on the player for 60 days.
- **The sway.** `kehillah_din_sway_modifiers.txt`, `kehillah_din_sway_triggers.txt`. Whom he followed is `kehillah_din_vote_<seat>_follows` on the activity, set in the option and cleared with the seat's vote. An exceptional argument is named before one that only held, and an earlier seat before a later.
- **What an answer does.** Each answer is its own generated effect, `kehillah_din_case<N>_answer_<P>_effect`, which the ruling runs and the option shows. In the option the temporary scope `kbd_outcome_preview` makes the two factors 1, so the last case's strength is never read. Every case's own effects were read as previews: each shows a line of text and keeps its rolls hidden, so none needed another line. The husband of case 2 comes home "if he is alive after all".
- **Whose opinion.** The visible opinion lines now name the holder of the convening title instead of the event's root. In the ruling those are the same person; for a guest judge reading the option they are not.
- **The verdict's two files** (`kehillah_din_verdict_custom_loc.txt`, `kehillah_din_verdict_l_english.yml`) were changed by hand, as on 2026-12-28, because `kehillah_generate_verdict_screen.py` stops at its count of cited books. Its source has the same change. Its output with the count set aside was compared with the files: the only differences left are the rows for books written in play, which another script adds.
- **A book's record.** `scripts/kehillah_book_court_record.py`, a generator of its own, so that the catalog's stays as it was. Two judges who carry one ruling from the same book count once. Sittings off the map argue nothing and count nothing.

## Side effects

- Letters of question (sheelot) borrow the topics of cases 1 and 2. Case 2 is now divorce and marriage, before divorce and witnesses, so a letter on it counts slightly different books.
- An AI judge still chooses an answer by temperament alone, without looking at his books.

## Not built

Refusals and appeals by the losing party, and higher stakes, as Daniel decided.

## To look at in the game

1. `event kehillah_din_argument_debug.3`, then convene. It limits the docket to cases 2, 7, 18, 33, 44 and 117; `.4` clears it. `.6` to `.10` give other cases.
2. On an answer's hover: the topic, the points, the gains and costs. Is it too long? Choose an answer whose points you noted: the best source's chance should be higher than "without a source" by about that much, unless it reached 95.
3. Answer from a topic you have studied, then from one you have not. The books offered should differ.
4. In the second case, after a strong or weak ruling in the first: the amounts on the hovers should still be the full ones, and those on the ruling's closing option should be scaled. If the ruling's amounts are always full, `kbd_outcome_preview` has leaked.
5. The verdict after you persuaded and a later judge agreed: "for the same ruling from ..., following my argument." Then a sitting where you failed: no such clause.
6. The hover on a book you won with: "Has carried 1 ruling at court".
7. As a guest judge in another town's court: the header names the head of that court, and the opinions are of that head.
8. `error.log` after a sitting: nothing about `kehillah_din_study_`, `kehillah_din_vote_`, `kbd_outcome_preview` or `kehillah_book_carried`.
