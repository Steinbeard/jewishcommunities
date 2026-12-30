# The Bet Din case flow: what the judge has studied, a prototype for three cases

**Status: rebuilt 2026-12-30, then given a book picker and the panel of the bench the same day, on the branch `bet-din-picker` (cut from `bet-din-dayyanut`). Linted: no new xTiger reports. Played in a test game. The case flow is reached only from the console; the Dayyanut track, the authority multiplier, the lines on the opening and closing screens and the domain view tag are in the ordinary game too.**

The first version is recorded in [its play-test](../argument-flow/index.html). Daniel's verdict was that studying a reading only gave a better chance of convincing a colleague, if one disagreed. Then every reading you had studied on a case's topic did something visible in every case, and the game offered up to three books. Daniel's verdict on that: we lost some agency over choosing sources. Now you choose the book yourself, in a slot above the answers, and the readings that act are the ones you have studied **in that book**.

## How to play it

Use a **test save**: the commands change what your character has read and more. A full restart is needed first (new texts, a new trait track). You must be the one who convenes, and the other two judges must not be players.

1. `event kehillah_din_flow_debug.1` turns the flow on. It lifts the wait between sittings and, while it is on, the charter's limit on the court's authority.
2. Choose a judge:

| Command | The judge |
|---|---|
| `event kehillah_din_flow_debug.2` | Deep Iyyun and nothing else: Learning 31, Minhag Ashkenaz, Iyyun III on every topic |
| `event kehillah_din_flow_debug.5` | All three readings at different depths (table below), Learning 20 |
| `event kehillah_din_flow_debug.6` | Lightly read: Learning 10, the Mishnah read but not studied, Pesak I on Talmud Bavli Nezikin |

   Each of these makes the character forget every other book. Skip them to play your own judge.

3. `event kehillah_din_flow_debug.3` adds a little-known book, the Tosefta, to any of them. It is lowered to Obscure in your rite, because no book is Obscure at the start in a Rabbanite rite.
4. The court's authority: `.7` Ignored (15), `.8` Heeded (40), `.9` Respected (60), `.10` Revered (85).
5. `event kehillah_din_flow_debug.11` sets every tally of the judge's name to 2 of 3, so the next ruling earns a name.
6. Convene a sitting. Its cases are the refugees (32), the missing scroll (61) and the funeral (116).
7. `event kehillah_din_flow_debug.4` turns the flow off. What the other commands gave stays.

What `.5` knows, one book each:

| Book | Answers it covers | Pesak | Iyyun | Aggadah |
|---|---|---|---|---|
| Talmud Bavli Nezikin | refugees, all three; scroll, first and second; funeral, third | I | III | II |
| Talmud Bavli Moed | scroll, third | II | I | III |
| Talmud Bavli Niddah | funeral, first and second | III | II | I |

## The screens

1. **Judgment.** The case, a slot for the book you cite, and three answers.
   - The empty slot is a dashed square with a grey book. A click opens the list of every book you have read that covers at least one of the three answers. Each row gives the book's picture, name, kind and standing, what you have studied in it, and which answers it covers.
   - A click on a row puts the book in the slot. The answers that it covers turn gold. A click on the filled slot opens the list again; the cross, or *Cite no book*, empties it.
   - Each answer's hover says what citing the book there will do: your readings in it, *For the ruling*, *For you*, and what it is worth against a colleague. With an empty slot it says that you cite no book, that none of your readings acts, and how many books you have read that cover this.
   - If you give an answer that the book in the slot does not cover, you cite no book. The hover says so first.
2. **Bench**, only if a colleague disagrees. What each colleague would rule, how the vote stands, his objection, and four buttons: argue it out, an arrangement, stand by your answer, yield.
3. **Verdict.** What happened, told; its button lists everything the ruling did.

**The Bench**, a panel beside the window on all three screens, made from the Synod's (*Where They Stand*). Its sides are the three answers, each in its own color, with the judges who stand with it. The bar on top has one cell for each vote, and the line under it names the answer that has a majority.

- The two colleagues are on it from the start of the case. That is honest: the script settles what each of them would rule when the case is drawn, before you choose anything.
- You are under *Not decided yet* until you answer. After the bench screen, a colleague who came over has moved, and so have you if you yielded.
- The number on a judge is the strength of his case; its hover lists what it is made of. Yours changes as soon as you put a book in the slot.
- It stands beside the event window because the activity window, where the Synod has its panel, is not on screen while a case's events are open.

## The rules

### What study does

