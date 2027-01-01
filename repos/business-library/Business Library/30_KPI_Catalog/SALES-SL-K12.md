---
id: "SALES-SL-K12"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL06"
unit: "Percentage"
source_id: "P-SLS-02"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K12 · S&OP Demand Commit Bias %

- **Domain / Module:** `sales` · `SL06`
- **Formula:** `(Committed_Forecast_Units - Actual_Orders_Units) / Actual_Orders_Units`
- **Grain:** SKU / channel / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly S&OP lock
- **Owner:** Sales Ops
- **Threshold Rule:** Keep bias within +/-10% for chilled perishables
- **Action:** Re-calibrate promo uplift assumptions with M05 planner
- **Source:** `P-SLS-02` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
