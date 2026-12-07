# User guide | v1.0

## Demo and local import
Open `portfolio.html` for a synthetic example. Change demand, production, receipt delay and safety threshold; run, filter, select a row and export. For Excel import start the local service as in README and use Studio. Select the synthetic workbook, detect matching visible sheets and import the selected dates. Export portfolio JSON and open it in the dashboard.

## Public spreadsheet interchange
Each daily sheet describes one item/location model. Row 1 must contain these exact headers in this order:

| Column | Header | Meaning |
|---|---|---|
| A | date | ISO date or Excel 1900-system date |
| B | mode | US (domestic), MX (cross-border), IMPORT (destination only) |
| C | plant_balance | Saved closing plant balance; required for US/MX |
| D | warehouse_balance | Saved closing destination balance; required for MX/IMPORT |
| E | plantDemand | Local plant demand |
| F | production | Planned production |
| G | shipment | Positive outbound quantity (MX only) |
| H | plantAdj | Signed plant correction |
| I | demand | Destination demand |
| J | receipt | Destination arrivals |
| K | warehouseAdj | Signed destination correction |

Include the day immediately before the selected start with opening balances, then all consecutive days. Enter explicit numeric zero for inactive flows and blank only inactive balance columns. Recalculate/save formulas before importing. No macro execution. Negative balance denotes unmet demand; negative movements other than adjustments are rejected. A workbook using another layout must be mapped externally to this public format.

For MX/IMPORT add a companion sheet named `<daily sheet name>_Receipts`, with headers `id,eta,qty,actual,reference`. IDs must be unique; ETA and optional actual date use ISO dates or Excel dates. Quantities are nonnegative; actual/reference are informational. The software aggregates ETA quantities and compares against daily receipt totals. If not reconciled, the delay scenario is blocked. Only baseline events within the selected horizon are modeled; delayed receipts outside the horizon are reported.

Forecast sheets use headers `item,week,qty` (ISO Monday date, nonnegative quantity, one row per item/week). Alternatively load JSON arrays with these fields. Missing weeks are not zero. Percentage change from zero is undefined. For risk impact, explicitly map a matching item and demand field. Common full weeks only are allocated using original daily proportions; weekly total is conserved. Positive forecast with zero baseline demand cannot be allocated automatically. No live EDI processing is implied.

## Review and troubleshooting
A cached balance mismatch requires investigation, not a forced correction. Manual or synthetic data without references is unverified. Risk thresholds are user choices. Never infer actual shortage reduction from simulated results. Keep exported operational data private. Stop the loopback service with Ctrl+C. If browser access is blocked by organizational policy, use the standalone portfolio and authorized batch converter; do not bypass the policy.
