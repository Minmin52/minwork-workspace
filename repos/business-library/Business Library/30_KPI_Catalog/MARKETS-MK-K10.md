---
id: "MARKETS-MK-K10"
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

# MARKETS-MK-K10 · Channel On-Time Shipment Rate

- **Domain / Module:** `markets` · `MK06`
- **Formula:** `On_Time_Compliant_Orders / Total_Channel_Orders_Due`
- **Grain:** Channel partner / week | **Unit:** Percentage
- **Window / Cutoff:** Weekly delivery cutoff window
- **Owner:** Channel & Ops Lead
- **Threshold Rule:** Must meet contracted SLA floor (critical for chilled perishables and B2B SLAs)
- **Action:** Trigger joint root-cause review or shift volume to compliant channel partner
- **Source:** `P-MKT-10` · [Open Vault](obsidian://open?vault=Market%20Knowledge%20Vault)
