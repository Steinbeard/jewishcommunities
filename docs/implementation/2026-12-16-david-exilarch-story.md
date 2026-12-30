# David ben Hezekiah: The Road to the Exilarchate

**Status:** Source built 2026-12-16, live test pending. Extends the current [Exilarchate and Geonim design](../spec/2026-12-06-exilarchate-and-geonim.md) and the [1066 David setup](2026-11-16-david-and-the-exilarchate.md); the latter's original one-click restoration is superseded.

**2026-12-28:** the texts, the arrival and the seat's event were rewritten; see [the Exilarch's return](2026-12-28-exilarchs-return.md).

**2026-12-27:** the opening event was rebuilt with three choices; see [how a story opens](2026-12-27-how-stories-open.md).

Daniel asked for Hezekiah ben David as an adventurer seeking Baghdad. The mod's playable 1066 claimant is **David ben Hezekiah** (9001102), his son; Hezekiah (9002053) was already Exilarch and dies before the bookmark. This story uses the existing claimant rather than changing the father's dates or inventing a second start. David's individual name and exile placement are scenario reconstructions. [Encyclopaedia Judaica on David](https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/david-ben-hezekiah) records a son and later Exilarch, while the [older exile narrative](https://jewishencyclopedia.com/articles/12364-princes-of-the-captivity) sends two sons to Spain. These traditions need not describe the same chronology.

A player-controlled David begins a visible story and gets a full-screen introduction on a new 1066 start. A yearly hook backfills the story for a player-controlled adventurer on an older save; it runs once and respects a finished marker. At monthly intervals the story recognizes arrival in Baghdad (a choice between +10 incumbent opinion or 35 prestige), holding the Baghdad community (35 prestige or 35 piety), then **holding that community and being confirmed Exilarch** (150 prestige, story ends). Milestones are checked highest-first and cannot fire repeatedly. Acquiring the seat without arriving as an adventurer may skip the arrival scene. If David loses the seat, finishing still requires him to regain it. Death ends the story; it does not pass to an heir. No story event itself transfers a title or appoints an Exilarch.

The existing Press Community Claim interaction handles the Baghdad transfer and its ordinary location, claim, cost and consent gates. The current Restore the Exilarchate decision independently handles eligibility, costs, Geonic support, and host confirmation; holding the titular title while awaiting recognition is not completion. The story remains after David becomes a community leader. Its progress counter records milestones, not a promise that earlier conditions still hold. Existing game mechanics remain available if the story is missed or ended.

## Live validation

Pending: a Terra-controlled isolated boot could not safely expose the game window for input; xTiger MCP tools were unavailable. [Attempt log](../testing/2026-12-16-david-exilarch-live-playtest-log.md). Boot the 1066 David bookmark in an isolated Terra-controlled CK3. Confirm one introduction and backfill on a pre-existing save, no event for other characters, arrival choices and displayed effects, the existing claim interaction, the Baghdad milestone after the seat transfer, and the existing restoration decision. Verify that an unconfirmed or non-Baghdad Exilarch does not finish the story, confirmed Baghdad does, the finale fires once, and death ends it. Save/reload at each stage, check the story visualization and the debug/error logs against the boot baseline. `event kehillah_david_story_debug.1` logs the titles, confirmation, completion and phase; `.2` previews the introduction on a disposable player-David save. Neither probe grants titles.

## The window and the reward (2026-12-30)

**Status: built 2026-12-30 at Daniel's request. Six unit tests pass and xTiger reports nothing on the touched files. Not played.**

Daniel: the story says it has three phases, but not what they are or what happens in each, and finishing it should give a unique character modifier. The window had a bar "Milestones", 0 to 3, which never showed 3, because the story closes at that moment.

- **The steps.** The bar is gone. The window's text (`custom_string_key`, `KehillahDavidStorySteps`) lists the three steps: come to Baghdad, lead its community, be made Exilarch. Finished steps are ticked, and the one he is at says what to do. It goes by what he holds, so if he loses Baghdad the second step is open again.
- **The reward.** `kehillah_david_restorer_modifier`, *Restorer of the Exilarchate*: +3 Diplomacy, +1 Prestige a month, +10 opinion among Jews, for life, also if he loses the office. It is shown in *An Exilarch in Baghdad* (`kehillah_exilarch.0031`), and the window names it from the start.
- **When that window did not give it** (it never came, or he was Exilarch before there was a reward), he gets it with a message: from the story's monthly check, or from the yearly one.
- **Declined:** a David who chose to stay in Granada gets nothing. This is marked from now on (`kehillah_david_story_declined`); an older save where he declined and became Exilarch anyway gets the reward.

Not Daniel's: the three numbers, the name, and that nothing is given for the single steps.

To look at: the story window at each of the three steps (does the text fit, does the leader's name open his window, does the reward's name show its effects on hover); the reward in the large window; the message at the new year in a save where he is already Exilarch.
