---
id: "T-RECEIPT"
type: "tool"
domain: "P2P and exceptions"
module: "R1"
aliases: ["T05", "acceptance log", "receipt template", "invoice checklist"]
source_ids: ["S-T-ACCEPT", "S-L08"]
requires: ["[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Reconcile returns and signed credits to the original invoice]]"]
constrains: ["[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[30_Cases/C17-W3 service acceptance and invoice hold]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Record receipt, service acceptance, and invoice review

Use the Part A template to document physical receipt and the supported acceptance decision before matching an invoice. [[40_Sources/S-T-ACCEPT|S-T-ACCEPT · Part A 1.0 template library · all]] · [[40_Sources/S-L08#Lines 30|S-L08 · 1.0 · L30–L37 · Receipt and acceptance answer different questions]]

## Work through it

Retain the released order line and supplier, dates, expected and arrived quantities or service scope, test results, rejects and supporting records. Record who independently accepted what and which issue is still open. [[40_Sources/S-L08#Lines 52|S-L08 · 1.0 · L52–L66 · Match substance before passing an invoice to Finance]]

## Check the result

Deliver linked receipt, acceptance and exception records for Finance. Apply the case's current version and current role arrangements.

## Related work

- [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Reconcile returns and signed credits to the original invoice|Reconcile returns and signed credits to the original invoice]]
- **Constrains:** [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
