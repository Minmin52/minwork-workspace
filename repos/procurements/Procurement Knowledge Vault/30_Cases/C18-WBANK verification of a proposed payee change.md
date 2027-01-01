---
id: "C-C18-WBANK"
type: "case"
domain: "P2P and exceptions"
module: "R8"
case_id: "C18-WBANK"
aliases: ["C18-WBANK", "C-MASTER-G01", "PAYREF-G-A", "PAYREF-G-B"]
source_ids: ["S-C18", "S-R8-CONTACT"]
requires: ["[[10_Knowledge/Independently verify a supplier or bank detail change]]", "[[10_Knowledge/Confirm supplier identity and financial evidence]]"]
constrains: ["[[10_Knowledge/Independently verify a supplier or bank detail change]]", "[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# C18-WBANK verification of a proposed payee change

SIMULATED. A message requests an immediate change to the active Cobalt payment token and supplies a new callback. Treat it as a pending claim. [[40_Sources/S-C18#Lines 45|S-C18 · 1.0 · L45–L52 · 6. A bank-change request requires its own independent evidence]] · [[40_Sources/S-C18#Lines 53|S-C18 · 1.0 · L53–L60 · 7. Separate worked bank case WBANK]]

## Work through it

Preserve the request, keep the verified master version, place the affected route on hold and consult a supplier-specific trusted contact record established independently. Record the verification result, authority and effective decision for this branch. [[40_Sources/S-R8-CONTACT#Lines 7|S-R8-CONTACT · Part C v1.0 trusted-contact packet · L7–L19 · 1. Supplied onboarding and contact-source evidence]]

## Check the result

Use no real payment account data. Retain distinction between the bank review and the eligibility, approval and execution of an actual invoice.

## Related work

- [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]] · [[10_Knowledge/Confirm supplier identity and financial evidence|Confirm supplier identity and financial evidence]]
- **Constrains:** [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]] · [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
