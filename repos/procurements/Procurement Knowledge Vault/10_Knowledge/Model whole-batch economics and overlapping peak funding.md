---
id: "KM-BATCH-CASH"
type: "method"
domain: "Product and category"
module: "M06"
aliases: ["kinh tế lô hàng", "vốn ứng đỉnh", "peak funding", "SP03", "overlapping batches", "IAS 2"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]", "[[10_Knowledge/Validate customer need and product proposition before sourcing]]"]
constrains: ["[[10_Knowledge/Model when cash is needed]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]"]
produces: ["[[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts]]", "[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]", "[[10_Knowledge/Confirm decision authority for the whole exposure]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Model whole-batch economics and overlapping peak funding

Evaluate every new SKU or batch on both whole-batch economics (including scrap and setup) and cumulative dated cash flow (**Peak Funding**). A profitable batch can still create an unmanageable cash deficit when a second purchase batch must be paid before the first batch is collected. [[40_Sources/S-MGMT-V3#SP03|S-MGMT-V3 · M06 · SP03 · L839–L951]]

## Work through it

Keep sold units, scrapped units, and saleable ending inventory on separate lines (unsold saleable stock remains an inventory asset under accounting principles rather than an immediate loss, yet its cash outflow has already occurred). Map purchase payment dates, setup cash, selling outflows, and customer collection dates to locate maximum negative cumulative cash (**Peak Funding**) across one-batch and overlapping multi-batch horizons. [[40_Sources/S-MGMT-CASES#VAL14-VAL17|S-MGMT-CASES · VAL14–VAL17]]

## Check the result

Compare Peak Funding plus minimum reserve against dedicated product budget and corporate cash headroom before authorizing any pilot purchase.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]] · [[10_Knowledge/Validate customer need and product proposition before sourcing|Validate customer need and product proposition before sourcing]]
- **Constrains:** [[10_Knowledge/Model when cash is needed|Model when cash is needed]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]]
- **Produces:** [[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts|Design product pilots with stop rules and cohort maturity readouts]] · [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]] · [[10_Knowledge/Confirm decision authority for the whole exposure|Confirm decision authority for the whole exposure]]
