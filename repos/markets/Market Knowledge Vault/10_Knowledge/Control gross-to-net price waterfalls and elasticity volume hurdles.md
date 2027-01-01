---
id: "KM-PRICE-WATERFALL"
type: "control"
domain: "Commercial pricing and unit economics"
module: "MK05"
aliases: ["price waterfall", "thác giá", "pocket margin", "midpoint price elasticity", "co giãn giá", "discount volume hurdle", "break-even CVP"]
source_ids: ["P-MKT-08", "P-MKT-09", "P-MKT-10", "S-MKT-METRICS"]
kpi_ids: ["MK-K04", "MK-K05", "MK-K06", "MK-K07", "MK-K09", "MK-K12"]
deliverable_id: "MK-E05"
bridge_ids: ["M02", "M03", "M04"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Classify market structure differentiation and price-war traps]]"
  - "[[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]"
constrains:
  - "[[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]]"
  - "[[20_Playbooks_and_Tools/Check upfront working-capital funding on B2B service contracts]]"
uses_input:
  - "[[40_Sources/P-MKT-08]]"
  - "[[40_Sources/P-MKT-09]]"
  - "[[40_Sources/P-MKT-10]]"
produces:
  - "[[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]]"
  - "[[20_Playbooks_and_Tools/Check upfront working-capital funding on B2B service contracts]]"
  - "[[10_Knowledge/Design route-to-market channels and prevent channel conflict]]"
tags:
  - mk05
  - pricing
---

# Control Gross-to-Net Price Waterfalls and Elasticity Volume Hurdles

Measure commercial profitability on net pocket price after all rebates, credit financing, and channel service costs.

## Core Controls

1. Check all Five Critical Cs before quoting a price: `Cost`, `Customers`, `Channels`, `Competition`, and `Compatibility` (`P-MKT-09`).
2. Reconcile the **Gross-to-Net Price Waterfall** (`MK-K05`, `MK-K07`):
   - `Net Invoice Price = List Price * (1 - On_Invoice_Discount_Pct)`
   - `Pocket Price = Net Invoice Price - Off_Invoice_Rebate - Credit_Term_Financing_Cost`
   - `Pocket Contribution = Pocket Price - Variable_COGS_or_Delivery - Channel_Cost_To_Serve`
3. Pair Midpoint Price Elasticity (`MK-K04`, `P-MKT-08`) with the `Discount Break-Even Volume Hurdle %` (`MK-K06`):
   `Required_Volume_Lift = (-Price_Cut) / (Old_Pocket_Contribution + Price_Cut)`.
   Even when demand is elastic (`|Ed| > 1`), a discount destroys profit unless volume lift clears `MK-K06` (`MK-VAL07`).
4. Model cumulative cash outflows on front-loaded B2B service contracts (`MK-K09`, `P-MKT-10`). Billing delays of 120 days create deep cash troughs despite strong accounting margins (`MK-VAL09`).

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Classify market structure differentiation and price-war traps]] · [[10_Knowledge/Map value propositions across B2C triggers and B2B buying centers]]
- **Gate Playbooks:** [[20_Playbooks_and_Tools/Evaluate a trade discount proposal with price waterfall and volume hurdles]] · [[20_Playbooks_and_Tools/Check upfront working-capital funding on B2B service contracts]]
- **Channel Control:** [[10_Knowledge/Design route-to-market channels and prevent channel conflict]]
- **Sources:** [[40_Sources/P-MKT-08]] · [[40_Sources/P-MKT-09]] · [[40_Sources/P-MKT-10]] · [[40_Sources/S-MKT-METRICS]]
