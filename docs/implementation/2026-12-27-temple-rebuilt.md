**Status:** SOURCE BUILT 2026-12-27 (Daniel's request), not checked with xTiger and not played.

# The Temple is rebuilt

Finishing the Temple in Jerusalem used to pass without a word. Now it starts a chain of five events, once in a game, for the Jewish ruler who holds Jerusalem that day, whoever paid for the building.

**The base game's upgrade stays as it is.** The Temple is still built by upgrading the Dome of the Rock, and no building was changed. This replaces the part of [From Community to Kingdom](../spec/2026-12-25-from-community-to-kingdom.md), section 8, that would close the upgrade button to Jews.

## The events

`events/kehillah_temple_rebuilt_events.txt`; the effects, variables and scopes are listed at the top of `common/scripted_effects/kehillah_temple_rebuilt_effects.txt`.

| Event | What happens | What it changes |
|---|---|---|
| .0001 | It is finished. The builder names the most learned Kohen, the most pious, or himself | The man comes to his court |
| .0002 | The High Priest is seated, or the event says what is missing | The office, through the existing restoring |
| .0003 | Shall the offerings begin again? | Yes does what *Restore Jerusalem's Temple Service* does, without its cost or its 500 prestige. No leaves the decision open |
| .0004 | The first service: lead the procession, or stand in the crowd | Piety, or popular opinion in Jerusalem and the opinion of one's own faith |
| .0005 | 40 to 70 days later, to the leader of every community and every landed Jewish ruler | Go, send a gift, or stay. Staying costs nothing |

- **What is skipped.** With a High Priest already sitting: .0001 and .0002. With the service already restored: .0003. With no Kohen anywhere: everything up to the letter, which then says that nobody serves.
- **Who is found.** The court, then the realm, then everywhere, until there are two: grown, free men of the builder's faith who rule nothing. Outside his own court, not a lord's heir. Piety is read from zeal and virtues, because courtiers gather none.
- **Two sides on the offerings.** A rite that holds Messianic Hope, Temple Service or Sacred Homeland wants them. Any other that holds Sacred Liturgy or Scholarly Study wants prayer. Its leaders are pleased (+20) or disappointed (-15). Nobody else minds.
- **Jerusalem** gains *Pilgrims at the Temple* when the letters go out. It ends when the Temple is gone or no Jew holds the county, and comes back if one does again.
- **The journey** is made on the map by a player, there and back. A computer leader pays for it instead. A player who closes the planner gets the letter again.
- **No chain** if the holder is not a Jew, or is a Samaritan, whose place is Gerizim.

## What seating a High Priest really requires

The chain asks what the restoring asks, and forces nothing:

- the county of Jerusalem follows the builder's faith; and
- **for himself:** a Kohen, a duke or higher, with no lord below a king;
- **for another man:** a king or higher, who himself holds a barony with a temple holding in the county of Jerusalem.

**The last one is hard to meet.** In 1066 the only temple holding in the county is Nablus, where the Samaritans are, and by 1178 it is a castle. A king who is not a Kohen will usually read "No High Priest Yet", and the decision asks the same of him. The Kohen he named still serves at the altar. **Open for Daniel:** whether the finished Temple should count as the High Priest's living.

The decision also asks for a tenet, high piety, and its cost. The chain does not.

## Changes to what was there

- `kehillah_kohen_gadol_restore_effect` takes `scope:kehillah_kg_chosen` if it is saved. The decision still picks for itself.
- The service was available only with a Kohen ruler or a Kohen courtier. A High Priest seated on land is no courtier, so seating the only Kohen ended the service. Now he counts.
- Every High Priest of Jerusalem wears the garments reserved for him (`kehillah_kohen_gadol_portrait`), also one seated by the decision, and puts them off when the office ends.

## Left out

- Who names the next High Priest: his family inherits, as today. No new law and no new court position.
- An event for a chosen man who is a player: he rules nothing, so he never is one. A player who was High Priest before gets .0014.
- What a new ruler does with the Temple when Jerusalem is lost.
- A picture of the Temple. The base game's Jerusalem shows the Dome, so the events stand in a plain courtyard.

## What to play

Console, in a test save, as a Jew: `event kehillah_temple_rebuilt_debug.1` (with a Kohen), `.2` (without), `.3` (report), `.4` (the letter), `.5` before `.1` (a king holding Nablus), `.6` (ends the office).

1. **Finish the building itself.** That the game calls `on_building_completed` for this upgrade is read, not seen. The chain should begin the next day.
2. `.1` as a duke who is no Kohen: the reasons in .0002. After `.5`: the seating, the garments, and Rabbinic Judaism's head.
3. As a Kohen: naming himself, and that he keeps his government.
4. .0003: one line for each side, and a quiet `error.log` while it is open.
5. `.4`: go, and the event at Jerusalem; then the way home. Close the planner once.
6. Give Jerusalem to a Muslim: the modifier is gone the next day.
