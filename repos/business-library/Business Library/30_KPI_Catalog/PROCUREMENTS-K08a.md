---
id: "PROCUREMENTS-K08a"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M02;M08"
unit: "VND or count on same unit"
source_id: "Source/ledger/report at matched basis"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K08a · Net Reconciliation Variance

- **Domain / Module:** `procurements` · `M02;M08`
- **Formula:** `Sum Report - sum Control`
- **Grain:** Approved matching key and Cutoff | **Unit:** VND or count on same unit
- **Window / Cutoff:** Every refresh
- **Owner:** DataOwner;Finance
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Block unexplained material output; assign exceptions
- **Source:** `Source/ledger/report at matched basis` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
