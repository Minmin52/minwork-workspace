---
id: "SALES-SL-K01"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL02"
unit: "Ratio (x)"
source_id: "P-SLS-03"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K01 · Qualified Pipeline Coverage Ratio

- **Domain / Module:** `sales` · `SL02`
- **Formula:** `Open_Qualified_Pipeline_VND / Remaining_Period_Quota_VND`
- **Grain:** Rep or team / quarter | **Unit:** Ratio (x)
- **Window / Cutoff:** Weekly CRM snapshot
- **Owner:** Sales Manager
- **Threshold Rule:** Minimum 3.0x coverage for B2B cycles at <=33% win rate
- **Action:** Add top-of-funnel prospecting or disqualify stalled deals
- **Source:** `P-SLS-03` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
