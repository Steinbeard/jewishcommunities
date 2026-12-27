# Synods, the Gaon's rulings and the Sanhedrin: the build

**Status:** BUILT, all six stages, and played on the same day (2026-12-24). [The test record](../testing/2026-12-24-synods-and-sanhedrin-live-test.md)
says what was seen, what was fixed and what nobody has reached yet. The spec is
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

- **The Sanhedrin rules for every rite, and each rite answers.** A rite that refuses keeps its old way until it comes round. When every
  rite keeps one ruling, the Nasi has done what the court was restored for.
- **The Sanhedrin has a road to it.** A scholar wins the assent of seven rabbis, by letter, by a vote or by a ruling. They stay with his
  successor, an opponent writes against him, and they are the first College when the court sits.

## Stage 0: probes

Written in `events/kehillah_sitting_debug_events.txt` and answered in the live test.

| Question (spec 14) | How to see it | Answer |
|---|---|---|
| Our copy of the side panel shows and updates | Host a Synod, open the activity window | Yes. Redrawn after the first look |
| Three lists fit | The same | Yes, up to thirteen delegates |
| The landed stand-in hands over to an AI head | `event kehillah_sitting_debug.7`, wait a few weeks, search `debug.log` for `KEHILLAH_SITTING AI HANDOFF` | Yes, within two weeks, though not every time |
| Leaders in each rite in 867, 1066, 1178 | `event kehillah_sitting_debug.1` in each start | open |
| Supporters pass to an heir | `event kehillah_sanhedrin_road_debug.2`, then let the leader die; search `debug.log` for `KEHILLAH_ROAD` | Yes, most of them |
| A sitting with the old Synod intent survives the update | Load a save made during one | open |

The sides are also named in the event text and the roll call.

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
| The entry for those who refuse | `common/important_actions/kehillah_matter_actions.txt`, in the current situation: alerts can't share an icon |
| The Assembly in exile, and its names | `kehillah_olives_in_exile_trigger`, `kehillah_assembly_custom_loc.txt` |

**How it runs.**
1. At the Kallah's last scene, or on the Mount after the calendar, "I will rule" opens the Synod's own agenda (`kehillah_sitting.0100`).
   Bans and calling it off are hidden there.
2. `kehillah_motion_put_effect` sends a Gaon's question to `kehillah_reception.0001` instead of to a debate.
3. While he weighs it, the motion is on the gathering. When he rules it passes to the rite, because the gathering ends.
4. The ruling belongs to the academy's title, not to the man. If he dies, his successor inherits the refusers.
5. AI leaders answer at once. A player gets a letter. Each year refusers whose reasons have changed come round.
6. After five years, or as soon as nobody refuses, it closes: kept, settled, standing or overturned.

**The forecast is the vote.** The same value decides both, so nobody surprises him except a player, and anyone the other Gaon sways later.

**The Assembly** can now be held in exile, with its own name, no procession and no pilgrims' gifts, and AI Gaonim hold it through the
Kallah's stand-in, called in August.

**A ban is not a ruling.** A Gaon can read one out at either gathering on a leader who is deep in Niddui. It uses no rest and nobody votes on it.

## Stage 5: the court and the rites

