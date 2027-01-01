---
id: "MARKETS-MK-K12"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "Units or billable hours"
source_id: "P-MKT-10"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K12 · Commercial Break-Even Units (CVP)

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `Fixed_Period_Costs / Pocket_Contribution_Margin_Per_Unit`
- **Grain:** Offer or GTM launch / month | **Unit:** Units or billable hours
- **Window / Cutoff:** Monthly planning window
- **Owner:** Commercial Lead
- **Threshold Rule:** Break-even units must stay below verified operational capacity and SOM run-rate
- **Action:** Cut fixed launch overhead raise pocket margin or pause GTM rollout
- **Source:** `P-MKT-10` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
