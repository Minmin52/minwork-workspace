---
id: "PM-G2-DISCOUNT-GATE"
type: "playbook"
domain: "Commercial pricing and unit economics"
module: "MK05"
aliases: ["Gate G2 discount gate", "duyệt chiết khấu thương mại", "rebate volume hurdle gate"]
source_ids: ["P-MKT-03", "P-MKT-08", "P-MKT-09", "S-MKT-METRICS"]
kpi_ids: ["MK-K04", "MK-K05", "MK-K06", "MK-K07"]
deliverable_id: "MK-E05"
bridge_ids: ["C03", "M02", "M04", "M05"]
review_status: "source_checked"
last_verified: "2026-12-30"
requires:
  - "[[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]"
constrains:
  - "[[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]"
uses_input:
  - "[[40_Sources/S-MKT-METRICS]]"
  - "[[40_Sources/S-MKT-VAL]]"
produces:
  - "[[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]"
tags:
  - playbook
  - gate-g2
---

# Evaluate a Trade Discount Proposal with Price Waterfall and Volume Hurdles

Test every buyer rebate or discount request against pocket contribution floors, volume hurdles, and rival retaliation risk.

## Procedure

1. Compute current `Pocket Price` (`MK-K05`) and `Pocket Contribution` (`MK-K07`) after existing on-invoice discounts, off-invoice rebates, credit-day financing, and channel cost-to-serve.
2. Subtract the proposed price concession from unit pocket contribution. Block immediately if new unit pocket contribution turns zero or negative.
3. Calculate `Discount Break-Even Volume Hurdle %` (`MK-K06`).
4. Check three failure traps:
   - Promised buyer volume lift falls below `MK-K06` (`MK-VAL07`).
   - High oligopoly concentration (`CR3 >= 60%`, `MK-K02`) means rivals will match the price cut and cancel the volume lift (`P-MKT-03`).
   - Incremental volume exceeds `M05` replenishment or shift capacity (`K11` in `procurements`).
5. Convert any approved concession into a conditional, post-audit volume-tier rebate rather than an unconditional list-price cut.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Control gross-to-net price waterfalls and elasticity volume hurdles]]
- **Constrains:** [[20_Playbooks_and_Tools/Hand over commercial GTM terms into Order-to-Cash operations]]
- **Cases:** [[30_Cases/Vietnam chilled dairy GT versus MT and HoReCa route-to-market case]]
- **Sources:** [[40_Sources/P-MKT-03]] · [[40_Sources/P-MKT-08]] · [[40_Sources/P-MKT-09]] · [[40_Sources/S-MKT-METRICS]]
