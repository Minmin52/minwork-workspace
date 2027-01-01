---
id: "SALES-SL-K05"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL04"
unit: "Ratio (%)"
source_id: "P-SLS-06"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K05 · Trade Promotion Incremental ROI

- **Domain / Module:** `sales` · `SL04`
- **Formula:** `(Incremental_Pocket_Contribution - Promo_Spend) / Promo_Spend`
- **Grain:** Account / promo campaign | **Unit:** Ratio (%)
- **Window / Cutoff:** Post-promo 30-day pantry-loading cutoff
- **Owner:** KAM Lead
- **Threshold Rule:** Must exceed 0% positive net return after cannibalization
- **Action:** Terminate repeat promos that subsidize baseline buyers
- **Source:** `P-SLS-06` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
