---
id: "MARKETS-MK-K06"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "Percentage"
source_id: "P-MKT-10"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K06 · Discount Break-Even Volume Hurdle %

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `(-Price_Change_Per_Unit) / (Old_Contribution_Margin_Per_Unit + Price_Change_Per_Unit)`
- **Grain:** SKU or service offer / promotion proposal | **Unit:** Percentage
- **Window / Cutoff:** Pre-promotion Gate G2
- **Owner:** Pricing & Finance
- **Threshold Rule:** Reject discount if required volume hurdle exceeds reachable channel or operational capacity
- **Action:** Cancel price cut or tie discount strictly to incremental volume tiers
- **Source:** `P-MKT-10` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
