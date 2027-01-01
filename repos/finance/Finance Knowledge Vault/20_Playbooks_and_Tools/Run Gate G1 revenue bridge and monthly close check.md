---
id: "PF-G1-CLOSE"
type: "playbook"
domain: "Financial accounting and revenue"
module: "FN01"
case_id: ""
aliases: ["Gate G1 financial close", "đối chiếu doanh thu 511 521"]
source_ids: ["P-FIN-01", "P-FIN-02", "P-FIN-10"]
kpi_ids: ["FN-K01", "FN-K02"]
deliverable_id: "FN-E01"
bridge_ids: ["MK05", "SL04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]"
uses_input:
  - "[[40_Sources/P-FIN-02]]"
  - "[[40_Sources/P-FIN-10]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy P&L tax bridge and cold-room CapEx case]]"
tags:
  - fn01
  - playbook
---

# Run Gate G1 Revenue Bridge and Monthly Close Check

Reconcile billed invoices, Account 521 rebates, and implicit credit financing before locking monthly gross profit.

## Key Controls

- Track linked KPIs: `FN-K01`, `FN-K02`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]
- **Uses Input:** [[40_Sources/P-FIN-02]] · [[40_Sources/P-FIN-10]]
- **Produces:** [[30_Cases/Vietnam chilled dairy P&L tax bridge and cold-room CapEx case]]
