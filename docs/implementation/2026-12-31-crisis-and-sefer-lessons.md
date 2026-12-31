# Four more lessons: a first crisis, books and study, a first Bet Din, a first Yeshiva Visit

**Status:** built 2026-12-31, Daniel's request. Linted (see below). Not played: nothing here has been seen in the game. Follows [the first steps](2026-12-30-first-steps-lesson.md) and uses the same system.

## What was added

Each lesson opens by itself, once per machine, the first time its moment comes.

| Lesson | File in `common/tutorial_lessons/` | Opens when | Pages |
|---|---|---|---|
| A Community in Danger (`kehillah_first_crisis`) | `kehillah_crisis_advice.txt` | the player's own community has a crisis in Agitation or Armed host, and the event that opened it is closed | 5 |
| Books and Study (`kehillah_first_sefarim`) | `kehillah_sefer_advice.txt` | a library or the Ledger of Sefarim is on screen | 4 |
| Sitting in Judgment (`kehillah_first_bet_din`) | `kehillah_bet_din_advice.txt` | a court the player convened is seated | 5 |
| A Yeshiva Visit (`kehillah_first_yeshiva_visit`) | `kehillah_yeshiva_visit_advice.txt` | the player has arrived on a Yeshiva Visit he planned | 4 |

Texts are in `localization/english/kehillah_{crisis,sefer,bet_din,yeshiva_visit}_advice_l_english.yml`.

## Two lessons at once

The game shows one lesson at a time. Its own notes (`common/tutorial_lessons/_tutorial_lesson.info`) speak of "picking which lesson to show", and there is one lesson window. A lesson whose moment comes while another is open is not lost: it has not started, so it starts the next time its condition holds and no lesson is open.

- A crisis during the first steps: the crisis lesson opens when the first steps are finished or skipped, if the crisis is still in its first two phases.
- A library opened during another lesson: Books and Study opens the next time a library or the Ledger is open.
- A court seated during another lesson: the Bet Din lesson opens when that lesson ends, if the sitting is still going on. Otherwise at the next sitting.

This is from reading, not from play.

## The crisis lesson

- The first page stops the clock, as the first page of the first steps does.
- The second page opens the crisis window itself, with the same effect as a click on the red alert (`open_view_data = situation` on the community's `kehillah_crisis_situation`). The base game's lessons never open a window this way, so this is the first thing to check in play. If it does nothing, the page still says where the alert is.
- The lesson waits for the opening event to close: that event sets `kehillah_crisis_intro_accepted` on the leader while it is on screen.
- It covers the community crisis only. A Talmud trial, a decree and an expulsion have no lesson.
- Later pages do not go back if the window is closed. A click on an action may replace the crisis window, and a page that reopened it would close the action.

## Books and Study

Three widgets have a `widgetid` now, so a lesson can ask whether they are on screen: the library window (`kehillah_library_window`), the library panel of the Jewish Quarter (`kehillah_domicile_attached_library` in `gui/window_domicile.gui`, an override of a base game file) and the Ledger (`kehillah_sefarim_ledger_window`). The condition has no other test, so a landed Jewish ruler and an adventurer get the lesson too. The pages point at nothing: the library and the Ledger are different windows, and the lesson may open over either.

## The Bet Din lesson

Rewritten the same day, after [the case flow became how every case is heard](2026-12-31-bet-din-case-flow-default.md) and the old screens were removed. The first version said only what held in both ways of hearing a case; three of its four pages were then wrong in places (a chance in an answer's hover, "a few cases", a strength that came from the chance).

Five pages now: the court; Court Pressure and Court Authority; your answer and your book (Your Source, Books You Can Cite, the answer's hover and its Details); the bench and The Bench Disagrees with its four choices; the verdict, the five strengths, The Docket Is Closed and the year's wait. It gives one rule of strength, that three votes make a stronger ruling than two, and leaves the rest to the hovers.

It is written for the player who convenes, the only one who gets it. If Your Source, Books You Can Cite, The Bench Disagrees or The Docket Is Closed is renamed, change the page.

## The Yeshiva Visit lesson

Added later the same day, Daniel: "Maybe we should have one for a Yeshiva visit". A lesson for those who take part in another community's crisis was offered and declined ("no need").

- It opens on arrival, for any of the three purposes (Study for Semicha, Study Books, Learn from a Master), also at the yeshiva of the player's own community. The pages say what the three share and where they differ.
- Arrival is "at this activity as its host, and not on the road" (`has_activity_state = travel`, asked only of someone at an activity).
- The arrival event opens at the same moment in the middle of the screen. The pages are at the far left and the first stops the clock.
- It states four rules from [the visit's stay](2026-12-22-yeshiva-visit-stay.md) and [semicha by courses](2026-12-29-yeshiva-visit-quiet-weeks-and-rosh.md): three good courses earn semicha and months count more slowly; a first book within two months (`kehillah_visit_book_ceiling_days`); a partner from home rides along on a book visit only; a year before the next book visit. If one of these changes, change the page.

## Linter

The four lesson files in `common/tutorial_lessons/` now begin with a byte order mark, which xTiger asked for. The Yeshiva Visit lesson draws no report.

xTiger reports one new warning on these files: `primary_title` "is for character but scope seems to be none", on the line that opens the crisis window. xTiger does not know that a lesson's root is the player; the base game's lessons use `domicile.` in the same place.

## To check in play

1. Crisis: start one on your own community (the crisis debug events). After the opening event is closed the lesson opens and the clock stops.
2. Page two opens the crisis window. The pages at the lower left do not cover it.
3. The names in the pages match the window: Agitation, Armed host, Spared, Future Phases, Actions, Suggested Actions.
4. Library: open the Beit Midrash from the Jewish Quarter, and in another game from the character window. The lesson opens each time on a machine that has not finished it, and does not open at the start of a game with no library on screen.
5. Ledger: open it first, before any library. The lesson opens, and its pages at the far right can be read beside the Ledger.
6. Bet Din: convene one. The lesson opens when the court is seated, to the left of the sitting's window. Its pages match the screens: the slot Your Source at the top right, the bench under it, the four choices on The Bench Disagrees.
7. Open a library while the first steps are still open: nothing new opens. Finish them, open the library again: Books and Study opens.
8. No line that names one of the four lessons in `error.log`.
9. Yeshiva Visit: plan one. Nothing opens on the road. On arrival the lesson opens at the left of the arrival event and the clock stops. On a term, the line Toward semicha is in the Yeshiva Visit window as page three says.

To see a lesson again, take its name out of `tutorial.txt` while the game is closed, or use Reset Reactive Advice.
