**Status:** LIVE-CHECK LOG, 2026-12-15 overnight run. Each check was run by a Sonnet subagent in its
own CK3, started through the xtiger MCP tools with no other CK3 open, and closed afterward by PID.
Build record: [the overnight build](../implementation/2026-12-15-learning-journeys-overnight.md).

# Learning journeys: overnight live checks

**Static checks on every slice:**
- **xTiger** reported nothing new against the baseline. The only new findings are the 1.21 tokens
  it does not know yet (`trade_good_need`, `prosperity_growth`) and one vanilla gui field.
- **pytest** showed only the 12 failures already known before the run.

## Slice 1: the building is the yeshiva (1066 Worms)

**Pass**, except step 7.

- **Boot:** clean for the change.
- **Start ranks:**
  - Worms: rank 1, `beit_midrash_03`, fame 60, `qd_beit_midrash_03`.
  - Jerusalem: rank 3, `_05`, fame 80, `qd_05`.
  - Lucena: rank 2, `_04`, fame 50, `qd_04`.
  - No old `kehillah_quarter_yeshiva_*` building stands.
- **`kehillah_yeshiva_debug.1`:** reads "QUARTER BUILDING Yeshiva".
- **Founding path (Mainz):** raising Mainz to `_03` ran the founding effect: fame 25, the founded
  flag, the news "has founded a yeshiva under Ray Isaac", and `qd_03`.
- **Mirror down:** lowering to `_02` stepped the district to `qd_02` and the rank to 0.
- **Tooltip:** the Metivta tooltip lists the fame gate, "The yeshiva's name is great enough for a
  Metivta".
- **Not done:** two months of play. Speed keys were unreliable while the console had focus.

## Slice 2: the regency (1066 Worms)

**Pass.**

- **Travel:** a trip to Mainz started a regency (Rav Asher), with vanilla's "Regency Begins"
  notice. It ended on return ("Power Sharing Ended") through vanilla's `diarchy.0112`.
- **Prison:** imprisonment by the county holder started the regency. Release ended it through our
  check (`kehillah_regency_end_if_home_effect: the regency ends`).
- **Character window:** shows the Regent slot.
- **Regent's menu:** Swing the Scales of Power and Dismiss Regency.
- **Debug events:** `.2` and `.3` start and end it at home.
- **error.log:** no lines from the new files.
- **Not tested:** the aborted-journey path.

## Slice 3a: Gaonates by name (1178 Sura, then 1066 Worms)

**Pass**, after two fixes.

- **1178 starts:**
  - Sura (Yosef 9001460) and Pumbedita (Nahum 9001461): Metivtot, geonic, fame 150.
  - Baghdad (Samuel ben Eli): Academy, name baghdad, not geonic.
  - The Kallah: open to Sura and Pumbedita, not to Baghdad.
- **Vacancy and refill:** removing the Rabbi trait from Sura's Gaon emptied the seat, and the
  vacancy event (.0002) rendered fully. Restoring the trait filled it again, and the seat-filled
  event (.0001) rendered.
- **1066 starts:**
  - Sura and Pumbedita: Yeshivot, names held, not geonic, fame 15.
  - Jerusalem: a geonic Metivta.
- **Take-up path:** raising Pumbedita to a Metivta under its rabbi leader filled the seat.
- **Found and fixed before the commit:**
  1. The `.0001` option tooltip used `ROOT.Char`. It printed blanks and logged about 940 loc errors.
     It now uses `GetPlayer`.
  2. Jerusalem in 1178 started as a living Gaonate. It is now a Yeshiva holding a vacant name.

  Neither fix has been re-run live.
- **Not tested live:** taking up a fallen name from a scattered record. No start has one: every
  name is held by a living community.

## Slice 3b: the Assembly on the Mount of Olives (1066, playing Jerusalem)

**Pass after fixes.**

- **Triggers:** Jerusalem's Gaon can host the Assembly and cannot host the Kallah.
- **Planner:** lists "Assembly on the Mount of Olives" and not the Kallah. Its text renders, and
  only Jerusalem is a valid venue.
- **Phase events:** .0001, .0010 and .0020 render with real names ("Let Abraham walk in front of
  me", "Read Sar Shalom's name first, as a Haver of the academy").
- **Close:** .0099 reports the attendance (18). Its tooltip gives fame (+9 for the 18), Greatness
  (moderate), gold and prestige.
- **Haver:** six guests received the Haver modifier.
- **error.log:** no loc errors from the Assembly's text.
- **Found and fixed:**
  1. **Phases 2 and 3 stalled** in "Waiting". They lacked the Kallah's `on_enter_phase` nudge.
  2. **The Kallah's two-month arrival** put Hoshana Rabbah in December. The Assembly is now planned
     July to September, and guests have one month to arrive.
  3. **Two "variable not set" lines** came from `kehillah_kallah_attendance`. The Kallah's reward
     values are now guarded.
- **Re-check after the fixes:** planned 15 Sep 1066, all four events fired unaided (31 Oct, 3 Nov,
  7 Nov, 9 Nov), with nothing in error.log from the Assembly.
- **Not tested:** .0098, the event for a player guest, since no player was a guest.
