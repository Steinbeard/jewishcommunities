# The first steps of a Kehillah leader, and a quiet first year

**Status:** built 2026-12-30, Daniel's request. Played at Worms 1066 only (see Seen in play); Daniel has not read or played it. Supersedes the welcome lesson of [the advice lessons](2026-11-06-kehillah-advice-lessons.md).

## The lesson

`kehillah_first_steps` in `common/tutorial_lessons/kehillah_welcome_advice.txt`, thirteen short pages. It opens by itself two seconds into the first game in which the player leads a Kehillah. The old one had to be opened from an alert, explained more than it asked for, and told the player to Set the Community's Goal, a decision removed long ago.

| Page | Goes on when |
|---|---|
| Leading a Kehillah | Next |
| Open Your Realm | the Realm window is open |
| The Three Pillars | Next |
| Open the Laws Tab | the Laws tab is open |
| Choose a Leadership Style | a style is chosen, or Next |
| Your Council | the Council is open |
| Five Officers | Next |
| The Jewish Quarter | the Quarter is open |
| Order a Building | something is being built, or Next |
| Open a Book | a course of study is under way, or Next |
| The Bet Din, Your Host, Your First Year | Next |

- A step already done when the lesson reaches it is passed over. Back therefore goes to the last page that asks for nothing, or it would jump forward again.
- Every page but the last can skip the lesson.
- Progress is kept per machine in `tutorial.txt`. The lesson has a new name, so testers who finished the old one see it once. To see it again, take `kehillah_first_steps` out of that file while the game is closed, or use Reset Reactive Advice.
- The alert `action_kehillah_welcome_advice` is gone. The adventurer's lesson and alert are unchanged.
- The Laws tab button has a name now (`kehillah_laws_tab_tutorial_uses_this`) so the lesson can point at it.

## Where the pages sit

Order a Building and The Bet Din are at `far_right`. At `bottom_left` the first covered the building panel's Upgrade button and left Demolish showing; in the middle the second covered the study event that opens with it. The game's highlight is faint on the small round buttons, so the text also says where each one is.

## Spain and Persia

The base game opens the window of the struggle on the first day there, over the whole screen, and the lesson used to open on top of it (seen at Granada and Sura, 2026-12-30). A Kehillah that starts inside a struggle now gets the lesson a day later: `common/on_action/kehillah_first_steps_on_actions.txt` sets a flag that runs out by itself. The first page also stops the clock. Played at Sura 867: the struggle window stands alone, and the lesson comes on 2 January. That time it landed on another event, a dealer in books, that had come the same day; not looked into further.

## Contracts

`common/script_values/kehillah_contract_values.txt`, `kehillah_ct_board_roll_effect`.

- **First year:** the first quarter's look used to bring an offer for certain. It now starts a wait of a year (`kehillah_ct_first_wait_years`); the first offer comes at the first look after it. The wait is on the community's title. Not under the game rule Often.
- **After that:** Normal is 30 in 100 a quarter, was 40: about 1.2 offers a year. Rare and Often are as before. A community at the ruler's seat still adds 15.

## Seen in play

Worms 1066, test game, 2026-12-30:

- The lesson opened by itself, every step that waits for something went on by itself, and finishing it was recorded.
- Clock run from 15 September 1066: no offer of work for the first year; the first came between 13 October and 24 December 1067.
- No line about the lesson or the wait in error.log.
- Not looked at: other starts, a screen smaller than 2560 by 1440, a larger interface scale.
