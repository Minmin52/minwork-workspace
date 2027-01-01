---
id: "FINANCE-FN-K07"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN04"
unit: "Ratio (x)"
source_id: "P-FIN-01"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K07 · Interest Coverage Ratio

- **Domain / Module:** `finance` · `FN04`
- **Formula:** `EBIT / Interest_Expense`
- **Grain:** Company / quarter | **Unit:** Ratio (x)
- **Window / Cutoff:** Quarterly bank covenant check
- **Owner:** Finance Director
- **Threshold Rule:** Maintain >=3.0x SME bank safety cushion
- **Action:** Freeze incremental debt draws if ratio drops below 3.0x
- **Source:** `P-FIN-01` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
