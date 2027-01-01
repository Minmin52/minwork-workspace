---
id: "PROCUREMENTS-K02"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M02"
unit: "VND per currency"
source_id: "Receipt/Allocation/Refund/Reversal mappings"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K02 · Unallocated Cash

- **Domain / Module:** `procurements` · `M02`
- **Formula:** `Eligible net posted receipts - effective cash allocations`
- **Grain:** Receipt at Cutoff | **Unit:** VND per currency
- **Window / Cutoff:** Daily/Weekly
- **Owner:** Finance
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Trace remittance/customer/invoice; reconcile ledger/suspense
- **Source:** `Receipt/Allocation/Refund/Reversal mappings` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