Your depth in each reading, in the book you cite. Another book you have studied more deeply does not count. A book you have only read can be cited, but none of its readings acts. Grades stop at III. Tradition counts as Pesak.

| | I | II | III | If outvoted |
|---|---|---|---|---|
| Pesak | court authority +2 | +4 | +6 | nothing |
| Iyyun | Dayyanut experience +3 | +6 | +10 | the same |
| Aggadah | the loser accepts: no grudge | and the two parties are reconciled | and the loser becomes your friend | nothing |

- *Reconciled* is the "Settled Our Dispute" opinion both ways (+25), and an end to a grudge or rivalry between them. A loser who cannot become a friend (already one, or an enemy) is grateful instead (+20).
- Nothing applies if you rest on no book or yield.
- A judge who is not ordained banks the Dayyanut experience until he is.

### The source

| | For the ruling | For you |
|---|---|---|
| Authoritative and above | one step stronger | nothing more |
| Popular, Celebrated, Esteemed | 3% fewer cases waiting, times the authority | prestige +75 if it carries, -50 if not; the book's reception +5 or -5 |
| Obscure | nothing | prestige +150 or -100; reception +10 or -10; 2 toward *Judge of Forgotten Books* |

*Carries* means that your answer had at least two votes.

### The bench

**The strength of a judge's case** (`kehillah_din_flow_case_value`, one value for all three judges) = 15, plus half your Learning points (0 to 15), plus the sitting's preparation bonus or lay judge's penalty as elsewhere, plus the source, plus 10 for your teacher's book or your own, plus 5 for each grade of each reading in the book he cites. A colleague argues from the book he has read that does most for him on the topic of his answer, by the same rules. Only you prepare a sitting.

**Argue it out** = 40, plus the strength of your case, less the strength of the colleague's. Never under 5% or over 90%. The panel and the chance read the same two numbers. Before the panel, the chance was the strength of your case alone; a colleague at 40 leaves it as it was, a weaker one is easier to convince and a stronger one harder.

| Source | Points | Of the failures, how many put him off |
|---|---|---|
| Authoritative and above, or he has read it | +10 | 20% |
| In between | +15 | 40% |
| Obscure | +25 | 70% |
| No book | 0 | 40% |

A colleague who is put off thinks less of you, and the ruling is a step weaker.

