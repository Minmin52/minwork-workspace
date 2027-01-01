---
id: "KM-PILOT-COHORT"
type: "method"
domain: "Product and category"
module: "M06"
aliases: ["bán thử nghiệm", "điều kiện dừng", "độ chín nhóm khách", "SP04", "SP05", "pilot protocol", "cohort maturity"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]", "[[10_Knowledge/Test competition and deliverable capacity]]"]
constrains: ["[[10_Knowledge/Check capability, availability, and quality evidence]]", "[[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]", "[[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution]]"]
produces: ["[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Design product pilots with stop rules and cohort maturity readouts

Agree on the hypothesis, test metric, denominator, budget cap, quality gate, and stop rules **before** spending pilot cash, then read out repeat-buying and collection metrics only on cohorts that have reached full observation maturity. [[40_Sources/S-MGMT-V3#SP04-SP05|S-MGMT-V3 · M06 · SP04–SP05 · L952–L1005]]

## Work through it

Verify supplier feasibility, dry-run operations, and quality acceptance before launch (`SP04`). During readout (`SP05`), separate sell-in from sell-through, track eligible mature cohorts separately from pending cohorts (never divide repeats by immature buyers), and attribute multi-SKU invoice receipts proportionally without duplicating cash totals. [[40_Sources/S-MGMT-CASES#VAL19-VAL20|S-MGMT-CASES · VAL19, VAL20]]

## Check the result

Report metric coverage (`Eligible / Total`), confounders (seasonality or promotions), actual AR collections, scrap, and service issues before moving to the SP06 decision gate.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]] · [[10_Knowledge/Test competition and deliverable capacity|Test competition and deliverable capacity]]
- **Constrains:** [[10_Knowledge/Check capability, availability, and quality evidence|Check capability, availability, and quality evidence]] · [[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution|M06 pilot cohort maturity and multi-SKU invoice cash attribution]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]] · [[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution|M06 pilot cohort maturity and multi-SKU invoice cash attribution]]
- **Produces:** [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]]
