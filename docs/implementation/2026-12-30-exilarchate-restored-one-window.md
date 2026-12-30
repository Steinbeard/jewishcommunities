**Status: BUILT 2026-12-30 at Daniel's request ("Build it all"). Not played.** Changes the ending of [the Exilarch's return](2026-12-28-exilarchs-return.md). For the windows before it see [winning a seat](2026-12-30-winning-a-seat-fewer-windows.md).

# The Exilarchate restored: one large window

Daniel: too many events too quickly at the end; one large window should sell what the restoration means; do other communities hear of it? They did not: the news went to human players only.

| Before | Now |
|---|---|
| `kehillah_return.0020` The Office Is Given Back, and a message with the same news | The event stays. The message no longer goes to the new Exilarch himself |
| `kehillah_exilarch.0030` The Installation, a week later | `kehillah_exilarch.0031` *An Exilarch in Baghdad*, a large window |
| `kehillah_david_story.0004` The Prince of the Exile, within the month | Deleted. Its 150 prestige is in .0031, which also ends David's story |

`.0030` stays for an Exilarch who follows another. `.0031` is for every restoration, in any city and by any man of the House, with its own opening for David's first.

## Who hears, and what they think

`kehillah_exilarch_restored_prepare_effect` takes every Rabbinic community whose ruler shares the faith of the ruler who gave the office (the communities that will owe dues), and the two academy heads.

- **Against** (`kehillah_exilarch_unwelcome_trigger`): opinion of him at -10 or lower, or ambitious or arrogant with an opinion below 20. An academy head who promised to speak for him is never against (`kehillah_exilarch_backed`, 60 days).
- Welcome is +10 opinion, unwelcome -10, fading over ten years. A computer's Exilarch gets the same.
- The window names the eight greatest communities' leaders on each side and counts in the rest.
- The academy heads sit beside him in the text, or stay away and say they are ill, by the same test.

## Choices that are not Daniel's

- The sizes, the limit of eight, and that leaders under rulers of another faith do not react: they owe the Exilarch nothing.
- An older save with .0030 already waiting for David gets .0031 in its place.

## To see in the game

`event kehillah_return_debug.13` shows the window again for an Exilarch in office, on a save you can throw away.

1. The length of the text, and all four portraits.
2. The names of both groups under the text, and that the opinions moved.
3. An academy head who dislikes him: the empty seat, and his face.
4. A week after the petition: this window and nothing more about the office.
5. A restoration in another city or by another man: the other opening.
