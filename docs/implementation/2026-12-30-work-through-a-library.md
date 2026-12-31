# Working through a library

**Status:** built 2026-12-30 at Daniel's request ("Your character picks each next book; windows open only for real
decisions"). No xTiger reports on the change; the study tests pass. Not played; needs a restart.

Daniel, on the shorter courses: "Now study is too involved!!! Since you need to choose a new book every half a
minute". The courses were lengthened ([how long a course takes](2026-12-29-study-pace.md)); this takes away the
windows between them.

## What the player sees

- "What Shall I Study Next?" has one more choice: "I will work through the books of this library, one after another."
  It is there when the library holds a book he could take up, and not on a visit or a yeshiva term.
- From then on a finished book sends a message with what it gave and the next book's name. No result window, no
  choice, no opening window.
- A window still opens when the book teaches a way of reading, when he may become a Religious Scholar, when a teacher
  has a lesson for him, when the book was one his rite forbids, and when nothing is left to read. After the first
  three he goes on by himself.
- A deeper course, which he has to choose by hand, opens its result and then "What Shall I Study Next?" as before.
- The decision "Choose My Own Books" (beside Learn Torah) ends it; the book in hand is kept. Closing the book, ending
  the scheme or starting a new one ends it too. A visit elsewhere does not: it goes on when he is home.

## Which book comes next

The unread book that stands highest in his rite, in catalog order among equals. Left on the shelf: books at standing 3
or less, and books that argue for a tenet his rite forbids, since reading those costs Piety or puts the reader under
suspicion. The older random draw does not look at that, so it is not used here.

A book he did not understand is tried once more (2026-12-31, from Daniel's suggestion that the message say "Trying it
again"; not played). After a second failure it is set aside: the odds do not rise with each try, so trying without end
could hold him at one hard book for years. When only such books are left he is asked, and can try the last one again there.

These choices are Claude's: the order, setting a book aside after a second failure, and leaving distrusted books alone.

## How it works

`kehillah_study_through_effects.txt` (its head lists the variables). `kehillah_study_through_check_effect` runs in the
scheme's `on_phase_completed` and picks the next book before anything opens, so that the message can name it and the
last book still gets its result window. The next course is started by hidden events (`kehillah_study_guidance.0010`,
`.0011`), after the scheme's own reset, which would undo a first reading's head start.
`scripts/kehillah_study_through.py` writes the picker; `kehillah_library_catalog.py` runs it.

## To look at in the game (restart it first)

1. Finish a book, choose "I will work through the books of this library": a message names the book taken up, and the
   scheme shows it a quarter of the way in, with the study partner still seated.
2. `event kehillah_study_flow_debug.5` ends the course at once. A message should come and the next book start.
3. The same with a book that teaches a way of reading he does not know: the result window asks, then he goes on.
4. `event kehillah_study_flow_debug.6` writes to `debug.log` whether it is on and which book comes next.
5. The decision "Choose My Own Books", then the end of the course: the windows are back.
6. A yeshiva visit and back: it goes on at home.
7. Fail a book: the message says "You are trying it again" and the same book starts. Fail it again: the message names
   another book.
