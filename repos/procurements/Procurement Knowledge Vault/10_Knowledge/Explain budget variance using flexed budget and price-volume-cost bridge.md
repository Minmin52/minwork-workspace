---
id: "KM-BUDGET-BRIDGE"
type: "method"
domain: "Financial management"
module: "M04"
kpi_ids: ["K09"]
aliases: ["ngân sách linh hoạt", "chênh lệch ngân sách", "K09", "E04", "flexed budget", "variance bridge"]
source_ids: ["S-MGMT-V3", "S-MGMT-METRICS", "S-MGMT-CASES"]
requires: ["[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]"]
constrains: ["[[10_Knowledge/Connect procurement commitments to cash and service]]", "[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
uses_input: ["[[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review]]", "[[30_Cases/M04 higher sales with lower profit variance bridge]]"]
produces: ["[[10_Knowledge/Translate operational evidence into a 90-day plan and business case]]", "[[10_Knowledge/Verify a benefits claim against the right baseline]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Explain budget variance using flexed budget and price-volume-cost bridge

Compare Actual results against a **Flexed Budget** adjusted to actual activity volume before judging cost performance. Comparing raw actual costs against a static budget confuses higher volume-driven variable costs with operational waste. [[40_Sources/S-MGMT-V3#M04-Budget|S-MGMT-V3 · M04 · L603–L630]]

## Work through it

Lock the Original Budget without overwriting it. Build the **K09 Budget Profit Variance & Bridge** from `Original Budget Profit → Flexed Budget Profit` (volume effect) and `Flexed Budget Profit → Actual Profit` (price, unit cost, mix, and fixed-cost variances). Separate activity-driven cost increases from performance/efficiency cost overruns, and document the relevant operating range. [[40_Sources/S-MGMT-CASES#VAL11|S-MGMT-CASES · VAL11]]

## Check the result

Verify that all bridge components sum exactly to `Actual Profit - Original Budget Profit`, then attach a named owner, corrective action, and updated forward forecast with cash and service guardrails. Inside the bridge, separate **Procurement Purchase Price Variance** (`Actual Qty × (Std Cost - Actual Cost)`) from sales volume growth so higher revenue never hides supplier price drift. See [[40_Sources/P-ACCA-FLEX|P-ACCA-FLEX]] and Stage 4 of [[30_Cases/Vietnam chilled dairy distribution P2P to O2C simulation|CASE-VN-DAIRY-01]].

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]]
- **Constrains:** [[10_Knowledge/Connect procurement commitments to cash and service|Connect procurement commitments to cash and service]] · [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Uses input:** [[20_Playbooks_and_Tools/Conduct a monthly flexed budget and variance review|Conduct a monthly flexed budget and variance review]] · [[30_Cases/M04 higher sales with lower profit variance bridge|M04 higher sales with lower profit variance bridge]]
- **Produces:** [[10_Knowledge/Translate operational evidence into a 90-day plan and business case|Translate operational evidence into a 90-day plan and business case]] · [[10_Knowledge/Verify a benefits claim against the right baseline|Verify a benefits claim against the right baseline]]
