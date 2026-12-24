# Synods, the Gaon's rulings and the Sanhedrin: the build

**Status:** BUILDING. Stages 1 to 4 are built and checked in source (2026-12-24). **Nothing here has been played yet.**
Stages 5 and 6 are not started. The spec is
[here](../spec/2026-12-24-synods-gaonic-rulings-and-the-sanhedrin.md); this note says what the code does and where it departs.

**Replaces** the build described in [Synod consolidation](../spec/2026-11-26-synod-consolidation.md) and the vote parts of
[V46](../spec/v46-the-sanhedrin.md). The Synod is no longer an intent of the Bet Din.

## What a player sees now

- **Two activities,** a Synod and a Session of the Sanhedrin, in the activity list of whoever may call one. The Bet Din is a court
  again and mentions neither.
- **One question.** When the letters go out, the host picks a matter that is waiting, or raises his own: belief, practice, a book or a ban.
- **Sides in a panel** beside the activity window: For, Undecided, Against. Each face shows his score and why. An undecided one also
  shows the chance that he votes for it.
- **Two debates,** each with one choice: argue from the sources, speak with one of them, call in a favor, answer the opponent (second
  debate only), or put the question off. Then the vote.
- **Matters** wait on the rite, three at most, for ten years. A leader can bring one to the head of his rite. The head gets an alert.
- **Books can be received.** A rite can make a book it already rules by one of its foundations, or give one up.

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

## Stage 3: the canon

A rite can receive a book that is Authoritative there once three of its living rabbis have mastered it and nobody is disputing it. The
book then stands as Foundational in that rite. Giving it up returns it to where it stood.

| Part | Where |
|---|---|
| The rules, the choice of a book, what receiving one does | `kehillah_canon_effects.txt` and `kehillah_canon_triggers.txt`, by hand |
| What depends on the single work | `scripts/kehillah_canon_build.py` writes `kehillah_canon_generated_effects.txt`. Run it after the catalogue |
| Foundational standing | The two standing values, through `scripts/kehillah_library_catalog.py` |
| The book's name in text | `KehillahWorkIn_<scope>`, the helper that books written in play already use |

- **One list on the rite,** `kehillah_canon_received`, replaces the variable per work (`kehillah_canon_<work>`) that the standing values
  read and nothing ever set. Old works and books written in play go in the same list.
- **What qualifies** is worked out once a year into `kehillah_canon_ready`. The agenda offers three of them at a time, first those the
  host has mastered himself, and one received book to give up.
- **Sides:** a delegate leans For if he has mastered the book, if it was written in his community, or if it argues for his tenets. The
  same reasons count Against when it would be given up.
- **Where it was written,** the community's Greatness record already counts its books by standing, so the book is worth more there from
  that day. The leader gets a letter if he is a player, and so does a player of the author's family.
- **A received book starts no Machloket.** A book given up by a narrow vote may.
- **A narrow missing-book cost:** a library is marked down for each Foundational book it lacks, so a received book becomes one that every
  community of the rite needs.
- **Argue from the sources** now names the weightiest book the speaker has mastered on the question. If his rite rules by it, three of
  the undecided come over instead of two.

**A trap:** the lines that name a work in a scope must stay in `kehillah_book_object_l_english.yml`. `kehillah_open_book_gui.py` rewrites
them anywhere else into text that calls itself.

## Stage 4: the Gaon's rulings

**In play.** The head of a geonic rite can rule for it, alone, at his Kallah or at the Assembly, once in ten years. He picks a waiting matter
or a question of his own, hears the first row and the other academy, and sees who would refuse. The ruling binds at once. Each community
then follows or refuses for up to five years, and he can win refusers over one by one.

| What | Where |
|---|---|
| Who may rule, who is asked, what the variables mean | `common/scripted_triggers/kehillah_reception_triggers.txt` |
| Every number behind an answer | `common/script_values/kehillah_reception_values.txt` |
| Weighing, ruling, the yearly look, how it ends | `common/scripted_effects/kehillah_reception_effects.txt` |
| The events `kehillah_reception.0001` to `.0021` | `scripts/kehillah_reception_build.py` writes them |
| Seek Assent | `common/character_interactions/kehillah_assent_interactions.txt` |
| The alert for a refuser | `common/important_actions/kehillah_matter_actions.txt` |
| The Assembly in exile, and its names | `kehillah_olives_in_exile_trigger`, `kehillah_assembly_custom_loc.txt` |

**How it runs.**
1. At the Kallah's last scene, or on the Mount after the calendar, "I will rule" opens the Synod's own agenda (`kehillah_sitting.0100`).
   Bans and calling it off are hidden there.
2. `kehillah_motion_put_effect` sends a Gaon's question to `kehillah_reception.0001` instead of to a debate.
3. While he weighs it, the motion is on the gathering. When he rules it passes to the rite, because the gathering ends.
4. The ruling belongs to the academy's title, not to the man. If he dies, his successor inherits the refusers and the alert.
5. AI leaders answer at once. A player gets a letter. Each year refusers whose reasons have changed come round.
6. After five years, or as soon as nobody refuses, it closes: kept, settled, standing or overturned.

**The forecast is the vote.** The same value decides both, so nobody surprises him except a player, and anyone the other Gaon sways later.

