---
id: "PROCUREMENTS-K10"
type: "kpi"
domain: "procurements"
repo: "procurements"
module: "M05"
unit: "ratio; base-unit error"
source_id: "Versioned demand forecast/actual orders/sales/stockout flags"
vault_revision: "2026-12-22.85e7695ba015"
tags:
  - kpi
  - procurements
---

# PROCUREMENTS-K10 · Forecast WAPE & Bias

- **Domain / Module:** `procurements` · `M05`
- **Formula:** `WAPE=sum ABS(Forecast-Actual)/sum Actual; Bias=sum(Forecast-Actual) with sign stated`
- **Grain:** SKU/base unit/day in evaluation window | **Unit:** ratio; base-unit error
- **Window / Cutoff:** Weekly/Monthly
- **Owner:** Planning;Sales;Operations
- **Threshold Rule:** To be agreed from baseline, obligation and risk; not supplied as industry standard
- **Action:** Compare baseline; investigate promo/stockout/systematic bias
- **Source:** `Versioned demand forecast/actual orders/sales/stockout flags` · [Open Vault](obsidian://open?vault=Procurement%20Knowledge%20Vault)
