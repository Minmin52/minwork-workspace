---
id: "KM-UNIT-ECONOMICS"
type: "method"
domain: "Financial management"
module: "M04"
kpi_ids: ["K04"]
aliases: ["biên đóng góp", "kinh tế đơn vị", "cost-to-serve", "K04", "relevant cost", "weighted margin"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]"]
constrains: ["[[10_Knowledge/Compare total cost over an equivalent service period]]", "[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
uses_input: ["[[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review]]", "[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
produces: ["[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]", "[[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization]]", "[[10_Knowledge/Model whole-batch economics and overlapping peak funding]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Calculate SKU and channel contribution margin with cost-to-serve

Measure **K04 Product/Batch Contribution Margin** using net sales minus attributable variable and avoidable costs minus recognized spoilage, and aggregate by total monetary amounts rather than averaging percentages. [[40_Sources/S-MGMT-V3#M04-Econ|S-MGMT-V3 · M04 · L578–L602]]

## Work through it

Fix the cost scope, VAT basis, and time window across every SKU or channel compared. Include channel-specific cost-to-serve (delivery trips, rebates, returns, cold-chain handling, spoilage) and separate common fixed overheads that do not change with the decision. When `Net Sales <= 0`, label margin ratio `NotMeaningful` while keeping monetary amounts. Compute portfolio margin as `Total Contribution / Total Net Sales` (weighted), never an unweighted average of SKU percentages. [[40_Sources/S-MGMT-CASES#VAL02|S-MGMT-CASES · VAL02, VAL18]]

## Check the result

Confirm zero double-counting of spoilage between COGS and loss lines, and verify that cost-to-serve differences do not overturn headline gross-margin rankings.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]]
- **Constrains:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]] · [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Uses input:** [[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review|Conduct a monthly flexed budget and variance review]] · [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Produces:** [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]] · [[10_Knowledge/Review existing SKU assortment using relevant costs and cannibalization|Review existing SKU assortment using relevant costs and cannibalization]] · [[10_Knowledge/Model whole-batch economics and overlapping peak funding|Model whole-batch economics and overlapping peak funding]]
