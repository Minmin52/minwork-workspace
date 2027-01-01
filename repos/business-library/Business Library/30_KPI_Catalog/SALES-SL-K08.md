---
id: "SALES-SL-K08"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL03"
unit: "Percentage"
source_id: "P-SLS-04"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K08 · Upfront Mobilization Deposit Ratio %

- **Domain / Module:** `sales` · `SL03`
- **Formula:** `Upfront_Deposit_VND / Total_Contract_Value_VND`
- **Grain:** B2B contract | **Unit:** Percentage
- **Window / Cutoff:** Contract signature gate
- **Owner:** B2B Sales Lead
- **Threshold Rule:** Minimum 30% deposit when delivery precedes billing by >60 days
- **Action:** Escalate to Finance Director if buyer refuses deposit
- **Source:** `P-SLS-04` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
