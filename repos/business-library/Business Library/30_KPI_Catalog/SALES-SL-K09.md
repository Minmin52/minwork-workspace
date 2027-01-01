---
id: "SALES-SL-K09"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL03"
unit: "Percentage"
source_id: "P-SLS-03"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K09 · Buying Center Multi-Threading %

- **Domain / Module:** `sales` · `SL03`
- **Formula:** `Verified_Engaged_Buying_Roles / Required_Buying_Center_Roles`
- **Grain:** Opportunity / stage gate | **Unit:** Percentage
- **Window / Cutoff:** Weekly deal review
- **Owner:** Account Executive
- **Threshold Rule:** Require >=80% (4/5 roles) before proposal commitment
- **Action:** Pause forecast commit until Economic Buyer is met
- **Source:** `P-SLS-03` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
