---
id: "FINANCE-FN-K09"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN05"
unit: "Percentage"
source_id: "P-FIN-07"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K09 · Weighted Average Cost of Capital (WACC)

- **Domain / Module:** `finance` · `FN05`
- **Formula:** `(D/V)*rd*(1 - T) + (E/V)*re`
- **Grain:** Company / annual review | **Unit:** Percentage
- **Window / Cutoff:** Annual hurdle update
- **Owner:** CFO / Finance Director
- **Threshold Rule:** Re-validate whenever bank rates shift >=100 bps
- **Action:** Use WACC as minimum discount hurdle for NPV tests
- **Source:** `P-FIN-07` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
