# Test checklist: Teacher / Students / Chavruta rows and fellow students

**Status:** written 2026-12-13, not yet run. Covers
[the 2026-12-13 build](../implementation/2026-12-13-teacher-student-relations-ui.md). Use a test
save. Start with a clean `kehillah` baseline in `error.log`.

## Relationships tab

1. **A student with a teacher** (Rashi, `9000201`, in the Rhineland seed). Open his character
   window, Relationships tab.
   - Row 1 shows "Teacher" with Isaac ha-Levi's portrait.
   - Lovers show 4 slots, not 5.
2. **A yeshiva head with students.**
   - Row 2 shows "Students (N)" with up to 3 portraits, and "+N" past three.
   - Friends show 4 slots.
3. **More than three students:** click the expand button.
   - Expected: a full scrolling list of students.
   - If nothing happens, the engine rejects the `kehillah_students` key. Note it: the "+N" count
     still works.
4. **A character with a chavruta:** row 3 shows "Chavruta" beside Rivals, and Rivals show 6 slots.
5. **A character with none of these** (any vanilla ruler): the tab looks exactly as before.
6. **Layout:**
   - Nothing overlaps or is clipped in any row.
   - The header text fits, "Students (12)" included.
7. Check `error.log` for new lines after hovering the new portraits and headers.

## Fellow students

8. **The yearly backfill.**
   - Before the first new year, `event kehillah_teacher_debug.1` on a student shows `fellows=0`.
   - After the first new year, it shows the teacher's other students.
   - `debug.log` has `kehillah_teacher_fellows_backfill: fellow students linked`.
9. **A new student:** enrol a new student at a yeshiva. `kehillah_teacher_debug.1` on him lists the
   head's other students as fellows.

## Our Teacher Is Gone

10. **Preview the event.** As a student with a teacher, run `event kehillah_teacher_debug.3`.
    - The event shows your teacher on the right.
    - If a fellow student is more learned, he is in the lower left.
    - Option A:
      - Shown only with such a fellow.
      - Cannot be picked when he is away, and the reason reads in plain words.
      - Picking it makes him your teacher, and the old one becomes a former teacher.
11. **The real death.** As a student, kill your teacher (`kill` on him from the console).
    - Three days later the event fires.
    - `kehillah_teacher_debug.1` shows `former_teachers` up by one.
    - If no event fires, the death hook's root and target are the other way round. See the
      implementation doc's open risks.
