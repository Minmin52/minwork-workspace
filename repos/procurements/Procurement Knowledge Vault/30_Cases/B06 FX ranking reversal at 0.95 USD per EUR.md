---
id: "C-B06-FX095"
type: "case"
domain: "Commercial analysis"
module: "R3"
case_id: "FX-095"
aliases: ["B06", "FX-095", "BASE", "0.9854369", "anonymous TCO options"]
source_ids: ["S-B06", "S-WB-TCO"]
requires: ["[[10_Knowledge/Compare total cost over an equivalent service period]]", "[[10_Knowledge/Find why an exchange rate reverses a TCO ranking]]"]
constrains: ["[[10_Knowledge/Find why an exchange rate reverses a TCO ranking]]", "[[10_Knowledge/Evaluate a concession as a whole package]]"]
uses_input: ["[[20_Playbooks_and_Tools/Run the R3 TCO learner workbook]]"]
produces: ["[[10_Knowledge/Test whether an evaluation recommendation is robust]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# B06 FX ranking reversal at 0.95 USD per EUR

SIMULATED. For B06 BASE versus FX-095 the fixed comparison is 20 complete computers supplying three years. The change is the USD-per-EUR rate on C's acquisition. [[40_Sources/S-B06#Lines 29|S-B06 · 1.0 · L29–L34 · 5. Explanation]] · [[40_Sources/S-B06#Lines 35|S-B06 · 1.0 · L35–L47 · 6. Workflow and workbook binding]]

## Work through it

Workbook TCO!C18:F18 identifies BASE and TCO!C23:F23 identifies FX-095. Inputs!E7:F22 contains B/C source values. At 1.10 the B/C totals are USD 16,550 and USD 17,730. At 0.95 they are USD 16,550 and USD 16,185. C takes the lower rank. Equality is approximately 0.9854369 USD/EUR. [[40_Sources/S-B06#Lines 48|S-B06 · 1.0 · L48–L55 · 7. Explicit guided reversal demonstration — 30 analysis minutes]] · [[40_Sources/S-WB-TCO|S-WB-TCO · R3 learner edition; byte pin · TCO!C18:F23]]

## Check the result

Record this as a modeled sensitivity and a follow-up for Finance. These anonymous B05/B06 planning options and the later Cobalt negotiation values are distinct source cases.

[[99_Maintenance/Workbook Verification|Workbook cells and calculation evidence]]

## Related work

- [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]]
- [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Compare total cost over an equivalent service period|Compare total cost over an equivalent service period]] · [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]]
- **Constrains:** [[10_Knowledge/Find why an exchange rate reverses a TCO ranking|Find why an exchange rate reverses a TCO ranking]] · [[10_Knowledge/Evaluate a concession as a whole package|Evaluate a concession as a whole package]]
- **Uses input:** [[20_Playbooks_and_Tools/Run the R3 TCO learner workbook|Run the R3 TCO learner workbook]]
- **Produces:** [[10_Knowledge/Test whether an evaluation recommendation is robust|Test whether an evaluation recommendation is robust]]
