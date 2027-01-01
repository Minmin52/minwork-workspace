---
id: "FINANCE-FN-K06"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN04"
unit: "VND"
source_id: "P-FIN-06"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K06 · Minimum Liquidity Headroom

- **Domain / Module:** `finance` · `FN04`
- **Formula:** `Min(Cash_t + Undrawn_Facility) - Safety_Buffer`
- **Grain:** Company / week | **Unit:** VND
- **Window / Cutoff:** 13-week rolling forecast
- **Owner:** Treasury Lead
- **Threshold Rule:** Must remain >0 across downside cash stress test
- **Action:** Require upfront deposits or delay discretionary CapEx
- **Source:** `P-FIN-06` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
