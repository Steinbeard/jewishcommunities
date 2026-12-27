**Status:** SOURCE BUILT 2026-12-27 (Daniel's request), not checked with xTiger and not played.

# The Temple is rebuilt

Finishing the Temple in Jerusalem used to pass without a word. Now it starts a chain of five events, once in a game, for the Jewish ruler who holds Jerusalem that day, whoever paid for the building.

**The base game's upgrade stays as it is.** The Temple is still built by upgrading the Dome of the Rock, with its own price, time and rules. The mod's copy of the Temple has one more line in `on_complete`, which begins the chain. (It was first hooked to `on_building_completed`, which does not name the building: with the Temple standing already, any new building in Jerusalem would have begun it.) This replaces the part of [From Community to Kingdom](../spec/2026-12-25-from-community-to-kingdom.md), section 8, that would close the upgrade button to Jews.

## The events

`events/kehillah_temple_rebuilt_events.txt`; the effects, variables and scopes are listed at the top of `common/scripted_effects/kehillah_temple_rebuilt_effects.txt`.

| Event | When | What happens | What it changes |
|---|---|---|---|
| .0001 | the day the building is finished | The builder names the most learned Kohen, the most pious, or himself | The man is called |
| .0002 | about 3 weeks later for himself or a man of his court, 6 for one from his realm, 10 for one from a country in reach, 14 for one from farther off | He has come and puts on the garments | He is seated, through the existing restoring |
| .0003 | two or three weeks later | Shall the offerings begin again? | Yes: 500 prestige, and at the first service Temple Service is permitted and sacrifice is possible. No leaves the question open |
| .0004 | the next of Passover, Shavuot and Sukkot, at least two weeks on | The first service: lead the procession, or stand in the crowd | Piety, or popular opinion in Jerusalem and the opinion of one's own faith |
| .0005 | the festival after that, and the month following | To the leader of every community and every landed Jewish ruler | Go, send a gift, or stay. Staying costs nothing |

## The waits

Daniel, 27 December 2026: everything came on one day. The chain now takes about a year.

- **The festivals** are counted from the month: Passover about 5 April, Shavuot about 25 May, Sukkot about 1 October, two weeks to either side. The holiday events themselves only know the season, so they can't be asked.
- **What the player sees between the steps.** After each step a message says what comes next and when. Jerusalem has the county modifier *The Temple Is Being Made Ready*, which does nothing else, until the first service. The decision is not shown meanwhile.
- **The state is on `title:c_jerusalem`** (`kehillah_tr_step`, `kehillah_tr_wait` and the rest, listed at the top of the effects file). A hidden event, `.0060`, looks every week whether the wait is over, so a step may come up to a week late. It is put on whoever holds Jerusalem, and once a year it is made sure that it runs.
- **The holder dies.** His heir, if a Jew, goes on from the same step the next day and gets the message again. A question that was open is put to him within a week.
- **The Kohen dies on the road**, or rules something by the time he should come: on the day he was expected, the choice is offered again, and says why.
- **The High Priest dies before the first service, and no Kohen follows:** the next step turns back to the choice.
- **Jerusalem is lost,** or its holder leaves the faith: the chain stops, he is told, and the modifier ends. Whoever holds the Temple again finds the next step in the decision, which can also prepare the first service. The answer about the offerings is kept until then. The pilgrims, if only they were left, come by themselves once a Jew holds it.
- **A story cycle was considered** and not used. It belongs to one character and would have to be handed on at every death, and the player does not see it.

- **What is skipped.** With a High Priest of his faith already sitting: .0001 and .0002. With the service already restored too: .0003, and a message says that the Temple is finished. With no Kohen anywhere: everything up to the letters, which then say that there is no High Priest. A High Priest named after the first service: .0002, and no more.
- **Who is found.** The court, then the realm, then everywhere, until there are two: grown, free men of the builder's faith who rule nothing. Never a lord's heir, the builder's own included: the High Priest is on the church's government, which inherits no land, and a player could not go on as him. Piety is read from zeal and virtues, because courtiers gather none.
- **Two sides on the offerings.** A rite that holds Messianic Hope, Temple Service or Sacred Homeland wants them. Any other that holds Sacred Liturgy or Scholarly Study wants prayer. Its leaders are pleased (+20) or disappointed (-15). Nobody else minds.
- **Jerusalem** gains *Pilgrims at the Temple* when the pilgrims come. It ends when the Temple is gone or no Jew holds the county, and comes back if one does again.
- **The journey** is made on the map by a player, there and back. A computer leader pays for it instead. A player who closes the planner gets the letter again.
- **No chain** if the holder is not a Jew, or is a Samaritan, whose place is Gerizim.

## Starting it, and coming back to it

Daniel, 27 December 2026: the chain replaces the two old decisions. *Restore Jerusalem's Temple Service* and *Restore the Kohen Gadol* are deleted; nothing in script or in a save needs them. This supersedes section 3 of [the headship spec](../spec/2026-11-15-headship-offices-and-tenet-gates.md) as far as the decision, its cost, its tenet and its ranks go. One decision takes their place (`common/decisions/kehillah_temple_rebuilt_decisions.txt`):

`kehillah_temple_decision` always offers the next thing lacking, and says which. It is called *Rebuild the Temple* while there is none, and *The Temple in Jerusalem* after that. (On the first day these were three: Rebuild the Temple, Name a High Priest, Resume the Offerings.)

| What is lacking | When | What it does |
|---|---|---|
| **The Temple** | the Jewish holder of Jerusalem has the Dome of the Rock there and nobody is building the Temple | takes the building's price, 1000 gold and 1000 piety, and starts the same construction as the holding view |
| **A High Priest** | the Temple stands and his faith has no High Priest | .0001 again. Free; a year between searches (`kehillah_tr_searched`) |
| **The offerings** | a High Priest sits and the service is not restored | .0003 again. Free |
| **The first service** | a High Priest sits, the offerings are settled, and the chain stopped before the first service | .0004 at the next festival. Free |

It is not shown while the Temple is being built, while the chain runs, or when nothing is lacking.

- **It is a real construction.** The game has an effect for it, `start_building_construction_for_holder`, which takes no money and keeps every rule of the building. So the holding view shows it, and the game itself handles what happens if Jerusalem is lost. The next day the script looks whether the work began. If not, it says so and gives back what was paid. A work begun by script has no price stored, so cancelling it later in the holding view gives nothing back; the decision says so.
- **The first service is held once.** If nobody was High Priest when the Temple was finished, it is held when one is named. The pilgrims' letters also go out once.
- **A Temple from before this change**, or one finished under a ruler who is no Jew, starts with the decision, which asks for a High Priest.
- **Old saves.** The service and the High Priest now need the Temple. A save that restored them on the Dome of the Rock keeps both, and the offerings go on there.

## One High Priest for each faith

Daniel, 27 December 2026. Each faith has its own office, a title created when its first High Priest is named and recorded on the faith (`kehillah_kohen_gadol_title`). A Rabbinic and a Karaite High Priest can sit at once, and neither stands in the way of the other or serves for him. The Samaritans' High Priest holds `d_samaritan`, as in the base game, and is not touched. An older save's single office is moved to its faith within three months, or as soon as the Temple's events or decisions need it.

## Who heads the faith

`common/scripted_effects/kehillah_faith_headship_effects.txt`; its header says how another event hands the headship over.

- **The same rule for every Jewish faith:** a High Priest heads his faith if it has no head. The Karaites, like the Beta Israel and the Kabars, have a base game title for a head that nobody holds; it is put back when he is gone.
- **What was found (27 December 2026).** *Restore the Sanhedrin* is refused while the faith has a head, so a Nasi and a High Priest could meet only if one was named during the founding, and then the High Priest went on being marked as head. The other way round was wrong in every game: when a Sanhedrin lapsed over a sitting High Priest, the faith was left without a head.
- **Now:** a Nasi who takes the headship ends the High Priest's, who keeps his office, and his government is looked at the next day. When the Sanhedrin lapses, the High Priest heads the faith the next day.
- **A community leader** who heads his faith as High Priest and loses his last county loses the headship, not the office: the game would put a head of faith without land on the church's government and take his Quarter.

## When the Temple is lost

Daniel, 27 December 2026. For every faith but the Samaritans, when no ruler of the faith holds Jerusalem or the Temple no longer stands:

- **The service stops at once**, because it asks who holds Jerusalem.
- **His style and his title** are both *Kohen Gadol* (`kehillah_kohen_gadol_male`), also when he leads a community or is Nasi, and after his death. Until 27 December one who headed his faith read *Nasi*, the base game's name for the head of every Jewish faith.
- **The High Priest keeps his title for life**, as *Kohen Gadol without a Temple*, and heads the faith if he did. He and whoever named him are told, if they are players. The one exception is the community leader above, who cannot head a faith without land.
- **His heir while the Temple stands** is always a Kohen of his faith: his own kin first, sons before the rest. A High Priest run by the computer who has none gets a Kohen as court chaplain, the most learned at his court or a new man without a family, and that man is shown as heir ("Lowborn" is the game's word for no family). A player who never votes may be shown the heir of his land instead; the day after his death the office goes to a Kohen, or ends if there is none (`kehillah_kohen_gadol_pass_on_effect`).
- **Cattle, wine and grain** (the override of the building) are not needed to build it. Unmet, they cost the holder nothing; met, they add to his piety. The building's tooltip lists them as *Supplied with*, like the base game's incense and oil.
- **At his death the office ends.** While the Temple is lost his title is set to be destroyed on succession, a rule of the game, so nobody is his heir. The next day the office ends the way it does when no Kohen is left. The succession law is not changed.
- **If the faith regains the Temple while he lives**, everything is as before, by itself. After his death the new holder names another by the decision.
- **An older save** whose High Priest was restored on the Dome of the Rock needs only Jerusalem, also for those who follow him.

It is looked at the day after Jerusalem changes hands, its holder changes his faith or the Temple is finished, and yearly.

## How the High Priest is seated

**The Temple is his living** (Daniel, 27 December 2026), so the builder's own rank, a spare temple holding and the faith of the county no longer matter.

- **Another man** receives the office, a duchy without land whose seat is Jerusalem, and is his own lord. It is the state every High Priest is in who inherits the office. He cannot be a courtier as well: whoever holds a title has his own court. He goes on the church's government, unless the clergy are lay under a Nasi, where the game refuses it.
- **A king with a temple holding to spare** in the county (Nablus, in 1066) gives him that too, as before.
- **The builder himself** must be a Kohen and a duke or higher. This rank stays because the engine needs it: the office would be a count's first title, it passes by its own law, and a player would follow it and lose his county.
- **What ends the office:** its holder is no Kohen of its faith any more, or no Kohen is there to follow him. Not the builder's death or rank, and not a Nasi. After the loss of the Temple it ends with his death.
- **"No High Priest Yet"** is read only when no Kohen can be found.

The law that only a Kohen inherits is unchanged.

## Other changes to what was there

- `kehillah_kohen_gadol_restore_effect` takes `scope:kehillah_kg_chosen`.
- The service was available only with a Kohen ruler or a Kohen courtier. A High Priest is no courtier, so seating the only Kohen ended the service. Now he counts.
- Every High Priest of Jerusalem wears the garments reserved for him (`kehillah_kohen_gadol_portrait`), and puts them off when the office ends.

## Left out

- Who names the next High Priest: his family inherits, as today. No new law and no new court position.
- An event for a chosen man who is a player: he rules nothing, so he never is one. A player who was High Priest before gets .0014.
- What a new ruler does with the Temple when Jerusalem is lost.
- Who leads a faith when more than one could: that event belongs to the messianic work.

## The painted Temple, joined 27 December 2026

[The painted backgrounds](2026-12-27-temple-backgrounds.md) were built at the same time in another session, with events of their own for the same moments. This chain stays the only one, so no moment opens two windows.

- **Backgrounds.** The court: .0001, .0003, .0021, and .0002 and .0004 unless the next two apply. The hall: .0002, when the builder is himself the High Priest, because only a Kohen goes in. The altar: .0004 and .0014, once offerings are brought. .0003 stays in the court because the altar's picture has a fire on it, and that event asks whether to light one. The decision shows the hall while it looks for a High Priest, and the altar after that.
- **Moved into the chain:** the seating (the eight garments, the sash, the man who goes in alone, the answers), the first fire and the psalm, and the sight of the gold roof. The builder loses some stress at the seating.
- **Removed:** `kehillah_revival.0042` and `.0043`, the visible `kehillah_kohen_gadol.0003` (this chain has a hidden event of that number), and the two old decisions, which had come back with new pictures.
- **Kept as it was:** the pilgrim's sacrifice (`kehillah_revival.0045`), the pilgrimage's pictures and text, and `kehillah_revival_debug.0004`. The Kohen a pilgrim meets is now the High Priest of the pilgrim's own faith.
- **One set of facts.** `kehillah_temple_stands_trigger` says that the building stands, whoever holds it; `kehillah_tr_house_stands_trigger` adds a Jewish holder. Whether offerings are brought is `kehillah_temple_service_available_trigger` on both sides, which reads what this chain sets on Jerusalem.
- **To look at:** each picture with its people in front of it, and that a pilgrim gets no sacrifice event while the offerings have not begun.

## What to play

Console, in a test save, as a Jew: `event kehillah_temple_rebuilt_debug.1` (with a Kohen), `.2` (without), `.3` (report), `.4` (the letter), `.5` before `.1` (a king holding Nablus), `.6` (ends the office), `.7` (Jerusalem and the price of the Temple), `.8` (the building is finished now).

Before anything else, `.10` makes every wait one day, and `.10` again turns that off. `.11` ends only the wait that is running now. `.13` to `.16` go straight to the seating, the offerings, the first service and the letters. `.12` kills the man on the road: then `.11`, and the choice is offered again. `.3` reports the step. Let the chain run once at its own pace, and once with the holder killed between two steps.

1. **`.7`, then Rebuild the Temple.** That script can start this *upgrade*, and that the holding view shows it, is read and not seen. The base game uses the effect for upgrades of common buildings (a merchant who sponsors one), but keeps holy buildings out of that by choice.
2. **`.8`, or the end of the work.** The chain should begin the next day. Only the real end of the work proves that the game calls the building's `on_complete` here: `.8` begins the chain by itself.
3. **`.1` as a count or duke who is no Kohen.** The High Priest: his garments, his government, where he lives, and that he is there a year later. Kill him (`event kehillah_kohen_gadol_debug.0006`): a Kohen follows. The same under a Nasi.
4. As a Kohen: naming himself, and that he keeps his government.
5. .0003: one line for each side, and a quiet `error.log` while it is open. Choose prayer, and after the first service the decision *The Temple in Jerusalem*.
6. `.2`, then the decision *The Temple in Jerusalem*: the whole chain follows from the choice.
7. `.4`: go, and the event at Jerusalem; then the way home. Close the planner once.
8. Give Jerusalem to a Muslim: the modifier is gone the next day. Do it once during the building work too.
9. `.1`, seat a High Priest, then `.9` before the first service: the chain stops with a message, and after `.7` the decision goes on from there. The rest of this step: `.9` (Jerusalem goes to a ruler who is no Jew): the next day the High Priest's title and the message. `.7` takes it back, and he has his Temple again. `.9` once more, then `kehillah_kohen_gadol_debug.0006`: no heir, no office, and the faith has no head.
10. The same as a Karaite: the High Priest heads the faith, and after his death it is as before.
11. A High Priest first, then `kehillah_synod_debug.8`: the Nasi heads the faith, one head only. End the Sanhedrin: the High Priest heads it a day later, and both men keep the right government.
