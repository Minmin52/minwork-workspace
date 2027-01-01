---
id: "SALES-SL-K07"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL04"
unit: "Percentage"
source_id: "P-SLS-05"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K07 · Key Account Net Pocket Margin %

- **Domain / Module:** `sales` · `SL04`
- **Formula:** `Account_Pocket_Contribution / Account_Pocket_Revenue`
- **Grain:** Key account / quarter | **Unit:** Percentage
- **Window / Cutoff:** Quarterly JBP review
- **Owner:** KAM Lead
- **Threshold Rule:** Must stay above channel contribution floor from markets
- **Action:** Renegotiate listing fees or delivery frequency at JBP
- **Source:** `P-SLS-05` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
