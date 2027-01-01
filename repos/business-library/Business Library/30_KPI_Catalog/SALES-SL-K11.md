---
id: "SALES-SL-K11"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL06"
unit: "Ratio (x)"
source_id: "P-SLS-09"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K11 · LTV to CAC Ratio

- **Domain / Module:** `sales` · `SL06`
- **Formula:** `Customer_Lifetime_Gross_Margin_VND / Fully_Loaded_CAC_VND`
- **Grain:** Channel or segment / annual | **Unit:** Ratio (x)
- **Window / Cutoff:** Annual cohort audit
- **Owner:** Sales & Finance
- **Threshold Rule:** Minimum 3.0x ratio with <=12-month cash payback
- **Action:** Cut paid acquisition spend in segments below 3.0x
- **Source:** `P-SLS-09` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
