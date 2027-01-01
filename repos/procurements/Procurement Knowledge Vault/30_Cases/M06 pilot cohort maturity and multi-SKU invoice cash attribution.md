---
id: "CM-COHORT-ATTRIB"
type: "case"
domain: "Product and category"
module: "M06"
kpi_ids: ["K04"]
aliases: ["case đo bán thử M06", "độ chín cohort", "VAL19", "VAL20", "cohort maturity", "cash attribution"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]", "[[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts]]"]
constrains: ["[[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts]]", "[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
produces: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# M06 pilot cohort maturity and multi-SKU invoice cash attribution

SIMULATED. Synthesizes `VAL19` and `VAL20` to prevent two common pilot-readout errors: understating repeat-purchase rates by including immature customers in the denominator, and double-counting partial cash receipts across multiple SKUs on the same invoice. [[40_Sources/S-MGMT-V3#SP04-SP05|S-MGMT-V3 · L978–L1055]] · [[40_Sources/S-MGMT-CASES#Pilot-Cases|S-MGMT-CASES · VAL19, VAL20]]

## Work through it

- **Cohort maturity denominator (`VAL19`):** Out of 15 pilot buyers, only **10** have completed the full repeat-observation window (`coverage = 66.7%`) and **6** have repeated. True mature repeat rate is `6 / 10 = 60%`. Dividing by all 15 buyers produces a distorted `40%` rate that could falsely kill a viable SKU.
- **Invoice cash attribution conservation (`VAL20`):** When one multi-SKU invoice receives a partial payment of **5.0**, proportional management attribution splits it across two SKUs as `[3.0, 2.0]` (conserving total = `5.0`) instead of assigning `5.0` to each SKU and fabricating a `10.0` cash total.

## Check the result

Always publish cohort coverage alongside repeat rates and verify that SKU-level attributed cash sums exactly to invoice-level collected cash.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]] · [[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts|Design product pilots with stop rules and cohort maturity readouts]]
- **Constrains:** [[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts|Design product pilots with stop rules and cohort maturity readouts]] · [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
- **Produces:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
