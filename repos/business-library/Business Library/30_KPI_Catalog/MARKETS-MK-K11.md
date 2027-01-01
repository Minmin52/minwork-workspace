---
id: "MARKETS-MK-K11"
type: "kpi"
domain: "markets"
repo: "markets"
module: "MK06"
unit: "Percentage"
source_id: "P-MKT-10"
vault_revision: "2026-12-30.54fc2849a5f2"
tags:
  - kpi
  - markets
---

# MARKETS-MK-K11 · Channel Order Accuracy Rate

- **Domain / Module:** `markets` · `MK06`
- **Formula:** `Error_Free_Delivered_Orders / Total_Delivered_Orders`
- **Grain:** Channel / week | **Unit:** Percentage
- **Window / Cutoff:** Weekly fulfillment cutoff
- **Owner:** Channel & Ops Lead
- **Threshold Rule:** Drop below SLA threshold triggers rework cost and invoice dispute hold check
- **Action:** Audit order-entry master data and pack mapping before scaling GTM volume
- **Source:** `P-MKT-10` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
