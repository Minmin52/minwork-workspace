---
id: "KM-PERISHABLE-FEFO"
type: "control"
domain: "Operations and inventory"
module: "M05"
kpi_ids: ["K05", "K06"]
aliases: ["hàng tươi sống", "hạn sử dụng", "FEFO", "giữ hàng chất lượng", "K05", "K06", "mock recall", "perishable"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Define receiving evidence for food supply in Vietnam]]"]
constrains: ["[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization]]", "[[10_Knowledge/Define receiving evidence for food supply in Vietnam]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan]]"]
produces: ["[[10_Knowledge/Plan replenishment using periodic review protection period and MOQ]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]", "[[10_Knowledge/Specify complete goods and the acceptance test]]", "[[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Control perishable lots with FEFO, quality hold, and recall readiness

Track perishable stock at the SKU-lot-location level with expiry dates and quality status before attempting inventory optimization. Issue earliest-expiry lots only from quality-eligible stock (FEFO), never from quarantined or unsafe lots. [[40_Sources/S-MGMT-V3#M05-Stock|S-MGMT-V3 · M05 · L662–L684]]

## Work through it

Monitor **K05 Recognised Scrap/Loss Value** (approved loss/write-off postings on a consistent cost basis, separating returns and saleable ending stock) and **K06 At-risk Near-expiry Inventory** (eligible stock whose remaining selling window falls below the approved SKU/channel threshold, keeping Quality Hold separate). Maintain lot traceability from supplier receipt to customer delivery and run periodic mock recalls with Quality. [[40_Sources/S-MGMT-METRICS#K05-K06|S-MGMT-METRICS · K05, K06]]

## Check the result

Confirm that held or expired lots are physically and systemically blocked from picking, and that Quality confirms Vietnam food-safety requirements for each specific SKU. When chilled goods fail temperature checks at receipt, route the lot through [[20_Playbooks_and_Tools/Resolve a cold-chain delivery mismatch before payment|Resolve a cold-chain delivery mismatch before payment]] (`PM-COLD-HOLD`) and Stage 5 of [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]]. [[40_Sources/P-LOG-FEFO|P-LOG-FEFO]] · [[40_Sources/P-FAO-GHP|P-FAO-GHP]] · [[40_Sources/P-IFRS-IAS2|P-IFRS-IAS2]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define receiving evidence for food supply in Vietnam|Define receiving evidence for food supply in Vietnam]]
- **Constrains:** [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization|Review existing SKU assortment using relevant costs and cannibalization]] · [[10_Knowledge/Define receiving evidence for food supply in Vietnam|Define receiving evidence for food supply in Vietnam]]
- **Uses input:** [[20_Playbooks_and_Tools/Run an integrated 14-day demand, stock, and capacity plan|Run an integrated 14-day demand, stock, and capacity plan]]
- **Produces:** [[10_Knowledge/Plan replenishment using periodic review protection period and MOQ|Plan replenishment using periodic review protection period and MOQ]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]] · [[10_Knowledge/Specify complete goods and the acceptance test|Specify complete goods and the acceptance test]] · [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]]