**The Assembly** can now be held in exile, with its own name, no procession and no pilgrims' gifts, and AI Gaonim hold it through the
Kallah's stand-in, called in August.

**A ban is not a ruling.** A Gaon can read one out at either gathering on a leader who is deep in Niddui. It uses no rest and nobody votes on it.

## Departures from the spec

| Spec | Built | Why |
|---|---|---|
| Stages 1 and 2 are separate | Built together | The vote needs the sides, so a first version without them would have been thrown away |
| "Argue from a book" needs a book | Without one you can still argue from "the sources", and two move | Many heads have mastered nothing on a given question, and the choice would vanish for them |
| A narrow win on a grave question may open a Machloket | Only when a book is given up. On any other question the leading opponent holds a grudge and moves toward rivalry | A Machloket is always about a book |
| Anyone may ask to give a book up | Only a player does | An AI has no reason to, and it would undo what it had just done |
| Each side's leading community sways the undecided | The host's, and the leading opponent's | The host always leads his side |
| The Sanhedrin's rulings reach every rite | A tenet permitted or forbidden does. A practice changes in the Nasi's own rite | The rites accept or resist in stage 5 |
| A leader brings a tenet he likes | He must know it. The head who takes the matter up need not | Otherwise nobody could bring a head anything new |
| Hovering shows each leader's reasons for refusing | The forecast lists names; the reasons are in the Seek Assent window | Ten breakdowns in one tooltip can't be read |
| A favor buys the other Gaon's silence | Any way of winning him over does | He is one of the refusers, so Seek Assent already reaches him |
| A refuser's reasons can change either way | Those who follow leave only when the other Gaon speaks against it | Otherwise a ruling could unravel from ordinary changes of opinion |
| The ruling leaves the record with a loss | It enters the record only when kept, and an overturned one takes a gathering off | It would otherwise be counted before anyone had accepted it |
| Anyone who refuses stays a refuser | One who leaves the rite is dropped from the count | He is no longer asked |

## For Daniel

The ten choices in the spec's section 13 are still open. These came up in the build:

1. **A head alone can't ban a community's leader.** The button says to call a Synod instead. A Gaon, the head of the faith and the
   Nasi still can.
2. **What binds the whole faith takes two thirds** of the votes. Everything else takes a majority.
3. **The art is borrowed** from the Bet Din and the Kallah: activity pictures, headers and phase icons.
4. **AI Gaonim rule mostly when a matter waits,** and never when more than half would refuse. So an overturned ruling will nearly always be a
   player's.
5. **The number of communities matters.** In a rite with three others, one refuser is already more than a quarter, so the ruling can't settle.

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

**The canon.** `event kehillah_sitting_debug.8` runs the yearly look and logs how many books each rite could receive. `.9` makes three ready
in your rite, with every book written in play.

14. **Run `.8` in each start.** If no rite has a ready book in 1066 or 1178, three masters may be too many (`kehillah_canon_masters`).
15. **Run `.10`:** the log shows *Chovot ha-Levavot* at its old standing, at 9, and back.
16. **Put a book to a Synod.** Its name shows in the option, the letters, the debate and the ruling, for an old work and for one written
    in play. In the library it stands as Foundational afterward.
17. **Argue from the sources** as a rabbi with mastered books: the option names one that fits the question.

**The Gaon's rulings.** Play a Gaon who heads his rite: Pumbedita or Sura in 867, Jerusalem in 1066. `event kehillah_reception_debug.1` logs who
may rule, and later each community's answer and score.

18. **Hold a Kallah** and seat the learned in front. In the last scene choose to rule, and pick a question.
19. **The forecast:** the first row's leader and the other Gaon have portraits, and the hover lists who would refuse.
20. **Rule.** The faith window shows the change, and an alert appears for each refuser. The Kallah then ends by itself.
21. **Seek Assent** from the alert. The reasons add up, and a success removes the alert.
22. **Settle one:** `.4` leaves a single refuser; `.5`, then `.2`, closes it. With five or more other communities it settles, and the record names it.
23. **Overturn one:** rule again (`.6` rests the rite), `.3` makes everyone refuse, then `.5` and `.2`. The rite goes back to what it was.
24. **Let it rest** at the forecast: you are back at the letters and can still choose.
25. **As an ordinary leader,** get the letter, refuse, and check that the Gaon asks again within a few years.
26. **The Assembly in 1178** as the Gaon at Damascus or Giza: its name, no procession, no gifts intent, and a ruling before the names.
27. **An AI Assembly:** `event kehillah_kallah_debug.3`, then `.2` two months later.

## Checks

- Stage 4, xTiger against the last run of stage 3: one new report, false. A motion's subject can be a person, a tenet or a book, and the
  validator settles on one kind. No test fails that didn't before stage 1. `test_kehillah_reception.py` is new.

- Stage 3, xTiger against the last run before it: three new reports, all of them the validator not knowing variable maps. The catalogue
  and book generators, run in a copy, write the same standing values as the ones here. No test fails that didn't before.
- Stages 1 and 2, xTiger, this commit against the one before it: no new report. A fault planted in the debug events was caught, so the new files
  are read.
- Tests: the suite's remaining failures are all in the last commit as well. `test_kehillah_synod_consolidation.py` was rewritten for the new build.
