# Supply Risk Framework | v1.1 pilot candidate

A transparent, deterministic daily supply-risk screening tool for component suppliers. Three stock-flow models cover domestic production, cross-border distribution and imported supply. Compare demand revisions, simulate delayed receipts and screen a portfolio without pooling inventories across items.

**Pilot release prepared in December 2026. Licensed under the MIT License within the rights held by the licensor.** This is a decision-support prototype, not a production-certified system or evidence of historical deployment, external adoption or realized savings.

## Start in five minutes

1. Extract the ZIP. Open `index.html` directly in Chrome or Edge for a synthetic demonstration; no installation is needed for that view.
2. For spreadsheet import, install Python 3.10+ (standard library only). Double-click `START_WINDOWS.bat`, or run `python3 local_app.py` in the repository folder. Open `http://127.0.0.1:8765/`.
3. Select `examples/synthetic_supply.xlsx`, detect sheets, select Domestic, CrossBorder and Import. Enter start `2027-01-04`, days `14`, then import.
4. Audit the receipt schedule, simulate a delay, and export portfolio JSON. Open the Portfolio dashboard and import the JSON for multi-item screening.
5. In Studio compare sheets `Forecast_Old` and `Forecast_New` for `2027-01-04` through `2027-01-11`. For illustrative risk comparison, select Import, forecast item `Example-A`, and destination demand.

## Scope

- Daily plant and warehouse balances; shortages, backlog and user-defined low-stock thresholds.
- Receipt-event aggregation, baseline reconciliation and delay scenarios.
- Weekly forecast snapshot differences, missingness and explicitly mapped demand stress.
- Standardized Excel input and local JSON/CSV export; no live EDI feed, live carrier tracking, optimization or automatic dispatch.
- `US`, `MX`, `IMPORT` are legacy model codes for domestic, cross-border and imported supply, not geographic restrictions.

The public workbook format is described in [the user guide](docs/USER_GUIDE.md). Company-specific adapters, operational data, private validation records and proprietary identifiers are not distributed. Users must map authorized data to the standard template; arbitrary spreadsheet layouts are not automatically supported. No Excel formulas or macros are executed; saved numeric values are read. Review opening balances and reference checks before using results. Keep operational exports outside the repository. The server binds only to loopback; never expose it to a network or upload untrusted workbooks. No data is transmitted to external services by this application.

## Tests

Run `python -m unittest discover -s tests -v` and, with Node.js 20+, `node test_daily.js`, `node test_portfolio.js`, `node test_advanced.js`. The included GitHub Actions workflow runs these tests when pushed to an authorized repository. Also run `node test_pilot.js`. See [test report](docs/TEST_REPORT.md) for actual results and remaining limitations. The optional isolated browser smoke test (`python tests/browser_smoke.py`) passed in Chromium; the v1.0 live local-server browser workflow was subsequently exercised by the project user on Windows on December 7, 2026. On December 7, 2026, the v1.1 Windows browser pilot passed all six planned user acceptance checks, including four predefined risk scenarios, inventory chart rendering, and feedback file export. The GitHub Actions regression testing workflow also completed successfully (run #1, commit 24a37db). These results demonstrate functional verification within the tested scope, not independent expert validation or production certification.
## Installation-free pilot

Open `index.html` for four guided scenarios, risk summaries, charts and local feedback export. For future authorized static hosting see [Pages setup](docs/PAGES_SETUP.md).

## Documentation

[User guide](docs/USER_GUIDE.md) · [SOP](docs/SOP.md) · [Technical note](docs/TECHNICAL_NOTE.md) · [Release checklist](docs/RELEASE_CHECKLIST.md) · [Development history](CHANGELOG.md) · [Pilot feedback guide](docs/PILOT_FEEDBACK.md)

## Rights and provenance

This independent project draws on professional experience in automotive OE supply chain risk management. The software implementation was developed in December 2026 with AI assistance.

The project is licensed under the MIT License within the rights held by the licensor. No rights to third-party or employer-owned materials are granted.

See [LICENSE](LICENSE) and [RIGHTS.md](RIGHTS.md) for details.
