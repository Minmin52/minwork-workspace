---
id: "MARKETS-MK-K07"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "Percentage"
source_id: "P-MKT-09"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K07 · Channel Pocket Contribution Margin %

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `(Pocket_Revenue - Variable_COGS_or_Delivery - Channel_Cost_To_Serve) / Pocket_Revenue`
- **Grain:** Channel / SKU or service / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly accrual cutoff
- **Owner:** Commercial & Finance
- **Threshold Rule:** Must clear approved minimum contribution floor after full cost-to-serve
- **Action:** Reprice trade terms redesign delivery frequency or exit unprofitable channel tier
- **Source:** `P-MKT-09` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
