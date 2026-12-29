# Scenes that repeat

**Status:** built 2026-12-29 on the branch `claude/repeats-1229`, by reading only; xTiger reports nothing new. **Not loaded, not played.** Every new text key exists once and the braces balance.

It answers the repeats reported in [the let's play run](2026-12-26-lets-play-run.md): events that came back word for word after days or months. The causes below come from reading the script; none was reproduced in the game.

## The reported repeats

| Reported | Cause | Done | How to check |
|---|---|---|---|
| The Cart at the Ford, three times in a year | A scene of the old contracts (`kehillah_work.0111`) | **Already fixed:** the scene was taken out when the contracts were rebuilt (`8f397350`, 27 December) | It no longer exists |
| Among the Booksellers, twice in a year | Every search has two rounds, two weeks apart, with one text (`kehillah_book_contract.100`) | The second round says how the first went. A later commission opens differently | Take a "Find Books" contract; choose a place; wait two weeks |
| The Yeshiva of the Town, twice in five days | The stop on the road rolled 35% at every yeshiva passed, with no memory | One visit in three years for each traveler, and a second text at a yeshiva he has seen before. The same for the visitor who is not a Jew (`.0102`). The toast still comes | Travel past two yeshiva towns. Then `effect remove_character_flag = kehillah_yeshiva_visit_rest` and return to the first |
| The petition for the baptized, four times | Each community asked each year, whatever the ruler had said | After a refusal no community asks this ruler for five years; after a yes, one year. Nobody asks once he has banned the Jews, or while the community is under an edict. Four new texts remember his last answer. A new ruler may be asked at once | As a ruler with a community that has forced converts: refuse, wait. Then `effect remove_variable = kehillah_anusim_petition_rest`: the next one says that he refused |
| The badge offered again after nine months | A decree was rolled for each community | **Already fixed:** decrees are laws of the realm (`3b0acd4f`) and only computer rulers roll them. The event that offered them to a player is gone: he passes them on his laws tab, or his chaplain asks, at most once in eight years and never for a law that stands | `event kehillah_ruler_pressure_debug.1` with the mark in force |
| Three pleas on one day | Each community pleaded by itself | **Already fixed:** the ruler hears them all in one event (`1d7d99f8`, `kehillah_expulsion.0002`) | |
| A Share of the Wall, years after the wall was built | Drawn for as long as a wall stood, and even for gates alone | Now "Who Pays for the Wall": once for each piece of work on the wall (the Quarter Wall, the Fortified Quarter), within five years of it. A second text for the second time | `event kehillah_days_debug.1` marks the wall as new; `event kehillah_days_debug.4` draws |
| News from the Kehillah of Auxerre, twice in two months | `kehillah_crisis_begin_effect` runs again when the host forms in a crisis that has already begun, and sent the letter again. By then the race that the help counts in was over | One letter for each crisis. A second text for a later crisis of the same community. If the crisis begins with a host on the march, the text says that help cannot stop it, and the two choices that then did nothing (the Shtadlan, the lord's favor) are not offered | Follow a neighbor's crisis from the preaching to the host |
| The Diwan of ibn Gabirol, closed and opened again a year later | The thirty-year rest guards only the yearly roll. A synod's vote against the book, or a condemnation by the head of the rite, starts a quarrel without looking at it. Which of the two it was is not known | A synod's vote does not reopen a quarrel within ten years of its end. A condemnation still does, since it is one person's deliberate act. In every case the letter now says that the quarrel has opened again | Two quarrels over one book in one rite |

## Found besides, and fixed

- **The baptized, before the community's own leader** (`kehillah_anusim.0001`): the same text every year while converts live. Now every second year, with a second text. The rest is on the title and outlives the leader; it ends when the converts return. The recovery decision still allows him to ask each year.
- **A Petition for a Reshut** (`kehillah_exilarch_reshut.0001`): a player Exilarch could get it every year. Now once in three years, with a second text. He can still grant a reshut himself.
- **A student's seasons** (`kehillah_yeshiva.0311` to `.0316`): up to three draws a year with no memory. `.0312` to `.0316` now rest two years each, and `.0311` 300 days. A season may pass without a scene. A guest at a Kallah always has `.0311`.

## Found and left

| Event | What happens | Why it was left |
|---|---|---|
| `kehillah_work.0001`, the householder who objects | One text, at every contract of five kinds taken while Stability is low | It has a cost, so a gap changes the balance |
| `kehillah_yeshiva.0011`, a scholar asks to teach | 25% or 40% a year at a renowned yeshiva, no gap | A gap means fewer scholars |
| `kehillah_yeshiva.0330`, end of term | Twice a year, nearly the same text | It reports progress; needs more texts, not a gap |
| `kehillah_library_condition.0001`, a worn book | One text with another title, most years in a large old library | Each is a different book |
| `kehillah_ms_deed.0001`, `.0002` | Yearly while a movement runs | Each deed comes once |
| `kehillah_review.0001`, `.0010`, `.0020` | Once for each new book he masters | Follows his own study |
| `kehillah_sanhedrin_rites.0010`, `kehillah_reception.0011` | 30% a year while a rite refuses | The matter is still open; a second text would help |

Of the six groups that were asked about: `kehillah_study_gallery` is for the console only. `kehillah_ruler_pressure` rests eight years, `kehillah_incident` one year or more on the title, and the scenes of `kehillah_visit` a year for each community.

## Where the marks are

| Mark | On | For |
|---|---|---|
| `kehillah_yeshiva_visit_rest`, `kehillah_yeshivot_seen` | the traveler | three years; for good |
| `kehillah_study_pool_0311` to `_0316` | the student | 300 days; two years |
| `kehillah_anusim_petition_rest`, `kehillah_anusim_said_no`, `_said_yes` | the ruler | five years or one; for good |
| `kehillah_anusim_brought`, `_again`, `_rest` | the community's title | ten years; ten years; 700 days |
| `kehillah_days_wall_level`, `kehillah_days_wall_new` | the community's title | for good; five years |
| `kehillah_crisis_network_told` | the community's title | until the next crisis |
| `kehillah_network_again` | the neighbor's leader | until a letter about another community |
| `kehillah_mk_last` | the rite | ten years, only where a player heard the end |
| `kehillah_machloket_heard` | the player | for good |
| `kehillah_bc_searched`, `_before` | whoever takes the commission | for good |
| `kehillah_reshut_petition_rest`, `_heard`, `_again` | the Exilarch | three years; for good; for good |

`events/kehillah_book_contract_events.txt` is generated by `scripts/kehillah_book_contracts.py`, so the new texts of the booksellers are chosen in `KehillahBookSearchWhere` (custom localization) and neither file was changed.
