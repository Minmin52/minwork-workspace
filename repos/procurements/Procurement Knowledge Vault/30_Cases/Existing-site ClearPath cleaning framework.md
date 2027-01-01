---
id: "C-FA-S01"
type: "case"
domain: "Purchasing controls"
module: "R1"
case_id: "FA-S01"
aliases: ["FA-S01", "ClearPath", "500 square meters", "CONTACT-CP01", "PO-S01"]
source_ids: ["S-CASE-FA", "S-CASE-BASE", "S-L08"]
requires: ["[[10_Knowledge/Release an order under an existing framework]]", "[[10_Knowledge/Write a service scope that can be accepted]]"]
constrains: ["[[10_Knowledge/Release an order under an existing framework]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[10_Knowledge/Release an order under an existing framework]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Existing-site ClearPath cleaning framework

SIMULATED. FA-S01 covers the existing 500-square-meter site for twelve months from November 1, 2026, at USD 1,200 a month and USD 14,400 net total. [[40_Sources/S-CASE-FA#Lines 24|S-CASE-FA · Part A 1.0 · L24–L31 · Separate activity streams]] · [[40_Sources/S-CASE-BASE#Lines 117|S-CASE-BASE · C-PRACTICE-BASE-01 v1.0 · L117–L125 · 6. Contexts that must not be merged]]

## Work through it

PO-S01, SE-S01, INV-S01 and trusted contact CONTACT-CP01 belong to ClearPath. Confirm eligible service dates and the appointed acceptor before matching its invoice. [[40_Sources/S-L08#Lines 44|S-L08 · 1.0 · L44–L51 · Service acceptance needs observable work evidence]]

## Check the result

The NS-27 branch concerns the new annex. Its supplier role, scope, prices and independent contact evidence must be established from the correct version.

## Related work

- [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]] · [[10_Knowledge/Write a service scope that can be accepted|Write a service scope that can be accepted]]
- **Constrains:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[10_Knowledge/Release an order under an existing framework|Release an order under an existing framework]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
