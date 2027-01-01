---
id: "SALES-SL-K10"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL06"
unit: "Percentage"
source_id: "P-SLS-08"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K10 · Net Revenue Retention (NRR %)

- **Domain / Module:** `sales` · `SL06`
- **Formula:** `(Start_ARR + Expansion - Contraction - Churn) / Start_ARR`
- **Grain:** Annual customer cohort | **Unit:** Percentage
- **Window / Cutoff:** Trailing 12-month cohort
- **Owner:** Customer Success
- **Threshold Rule:** Target >=100% for healthy B2B retention base
- **Action:** Launch churn root-cause review if NRR drops below 95%
- **Source:** `P-SLS-08` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
