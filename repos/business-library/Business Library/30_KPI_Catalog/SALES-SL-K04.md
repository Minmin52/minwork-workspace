---
id: "SALES-SL-K04"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL05"
unit: "Percentage"
source_id: "P-SLS-02"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K04 · Pocket-Margin-Protected Commission %

- **Domain / Module:** `sales` · `SL05`
- **Formula:** `Commission_Paid_VND / Total_Pocket_Contribution_VND`
- **Grain:** Rep / channel / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly collected-cash & rebate accrual cutoff
- **Owner:** Sales & Finance
- **Threshold Rule:** Cap payout rate at <=10% of pocket contribution; claw back bad debt >90d
- **Action:** Replace revenue-based payouts that reward heavy-rebate deals
- **Source:** `P-SLS-02` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
