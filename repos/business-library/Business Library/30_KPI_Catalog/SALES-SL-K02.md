---
id: "SALES-SL-K02"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL02"
unit: "VND per day"
source_id: "P-SLS-03"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K02 · Sales Velocity (VND per Day)

- **Domain / Module:** `sales` · `SL02`
- **Formula:** `(Qualified_Accounts * Win_Rate * Avg_Pocket_Deal_Value) / Avg_Cycle_Days`
- **Grain:** Channel or segment / month | **Unit:** VND per day
- **Window / Cutoff:** Rolling 90-day cohort
- **Owner:** Sales Ops
- **Threshold Rule:** Track trend week over week; flag cycle-day spikes above 20%
- **Action:** Resolve Buying Center bottlenecks before adding lead volume
- **Source:** `P-SLS-03` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
