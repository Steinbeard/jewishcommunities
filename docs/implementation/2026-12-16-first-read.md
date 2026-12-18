# The first course on a book is a plain Read

**Status:** built 2026-12-16, source-checked; not yet live-tested (checklist at the end).
Brings the build in line with `docs/spec/2026-12-14-study-rework.md` ("Tracks open once the book
is Read"), which the build had folded into one step.

## Why

Daniel asked why Sefer Yetzirah, a lesser book in Ashkenaz, showed "Study for Esoteric:
Mysticism", a label that looks like a depth track. He then pointed out that a book is lesser for
some readers and core for others: Sefer Yetzirah is a core text for Merkabah mystics. "Core" is
checked live, by the book's standing in the reader's rite (`kehillah_reading_<work>_core_trigger`,
standing ≥ Authoritative). Labelling by "lesser vs core" would show the same book two ways.

Daniel chose option 2, a single rule for every book in every rite, and agreed to make the first
Read shorter.

## The rule

- **First course on any book: a plain Read.** You get the "Read the [book]" option
  (`kehillah_study_torah.0002.read`) with no reading to choose.
  - On success the book is Read. A core book gains no reading and no depth.
  - A lesser book still offers its reading afterwards through the Read event, as before.
  - The course opens with about half its progress already done
    (`kehillah_study_first_read_head_start`, 0.5).
- **Later courses:**
  - On a book that is core in your rite, the reading options appear, and each pass is a depth
    step (`kehillah_current_tracks_open_trigger`: core, and already Read).
  - On a book that isn't core, the course is a plain reread.
  - If a Synod or doctrine later raises a book you've already Read, its tracks appear on your next
    course.
- **The yeshiva, rebbes and AI:** they go through the same `kehillah_record_reading_method_effect`.
  The depth step there now requires the book to be on `kehillah_mastered_works` already. Every
  caller adds it to that list only after recording, so a first Read never steps depth on any path.
  The AI takes the plain Read option on every course, as it took the old fallback.
- **Legacy rule:** a book mastered before readings existed counts its first reading as known
  (depth 1). A plain first Read of a core book is now marked in `kehillah_mastery_typed_first_works`,
  so that legacy rule doesn't hand out the depth the Read withholds.
- **Existing characters** keep the depth and readings they already have.

## Code

- `scripts/kehillah_reading_depth.py`: the depth step requires that the book was already Read.
- `scripts/kehillah_mastery_methods.py`, on a core book:
  - recording a reading and the Read event's offer both need the book already Read;
  - a first Read marks it as read the new way.
- `common/scripted_triggers/kehillah_mastery_methods_triggers.txt`:
  `kehillah_current_tracks_open_trigger` and `kehillah_current_first_read_trigger`.
- `events/kehillah_study_torah_events.txt` (`.0002`):
  - the twelve reading options require open tracks;
  - the old fallback became the plain Read, which also seats a chavruta candidate.

## Live-test checklist

1. **First course on the Torah** (not yet Read):
   - Only "Read the Torah" and "Never mind" appear.
   - The progress bar starts about half full.
   - On success the book is Read, with no depth in any reading.
2. **Second course on the Torah:**
   - The reading options appear.
   - Passing one gives depth 1 (Acquainted) in that reading.
3. **Sefer Yetzirah as an Ashkenazi reader:**
   - "Read the Sefer Yetzirah", with the tooltip "Its reading: Mysticism".
   - After a successful Read, the Read event offers Mysticism.
   - A later course is a plain reread again.
4. **Sefer Yetzirah in a Merkabah rite with Hekhalot canon:**
   - The first course is a plain Read.
   - The second shows "Mysticism" with course odds as a real track.
5. **A character with existing depth** keeps it, and goes straight to the reading options on books
   they have already Read.

## Choosing a reading

**Status:** built 2026-12-16, live rendering pending.

The first course introduces the book and offers a plain Read. Later courses on a core text ask how
you will study the book. Each available reading shows its own course odds from the same preview
as its tooltip. Low is below 40%, Medium is 40% to below 70%, and High is 70% or more. A reading at
its depth cap says Track complete. The tooltip identifies the next step and suggests a teacher or
commentary for the same text and reading when there is no guide.

The course starts as soon as the player chooses an option. The selected reading carries into
course events and determines which track advances on success. Passage questions are available
through Send a She'elah while the course is active. Its passage option names the current work.
Books below core standing use plain readings. A successful first Read of such a book can
introduce its reading in the follow-up event.

For the rendering check, open a first Read with a chavruta, then reopen the Bavli's Seder Nashim
after reading it. Compare the Iyyun, Pesak and Aggadah buttons to their tooltips, including a
completed track. Check a core text with no open reading, and a reader for whom Remez is the only
available reading. After starting the course, check Send a She'elah on an eligible teacher.
