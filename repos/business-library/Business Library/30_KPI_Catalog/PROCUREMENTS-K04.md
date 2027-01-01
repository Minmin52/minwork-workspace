---
id: "PROCUREMENTS-K04"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M04;M06"
unit: "VND and ratio"
source_id: "Invoice lines/COGS/cost drivers/stock losses"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K04 · Product/Batch Contribution Margin

- **Domain / Module:** `procurements` · `M04;M06`
- **Formula:** `(Net Sales - defined attributable variable/avoidable costs - spoilage not elsewhere)/Net Sales`
- **Grain:** SKU/channel/batch, defined window | **Unit:** VND and ratio
- **Window / Cutoff:** Monthly/Pilot gate
- **Owner:** Commercial;Finance;Operations
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Review price/pack/channel/cost/scale with cash constraints
- **Source:** `Invoice lines/COGS/cost drivers/stock losses` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
