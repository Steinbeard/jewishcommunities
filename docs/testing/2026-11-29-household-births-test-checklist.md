**Status:** CHECKLIST, 2026-11-29; nothing below has been run. For Daniel, on a test save. Covers the household
births prototype ([spec](../spec/2026-11-29-household-births.md)).

# Household births: what to test

**Setup:** Worms 1066 (`bm_1066_kehillah_worms`), playing `d_kehillah_worms`, debug mode. Before starting,
note the `kehillah`-tagged lines already in `error.log`, so new ones stand out.

Debug events report into `debug.log`: search it for `kehillah_household_debug.14`, `.15` or
`kehillah_household_births`.

## 1. The deciding test (do this first)

1. `event kehillah_household_debug.14`. For each household, note:
   - eligible or not;
   - the saved values `kh_dbg_children`, `kh_dbg_target` and `kh_dbg_chance` in the scopes dump;
   - whether ROOM is yes.
2. Pick a couple that is eligible **and** already has 1 living child. That couple is at the engine's
   unlanded limit.
3. `event kehillah_household_debug.15`.
   - **PASS** on that couple: `make_pregnant` gets past the engine limit, and the prototype stands.
   - **FAIL**: the engine blocks it. Stop here and switch to `create_character` (spec §3).
4. Open the wife's character window: is the pregnancy trait shown (after the 60-day reveal)?
5. Run 280+ days. Is the child born, at the leader's court, with the head as father and the right
   faith, culture and dynasty?

## 2. The yearly roll in normal play

6. Run 5–10 years unpaused. Count `kehillah_household_births: a householder's wife is with child` lines in
   `debug.log`. Expect roughly 1 per household every 3–5 years while below target.
7. Re-run `.14` at the end: no couple should be above its target from the roll. Engine births can still
   add one.
8. Overcrowd the Quarter: courtiers at or above capacity, so the overcrowded modifier is on the leader.
   Then run `.14` (expect ROOM no) and one more year. Expect no new `kehillah_household_births` lines.

## 3. Guards

9. **Player:** make a household head or wife the player (or play a household head). They must never become
   pregnant by the roll; `.14` says "not eligible".
10. **Age:** a wife aged 40 or older is not eligible; at 35–39 the chance is halved.
11. **Wealth:** no debug event sets wealth. Use a `run` file or `ck3_script` instead, in the leader's scope:
    `primary_title = { random_in_list = { variable = kehillah_households limit = { NOT = { has_variable = kehillah_household_ruling } } set_variable = { name = kehillah_household_wealth value = 50 } } }`.
    Re-run `.14`, then repeat with 75. `kh_dbg_target` should go 2 → 3 → 4.
12. **The leader's house:** never touched. The leader's wife gets no `kehillah_household_births` line.

## 4. Display

13. A household head's character window shows the Ba'al Bayit modifier with a fertility line, with no
    `error.log` flood on hover.

## 5. Soak (later, with court-pressure slice 7)

14. A 20-year run: courtier count per community, children born by the roll, and the frame rate against a
    baseline run with the roll off. To turn it off, comment out the call at the end of
    `kehillah_household_yearly_effect`.

## Record

Log results in a dated `docs/testing/YYYY-MM-DD-household-births-live-test-log.md`: what ran, what actually
happened, and bugs found versus pre-existing ones.
