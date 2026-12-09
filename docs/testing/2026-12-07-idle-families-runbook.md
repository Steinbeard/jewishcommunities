**Status:** RUNBOOK, written 2026-12-07; not yet run. Covers the
[idle families and sending away](../spec/2026-12-07-idle-families-and-sending-away.md) work, steps
1–4, and the second-tier jobs. Record the results in a dated `YYYY-MM-DD-live-playtest-log.md`.

# Idle families: live-test runbook

Console commands are run in the debug console (`` ` ``), with the game in `-debug_mode`. `event X`
fires on your own character. Probe output goes to
`Documents\Paradox Interactive\Crusader Kings III\logs\debug.log`. Search for the event name, such as
`kehillah_leave_debug.1`.

Do part A before the others. Parts B to F each start from the state the part before left behind,
so run them in order on one save.

## A. Setup (5 minutes)

1. Start **Kehillah of Worms, 1066** (bookmark `bm_1066_kehillah_worms`, play `d_kehillah_worms`).
2. Pause. Open `logs\error.log` and note its last line. That's the baseline: anything below it is new.
3. Save as `idle-test-0`.

## B. Second-tier jobs (10 minutes)

1. Console: `instabuild`, so construction finishes at once. Use `gold 2000` if funds run short.
2. In the Jewish Quarter, build **Olive Press**, then **Olive Press II**. Do the same for **Dairy** → **Dairy II** and
   **Parchment Makers** → **Parchment Makers II**.
3. Hover each tier-II building:
   - **Pass:** the tooltip lists two posts it unlocks. They are the base trade plus **Oil Merchant**, **Butter
     Maker** or **Ink Maker**, each with a real name rather than a raw key.
4. Open the Businesses window and the employment list:
   - **Pass:** each new post shows with its icon, not a blank square.
   - **Pass:** the inputs are right. The Oil Merchant takes oil, the Butter Maker cattle and salt,
     the Ink Maker dyes.
5. Fill one of the new posts:
   - **Pass:** it takes a holder, and the employment counts go up by one.
6. `instabuild` again to turn it off. Check `error.log`: **pass** = no new lines that name
   `oil_merchants`, `butter_makers` or `ink_makers`.

## C. Step 1: crowding is "too many without work" (5 minutes)

1. Console: `event kehillah_leave_debug.4`. This adds 8 Jewish adults with no work to your court:
   6 single men and a married couple.
   - **Pass:** debug.log shows `excess` above 0.
2. Look at the community's pillar breakdown and outlook:
   - **Pass:** you see "Too many without work: X adults, the community can support Y" and the
     modifier **Too Many Without Work**.
   - **Pass:** nothing anywhere mentions synagogue size or room, synagogue tooltips included.
3. Save as `idle-test-crowded`.

## D. Step 2: alert and Ask Families to Leave (15 minutes)

1. Unpause for a few days.
   - **Pass:** the top bar shows **Struggling to Support Unemployed Families**.
   - **Pass:** its tooltip gives both numbers, with no `ERROR` (fixed 2026-12-08).
   - **Pass:** clicking it opens the **Ask Families to Leave** decision.
2. Pin one idle adult in the character window: open the character and click the pin, the button
   that puts them in the pinned list.
3. Console: `event kehillah_leave_debug.1`. It only reports and sends no one. In debug.log:
   - **Pass:** no line contains `FAIL`.
   - **Pass:** the pinned adult appears under `protected`, along with your spouse, your heir,
     your close family and the officers.
   - **Pass:** the chosen people are adults without work. If the married couple was chosen, the
     wife should show as `goes with family`.
4. Take the decision. The event should show up to 3 portraits and a fare.
   - Choose **No**. **Pass:** nothing happens, and nobody leaves.
   - Take the decision again and choose **Yes**. **Pass:** the fare is deducted. A message in the
     notification list (not a banner, since 2026-12-08) says how
     many went to other communities and how many took to the road. The chosen people are no
     longer in your court.
5. Unpause a few days.
   - **Pass:** the alert is gone, unless the community is still crowded.
   - **Pass:** any relative who stayed has the **Sent my kin away** opinion of you, -10 and fading.
6. Check `error.log`. **Pass:** no new lines from the decision, the event or the tooltips. Hover the
   decision and its options first, because tooltip errors only appear on hover.
7. Note how many took to the road. Part F needs some on the road.

## E. Step 3: the AI builds for work (a soak, 20–40 minutes)

1. Load `idle-test-0`. Console: `event kehillah_leave_debug.3`. This records every AI community's
   buildings, idle adults, excess, and both AI weights in debug.log.
2. Play 5–10 years at speed 5. Don't use observer mode: the probe fires on your own character.
3. Console: `event kehillah_leave_debug.3` again. Compare each community's `buildings` with its
   `was` column:
   - **Pass:** several AI communities built something, and the ones with `excess` above 0 or a
     `post-weight` above 0 built more often.
   - **Pass:** crowded communities with `crowded-quarters` of 2 or more show `excess` falling. That
     means they took Ask Families to Leave or sent settlers.
   - **Worth writing down even if it fails:** if `buildings` never changes for any AI community,
     the AI doesn't build Quarter buildings at all. That's a bigger problem than this feature, and
     the log entry should say so.
4. Check `error.log` for anything new over the years.

## F. Step 4: wanderers (15 minutes)

**Founding creates a title, which has crashed the game before. Save before every `.2` run.**

1. Load `idle-test-crowded`, the save from the end of part C. Your own community is crowded, so it won't
   take wanderers back.
2. Console: `event kehillah_wanderer_debug.3` twice. That puts 14 adults on the road at Worms.
   Nearby communities each take one family per pass, so the extra adults leave enough on the road
   to found.
3. Console: `event kehillah_wanderer_debug.1`.
   - **Pass:** 14 lines with `looking yes`, each with a location and `from` your community.
   - **Pass:** at least one line says `could found`.
4. Save as `idle-test-road`. Console: `event kehillah_wanderer_debug.2`, which runs the yearly pass.
   - **Pass, rejoining:** debug.log has `a family on the road joined a community` lines, at most
     one per community.
   - **Pass, founding:** debug.log has `families on the road founded a community`, and you get the
     usual founding news. The new community is on the map in a county near Worms, and its leader's
     court holds the rest of the party.
   - **Fail to write down:** a crash, a Game Over, a new community with no domicile, or a founder
     left in the pool while the title exists.
5. Console: `event kehillah_wanderer_debug.1` again.
   - **Pass:** those who joined a community or the new one now show `looking no`. Run `.2` once
     more and they drop off the list.
6. Optional, for the player message: load `idle-test-road`, then use `gold` and `instabuild` to
   build a job building until your community has an open post and isn't crowded. Then run `.2`.
   - **Pass:** you get **Families from the Road** with a wanderer's name.
7. Check `error.log` against the baseline.

## Afterwards

Write up a `docs/testing/YYYY-MM-DD-live-playtest-log.md` with each part's pass/fail and any new
`error.log` lines. Then, in ROADMAP.md, move the four entries (second-tier jobs, AI builds for work,
Ask Families to Leave, wanderers) from "pending" to "verified live", or list what failed.
