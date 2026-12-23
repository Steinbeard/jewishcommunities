# Weekday morning prayer events

**Status: BUILT 2026-12-23 at Daniel's request, xTiger reports nothing on these files, NOT live-tested.** Four events in which the men wear [tefillin](2026-12-23-tefillin.md). They join the everyday pool of [Days of the Community](../spec/2026-12-18-days-of-the-community.md), which grows from 33 events to 37. The draw and [spacing rules](../spec/2026-12-19-everyday-events-growing-gap.md) are unchanged.

| Event | Title | What happens | Needs |
|---|---|---|---|
| `kehillah_days.0034` | Nine Men | A householder packing his cart will not stay to be the tenth. A boy could be counted if he holds the Five Books. | a man as leader; a householder. The boy (7-12) and the Dayyan appear if there are any |
| `kehillah_days.0035` | One Pair Between Them | A father and his son of thirteen take turns with one pair of tefillin | a boy of 13-15 with his father in the community; once for each boy |
| `kehillah_days.0036` | The Order of the Passages | A learned man was taught another order for the four passages in the head box | the Dayyan; a householder with learning of 12 or more |
| `kehillah_days.0037` | A Visitor at the Morning Prayer | The county's lord walks in during the standing prayer and asks if the boxes are a charm | a man as leader; a lord who is not Jewish and whose capital is this county |

All need a leader of a rabbinic rite. Karaites, Samaritans and Beta Israel do not get them.

## Who wears what

- Tefillin, and a tallis where custom has him wear one: the leader in .0034 and .0037, the Dayyan in .0034 and .0036, the father in .0035, the learned man in .0036.
- Neither, on purpose: the man with the cart (he has not prayed), the boys, the scribe and the lord.

## Sources

Written from general knowledge, not checked against the texts on 2026-12-23:

- Counting a boy who holds the Five Books as the tenth: a custom that Rabbenu Tam called foolish. The Dayyan's line follows him. .0034 names no one, since the custom is older.
- Not answering a king during the prayer: Mishnah Berakhot 5:1, with the Talmud's limit to kings of Israel at Berakhot 32b.
- The two orders of the passages: the Shema third (Rashi) or last (Rabbenu Tam). The dispute is said to go back to the Geonim, so .0036 has no start date and names no one.
- Tefillin from thirteen: the game shows no teenager in them, so .0035 is about a boy who has none.

## Live test checklist

Play a male rabbinic leader. The console skips the triggers, so people may be missing.

1. `event kehillah_days.0034` to `event kehillah_days.0037`: tefillin on the men listed above, synagogue background, no blank names.
2. The small lower portraits in .0034 and .0035 are not cut off badly by the cap or tallis.
3. In .0034, without a boy, the text ends at the ark and the option to count him is hidden.
4. `event kehillah_days_debug.1`, then `event kehillah_days_debug.4` a few times: the new events come up in the real draw.
5. `error.log` has no new lines naming `kehillah_days`.
