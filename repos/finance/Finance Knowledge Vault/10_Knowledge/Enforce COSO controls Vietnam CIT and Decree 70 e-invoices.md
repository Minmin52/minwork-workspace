---
id: "KF-COSO-TAX"
type: "control"
domain: "Controls and Vietnam tax"
module: "FN06"
case_id: ""
aliases: ["COSO internal control", "CIT 20%", "Decree 70/2025", "e-invoice", "hóa đơn điện tử"]
source_ids: ["P-FIN-09", "P-FIN-10", "S-FIN-METRICS"]
kpi_ids: ["FN-K11", "FN-K12"]
deliverable_id: "FN-E06"
bridge_ids: ["M02", "SL05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]"
uses_input:
  - "[[40_Sources/P-FIN-09]]"
  - "[[40_Sources/P-FIN-10]]"
produces:
  - "[[20_Playbooks_and_Tools/Run Decree 70 e-invoice and CIT reconciliation]]"
tags:
  - fn06
  - control
---

# Enforce COSO Controls, Vietnam CIT, and Decree 70 E-Invoices

Maintain segregation of duties, document tax deductions, and issue adjustment e-invoices under Decree 70/2025/ND-CP.

## Key Controls

- Track linked KPIs: `FN-K11`, `FN-K12`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Reconcile accrual revenue VAS 511 521 and three statements]]
- **Uses Input:** [[40_Sources/P-FIN-09]] · [[40_Sources/P-FIN-10]]
- **Produces:** [[20_Playbooks_and_Tools/Run Decree 70 e-invoice and CIT reconciliation]]
