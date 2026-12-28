# Holiday scenes by circumstance

**Status:** Built 2026-12-27 by reading only. Not linted, not run through the unit tests, not played. Supersedes the scenes of [the holiday variety note](jewish-holiday-variety.md) and the "improve" items 1 to 5 of [the review of the old events](../iteration/2026-12-27-old-events-review.md). The feast openings are unchanged.

Daniel, 2026-12-27: "Please fix the scenes and make them real based on circumstances like you suggested, sounds cool!"

## How it works

1. Once a year the player has the same chance as before of a festival (60%, or 75% with Ritual Celebrations). The draw picks one of seven festivals, and rarely the last one again. Some years make a festival likelier: the first year of a leader the New Year, a rival the Day of Atonement, a crisis Hanukkah and Purim, a child or a wedding Passover.
2. When its month comes, a hidden chooser (`jewish_holiday_scene.0001` to `.0007`) looks for the people who could be in a scene and draws one of the scenes that are true then.
3. The last scene of each festival is kept in `jhs_last_<festival>` and is not drawn the next time.
4. Each chooser also holds an ordinary year, at a low weight: one line in the feed with a small effect. If no scene fits, that is what comes.

AI characters no longer queue holidays. They get a small effect in the yearly pulse, with no search and no event.

A scene is in the draw only if everyone it needs exists. The player's spouse is never the guest or the offended person.

## The scenes

| Festival | Scene | Event | Chosen when |
|---|---|---|---|
| New Year | First year in charge | `.0101` | under a year as leader or ruler |
| | A child born this year | `.0102` | own child under one |
| | The town against us | `.0103` | crisis under way or near |
| | Who went short | `.0104` | lean year and a poor householder |
| | Talk of the redeemer | `.0105` | high Anticipation or a movement; names the claimant |
| | Letter from the Sanhedrin | `.0106` | a Sanhedrin with a head, rabbinic rite, a ruler |
| Atonement | Asking pardon | `.0201` | someone really wronged (below) |
| | The old one who should not fast | `.0202` | a courtier of 58 or more |
| | The names of the dead | `.0203` | a death in the house this year, or an attack within ten |
| | The High Priest goes in | `.0204` | the Temple stands and a High Priest sits |
| Booths | One place left | `.0301` | a poor and a rich householder |
| | A booth like the ones we slept in | `.0302` | exiles, or a community founded by exiles under three years ago |
| | A guest at the door | `.0303` | a real guest, or someone who came this year |
| | The new couple | `.0304` | a child of the player married this year |
| Hanukkah | Watched | `.0401` | cold lord or crisis; one of the lord's people |
| | Asked about the lamp | `.0402` | lord indifferent or friendly, no crisis |
| | A lamp at my own gate | `.0403` | Jewish landed ruler with a Gentile vassal or courtier |
| | On the road | `.0404` | travelling or an adventurer, with a companion |
| Purim | The basket | `.0501` | a rival or a friend, wherever they live |
| | The play | `.0502` | someone to give it; also half the time on the day after the basket. Then it rests four years |
| | The enemy's name for Haman | `.0503` | crisis with a known agitator |
| | Nothing for the poor | `.0504` | lean year and a poor householder |
| Passover | The empty place | `.0601` | a death in the house this year and someone else who mourns |
| | A child asks | `.0602` | a child of 5 to 12 not yet answered; the question follows the year |
| | The new spouse's first | `.0603` | the player married this year |
| | A guest | `.0604` | a real guest, a newcomer or a poor householder |
| | Lean year | `.0605` | lean year and a poor householder |
| | Behind a barred door | `.0606` | crisis under way or near |
| | On the road | `.0607` | travelling or an adventurer, with a companion |
| | A prisoner in my cells | `.0608` | the player holds one |
| Weeks | The first letters | `.0701` | a boy of 5 to 7, Ashkenazi, and a learned teacher |
| | Who will speak | `.0702` | a scholar and a younger one |

"Lean year" is Affluence in its lowest band or a chest that can't pay. The game has no famine to ask about.

**Someone really wronged** is read from the opinion that the wrong itself left: prison, a title taken, a ruling at the Bet Din, help refused, a post taken away, unpaid wages, a debt pressed, being sent away. To these are added a hook used in the last two years, a rival, and kin or courtiers who think badly of the player. Forgiveness follows the person's traits and opinion and the speaker's diplomacy. If forgiven face to face or by letter, the grievance and the rivalry are removed. The same person is not asked again for four years.

**The child's answer** stays with the child as a modifier for twelve years.

## Choices made here, not Daniel's

- A leader's scenes move the three pillars. For anyone else the same choice moves prestige.
- A Jewish ruler's Hanukkah and the prisoner at the seder were not asked for.
- Left out as doubtful for the period: apple and honey, coins at Hanukkah, "next year in Jerusalem". The honey on the letters at Shavuot is attested for Ashkenaz in the 12th and 13th centuries; this is from memory.

## Other faults of the review fixed

- No Shtadlan is offered when there is none (`kehillah_crisis_network.0001`).
- A failed hymn is announced (`kehillah_faith_practice.0003`).
- The exilarch's tooltips no longer state odds in words.

## Files

- `events/jewish_holiday_scene_events.txt`, with effects, triggers, values and custom localization of the same name.
- `scripts/kehillah_holiday_revision_build.py` writes the calendar, the capability triggers and `events/jewish_holiday_events.txt`. The last now holds only the queue and hidden stubs for the old ids `.0001` to `.0013` and `.0201` to `.0213`, which open the right chooser if a save has one waiting.
- `events/kehillah_holiday_variant_events.txt` and its texts are gone; other rites have their own lines inside the scenes.
- `scripts/test_kehillah_faith_revision.py` was changed to match, and has not been run.

## Debug events

`event jewish_holiday_scene_debug.<n>`; the file's header has the full list.

- `.1` logs every choice with its reasons (`findstr /C:"HOLIDAY SCENE" debug.log`), `.2` reports the year and the people without a scene, `.3` forgets the last scenes.
- `.11` to `.17` open the chooser of New Year, Atonement, Booths, Hanukkah, Purim, Passover, Weeks.
- `.21` to `.34` set a circumstance: birth, child of seven, death, weddings, lost post, rival and friend, poor and rich, lean year, attack, exile, guest, prisoner, hook.

## What to look at in the game

1. `.1`, then each of `.11` to `.17` several times with `.3` between: does the scene suit the year, and are the people right?
2. `.26`, `.12`: the pardon. Do the chance bullets show, and is the grievance gone after forgiveness?
3. `.27`, `.15`: the basket, then the play a day later. Is the rival who kept the basket there? With four people in the scene, are the portraits readable?
4. `.23`, `.16`: the empty place. Does the text name the dead correctly ("my mother Rachel")?
5. Hanukkah under a cold lord and a friendly one.
6. The same as an adventurer, a landed ruler and a courtier.
7. `error.log` after each option tooltip.
