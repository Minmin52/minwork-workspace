---
id: "MARKETS-MK-K05"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK05"
unit: "Percentage"
source_id: "P-MKT-09"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K05 · Net Pocket Price Realization %

- **Domain / Module:** `markets` · `MK05`
- **Formula:** `Pocket_Price_Per_Unit / List_Price_Per_Unit`
- **Grain:** Customer / channel / SKU / month | **Unit:** Percentage
- **Window / Cutoff:** Monthly invoice and rebate accrual cutoff
- **Owner:** Pricing Lead
- **Threshold Rule:** Flag any channel or account dropping below approved pocket-price floor
- **Action:** Freeze discretionary off-invoice rebates and audit trade-term leakage
- **Source:** `P-MKT-09` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
