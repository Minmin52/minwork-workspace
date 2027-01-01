---
id: "C-FA-G01"
type: "case"
domain: "Purchasing controls"
module: "R1"
case_id: "FA-G01"
aliases: ["FA-G01", "Cedar", "S01", "PO-G01", "INV-G01"]
source_ids: ["S-CASE-FA", "S-CASE-BASE", "S-L07"]
requires: ["[[10_Knowledge/Release an order under an existing framework]]", "[[10_Knowledge/Specify complete goods and the acceptance test]]"]
constrains: ["[[10_Knowledge/Release an order under an existing framework]]", "[[10_Knowledge/Assess an urgent change before updating commitments]]"]
uses_input: ["[[10_Knowledge/Release an order under an existing framework]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Existing-site Cedar computer framework

SIMULATED. FA-G01 is the existing-site Part A framework. Cedar Devices S01 supplies 20 computers for USD 13,900 net delivered on separate original terms and a one-year warranty. [[40_Sources/S-CASE-FA#Lines 24|S-CASE-FA · Part A 1.0 · L24–L31 · Separate activity streams]] · [[40_Sources/S-CASE-BASE#Lines 117|S-CASE-BASE · C-PRACTICE-BASE-01 v1.0 · L117–L125 · 6. Contexts that must not be merged]]

## Work through it

PR-G01, AP-G01, FUND-G01, PO-G01, GR-G01/GR-G02 and INV-G01/CD-1107 belong to its own controlled call-off and receipt context. [[40_Sources/S-L07#Lines 30|S-L07 · 1.0 · L30–L37 · What an approved framework permits]]

## Check the result

The continuing NG-27 sourcing case has its own supplier, offer, approval and three-year requirements. Confirm the framework before using any of its records.

## Related work

- [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]] · [[10_Knowledge/Specify complete goods and the acceptance test|Specify complete goods and the acceptance test]]
- **Constrains:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]] · [[10_Knowledge/Assess an urgent change before updating commitments|Assess an urgent change before updating commitments]]
- **Uses input:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
