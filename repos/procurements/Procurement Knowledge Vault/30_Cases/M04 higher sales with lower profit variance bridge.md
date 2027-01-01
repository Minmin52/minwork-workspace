---
id: "CM-BUDGET-BRIDGE"
type: "case"
domain: "Financial management"
module: "M04"
kpi_ids: ["K04", "K09"]
aliases: ["case ngân sách M04", "bán nhiều hơn nhưng lời ít hơn", "VAL01", "VAL02", "VAL11", "VAL18"]
source_ids: ["S-MGMT-V3", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]", "[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]"]
constrains: ["[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]"]
uses_input: ["[[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review]]"]
produces: ["[[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# M04 higher sales with lower profit variance bridge

SIMULATED. Synthesizes `VAL01`, `VAL02`, `VAL11`, and `VAL18` to show why rising revenue can coincide with falling profit and cash, and why flexed-budget bridges and weighted margins are mandatory. [[40_Sources/S-MGMT-V3#Case-Budget|S-MGMT-V3 · L631–L661]] · [[40_Sources/S-MGMT-CASES#Budget-Cases|S-MGMT-CASES · VAL01, VAL02, VAL11, VAL18]]

## Work through it

- **Budget profit & cost bridge (`VAL11`):** Plan Profit = 5,000,000 VND; higher volume raises Flexed Profit to 7,000,000 (+2,000,000 volume effect), but Price (-1,200,000), Unit Cost (-1,200,000), and Fixed Cost (-400,000) drop Actual Profit to 4,200,000 (Total Variance = -800,000). Total cost rose from 25,000,000 to 30,600,000: 4,000,000 is expected activity-driven cost and 1,600,000 is true performance overrun.
- **Perishable spoilage conservation (`VAL02`):** Omitting 250,000 VND of spoiled batch cost inflates naive contribution to 540,000 instead of true contribution 290,000.
- **Weighted vs naive margin (`VAL18`):** Averaging SKU percentages yields a misleading 30% naive mean instead of the true 14% weighted margin.
- **Profit vs cash bridge (`VAL01`):** Profit of 20 coincides with Closing Cash 20, Inventory 40, AR 60, and Assets = Equity = 120.

## Check the result

Present the flexed bridge before cutting costs indiscriminately so activity-driven variable costs are separated from real price erosion or waste.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Read P&L, balance sheet, and cash flow as one linked system|Read P&L, balance sheet, and cash flow as one linked system]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]] · [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]]
- **Constrains:** [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]]
- **Uses input:** [[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review|Conduct a monthly flexed budget and variance review]]
- **Produces:** [[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review|Conduct a monthly flexed budget and variance review]]
