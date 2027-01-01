---
id: "MARKETS-MK-K02"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK02"
unit: "Percentage"
source_id: "P-MKT-03"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K02 · Top-3 Competitor Concentration Ratio (CR3)

- **Domain / Module:** `markets` · `MK02`
- **Formula:** `Sum_Top3_Rival_Sales / Total_Defined_SAM_Sales`
- **Grain:** Defined SAM / period | **Unit:** Percentage
- **Window / Cutoff:** Annual or quarterly cutoff
- **Owner:** Market Analyst
- **Threshold Rule:** CR3 >= 60% indicates oligopoly interdependence and high price-war retaliation risk
- **Action:** Avoid naked price cuts and compete via non-price differentiation or niche segment
- **Source:** `P-MKT-03` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
