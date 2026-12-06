**Status:** LIVE PROBE RUN 2026-12-05; native Treasury deposits and worker payments verified on Worms. Domicile income did not reach Treasury during the elapsed-time test; alternative native income candidates remain unverified. No production migration. Test-only companion to the [income audit](../implementation/2026-12-04-community-economy-income-audit.md). Does not enable Treasury in the released government.

# Native Treasury prototype

`scripts/kehillah_treasury_prototype.py ABSOLUTE_EMPTY_OUTPUT_DIRECTORY` generates a disposable overlay outside the checkout. It copies this checkout's Kehillah government and adds only `treasury = yes`; it does not add administrative budget flags, convert costs, change succession, or transfer existing personal wealth. Mount it after the audit checkout in a separate test profile. Never use a campaign save. The generator rejects the checkout and its subdirectories, and rejects a nonempty output directory.

Console events:

| Event `kehillah_treasury_probe.N` | Action |
|---|---|
| 1 | Log gold, Treasury, monthly gold balance, Treasury income and balance |
| 2 | Add 10 Treasury, log resulting state |
| 3 | Transfer 5 personal gold into the same character's Treasury |
| 4 | Pay 5 Treasury as gold to a random courtier, logging recipient balances |
| 5 / 6 | Add / remove exactly +1 domicile monthly gold |
| 7 / 8 | Add / remove the salary-budget Treasury base candidate (+1) |
| 9 / 10 | Add / remove the liege Treasury income candidate (+1) |

The last two modifier pairs are experiments, not approved income channels. Compare snapshots after an engine tick and over a full month, and compare the vanilla Treasury tooltip against cash transactions. A successful `add_treasury` effect does not establish recurring Treasury income. Check error.log against the boot baseline and close only the recorded isolated PID. Save/reload, construction, appointment succession, AI and spending migration remain separate follow-ups unless explicitly covered by actual results below.

## Actual attempt, 2026-12-05

A Luna tester connected directly to `xtiger-mcp.exe` over stdio without changing global Codex configuration: send MCP `initialize` (protocolVersion `2024-11-05`), `notifications/initialized`, then `tools/list`. Set `CK3_USER_DIR` in the server process to the exact isolated game's `-userdir`. This exposed `ck3_script`, `ck3_logs`, `ck3_click` and other tools despite their absence from the session's initial tool inventory. Status reported CK3 1.21.1.1 and xTiger 1.6.10-alpha. Future sessions should try this route before concluding tools are unavailable.

The overlay and the audit checkout were mounted, in that order of priority (audit first, overlay second), in `C:/Users/Daniel/.codex/ck3-test/treasury-prototype-20261205`. Explicit launch used `-debug_mode -develop -gdpr-compliant -userdir=...` and window title `Kehillah_Treasury_Probe`; owned PID was 19700. No other CK3 process was present before launch. The prototype parsed: log reported all ten probe events loaded. No active campaign government files were changed. Active checkout validator baseline was 0 fatal, 1037 errors, 2105 warnings, 37 untidy, 166 tips; this is not a fixture runtime pass.

The tester reached Worms 1066 / Isaac at character selection. Repeated Start clicks closed the details panel without entering a campaign. The diagnostic marker file was correctly written in this profile's `run/xtiger_script.txt`, but the console replied `No game state`; no marker or completion line appeared. This confirms the precondition failed, not a financial result. No money-changing events were fired. The test instance was left at the selection screen to allow Daniel to start the campaign manually; recheck process ownership before resuming. No Treasury destination, native income-display, transfer-conservation, monthly accrual or succession result is claimed.

## Retry: actual numeric runtime results, 2026-12-05

Luna corrected the Start button hit position (`x=0.885, y=0.91`, rather than the lower previous click), entered a campaign and confirmed Isaac HaLevi of `d_kehillah_worms`, internal ID 34645 / history ID 9000002. The first overlay setup returned `has_treasury=no`; transfers reported that the character did not use Treasury. This is not proof the engine lacks support: effective override precedence and the absent government flag remained confounding factors. The old formatted logging string also raised `pdx_data_localize` errors and emitted blank fields, including after numeric formatting was added.

