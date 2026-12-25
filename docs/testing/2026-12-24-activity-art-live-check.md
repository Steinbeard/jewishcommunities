# Activity art live check

**Status:** In-game rendering pending, 2026-12-24. See [the paintings and source checks](../implementation/2026-12-24-activity-art.md).

The Terra tester launched the art branch twice with `scripts/kehillah_isolated_ck3_test.ps1 -Visible` and checked process ownership and the isolated profile. The aim was to see a European Bet Din or Yeshiva Visit header at Worms in 1066.

- The first session (PID 35896) was still initializing when inspected. The log reached the main menu as the test ended. A separate game was left alone.
- On retry (PID 34360) Task Manager was in front on the only display. The tester could not focus the verified game window and sent no input. Both test processes were closed individually.

Neither startup log showed activity texture errors. No activity was opened, so on-demand texture loading, cropping and regional selection remain unverified in game. The logs contained unrelated findings, including county GUI messages.

For a visual check, compare the planner at Worms with one at Fustat. Check a Yeshiva Visit across regions after arrival for the change of scenery. The Synod and Sanhedrin should have distinct headers, and the Gaon's gatherings should show the academy and the Mount of Olives respectively.
