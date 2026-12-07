# v1.1 verification addendum — December 7, 2026

Python public-format tests (4), daily/portfolio/advanced JavaScript tests, pilot regression script and isolated Chromium UI smoke test (including pilot presets, chart selection and feedback download): PASS in development environment. The v1.0 Windows user performed the local workbook workflow on December 7, including 56/56 cached balances and 28/28 receipt-day comparisons. This is not an external pilot. v1.1 live Windows regression and hosted Pages validation remain pending.

# Public package verification — December 2026

| Check | Result |
|---|---|
| Python public-format unit tests | PASS (4 tests; includes 56 synthetic closing balances and 28 receipt-day comparisons) |
| JavaScript daily, portfolio and advanced test scripts | PASS (all three scripts) |
| Isolated Chromium UI smoke test | PASS (synthetic portfolio, scenario run, detail table, CSV download and forecast demo) |
| Live browser-to-loopback server workflow | NOT VERIFIED (environment blocked local address navigation) |
| Windows installation and external pilot | NOT VERIFIED |

The isolated UI test inlines the existing application scripts into a fresh browser page; it does not exercise HTTP or workbook uploads. To repeat: install Playwright for Python and Chromium, then run `python tests/browser_smoke.py` (optionally set `CHROMIUM_PATH` to a local Chromium executable). Python standard library alone suffices for normal application operation. See README for the end-to-end manual workflow.

The earlier restricted RC1 reconciliation of operational workbook samples is not a test of this public standardized adapter. The public package is tested on synthetic inputs only. No third-party adoption, operational savings, or prediction accuracy is claimed.
