---
id: "MARKETS-MK-K09"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "VND or USD"
source_id: "P-MKT-10"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K09 · B2B Upfront Contract Peak Cash Gap

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `Min_Cumulative_Net_Cash_Flow_t (Receipts_t - Payroll_and_Direct_Outflows_t)`
- **Grain:** Contract or cohort / week | **Unit:** VND or USD
- **Window / Cutoff:** Contract cash schedule through first positive cumulative week
- **Owner:** Commercial & Finance
- **Threshold Rule:** Absolute peak cash gap must stay within available working-capital buffer
- **Action:** Add upfront mobilization deposit shorten milestone billing or reject contract terms
- **Source:** `P-MKT-10` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
