---
id: "DM-BUDGET-REVIEW"
type: "playbook"
domain: "Financial management"
module: "M04"
evidence_id: "E04"
kpi_ids: ["K04", "K09"]
aliases: ["rà soát ngân sách hàng tháng", "E04", "budget review pack", "variance review"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS"]
requires: ["[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]", "[[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge]]"]
constrains: ["[[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs]]", "[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
uses_input: ["[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
produces: ["[[10_Knowledge/Translate operational evidence into a 90-day plan and business case]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Conduct a monthly flexed budget and variance review

Run a disciplined monthly P&L and budget review that isolates volume, price, mix, unit-cost, spoilage, and fixed-cost drivers and converts variances into owned corrective actions. [[40_Sources/S-MGMT-V3#M04-Budget|S-MGMT-V3 · M04 · L578–L661]]

## Work through it

Pull locked Original Budget, compute Flexed Budget at actual volume, and build the `K09` profit and cost bridges by SKU, channel, and cost centre. Review `K04` weighted contribution margin and `K05` scrap impact without double-counting. Update the forward reforecast without overwriting the Original Budget.

## Check the result

Publish the `E04 Budget Review Pack` with each material variance linked to a verified root cause, action owner, expected financial effect, and cash/quality/service guardrails.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]] · [[10_Knowledge/Explain budget variance using flexed budget and price-volume-cost bridge|Explain budget variance using flexed budget and price-volume-cost bridge]]
- **Constrains:** [[10_Knowledge/Align Sales, Finance, Quality, and Operations on shared trade-offs|Align Sales, Finance, Quality, and Operations on shared trade-offs]] · [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Uses input:** [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Produces:** [[10_Knowledge/Translate operational evidence into a 90-day plan and business case|Translate operational evidence into a 90-day plan and business case]]
