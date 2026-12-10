# Shared job row: keeping generated GUI small

**Status: BUILT 2026-12-10 (commit `4c1bfea1`), live-checked by Daniel.**
This changes how `scripts/kehillah_workplace_ui.py` emits the Community Economy
rows, which were built in the 2026-12-01 workplace-manager rebuild. The
evidence is in
[2026-12-10-boot-memory-bisect-log.md](../testing/2026-12-10-boot-memory-bisect-log.md).

## Rule for generated GUI

**Never paste one GUI block per item from a generator.** CK3 parses and
compiles every line of every `.gui` file at boot, whether or not anything is
ever shown. The memory it takes grows faster than the file does. At 1.3 MB,
`kehillah_employment.gui` alone took 20+ GB and stalled boot for 5+ minutes.

Instead:
1. Write **one `type`** and place it once per item, passing only a data object
   (here `datacontext = "[GetCourtPositionType('<position>')]"`). Placing a type
   many times is cheap: 93 placements loaded like no panel at all.
2. Inside the type, reach item-specific text, values and checks through
   **computed names**:
   - `Localize(Concatenate(...))` for loc keys, including keys that contain
     their own data functions;
   - `GetCharacterEmployedAs(<CString expression>)`;
   - `MakeScope.ScriptValue(<expression>)`;
   - `GetScriptedGui(<expression>)`;
   - `GetBuildingType(<expression>)`.

   All were live-checked on 10 Dec. **Texture paths built with Concatenate
   render blank**, so take icons from a data object (`CourtPositionType.GetIcon`).
3. Put complex per-item logic in **loc**, not GUI. CK3 parses a loc key's data
   functions only when the key is shown.
4. Keep any generated `.gui` file to a few hundred KB. After a large GUI change,
   time a boot and note its peak memory (the method is in the bisect log).

## How the job row works

- `kehillah_wp_key_<position>` maps a position to its job id; `job_name()` and
  `job_loc()` in the generator build the computed names from it.
- Per-job flags are loc keys holding `yes` or `no`:
  `kehillah_wp_<job>_f_income`, `_f_earns`, `_f_affluence`, `_f_greatness`,
  `_f_stability`, `_f_inputs`, `_f_native0`, `_f_native1`. The row compares
  them with `ObjectsEqual(..., 'yes')`.
- **Inputs:**
  - Without a workshop building, the row shows one loc line,
    `kehillah_wp_<job>_inputs_market`. Each input's colour (`_cP`, `_cY`,
    `_cN`, `_cW`) is picked from the same market checks as before.
    `kehillah_wp_<job>_inputs_tt` joins each input's tooltip.
  - With a workshop building (`kehillah_wp_<job>_bld_0` or `_bld_1`), a
    `flowcontainer` lists that building's live needs
    (`GetNeedsAtProvince`), coloured by how well each is met.
  - Loc read by computed name has no widget datacontext, so `TradeMarket.` is
    rewritten to the global path through `DomicileWindow`.
- The experience stage reads its custom loc through
  `kehillah_wp_stagefn_<position>`.

## Departures from the 2026-12-01 panel

- The inputs line is one string with one combined tooltip; before, each input
  had its own label and tooltip.
- With a workshop building present, the line lists all of the building's
  supply needs, not only the job's own inputs.
- The job icon comes from the game (`CourtPositionType.GetIcon`), not a file
  path.
- The Yeshiva section icon (`kehillah_wp_yeshiva.dds`), first hand-edited into
  the GUI, is now set in the generator.

The old per-job function is kept as `legacy_row()` for reference; nothing
emits it.
