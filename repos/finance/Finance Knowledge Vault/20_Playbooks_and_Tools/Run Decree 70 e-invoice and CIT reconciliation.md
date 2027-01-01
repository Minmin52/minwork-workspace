---
id: "PF-TAX-EINVOICE"
type: "playbook"
domain: "Controls and Vietnam tax"
module: "FN06"
case_id: ""
aliases: ["Decree 70 e-invoice playbook", "quyết toán thuế TNDN"]
source_ids: ["P-FIN-09", "P-FIN-10"]
kpi_ids: ["FN-K11", "FN-K12"]
deliverable_id: "FN-E06"
bridge_ids: ["M02"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Enforce COSO controls Vietnam CIT and Decree 70 e-invoices]]"
uses_input:
  - "[[40_Sources/P-FIN-09]]"
  - "[[40_Sources/P-FIN-10]]"
produces:
  []
tags:
  - fn06
  - playbook
---

# Run Decree 70 E-Invoice and CIT Reconciliation

Replace prohibited cancellations with adjustment e-invoices and reconcile non-deductible add-backs before CIT filing.

## Key Controls

- Track linked KPIs: `FN-K11`, `FN-K12`.
- Separate international principles (`IFRS`, `COSO`) from Vietnam statutory rules (`TT200`/`TT133`, `ND123`/`ND70`, `CIT`).
- Label all synthetic ledger and forecast rows `[SIMULATED]`.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Enforce COSO controls Vietnam CIT and Decree 70 e-invoices]]
- **Uses Input:** [[40_Sources/P-FIN-09]] · [[40_Sources/P-FIN-10]]
- **Produces:** Verified statutory and board reporting pack
