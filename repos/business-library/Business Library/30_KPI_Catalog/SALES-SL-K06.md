---
id: "SALES-SL-K06"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL05"
unit: "Percentage"
source_id: "P-SLS-07"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K06 · Discount Authority Compliance %

- **Domain / Module:** `sales` · `SL05`
- **Formula:** `Compliant_Orders_Within_Authority / Total_Issued_Orders`
- **Grain:** Rep / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly order audit
- **Owner:** Commercial Control
- **Threshold Rule:** Target 100%; zero unapproved off-invoice side letters
- **Action:** Block invoice release until exception approval is logged
- **Source:** `P-SLS-07` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
