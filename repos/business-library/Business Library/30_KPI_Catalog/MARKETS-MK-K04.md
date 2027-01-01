---
id: "MARKETS-MK-K04"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "Dimensionless ratio"
source_id: "P-MKT-08"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K04 · Midpoint Price Elasticity of Demand (|Ed|)

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `ABS(((Q2 - Q1) / ((Q2 + Q1) / 2)) / ((P2 - P1) / ((P2 + P1) / 2)))`
- **Grain:** SKU or service package / segment / test window | **Unit:** Dimensionless ratio
- **Window / Cutoff:** Controlled price-test window
- **Owner:** Pricing Lead
- **Threshold Rule:** |Ed| > 1 is elastic (price cut raises gross revenue but check margin); |Ed| < 1 is inelastic
- **Action:** Pair elasticity readout with contribution margin hurdle MK-K06 before changing price
- **Source:** `P-MKT-08` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
