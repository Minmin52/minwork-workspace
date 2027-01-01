---
id: "KF-COST-IAS2"
type: "method"
domain: "Cost accounting"
module: "FN02"
case_id: ""
aliases: ["cost accounting", "IAS 2", "absorption costing", "gross margin", "giá vốn hàng bán"]
source_ids: ["P-FIN-04", "S-FIN-METRICS"]
kpi_ids: ["FN-K02"]
deliverable_id: "FN-E02"
bridge_ids: ["M04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]"
uses_input:
  - "[[40_Sources/P-FIN-04]]"
  - "[[40_Sources/S-FIN-METRICS]]"
produces:
  - "[[10_Knowledge/Build flexed FP&A budgets and variance bridges]]"
tags:
  - fn02
  - method
---

# Apply IAS 2 Costing and Overhead Allocation Rules

Measure product and service margins using FIFO or weighted average cost and track fixed overhead absorption.

## Key Controls

- Track linked KPIs: `FN-K02`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]
- **Uses Input:** [[40_Sources/P-FIN-04]] · [[40_Sources/S-FIN-METRICS]]
- **Produces:** [[10_Knowledge/Build flexed FP&A budgets and variance bridges]]
