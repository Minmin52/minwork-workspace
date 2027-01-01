---
id: "KF-ACCRUAL-REV"
type: "method"
domain: "Financial accounting and revenue"
module: "FN01"
case_id: ""
aliases: ["accrual accounting", "kế toán dồn tích", "IFRS 15", "VAS 511 521", "three statement bridge"]
source_ids: ["P-FIN-01", "P-FIN-02", "P-FIN-03", "P-FIN-04", "P-FIN-10"]
kpi_ids: ["FN-K01"]
deliverable_id: "FN-E01"
bridge_ids: ["MK05", "SL04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  []
uses_input:
  - "[[40_Sources/P-FIN-01]]"
  - "[[40_Sources/P-FIN-02]]"
  - "[[40_Sources/P-FIN-03]]"
produces:
  - "[[10_Knowledge/Apply IAS 2 costing and overhead allocation rules]]"
tags:
  - fn01
  - method
---

# Reconcile Accrual Revenue, VAS 511/521, and Three Statements

Separate accounting net revenue (511 minus 521) from economic pocket revenue and actual cash receipts.

## Key Controls

- Track linked KPIs: `FN-K01`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** Upstream commercial feeds from `markets`, `sales`, and `procurements`
- **Uses Input:** [[40_Sources/P-FIN-01]] · [[40_Sources/P-FIN-02]] · [[40_Sources/P-FIN-03]]
- **Produces:** [[10_Knowledge/Apply IAS 2 costing and overhead allocation rules]]
