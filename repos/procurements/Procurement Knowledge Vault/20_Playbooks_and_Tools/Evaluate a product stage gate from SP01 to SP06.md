---
id: "DM-PRODUCT-GATE"
type: "playbook"
domain: "Product and category"
module: "M06"
evidence_id: "E06"
aliases: ["cổng kiểm duyệt sản phẩm", "E06", "SP01-SP06", "product decision pack", "stage gate"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization]]", "[[10_Knowledge/Validate customer need and product proposition before sourcing]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]", "[[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts]]", "[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]"]
constrains: ["[[10_Knowledge/Complete the sourcing plan before issuing the request]]", "[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]", "[[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution]]"]
uses_input: ["[[30_Cases/M06 one-batch profit versus two-batch peak funding gap]]", "[[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution]]"]
produces: ["[[10_Knowledge/Translate operational evidence into a 90-day plan and business case]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Evaluate a product stage gate from SP01 to SP06

Guide any assortment change or new SKU launch through six evidence gates (`SP01`–`SP06`) so capital is committed incrementally only as desirability, feasibility, and cash viability are proven. [[40_Sources/S-MGMT-V3#M06|S-MGMT-V3 · M06 · L757–L1061]]

## Work through it

- **SP01:** Assortment Scorecard (relevant costs and cannibalization).
- **SP02:** Opportunity Brief (customer job, spec, acceptance criteria).
- **SP03:** Whole-batch economics and overlapping Peak Funding vs budget/reserve.
- **SP04:** Supplier feasibility, quality sign-off, and Pilot Protocol with stop rules.
- **SP05:** Mature-cohort readout (sell-through, repeat rate, AR collections, scrap).
- **SP06:** Scale / Change / Hold / Stop decision with formal exit plan.

## Check the result

Record each gate approval and unresolved condition in the `E06 Product Decision Pack`; block purchasing whenever SP03 Peak Funding or SP04 quality/stop-rule gates are incomplete.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization|Review existing SKU assortment using relevant costs and cannibalization]] · [[10_Knowledge/Validate customer need and product proposition before sourcing|Validate customer need and product proposition before sourcing]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]] · [[10_Knowledge/Design product pilots with stop rules and cohort maturity readouts|Design product pilots with stop rules and cohort maturity readouts]] · [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]]
- **Constrains:** [[10_Knowledge/Complete the sourcing plan before issuing the request|Complete the sourcing plan before issuing the request]] · [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]] · [[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution|M06 pilot cohort maturity and multi-SKU invoice cash attribution]]
- **Uses input:** [[30_Cases/M06 one-batch profit versus two-batch peak funding gap|M06 one-batch profit versus two-batch peak funding gap]] · [[30_Cases/M06 pilot cohort maturity and multi-SKU invoice cash attribution|M06 pilot cohort maturity and multi-SKU invoice cash attribution]]
- **Produces:** [[10_Knowledge/Translate operational evidence into a 90-day plan and business case|Translate operational evidence into a 90-day plan and business case]]
