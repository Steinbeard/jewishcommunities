# Synods, the Gaon's rulings and the Sanhedrin: the build

**Status:** BUILDING. Stages 1 and 2 are built and checked in source (2026-12-24). **Nothing here has been played yet.**
Stages 3 to 6 are not started. The spec is
[here](../spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md); this note says what the code does and where it departs.

**Replaces** the build described in [Synod consolidation](../spec/2026-11-26-synod-consolidation.md) and the vote parts of
[V46](../spec/v46-the-sanhedrin.md). The Synod is no longer an intent of the Bet Din.

## What a player sees now

- **Two activities,** a Synod and a Session of the Sanhedrin, in the activity list of whoever may call one. The Bet Din is a court
  again and mentions neither.
- **One question.** When the letters go out, the host picks a matter that is waiting, or raises his own: belief, practice or a ban.
- **Sides in a panel** beside the activity window: For, Undecided, Against. Each face shows his score and why. An undecided one also
  shows the chance that he votes for it.
- **Two debates,** each with one choice: argue from the sources, speak with one of them, call in a favor, answer the opponent (second
  debate only), or put the question off. Then the vote.
- **Matters** wait on the rite, three at most, for ten years. A leader can bring one to the head of his rite. The head gets an alert.

## Stage 0: probes

Written in `events/kehillah_sitting_debug_events.txt`, **not run**. None of the spec's section 14 has an answer from the game yet.

| Question (spec 14) | How to see it | Answer |
|---|---|---|
| Our copy of the side panel shows and updates | Host a Synod, open the activity window | open |
| Three lists fit | The same | open |
| The landed stand-in hands over to an AI head | `event kehillah_sitting_debug.7`, wait a few weeks, search `debug.log` for `KEHILLAH_SITTING AI HANDOFF` | open |
| Leaders in each rite in 867, 1066, 1178 | `event kehillah_sitting_debug.1` in each start | open |
| Supporters pass to an heir | Belongs to stage 6 | open |
| A sitting with the old Synod intent survives the update | Load a save made during one | open |

If the panel fails, the sides are still named in the event text and the roll call.

## Stages 1 and 2: how it is built

| Part | Where |
|---|---|
| The two activities and all the sitting's events | `scripts/kehillah_synod_build.py` writes them. Edit it, never its output. `--check` compares |
| A motion: what is asked, who takes which side, the vote, what changes | `kehillah_motion_*` triggers, values and effects. The variables are explained at the top of the triggers file |
| Matters | `kehillah_matter_effects.txt`, the interaction, the alert |
| The course of a sitting and the AI's sittings | `kehillah_sitting_*` |
| Every number | `common/script_values/kehillah_motion_values.txt` |
| The choice of tenet | `scripts/kehillah_reform_build.py`, as before |
| The panel | `gui/activity_window_widgets/kehillah_sitting_sides_widget.gui`, its own file. No vanilla file is replaced |

**A motion sits on the activity that carries it** and is read through `scope:kehillah_motion`. The Gaon's gatherings will carry
theirs in the same way in stage 4.

**A step of persuasion is worth exactly what was lacking.** Moving a delegate from Undecided to For adds the points he was short of, so
his hover shows one number for the debate and the sides always follow from the score.

**The AI's Synods** go through a landed stand-in, like its Bet Din, because the engine never plans an activity for a landless host.

**Fixed on the way**
- When the Sanhedrin lapses, every rite of the faith gets its doctrines back. The old effect named four and missed two.
- A ban target is found by rite, not by region.
- A book controversy queues a tenet only when one book wins outright.

**Removed**
- The Synod and Sanhedrin intents, and the text, flags, values and triggers of the motions that could no longer be put.
- `scripts/kehillah_synod_agenda_build.py` and `kehillah_synod_vote_build.py`. They wrote the agenda pages and vote effects that are
  gone, and running them would have brought those back. `kehillah_synod_build.py` replaces both.

## Departures from the spec

| Spec | Built | Why |
|---|---|---|
| Stages 1 and 2 are separate | Built together | The vote needs the sides, so a first version without them would have been thrown away |
| "Argue from a book" names your best book; three delegates move for an Authoritative one | "The sources are with me." Two move, no book is named | Naming it needs a generated list by subject. It comes with stage 3, which gives books their place in the score |
| A narrow win on a grave question may open a Machloket | The leading opponent holds a grudge and moves toward rivalry | A Machloket is about a book, and these questions aren't yet. Look again in stage 3 |
| Each side's leading community sways the undecided | The host's, and the leading opponent's | The host always leads his side |
| The Sanhedrin's rulings reach every rite | A tenet permitted or forbidden does. A practice changes in the Nasi's own rite | The rites accept or resist in stage 5 |
| A leader brings a tenet he likes | He must know it. The head who takes the matter up need not | Otherwise nobody could bring a head anything new |

## For Daniel

The ten choices in the spec's section 13 are still open. These came up in the build:

1. **A head alone can't ban a community's leader.** The button says to call a Synod instead. A Gaon, the head of the faith and the
   Nasi still can.
2. **What binds the whole faith takes two thirds** of the votes. Everything else takes a majority.
3. **The art is borrowed** from the Bet Din and the Kallah: activity pictures, headers and phase icons.

## What to play

Use a test save. `event kehillah_sitting_debug.2` makes you the head of your rite with prestige, and `.3` puts two matters before it.

1. **Call a Synod** from the activity list. The agenda shows the waiting matters first. Pick the practice.
2. **The letters:** the option closes the agenda and the delegates travel.
3. **The opening:** the panel lists everyone on a side, and the counts in the text match it. Hover three faces.
4. **First debate:** speak with one delegate. Win or lose, he moves only on a success, and a toast names him.
5. **Second debate:** the opponent has a portrait. Answer him.
6. **The ruling:** the count, the roll call on hover, and the practice changed in the faith window.
7. **Call another at once:** it is greyed out with the reason.
8. **A tenet with the rite full:** you are asked what gives way, and only that one leaves.
9. **A ban** on a leader (`.3` makes one).
10. **Put one off:** no vote, and the matter is still there.
11. **As an ordinary leader:** right-click the head of your rite, Bring a Matter. Then attend his Synod: you are asked for your side.
12. **The Bet Din:** a full sitting, with no trace of a Synod.
13. **`error.log`** after each, above all while an option's tooltip and the panel are open.

## Checks

- xTiger, this commit against the one before it: no new report. A fault planted in the debug events was caught, so the new files
  are read.
- Tests: the suite's remaining failures are all in the last commit as well. `test_kehillah_synod_consolidation.py` was rewritten for the new build.
