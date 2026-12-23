# Retired content removed

**Status:** built 2026-12-22 at Daniel's request; checked by xTiger and the test scripts, not live-tested.

Removed because nothing could reach it, or because it was test scaffolding:

- **Three test activities** (AI probe, roaming scheduler probe, hand-off probe) with their effects, triggers, events, text and art. The first two were live in ordinary games. The experiment record stays in [bet_din_ai_experiments.md](../bet_din_ai_experiments.md).
- **The old yearly pulses and their events:** "The Bailiff's Demand", "An Ugly Rumour" and "Stones in the Night" (`kehillah.0001`-`.0003`), and the two dispute events (`kehillah_dispute.0001`-`.0002`). Unsubscribed since 2026-10-09, when the Bet Din took over routine cases.
- **Bet Din case 4, first version.** `kehillah_din_case4_cast_effect` replaced it.
- **The unused next-book chooser** (`kehillah_study_torah.0010`), its generated effect and its text.
- **Four synod redirect stubs** (`kehillah_synod.0105`-`.0108`).

Kept on purpose, for saves: the opinion and character modifiers these events gave (a save may still hold them), and the hidden council tasks, court positions, Homiletics migration and Examine Scripture stub.

**To check in game:** load a save from before this change, including one where an AI ruler is hosting a scheduler-probe activity if there is one, and confirm it loads and runs a month.
