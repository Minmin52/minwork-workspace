---
id: "FINANCE-FN-K11"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN06"
unit: "Percentage"
source_id: "P-FIN-10"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K11 · Effective CIT Rate %

- **Domain / Module:** `finance` · `FN06`
- **Formula:** `CIT_Expense / Accounting_PBT`
- **Grain:** Company / year | **Unit:** Percentage
- **Window / Cutoff:** Annual tax finalization
- **Owner:** Tax Accountant
- **Threshold Rule:** Flag spread >2pp above 20% statutory rate
- **Action:** Eliminate undocumented expenses causing add-backs
- **Source:** `P-FIN-10` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
