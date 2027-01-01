---
id: "KM-RTM-CONFLICT"
type: "control"
domain: "Distribution channels and Go-To-Market"
module: "MK06"
aliases: ["route to market", "kênh phân phối", "GT MT HoReCa", "channel conflict", "xung đột kênh", "disintermediation", "O2C handover"]
source_ids: ["P-MKT-09", "P-MKT-10", "S-MKT-METRICS"]
kpi_ids: ["MK-K08", "MK-K10", "MK-K11"]
deliverable_id: "MK-E06"
bridge_ids: ["M02", "M03", "M04", "M05", "M06"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/P-MKT-09]]"
  - "[[40_Sources/P-MKT-10]]"
produces:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
tags:
  - mk06
  - channels
---

# Design Route-to-Market Channels and Prevent Channel Conflict

Select direct and indirect channel paths that preserve intermediary margin viability, fulfillment `SLA` compliance, and clean `O2C` handovers.

## Core Controls

1. Screen channel partners on domain experience, financial health, reputation, and coverage reach (`P-MKT-10`).
2. Check `Intermediary Margin Viability %` (`MK-K08`, `P-MKT-09`) at every wholesale and retail tier. When an intermediary cannot cover handling costs, the channel degrades or collapses.
3. Prevent three channel conflict modes (`P-MKT-10`):
   - **Vertical conflict:** Misaligned margins, rebates, or inventory risk between supplier and distributor.
   - **Horizontal conflict:** Same-tier distributors or stores undercutting price floors across territories.
   - **Unplanned disintermediation:** Launching direct `D2C` discounts that cannibalize active wholesale partners without pack or tier differentiation.
4. Enforce operational channel metrics (`MK-K10` `On-Time Shipment Rate`, `MK-K11` `Order Accuracy Rate`) before scaling perishable goods or B2B `SLA` commitments.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Produces:** [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Cases:** [[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]
- **Sources:** [[40_Sources/P-MKT-09]] · [[40_Sources/P-MKT-10]] · [[40_Sources/S-MKT-METRICS]]
