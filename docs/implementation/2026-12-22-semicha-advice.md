# Seeking semicha: the suggestion and the teacher's question

**Status:** built 2026-12-22 at Daniel's request ("Build both"). xTiger-clean, not live-tested.

A player who could be ordained, and would gain by it, was never told so. Two things now say it.

| Part | What it does | Where |
| --- | --- | --- |
| **The suggestion** | "You Could Seek Semicha" in the top bar, with a line for each reason that holds. A click opens the Yeshiva Visit planner | `kehillah_semicha_actions.txt` |
| **The question** | Two weeks after a course finished well, a rabbi beside the player asks why he has never sat for semicha, and names a yeshiva. Plan the visit, wait, or refuse for good | `kehillah_semicha.0009`, `.0010` |

**When it is open** (`kehillah_semicha_advice_open_trigger`): he may enroll and is not enrolled, has
the Learning a player's semicha asks (8, `kehillah_ordination_learning_floor_value`; the 13 in
`kehillah_yeshiva_semicha_learning` is for AI students), a yeshiva of his faith runs terms, and he is
not at war, in a crisis, traveling or at an activity.

**The reasons:** no one can preside over his Bet Din; his yeshiva has no ordained head; he has
mastered three books; Learning is his best skill. The suggestion needs one. The question needs the
three books, so that it comes from study.

**Who asks:** his own rebbe, else the community's rabbi, else an ordained courtier; in the same place
and not ill-disposed to him. The yeshiva named is the most famous he could enter, within diplomatic
range if there is one. With no such rabbi or yeshiva, nothing happens and the next course tries again.

**Refusing** sets `kehillah_semicha_advice_declined`, which ends both. Otherwise he may be asked again
after five years. The visit itself is never closed.

The planner cannot be opened with Study for Semicha already chosen, so the click text names it.

## Live-test checklist

1. `event kehillah_semicha_debug.20` logs OPEN, each REASON and ADVISER in `debug.log`, then fires the
   question if a rabbi and a yeshiva are found.
2. The suggestion shows for an unordained leader with a reason, lists only reasons that hold, and its
   click opens the planner.
3. The question's first option opens the planner; its last makes the suggestion disappear.

## Not done

- Tooltips on things locked to rabbis that point to a yeshiva.
- A like suggestion for an unordained heir.
