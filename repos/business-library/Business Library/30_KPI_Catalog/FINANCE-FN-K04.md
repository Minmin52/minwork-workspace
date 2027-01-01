---
id: "FINANCE-FN-K04"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN03"
unit: "VND"
source_id: "P-FIN-05"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K04 · Flexible-Budget Profit Variance

- **Domain / Module:** `finance` · `FN03`
- **Formula:** `Actual_EBIT - Flexed_Budget_EBIT_at_Actual_Volume`
- **Grain:** Business unit / month | **Unit:** VND
- **Window / Cutoff:** Monthly MBR
- **Owner:** FP&A Lead
- **Threshold Rule:** Separate Price, Mix, CTS, and Fixed-Cost variances >5%
- **Action:** Assign corrective owner per variance driver
- **Source:** `P-FIN-05` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
