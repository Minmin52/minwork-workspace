---
id: "K-UNITS"
type: "method"
domain: "Data and calculations"
module: "R0"
aliases: ["unit conversion", "pack sizes", "percent denominator"]
source_ids: ["S-L01"]
constrains: ["[[10_Knowledge/Normalize supplier offers before comparing price]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run the R3 TCO learner workbook]]"]
produces: ["[[10_Knowledge/Normalize supplier offers before comparing price]]", "[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Put packs and eaches on a common basis

Use the number of complete usable units as the denominator when the decision requires usable units. Confirm the pack size on the supplier record and preserve the quoted unit. [[40_Sources/S-L01#Lines 30|S-L01 · 1.0 · L30–L39 · Understand the quantities]] · [[40_Sources/S-L01#Lines 40|S-L01 · 1.0 · L40–L49 · Ratios, percentages and denominators]]

## Work through it

Multiply ordered packs by units per pack. Divide comparable extended cost by complete units only after including the price components that belong in scope. Compute a percentage as the amount divided by its stated base. Use compatible numerator and denominator units. [[40_Sources/S-L01#Lines 50|S-L01 · 1.0 · L50–L62 · Repeatable workflow - 25-minute reasoning block]]

## Check the result

Check for fractional packs, unsuitable components, a zero denominator, rounding, and changes to the order multiple. Retain both the raw quotation and the conversion assumptions.

## Related decisions and evidence

- **Constrains:** [[10_Knowledge/Normalize supplier offers before comparing price|Normalize supplier offers before comparing price]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[20_Playbooks_and_Tools/Run the R3 TCO learner workbook|Run the R3 TCO learner workbook]]
- **Produces:** [[10_Knowledge/Normalize supplier offers before comparing price|Normalize supplier offers before comparing price]] · [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[10_Knowledge/Calculate SKU and channel contribution margin with cost-to-serve|Calculate SKU and channel contribution margin with cost-to-serve]]
