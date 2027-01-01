---
id: "K-FX"
type: "method"
domain: "Commercial analysis"
module: "R3"
aliases: ["FX-095", "BASE", "currency scenario", "ranking reversal", "break-even FX", "sensitivity"]
source_ids: ["S-B06", "S-WB-TCO", "P-NIST-LCC"]
requires: ["[[10_Knowledge/Compare total cost over an equivalent service period]]"]
constrains: ["[[10_Knowledge/Test whether an evaluation recommendation is robust]]", "[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]"]
uses_input: ["[[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR]]", "[[20_Playbooks_and_Tools/Run the R3 TCO learner workbook]]"]
produces: ["[[10_Knowledge/Test whether an evaluation recommendation is robust]]", "[[10_Knowledge/Evaluate a concession as a whole package]]", "[[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Find why an exchange rate reverses a TCO ranking

Vary one uncertain driver first and hold the documented decision scope fixed. In B06, use 20 units, three years, and reporting USD. Convert only C's EUR 10,300 acquisition and keep its USD 6,400 net other components fixed. [[40_Sources/S-B06#Lines 29|S-B06 · 1.0 · L29–L34 · 5. Explanation]] · [[40_Sources/S-B06#Lines 35|S-B06 · 1.0 · L35–L47 · 6. Workflow and workbook binding]]

## Work through it

Read the EUR acquisition and USD driver inputs in the pinned learner workbook. At 1.10 USD/EUR C totals USD 17,730 and B is cheaper at USD 16,550. At 0.95 C totals USD 16,185 and becomes cheaper by USD 365. A is USD 19,300 in both. Solve the equality at about 0.9854369 USD/EUR and test a rate on either side. [[40_Sources/S-B06#Lines 48|S-B06 · 1.0 · L48–L55 · 7. Explicit guided reversal demonstration — 30 analysis minutes]] · [[40_Sources/S-WB-TCO|S-WB-TCO · R3 learner edition; byte pin · TCO!C18:F23]] · [[40_Sources/P-NIST-LCC|P-NIST-LCC · HB 135e2025 · Sections 2.4.2 and 8.2–8.3; use method in its source context]]

## Check the result

Use the scenario to request material FX exposure evidence. Retain the chosen rate basis, life, volume, functional specification, acquisition cap, and distinct approval state. The learner workbook gives the inputs and blank exercise outputs; the verification records the separately recalculated public example.

[[99_Maintenance/Workbook Verification|Workbook cells and calculation evidence]]

## Related work

- [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]]
- [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]]
- **Constrains:** [[10_Knowledge/Test whether an evaluation recommendation is robust|Test whether an evaluation recommendation is robust]] · [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]]
- **Uses input:** [[30_Cases/B06 FX ranking reversal at 0.95 USD per EUR|B06 FX ranking reversal at 0.95 USD per EUR]] · [[20_Playbooks_and_Tools/Run the R3 TCO learner workbook|Run the R3 TCO learner workbook]]
- **Produces:** [[10_Knowledge/Test whether an evaluation recommendation is robust|Test whether an evaluation recommendation is robust]] · [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]] · [[10_Knowledge/Build a 13-week rolling cash forecast with daily minimum checks|Build a 13-week rolling cash forecast with daily minimum checks]]
