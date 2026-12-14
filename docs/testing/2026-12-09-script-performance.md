# Script performance captures

**Status: SOURCE BUILT 2026-12-09. Native capture and console probes await a live check.**

Use CK3's Script Profiler to time actual trigger, effect, and weighting work.
The installed build contains the profiler console commands and export schema.
The mod's debug events log capture markers and set the staffing comparison
condition. Logging inside candidate loops would add work to the paths under test.

## Capture

1. Open a copy of the affected save in a fresh debug/develop session. Pause,
   close panels, fix the camera, and use the same autosave settings each run.
2. For the baseline, enter `event kehillah_performance_debug.1`. For the variant,
   reload the original save and enter `event kehillah_performance_debug.2`.
   The variant skips recurring hiring in the AI household economy pass and the
   employment settlement. Use the original save for each run so both begin with
   the same appointments and vacancies. The flag persists if the variant is saved.
3. Enter `Script.Profiling.Start`, close the console, and advance the same six
   game months at speed 5. Pause, enter `Script.Profiling.Stop`, then
   `Script.Profiling.Export`. With no argument the engine numbers the CSV in the
   active game's `logs` directory. `event kehillah_performance_debug.3` adds an
   optional checkpoint to `debug.log`. Run `.1` again to restore hiring in the
   variant session.
4. Repeat each condition three times. Record elapsed time separately with the
   profiler off for the simulation benchmark. For diagnosis use profiling in both
   builds and compare captures over matching game dates and tick counts.

Pass the path printed by `Script.Profiling.Export` to the summary script.

```powershell
$capture = 'C:\path\to\logs\script_profile_000.csv'
python scripts/kehillah_script_profile.py $capture
python scripts/kehillah_script_profile.py $capture --match employment --limit 30
python scripts/kehillah_script_profile.py $capture --match ai_will_do
```

Use **self time** to rank where time was spent and **total time** to inspect a
single site's cost including its children. Summing total time across nested
sites can count the same work twice. Compare call count and max time alongside
self time to distinguish frequent checks from occasional spikes. The summary
retains the CSV's native units.

| Feature | Search terms or script sites |
| --- | --- |
| Staffing | `employment`, `kehillah_employment_fill_vacancy_effect`, native court position aptitude |
| Household economy and site refresh | `household`, `business_refresh` |
| Newcomers and family scoring | `newcomers`, `kehillah_roster_fit_effect` |
| Study, book requests and inspirations | `study_torah`, `mastery_methods`, `book_merchant`, `book_contract`, `sefer_inspiration` |
| Crises and host reactions | `crisis`, `mob`, `host_arrest` |
| AI weights | Search the decision, interaction or event filename first. Use type and variant where the engine labels the weighting row. Check source line for context. |

The default summary includes mod-named files. A `--match` search can include
vanilla overrides and shared native callers. If a weight is rolled into a parent
site in the export, use that site's timing rather than inferring a separate cost.
A paused comparison with the Employment window open can catch script work from
UI bindings. Measuring frame pacing also requires a frame-time capture.

xTiger validates the probes and can help a Luna tester drive a dedicated CK3
instance where its live tools are connected. CK3 records and exports the timings.

## Windows trace for a frozen loading screen

Windows Performance Recorder can capture activity between CK3 log entries. Use
this for a 100% loading freeze or paused map stutter. The installed Windows
command-line recorder lists both `GeneralProfile` and `GPU` in `wpr -profiles`.

1. Reach the bookmark screen with the mod enabled. Open PowerShell as
   Administrator, and run `wpr -status` to check for an existing recording.
2. Start the capture, then click Play on a fresh 1066 start. Note the wall-clock
   time when the window stops and starts responding. If it hangs, capture at
   least the first minute. Stop soon after it recovers, or after about two
   minutes if it stays frozen.

   ```powershell
   wpr -start GeneralProfile -start GPU -filemode
   ```

   ```powershell
   wpr -stop "$env:TEMP\ck3-modded-map-load.etl"
   ```

3. Run the same test on a fresh vanilla 1066 start with matching launch flags
   and graphics settings. Save it as `ck3-vanilla-map-load.etl`. Record straight
   from before launch instead if reproducing the earlier freeze before the main
   menu. For paused map stutter, capture 20 to 30 seconds of panning with all
   windows closed, using the same location and zoom in both runs.

In Windows Performance Analyzer, select the interval around the freeze and
focus on `ck3.exe`. Compare CPU Usage (Sampled), CPU Usage (Precise), disk
activity, hard faults, and GPU activity. Sustained hard faults backed by
`pagefile.sys` plus low available RAM support memory pressure. Reads of game
assets without those signs point toward loading or streaming. A busy CK3 thread
without much I/O suggests active processing. Low CPU usage during a thread wait
calls for inspecting the wait's duration and stack.

Task Manager's Memory tab can record **Available** and **Committed** during
the hitch. The installed RAM total and CK3's working set alone cannot establish
memory pressure. Dedicated GPU memory is a separate measurement.

[Microsoft's Windows Performance Recorder and Analyzer guide](https://learn.microsoft.com/en-us/troubleshoot/windows-server/support-tools/support-tools-xperf-wpa-wpr)
