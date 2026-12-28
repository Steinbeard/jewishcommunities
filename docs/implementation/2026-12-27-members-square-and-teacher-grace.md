# Members on the Domain tab, and a teacher who stays through a short absence

**Status:** built 2026-12-27 from Daniel's notes; not checked with xTiger, unit tests or the game yet. The interface files (`gui/`) need a restart of the game to be sure of loading.

## Members, not householder families

- The square on the Domain tab reads **Members** and counts the adults of the community, the leader not included. The number is `kehillah_employment_adults_value`, the count the Community Economy already uses. Its box of the same kind follows, since both open one window.
- The hover says what members are and why their number matters, then counts adults, those with a post, study or trade, those without work, and children (`kehillah_members_children_value`).
- The window lists every adult: name, post or study, and whose household he or she is of. A head of a household has a brighter line with the family's trade. Order (`kehillah_member_order_value`): the leader's house, the council, posts, study and trade routes, then by the family's trade, eldest first. The list is made when the window opens (`kehillah_members_list_effect`); someone who dies or leaves drops out at once, and a newcomer shows when it is next opened.
- Households work as before. Texts that said "counted among the householders" now speak of a household of one's own.

**Left as it is.** The Pressure square does not count adults: its cases grow with the number of *families*, so its hover still gives that number. "Householders" stays in event texts, offices, disputes and the death screen, where it is an ordinary word.

## The teacher's grace

- A teacher in the seat keeps it for 60 days after he and the reader part (`var:kehillah_study_teacher_near`, a dated variable on the reader). It is renewed by the study scheme's monthly check, and as a journey starts, while they are still together. A new teacher must still be near. The rule is one trigger, `kehillah_study_teacher_may_sit_trigger`.
- When the seat is empty at the monthly check (or when the Learning window opens), a player is told who left and why: death, prison, illness, faith, post, too long apart, or a poor opinion. Death is told the same day. If no reason is found, the reader sent him away himself and nothing is said. A new course or a yeshiva visit that empties the seat also says nothing.
- The scheme's own rule never makes a teacher leave over opinion alone (the leave threshold is -25, and the worst opinion scores 0 before the game's own terms), so that message may never be seen.
- The hover on "Teacher" in the scheme window says that a teacher not of your court teaches you only while you stay near.
- The chavruta's seat was left alone. Its location test is shared with other uses, and he already sits down again by himself on return.

## What to look at in the game

1. Domain tab: the Members number equals the rows in the window and the Members box in the Community Economy.
2. The window with a large community: it scrolls, the last row is whole, no line is cut.
3. As an adventurer with a teacher in another court: leave the county and return within two months; he keeps his seat. Stay away longer; one message names him.
4. Take a teacher out by hand: no message.
5. `error.log` stays clean with the Members window and the scheme window open.

## Pressure counts members too (same day)

**Changed later the same day:** beyond ten members each further one adds less; see [the balance note](2026-12-27-balance-after-the-first-long-run.md).

Daniel: "could we change pressure to be from members? Adult members I think". The Bet Din's Pressure grew by 0.5 a quarter for each household, 0.5 for a household head of hard nature and 1 for each pair of rival heads. It now grows by 0.2 for each adult member (the Members square's count), 0.25 for each member of hard nature and 1 for each pair of rival members, so a community of five families grows about as before. The tooltip's list names members, not heads; it is made once a quarter (title list `kehillah_court_strained`), so it is empty until the first quarter of a new game. Not linted, not played. To look at: the Pressure tooltip's "Members of the community" line and list, and whether the yearly growth of a large community (Baghdad, Fustat) is still one that three good rulings can relieve.
