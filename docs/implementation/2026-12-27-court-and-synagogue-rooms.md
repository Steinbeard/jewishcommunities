# A courtroom and synagogues for our events, and better decision pictures

**Status:** built 2026-12-27; **not yet seen in the game.**

## The problem

About 600 of our events have the `faith` theme and no background of their own, 490 of them in the Bet Din.
Vanilla's theme has no room for a Jewish character, so they stood in an empty stone church.

## The rooms

| Background | Shown for |
|---|---|
| `kehillah_bet_din_background` | Every `faith` or `learning` event during a sitting of the Bet Din, and the activity's window |
| `kehillah_synagogue_background` | Every other `faith` event of a Jewish character: Europe or MENA, by `kehillah_decision_art_mena_trigger` |

- Both come from `common/event_themes/kehillah_room_themes.txt`, a by-name override of two small vanilla themes,
  so no event was edited. Vanilla's own `faith` events show the synagogue to Jewish characters too.
- An adventurer outside a sitting still sees the country around his camp, as in vanilla.
- An event with its own `override_background` keeps it. Vanilla events that name the `temple` background still
  show the church.

## Decision pictures

| Decision | Was | Now |
|---|---|---|
| Restore Jerusalem's Temple Service | The Dome at sunset | The great altar |
| Restore the Kohen Gadol | The Dome at sunset | The heikhal |
| Establish the Office of the Gaon | A glowing figure over a crowd | The Kallah's courtyard |
| Write the Memorbuch; Collect My Travel Notes | A couple in a swan boat | Our scribe |
| Invite Jewish Settlers (and to England) | A king's council | Our settlers |

Sources are `scripts/activity_art_sources/kehillah_scene_*.png` and `kehillah_decision_*.png` on Daniel's
machine, converted by `scripts/kehillah_activity_art.py`. The three rooms were painted with Codex's image tool.

## To check in the game

1. A sitting of the Bet Din: the window, a hearing, a ruling. Faces lit, and nobody hides the judges' table.
2. A holiday or sermon event at Worms, then at a community in Egypt or Iraq: the two synagogues.
3. The seven decisions in the decisions window: the subject must show in the middle of the narrow row.

## Synagogues repainted (2026-12-30)

Daniel found our two synagogues "a little too sterile" beside vanilla's `gdp_jewish_temple`. Both were repainted
with vanilla's picture as the reference for finish and light: the same architecture, now with benches, book stands,
lamps, mats and carpets, a prayer shawl, and signs of wear. He chose Europe by lamplight and the Middle East by
morning sun. Same file names, so every use picks them up. The first versions are the `_v1` sources on his machine.

The sermon events (`kehillah_sermon.0001`, `.0007`, `.0010`, `.0020`-`.0022`) use `gdp_jewish_temple` everywhere.

Not yet seen in the game: check that faces stay readable against the darker rooms.

## Middle Eastern courtroom repainted (2026-12-31)

Daniel found the courtroom shown outside Europe "too sterile and not really MENA": it was the first, half-timbered
room of 27 December, kept for the East when Europe got its own. `kehillah_bet_din_room.dds` is now a raised alcove
with a divan and three cushions for the judges, a low table with books and pens, lattice cupboards, a hanging lamp and
a lattice window's light. Daniel chose it from three candidates and asked for two changes: no scales on the table
("over the top"), and a plain plastered arch in place of a red-and-white striped one, which was too Andalusian for a
room that also serves Fez, Fustat and Baghdad. The picture is mirrored so that the divan falls in the part of the event
window that the text does not cover. Painted with Codex from vanilla's `fp4_study_physician_mena` and our Middle
Eastern synagogue. Same file name. The old source is `kehillah_scene_bet_din_room_v1.png` on his machine, and the
three candidates are in `bet_din_room_mena_candidates.png` there.

Not yet seen in the game: needs a restart. Check that the divan shows between and behind the two characters.
