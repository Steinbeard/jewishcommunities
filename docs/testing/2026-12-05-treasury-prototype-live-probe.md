**Status:** PROTOTYPE BUILT AND BOOTED 2026-12-05; Treasury runtime probe BLOCKED at character selection, no income result. Test-only companion to the [income audit](../implementation/2026-12-04-community-economy-income-audit.md). Does not enable Treasury in the released government.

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