A disposable campaign save was created. The first owned process (19700) was closed, then a complete standalone copy of the audit checkout was made outside the repository at `C:/Users/Daniel/.codex/ck3-test/treasury-standalone-mod-20261205`, with the prototype government and events. This version has both `treasury=yes` and `government_has_treasury`. Only this mod was mounted in the fresh `treasury-standalone-profile-20261205` userdir; owned PID 9368. The saved campaign was copied and loaded (the save's old mod-list metadata reported missing mods). Runtime checks confirmed both Kehillah and Treasury flags and `has_treasury=yes`. Because load arrangement and flag changed together, this does not independently prove which fixed activation.

Formatted localization logging was replaced by `save_scope_value_as` and `debug_log_scopes`, which yielded numeric values. The generator now supports `--with-treasury-flag` (the successful setup used this flag together with the Treasury rule) and uses these raw numeric dumps. Financial probes explicitly scoped the holder of `title:d_kehillah_worms`; a portrait/UI ambiguity was not used to infer the actor.

| Step | Leader gold | Treasury | Worker gold | Result |
|---|---:|---:|---:|---|
| Baseline | 115 | 10 | — | Monthly gold balance 2.72; monthly Treasury income 0.00 |
| Add 10 Treasury | 115 | 20 | — | Treasury credited, personal gold unchanged |
| Transfer 5 own gold into own Treasury | 110 | 25 | — | Equal debit and credit |
| Pay worker 5 Treasury as gold | 110 | 20 | 0 → 5 | Treasury/recipient transfer conserved |

These are disposable test balances, not the community's real starting budget. The earlier formatter errors are probe faults, not evidence that these raw-measured transactions failed.

### Elapsed-time income and vanilla display

The +1 domicile modifier was active from 15 September to 16 December 1066. Leader gold changed 110 → 121.69, while Treasury remained exactly 20 and `monthly_character_treasury_income` remained 0.00. At the end, monthly gold balance was 4.86 rather than the earlier 2.72. Ordinary campaign events also ran, so this is not an isolated measurement of the +1 modifier or a proof of exact job-income reconciliation. The vanilla top bar showed Treasury 20.0 and +0.0 income. Thus native Treasury activation did not automatically redirect domicile income during this test.

The salary-budget-base +1 and liege-add +1 candidates were applied sequentially; their immediate Treasury income remained 0.00. No full month elapsed under each candidate and their cache behavior was not established. They remain UNVERIFIED, not proven impossible. The final date was 20 December 1066. No save/reload Treasury persistence, construction payment, succession, insolvency or AI behavior pass is claimed.

### Errors, reproducibility and cleanup

Four built-in snapshot events produced the known `pdx_data_localize.cpp:161` formatter error, even with `|2`; raw script scope dumps bypassed it. The reusable generator now emits raw saved scope values instead. Baseline included six setup script-system errors; two unrelated simulation errors appeared during the elapsed-time run. There were no Treasury transfer-effect errors in the successful standalone run. The first failed activation run did have such transfer errors and is recorded above separately.

The tester rechecked PID 9368's isolated userdir and title and stopped only that process. The prior PID 19700 had also been stopped by ownership. No production campaign or global Codex configuration was changed. Disposable fixtures, logs and save remain under the two Treasury test profiles for review. The reproducible working script pattern is:

```text
title:d_kehillah_worms = {
    holder = {
        save_scope_value_as = { name = ke_probe_gold value = gold }
        save_scope_value_as = { name = ke_probe_treasury value = treasury }
        save_scope_value_as = { name = ke_probe_gold_balance value = monthly_character_balance }
        save_scope_value_as = { name = ke_probe_treasury_income value = monthly_character_treasury_income }
        debug_log_scopes = yes
    }
}
```

The follow-up design decision is how to fund Treasury while preserving accurate recurring-income reporting. Conserved `pay_gold_to_treasury`/`pay_treasury_to_gold` transfers are now verified building blocks, but a periodic transfer alone does not satisfy a native recurring Treasury-income UI requirement. Native income candidates need isolated, time-advanced tests before selecting an approach.
