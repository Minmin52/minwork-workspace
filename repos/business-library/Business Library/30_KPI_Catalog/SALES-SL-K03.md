---
id: "SALES-SL-K03"
type: "kpi"
domain: "sales"
repo: "sales"
module: "SL02"
unit: "Percentage"
source_id: "P-SLS-03"
vault_revision: "2026-12-30.f4f7269ce14d"
tags:
  - kpi
  - sales
---

# SALES-SL-K03 · Stage-to-Win Conversion Rate %

- **Domain / Module:** `sales` · `SL02`
- **Formula:** `Closed_Won_Opportunities / Total_Qualified_Opportunities`
- **Grain:** Channel / quarter | **Unit:** Percentage
- **Window / Cutoff:** Closed cohort cutoff
- **Owner:** Sales Manager
- **Threshold Rule:** Compare against planning win-rate assumption from markets
- **Action:** Audit stage exit criteria if variance exceeds 5 percentage points
- **Source:** `P-SLS-03` · [Open Vault](obsidian://open?vault=Sales%20Knowledge%20Vault)