**An arrangement** = 20 plus one and a half times your Diplomacy or Stewardship points (0 to 45), so at most 65%. The price is paid whether or not it works: a medium sum of gold (vanilla's `medium_gold_value`) from the chest or your own purse, or 100 prestige.

| Case | First answer | Second | Third |
|---|---|---|---|
| Refugees | Buy more grain now. (Stewardship, chest) | Write to the next town. (Diplomacy, prestige) | Take a family home myself. (Diplomacy, purse) |
| Scroll | Order a new scroll. (Stewardship, chest) | Write to their elders. (Diplomacy, prestige) | Pledge my own silver. (Stewardship, purse) |
| Funeral | Go and ask him myself. (Diplomacy, prestige) | Buy an hour of quiet. (Stewardship, chest) | Pay the carpenter myself. (Stewardship, purse) |

**Yield**: -50 prestige, the colleague is grateful, and your study and book do nothing.

If both colleagues disagree, the one in the second seat argues and is the only one who can be won.

### The strength of the ruling

Three votes strong, two sound, a three-way split weak. One step stronger for a well-known book, if the ruling is yours. One step weaker if you were outvoted or yielded, and one if a colleague was put off. So outvoted is narrow, and yielding gives a sound ruling at best.

### Authority

| | Ignored | Heeded (25) | Respected (50) | Revered (75) |
|---|---|---|---|---|
| Of the usual number of waiting cases, a ruling settles | 80% | 90% | 100% | 125% |

This is one shared value, `kehillah_court_relief_scale_value`, so **ordinary sittings and off-screen courts use it too**. The authority before the ruling counts. The flat extra relief of a landmark sitting is not multiplied. The charter's limit is unchanged: 49 in the lord's courts, 74 with royal appeal or arbitration.

It is shown on the opening screen (*The Court Is Seated*), on the closing screen, and in the domain view as a fourth square, Court, between Pressure and Danger, with a hover (the four squares are 62 px wide).

### The judge's name

Only a ruling that is your own answer counts. Each reading that took effect adds 1, an Obscure book adds 2, and every kind you did not use loses 1. A tally runs from 0 to 5. At 3 you get the name. You keep it until another kind reaches 3 and is ahead of it. One name at a time.

## Dayyanut

A fourth track on the Rabbi trait, at 30, 65 and 100. All Rabbi experience from the Bet Din now goes to it; before, it went to Talmudics:

- the three judges, if ordained: excellent 4, strong 3, sound or narrow 1, weak 0 (3 and 1 in the older hand-written cases);
- ordained guests who followed a case: 1, or 2 if they agreed.

The experience already earned in Talmudics stays there.

## Names, to change as you like

In `QUALITY` and `NAMES` at the top of `scripts/kehillah_generate_din_flow.py`.

| Readings | The ruling |
|---|---|
| Pesak | a firm ruling |
| Iyyun | a searching ruling |
| Aggadah | a gentle ruling |
| Pesak and Iyyun | a reasoned ruling |
| Pesak and Aggadah | an even-handed ruling |
| Iyyun and Aggadah | a thoughtful ruling |
| All three | a masterful ruling |

| Kind | The judge | Placeholder effect |
|---|---|---|
| Pesak | Decisive Judge | monthly piety +5% |
| Iyyun | Searching Judge | Learning lifestyle experience +10% |
| Aggadah | Peacemaking Judge | general opinion +3 |
| Obscure books | Judge of Forgotten Books | monthly prestige +10% |

## Placeholders and spoofs

- Nothing reads the Dayyanut track yet.
- Dayyanut's icon is the base game's scales, resized. Its bonuses are a first real set, not balanced: same-faith opinion +5 and 5% less stress at 30; the same again with courtier and guest opinion +5 at 65; Diplomacy +1, Stewardship +1 and prestige +0.5 a month at 100.
- The effects of the four names, and three rulings as the number needed.
- While the flow is on, the charter's limit on authority is lifted for every court.
- The Tosefta's standing in `.3`, and the study given by `.2`, `.5` and `.6`. The flow itself reads real study data.

## Files

- By hand: `common/scripted_effects/kehillah_din_flow_effects.txt` (the rules), `common/scripted_triggers/kehillah_din_flow_triggers.txt`, `common/script_values/kehillah_din_flow_values.txt` (the numbers), `common/modifiers/kehillah_din_name_modifiers.txt`, `events/kehillah_din_flow_debug_events.txt`.
- Case texts: `flow=dict(...)` on the nine answers in `scripts/kehillah_din_ruling_cases_data_d.py`, `_e.py` and `_f.py`.
- Generated by `scripts/kehillah_generate_din_flow.py`, then `scripts/kehillah_din_headings.py`: the events, the generated effects, the custom localization, the texts, and for the picker `common/scripted_guis/kehillah_din_flow_generated_gui.txt` (one click per book) and `common/script_values/kehillah_din_flow_generated_values.txt` (what a row says).
- The picker by hand: `gui/kehillah_din_flow_picker.gui` (slot, list, gold ground), `gui/event_window_widgets/event_window_widget_kehillah_din_flow_source.gui`, and the window `gui/event_windows/kehillah_din_flow_event.gui`, a taller copy of the game's `character_event` window. Compare that copy with the game's after an update.
- The panel of the bench: `gui/kehillah_din_flow_bench_panel.gui`. It reuses the types of `gui/activity_window_widgets/kehillah_sitting_sides_widget.gui`, in which a delegate's number, its hover and the list's item are now blocks that can be replaced; the Synod's own panel is the same as before.
- The empty slot's picture: `scripts/kehillah_din_source_slot_art.py`.
- Tests: `scripts/test_kehillah_din_flow.py`.

## How the choice is kept, and what updates while a screen is open

Found in a test game, 1.21.2:

- **An option's hover is built anew each time you point at it.** After a click in the picker, the next hover reads the new variables, so the hovers need nothing special.
- **The interface reads player variables live.** The slot, the list and the gold under the answers change at once. The gold is a widget behind each option button in our own event window; the game's window has no place for it.
- A person's name on an option button opens that person's card instead of the button's hover. Names on buttons therefore use `GetFirstNameNoTooltip`.

- The book is `kehillah_din_flow_book` on the player, set by a scripted GUI. It can change only while he has not answered, and only to a book on the list. It is cleared when a case is drawn and when it ends, with the list.
- The AI never sees these events: the flow is for the head of the court, a player, with the console mark set.

## What to look at when it is played

- Whether 40 is the right even match: with a good book against a weak colleague the chance is soon 90%.
- Whether an answer's hover on the first screen is too long with all three readings.
- Whether the bench text fits its box when both colleagues object.
- Whether a greyed arrangement gives its reason, and whether only one arrangement shows.
- Whether the four narrower squares in the domain view fit their text, and whether the standing text beside them is cut off.
