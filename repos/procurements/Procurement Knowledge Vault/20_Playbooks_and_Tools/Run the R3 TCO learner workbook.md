---
id: "T-TCO"
type: "tool"
domain: "Commercial analysis"
module: "R3"
aliases: ["TCO spreadsheet", "scenario selector", "FX-095", "whole life cost worksheet"]
source_ids: ["S-WB-TCO", "S-T-TCO", "S-B06"]
requires: ["[[10_Knowledge/Put packs and eaches on a common basis]]", "[[10_Knowledge/Normalize supplier offers before comparing price]]"]
constrains: ["[[10_Knowledge/Compare total cost over an equivalent service period]]", "[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]"]
uses_input: ["[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]"]
produces: ["[[10_Knowledge/Find why an exchange rate reverses a TCO ranking]]", "[[10_Knowledge/Score, moderate, and document supplier evaluation]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Run the R3 TCO learner workbook

Use the R3 source learner edition to compare three equivalent options in reporting USD. Keep the input data and chart of scenarios on the source revision shown in the source record. [[40_Sources/S-WB-TCO|S-WB-TCO · R3 learner edition; byte pin · Assumptions!C4:E4; Assumptions!C28:D35; Inputs!C7:F31; TCO!C7:H10; TCO!C17:J24; Checks!C6:F20]] · [[40_Sources/S-T-TCO|S-T-TCO · Part B library, byte pin · all]]

## Work through it

Read Assumptions!D4 for the scenario selector, Assumptions!D28 and D29:D35 for USD/EUR, Inputs!C7:F31 for source inputs, and TCO!C17:J24 for quantity, life, rate and learner results. TCO!G18:J18 and G23:J23 are blank exercise tasks in the original. [[40_Sources/S-B06#Lines 35|S-B06 · 1.0 · L35–L47 · 6. Workflow and workbook binding]]

## Check the result

Save the base copy. Reproduce the B06 public scenario using the exact workbook inputs, record new assumptions, reconcile units and rank, and link the reviewed sensitivity note. Keep capacity/cash, acquisition ceiling, and authority separate.

[[99_Maintenance/Workbook Verification|Workbook cells and calculation evidence]]

## Related work

- [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]]
- [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Put packs and eaches on a common basis|Put packs and eaches on a common basis]] · [[10_Knowledge/Normalize supplier offers before comparing price|Normalize supplier offers before comparing price]]
- **Constrains:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]] · [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]]
- **Uses input:** [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]]
- **Produces:** [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]] · [[10_Knowledge/Score, moderate, and document supplier evaluation|Score, moderate, and document supplier evaluation]]
