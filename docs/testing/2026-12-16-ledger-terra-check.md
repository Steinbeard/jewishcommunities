**Status:** Source checks pass; live check attempted but unrun, 2026-12-16.

# Ledger layout and forecasts

The dedicated tester was launched with model `gpt-6.1-terra`. xTiger MCP tools were
unavailable. The documented Windows fallback was blocked at its process-ownership
precondition: `Get-CimInstance Win32_Process -Filter "name='ck3.exe'"` returned
`Access to a CIM resource was not available to the client`. No game was launched,
controlled, stopped or captured. There is no visual or runtime pass to report.

Source verification: the forecast regression test passes, including preservation of
actual teacher depth. All generated forecast references and pip targets resolve.
xTiger before/after: 0 fatal, 1061 errors, 3261 warnings, 37 untidy, 156 tips;
no new reports. These are the shared checkout's existing reports, not a clean build.

Pending visual checks: frame and toolbar fit, compact Tanakh/Bavli/Yerushalmi sets,
unread/read text, mastery heading, colored preparation names with source tooltips,
unreached pip forecasts, and trait-gated Seek a copy. A read-only console snapshot
is available with `event kehillah_ledger_debug.1`.
