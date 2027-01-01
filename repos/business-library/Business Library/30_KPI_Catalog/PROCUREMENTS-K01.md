---
id: "PROCUREMENTS-K01"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M02;M03"
unit: "VND per currency"
source_id: "Posted invoices/adjustments/effective allocations"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K01 · Overdue Receivables

- **Domain / Module:** `procurements` · `M02;M03`
- **Formula:** `Sum positive open amounts where Due Date < Cutoff`
- **Grain:** Invoice at Cutoff | **Unit:** VND per currency
- **Window / Cutoff:** Weekly
- **Owner:** Finance;Sales
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Investigate/collect/resolve claim by invoice
- **Source:** `Posted invoices/adjustments/effective allocations` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
