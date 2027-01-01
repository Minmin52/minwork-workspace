---
id: "FINANCE-FN-K01"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN01"
unit: "VND"
source_id: "P-FIN-10"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K01 · Accounting Net Revenue (Net 511)

- **Domain / Module:** `finance` · `FN01`
- **Formula:** `Gross_Revenue_511 - Trade_Rebates_and_Allowances_521`
- **Grain:** Company / channel / period | **Unit:** VND
- **Window / Cutoff:** Monthly accrual close
- **Owner:** Chief Accountant
- **Threshold Rule:** Reconcile exact variance vs markets economic pocket revenue
- **Action:** Investigate unaccrued off-invoice rebates before close
- **Source:** `P-FIN-10` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
