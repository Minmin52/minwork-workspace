---
id: "MARKETS-MK-K01"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK03"
unit: "VND or USD"
source_id: "P-MKT-04"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K01 · Bottoms-Up Serviceable Obtainable Market (SOM)

- **Domain / Module:** `markets` · `MK03`
- **Formula:** `Reachable_Target_Accounts * Expected_Win_Rate * Annual_Units_Per_Account * Net_Pocket_Price`
- **Grain:** Segment / channel / year | **Unit:** VND or USD
- **Window / Cutoff:** Annual planning cutoff
- **Owner:** Commercial Lead
- **Threshold Rule:** Must exceed fixed GTM cost break-even revenue before launch
- **Action:** Hold market entry or narrow segment scope if SOM falls below break-even
- **Source:** `P-MKT-04` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
