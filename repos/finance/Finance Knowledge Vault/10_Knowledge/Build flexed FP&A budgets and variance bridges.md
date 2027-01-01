---
id: "KF-FPA-VAR"
type: "method"
domain: "FP&A and budgeting"
module: "FN03"
case_id: ""
aliases: ["FP&A", "flexible budget", "variance bridge", "biến động ngân sách", "EBIT"]
source_ids: ["P-FIN-05", "S-FIN-METRICS"]
kpi_ids: ["FN-K03", "FN-K04"]
deliverable_id: "FN-E03"
bridge_ids: ["SL05", "M04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Apply IAS 2 costing and overhead allocation rules]]"
uses_input:
  - "[[40_Sources/P-FIN-05]]"
  - "[[40_Sources/S-FIN-METRICS]]"
produces:
  - "[[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]"
tags:
  - fn03
  - method
---

# Build Flexed FP&A Budgets and Variance Bridges

Flex variable budgets to actual volume before separating price, mix, commission, and fixed overhead variances.

## Key Controls

- Track linked KPIs: `FN-K03`, `FN-K04`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Apply IAS 2 costing and overhead allocation rules]]
- **Uses Input:** [[40_Sources/P-FIN-05]] · [[40_Sources/S-FIN-METRICS]]
- **Produces:** [[10_Knowledge/Manage treasury CCC liquidity and debt covenants]]
