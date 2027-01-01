---
id: "KM-ASSORTMENT"
type: "method"
domain: "Product and category"
module: "M06"
aliases: ["rà soát danh mục sản phẩm", "SP01", "assortment scorecard", "keep or drop SKU", "cannibalization"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]"]
constrains: ["[[10_Knowledge/Clarify the need before selecting the solution]]", "[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]"]
uses_input: ["[[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06]]"]
produces: ["[[10_Knowledge/Validate customer need and product proposition before sourcing]]", "[[10_Knowledge/Decide whether to scale, change, hold, or stop a product]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Review existing SKU assortment using relevant costs and cannibalization

Start product management with the existing revenue-generating assortment before chasing new SKUs. Evaluate keep, fix, or discontinue decisions strictly on relevant revenues and avoidable costs across the whole portfolio, never on allocated common fixed overheads. [[40_Sources/S-MGMT-V3#SP01|S-MGMT-V3 · M06 · SP01 · L786–L813]]

## Work through it

Score each SKU/pack/channel on net sales, **K04 Contribution Margin**, returns, **K05 Scrap**, stock exposure, AR collection speed, and service load. Test cross-product effects (cannibalization or basket-anchor loss) before proposing a delisting, and label every cannibalization assumption separately from observed evidence.

## Check the result

Verify that dropping a SKU actually reduces avoidable costs more than it loses net contribution, and confirm remaining inventory, supplier PO, and customer transition obligations.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]]
- **Constrains:** [[10_Knowledge/Clarify the need before selecting the solution|Clarify the need before selecting the solution]] · [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]]
- **Uses input:** [[20_Playbooks_and_Tools/Evaluate a product stage gate from SP01 to SP06|Evaluate a product stage gate from SP01 to SP06]]
- **Produces:** [[10_Knowledge/Validate customer need and product proposition before sourcing|Validate customer need and product proposition before sourcing]] · [[10_Knowledge/Decide whether to scale, change, hold, or stop a product|Decide whether to scale, change, hold, or stop a product]]
