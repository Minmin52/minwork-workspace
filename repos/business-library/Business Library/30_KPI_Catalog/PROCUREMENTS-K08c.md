---
id: "PROCUREMENTS-K08c"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M02;M08"
unit: "VND or same-unit amount"
source_id: "Key-level matched/unmatched ledger comparison"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K08c · Sum of Absolute Reconciliation Variances

- **Domain / Module:** `procurements` · `M02;M08`
- **Formula:** `Sum ABS(Report(key)-Control(key))`
- **Grain:** Approved matching key and Cutoff | **Unit:** VND or same-unit amount
- **Window / Cutoff:** Every refresh
- **Owner:** DataOwner;Finance
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Investigate gross unreconciled exposure
- **Source:** `Key-level matched/unmatched ledger comparison` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