**Files:** `kehillah_sanhedrin_rites_triggers.txt`, `_values.txt`, `_effects.txt`, `_l_english.yml`, and events from
`scripts/kehillah_sanhedrin_rites_build.py`. The prefix is `kehillah_hc_`. (`kehillah_court_*` and `kehillah_ct_` belong to the lords' courts.)

**Where the ruling is.** While the College sits, the motion is on the activity, as at a Synod. When it carries, the motion moves to the court's own
title (`scope:kehillah_hc_court`), with three lists beside it: the rites that keep it, that refuse it, and that have yet to answer. It stays
there until the next ruling, or until the court falls.

**Who is asked.** Every rite with a community that the ruling would change. A ban is a question for the banned leader's rite only.
Permitting or forbidding a tenet still binds the whole faith by two thirds, and no rite is asked.

**What a rite says.** It keeps the ruling at 0 or more:

| Reason | Counts |
|---|---|
| Its head's opinion of the Nasi | -30 to +30; +100 when the Nasi heads it himself |
| Its rabbis in the College | +15 each, up to +45 |
| It holds Iyyun or Pesak | +20 |
| It holds Messianic Hope, Temple Service or Sacred Homeland, and neither of those | -20 |
| How far the ruling breaks with received practice | minus the question's controversy |

The opening of the sitting foretells each rite's answer, and names the reasons of those that would refuse. A player who heads a rite gets a letter instead.

**What refusing does.** Nothing changes in that rite. Its leaders and the Nasi think 15 less of each other for six years, and so do its head and the
heads of the rites that keep the ruling. It doesn't stack, and it goes when the rite comes round.

**Each year** (`kehillah_hc_yearly_effect`) every rite that refuses is asked again by the same count, so seating its rabbis or winning its head
over is how the Nasi brings it round. A player who refuses gets the letter again now and then.

**A split** (Daniel, 2026-11-15). In a rite that refuses, leaders who hold with the court may leave and found a rite that keeps the ruling. They are
members of the College, or think 20 or more of the Nasi and hold Iyyun or Pesak themselves. It takes three of them and a leader with the second level of
piety. The yearly chance is 2 for each year of refusal, plus up to 10 for their share, at most 25. A player in the old rite chooses whether to go.

**The last goal.** When no rite refuses or has yet to answer, a rite besides the Nasi's own took the ruling up, and every rite now keeps it,
`kehillah_sanhedrin_rites.0020` rewards him, and his community's record gets its largest single entry (250). Once for each court
(`kehillah_hc_one_law` on its title); after that such a ruling is a short message.

**The College.** While fewer than seven sit, the nearest rabbis beyond the court's reach are seated too, if they don't think ill of the Nasi. Their seats
don't lapse for distance (`kehillah_sanhedrin_from_afar`).

**Questions from every rite.** The agenda has a page for what the other rites ask, one rite at a time, and the practice page has one for asking the others to do as
the Nasi's own rite does. The Sanhedrin can be called for any of these, and the alert counts them.

**The session waits** up to eight months for its members, and opens when the last who accepted is there. Whoever can't arrive in that time never
comes, and Sana'a is seven months from Jerusalem. A closer College meets sooner.

**The rites stay one faith.** The engine makes a rite a faith of its own once it differs enough from the main one, and that is the Nasi's own after
the restoration. `kehillah_rite_kinship_effects.txt` brings back whoever still holds the Oral Torah.

**Marriage is the rites' own question.** Vanilla ends polygamy in the main rite by an event of its own. Every rite now carries the marks that hold
it off, in starts from the year 1000 on.

**Fixed on the way.** An author whose book several rites receive gets one letter, not one from each.

## Stage 6: the road to the Sanhedrin

**Superseded 2026-12-27** by [the founding](2026-12-27-sanhedrin-founding.md): the seven assents, the yearly letter, the opponent and the passing to a successor are gone.

**Files:** `kehillah_sanhedrin_road_*` (triggers, values, effects, hooks, modifier, alert, events, probes, text) and
`common/character_interactions/kehillah_road_interactions.txt`. The prefix is `kehillah_rd_`.

**Where it is kept.** On the seeker: a list of those who assented, a list of those who refused, and his opponent. Only a rabbi who could sit
in the College counts (`kehillah_rd_rabbi_trigger`, which the College's own test now uses). So a supporter who loses his community stops
counting at once, and the yearly look takes him off with a notice.

**Three ways to an assent:**

- **Seek Assent,** once a year, and once in three years for the same man. A favor makes it certain. It carries the same name as a Gaon's
  Seek Assent, and only one of the two shows on anybody.
- **A question for the rite,** *Shall ordination be given again, beginning with me?* At a Synod, everyone who votes for it assents, even if it
  fails. When a Gaon rules it, he and every community that follows assent. The rite itself doesn't change.
- **His own pupils.** Whoever he ordained and now leads a community assents within the year. `kehillah_grant_semicha_effect` records who
  ordained whom from now on, so nobody ordained before this update counts.

**What a rabbi weighs** (`kehillah_sanhedrin_road_values.txt`); he agrees above 0:

| Reason | Counts |
|---|---|
| Nobody has been ordained so for centuries | -60 |
| The seeker's standing and skill, as in a Gaon's Seek Assent | `kehillah_assent_persuade_value` |
| Opinion of him | -40 to +40 |
| Holds Oral Torah or Religious Law / waits for Heaven to restore the court | +25 / -25 |
| Friend / rival | +40 / -40 |
| Follows his rulings; learned from him | +30 each |
| Others have agreed | +5 each, up to +30 |
| Is more learned than he is | -2 a point, down to -30 |
| Is the opponent | -30 |

**What it gives on the way.** Prestige for each. At three, a lasting honor. At seven, the largest reward and an entry in the Greatness record (100).

**The opponent** is the most learned AI rabbi who refused, once three have assented. Every two years he writes to the supporter who likes the
seeker least, and the seeker answers him in public, writes to the supporter, calls in a favor, or lets him go. A man the seeker ordained never
wavers. When the opponent is won over or dies, nobody takes his place for eight years.

**It outlives him.** `on_death` leaves the names on his primary title for a year, and whoever gains the title takes them up. Those who think
ill of the successor fall away. An AI successor keeps them for whoever follows.

**The decision** shows every step, with the count so far and the names. From three assents until one comes from the Land, it lists the communities there and who leads them.
When the court sits, those who assented are seated first, wherever they live.

**Reaching the Land.** Petition for Land appears once somebody has assented. Each assent adds 3 to its odds, and a favor adds 30 and is used up. The
alert *A Seat in the Land* opens Weigh the Seat on a leader there who is sixty or ailing.

## Departures from the spec

| Spec | Built | Why |
|---|---|---|
| Stages 1 and 2 are separate | Built together | The vote needs the sides, so a first version without them would have been thrown away |
| "Argue from a book" needs a book | Without one you can still argue from "the sources", and two move | Many heads have mastered nothing on a given question, and the choice would vanish for them |
| A narrow win on a grave question may open a Machloket | Only when a book is given up. On any other question the leading opponent holds a grudge and moves toward rivalry | A Machloket is always about a book |
| Anyone may ask to give a book up | Only a player does | An AI has no reason to, and it would undo what it had just done |
| Each side's leading community sways the undecided | The host's, and the leading opponent's | The host always leads his side |
| Others may attend the College and speak | Only its members come | The sides panel and the vote are built for voters, and a guest who has no vote would have nothing to do |
| Leaders of rites that refuse and that keep a ruling dislike each other | Only the heads of those rites do. All leaders of a rite that refuses fall out with the Nasi | Every pair of leaders would be hundreds of opinions a ruling |
| A believer holds the winning office's gate tenets | Iyyun or Pesak, which are what a court of sages stands on | The Sanhedrin has no tenet of its own |
| Every rite must keep a ruling for the last goal | The same, but a ban doesn't count | A ban concerns one rite |
| A leader brings a tenet he likes | He must know it. The head who takes the matter up need not | Otherwise nobody could bring a head anything new |
| Hovering shows each leader's reasons for refusing | The forecast lists names; the reasons are in the Seek Assent window | Ten breakdowns in one tooltip can't be read |
| A favor buys the other Gaon's silence | Any way of winning him over does | He is one of the refusers, so Seek Assent already reaches him |
| A refuser's reasons can change either way | Those who follow leave only when the other Gaon speaks against it | Otherwise a ruling could unravel from ordinary changes of opinion |
| The ruling leaves the record with a loss | It enters the record only when kept, and an overturned one takes a gathering off | It would otherwise be counted before anyone had accepted it |
| Anyone who refuses stays a refuser | One who leaves the rite is dropped from the count | He is no longer asked |
| An alert when a seat in the Land falls open | When a leader there is sixty, ill or infirm | A seat never stands empty in this mod, so there is no moment to announce |
| One Seek Assent for both uses | Two definitions with one name | The reasons, the choices and the waiting times differ, and a ban has no place here |
| Those who vote for it assent | Also when the vote fails, but not without a quorum | They have said it in public either way |
| Nothing about the AI | AI leaders neither seek assent nor take either decision. They could restore the court before | An AI can't work toward seven assents yet, and this is the player's goal |

## For Daniel

The ten choices in the spec's section 13 are still open. These came up in the build:

1. **A head alone can't ban a community's leader.** The button says to call a Synod instead. A Gaon, the head of the faith and the
   Nasi still can.
2. **What binds the whole faith takes two thirds** of the votes. Everything else takes a majority.
3. **The art is borrowed** from the Bet Din and the Kallah: activity pictures, headers and phase icons.
4. **AI Gaonim rule mostly when a matter waits,** and never when more than half would refuse. So an overturned ruling will nearly always be a
   player's.
5. **The number of communities matters.** In a rite with three others, one refuser is already more than a quarter, so the ruling can't settle.

6. **A question of belief rarely reaches the last goal.** A rite that is full takes a new tenet only if it holds the one named to give way, so
   some rites can't be asked. A practice is the likeliest road.
7. **How easily rites refuse** is a guess: `kehillah_hc_*` at the top of `kehillah_sanhedrin_rites_values.txt`.
8. **No AI will restore the Sanhedrin any more.** If you want a world where it can happen without you, the AI needs a way to gather assent.
9. **How fast seven assents come** is a guess too. One letter a year and a Synod now and then should take most of a life, or two.
10. **A favor in the petition is always used** when your liege owes you one. There is no choice to keep it.

These came up in play:

11. **The last goal can come with the first ruling.** Three members came, all four voted for monogamy, the other two rites agreed at once, and the
    court had reached its end within half a year of its restoration. If that is too soon, the goal could ask for several rulings that all keep.
    Its reward now comes once for each court.
12. **The Nasi permits or forbids a tenet only with the College.** Vanilla's two decisions for it are hidden from him.
13. **The court falls at once** when another faith takes its county, or when a Rabbinic king takes it from the living Nasi. There is no time to win it back.
14. **A ruling never puts a rite outside the faith,** however far apart they grow. Only giving up the Oral Torah does.
15. **A rite that splits off** is named after its founder's town.
16. **A threat adds to persuasion** when you seek assent. It used to replace it, and could be worth less than nothing.
17. **AI Bet Dins now really sit,** and everyone within diplomatic range hears of each: about eight a year for most leaders. If that is too much
    news, it could be kept to courts of your own rite, or to those of note.
18. **AI Synods are rare:** none in fourteen years with nobody playing, and by the numbers one in about fifteen years for each rite.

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
15. **Run `.9`, then `.10`:** the log shows *Chovot ha-Levavot* at its old standing, at 9, and back.
16. **Put a book to a Synod.** Its name shows in the option, the letters, the debate and the ruling, for an old work and for one written
    in play. In the library it stands as Foundational afterward.
17. **Argue from the sources** as a rabbi with mastered books: the option names one that fits the question.

**The Gaon's rulings.** Play a Gaon who heads his rite: Pumbedita or Sura in 867, Jerusalem in 1066. `event kehillah_reception_debug.1` logs who
may rule, and later each community's answer and score.

18. **Hold a Kallah** and seat the learned in front. In the last scene choose to rule, and pick a question.
19. **The forecast:** the first row's leader and the other Gaon have portraits, and the hover lists who would refuse.
20. **Rule.** The faith window shows the change, and the refusers stand in one entry of the current situation. The Kallah then ends by itself.
21. **Seek Assent** from that entry. The reasons add up, and a success takes the leader off it.
22. **Settle one:** `.4` leaves a single refuser; `.5`, then `.2`, closes it. With five or more other communities it settles, and the record names it.
23. **Overturn one:** rule again (`.6` rests the rite), `.3` makes everyone refuse, then `.5` and `.2`. The rite goes back to what it was.
24. **Let it rest** at the forecast: you are back at the letters and can still choose.
25. **As an ordinary leader,** get the letter, refuse, and check that the Gaon asks again within a few years.
26. **The Assembly in 1178** as the Gaon at Damascus or Giza: its name, no procession, no gifts intent, and a ruling before the names.
27. **An AI Assembly:** `event kehillah_kallah_debug.3`, then `.2` two months later.

**The court and the rites.** As a leader in the Land, `event kehillah_synod_debug.8` restores the Sanhedrin. Then
`event kehillah_sanhedrin_rites_debug.1` logs the College and what each rite says.

28. **The College** has seven members or more, some from afar. A year later the far ones still sit.
29. **Call a session.** The agenda counts its options without running off the window: with matters waiting it can have nine. *What do the other
    rites ask of us?* shows one rite at a time, with its head's portrait.
30. **Let the others do as we do:** pick a practice, and hover the opening's option. It lists who would keep it and who would refuse, with numbers that add up.
31. **Win the vote with one rite refusing.** The text names it, its doctrine in the faith window hasn't changed, and the others' has.
32. **Win it over:** raise its head's opinion, then `.3`. A toast says it keeps the ruling, and the opinion penalties are gone.
33. **The last goal:** `.5`. The event names the ruling, and the record gains its entry, once.
34. **As the head of another rite,** get the letter, refuse, and get it again within a few years. Then accept.
35. **A split:** `.6`, then `.4`. The new rite has a sensible name and keeps the ruling. As a leader in the old rite, try both answers.
36. **Put another rite's question of belief** when that rite is full: you are asked what gives way there, not in your own.
37. **Lose the seat:** the ruling and its penalties go with the court.

**The road to the Sanhedrin.** In Worms, 1066. `event kehillah_sanhedrin_road_debug.1` makes you the scholar, and `.5` logs who stands behind you and
what each rabbi would weigh.

38. **The decision** Restore the Sanhedrin shows each step, with a count of 0.
39. **Seek Assent** from another rabbi: the reasons add up, and an accepted letter raises the count. On a leader who refuses your ruling, only the
    other Seek Assent shows.
40. **At a Synod** pick *Whether ordination may be given again, beginning with me*. Those who voted for it are in the decision's list, and one notice gives the sum.
41. **At three** (`.2`): the event with three portraits, the honor, and the communities of the Land named in the decision.
42. **The opponent:** `.3`, then `.4`: his letter comes within two months. Then `.4` again: a supporter wavers. Try all four answers.
43. **Your pupil:** `.7`. A notice says that he stands behind you.
44. **Die** with some assents. The event names who stayed and who must be asked again, and the decision's count agrees.
45. **The alert** *A Seat in the Land*, with three assents and an old leader in the Land. A click opens Weigh the Seat.
46. **Petition for Land** as a leader in the Land: hidden before the first assent, then its odds name the assents and the favor.
47. **At seven** (`.2` until then, and `.6` for one from the Land): the event, and the record's entry, once.
48. **Restore it.** The seven are in the College, those from afar too.

## Checks

- Stage 6, xTiger against the commit before it: no new report. A fault planted in each of its nine script files was caught, so all are read. No test fails that didn't before stage 1. `test_kehillah_sanhedrin_road.py` is new.
- **In the engine:** another session's debug game on 2026-12-24 at 17:20 loaded stages 1 to 5. Its `error.log` has no script error in their files,
  only notices about variables and probes that nothing calls. That shows that they parse, and nothing more. Stage 6 was first loaded in the live test.

- Stage 5, xTiger against the last run of stage 4: no new report. No test fails that didn't before stage 1. `test_kehillah_sanhedrin_rites.py` is new.

- Stage 4, xTiger against the last run of stage 3: one new report, false. A motion's subject can be a person, a tenet or a book, and the
  validator settles on one kind. No test fails that didn't before stage 1. `test_kehillah_reception.py` is new.

- Stage 3, xTiger against the last run before it: three new reports, all of them the validator not knowing variable maps. The catalogue
  and book generators, run in a copy, write the same standing values as the ones here. No test fails that didn't before.
- Stages 1 and 2, xTiger, this commit against the one before it: no new report. A fault planted in the debug events was caught, so the new files
  are read.
- Tests: the suite's remaining failures are all in the last commit as well. `test_kehillah_synod_consolidation.py` was rewritten for the new build.
