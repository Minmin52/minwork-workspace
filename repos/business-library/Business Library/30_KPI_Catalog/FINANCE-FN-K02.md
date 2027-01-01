---
id: "FINANCE-FN-K02"
type: "kpi"
domain: "finance"
repo: "finance"
module: "FN02"
unit: "Percentage"
source_id: "P-FIN-04"
vault_revision: "2026-12-30.fc2c2cad1a7f"
tags:
  - kpi
  - finance
---

# FINANCE-FN-K02 · Gross Margin %

- **Domain / Module:** `finance` · `FN02`
- **Formula:** `(Accounting_Net_Revenue - COGS) / Accounting_Net_Revenue`
- **Grain:** SKU / channel / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly inventory close
- **Owner:** Cost Controller
- **Threshold Rule:** Flag variance >2pp vs standard recipe or flexed budget
- **Action:** Audit yield loss, spoilage, or supplier price drift
- **Source:** `P-FIN-04` · [Open Vault](obsidian://open?vault=Finance%20Knowledge%20Vault)
