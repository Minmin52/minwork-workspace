---
id: "MARKETS-MK-K08"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK06"
unit: "Percentage"
source_id: "P-MKT-09"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K08 · Intermediary Margin Viability %

- **Domain / Module:** `markets` · `MK06`
- **Formula:** `(Channel_Resale_Price - Supplier_Net_Invoice_Price - Earned_Rebate_Adjustment) / Channel_Resale_Price`
- **Grain:** Channel tier / SKU / price list | **Unit:** Percentage
- **Window / Cutoff:** Price-list release cutoff
- **Owner:** Channel Manager
- **Threshold Rule:** Must cover intermediary operating cost to prevent delisting or vertical conflict
- **Action:** Adjust tier price ladder or pack differentiation across channels
- **Source:** `P-MKT-09` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
