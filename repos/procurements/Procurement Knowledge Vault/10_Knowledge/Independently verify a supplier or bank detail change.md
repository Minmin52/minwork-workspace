---
id: "K-BANK"
type: "exception"
domain: "P2P and exceptions"
module: "R1"
aliases: ["bank account change", "payee verification", "supplier master", "callback", "independent verification"]
source_ids: ["S-L09", "S-C15", "S-C18", "S-R8-CONTACT"]
requires: ["[[10_Knowledge/Confirm supplier identity and financial evidence]]", "[[10_Knowledge/Disclose conflicts and protect supplier information]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[30_Cases/C18-WBANK verification of a proposed payee change]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[30_Cases/C18-WBANK verification of a proposed payee change]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Independently verify a supplier or bank detail change

Protect the affected payment path as soon as a change request is received. Verify the correct supplier using an established contact whose source is independent of the request. [[40_Sources/S-L09#Lines 48|S-L09 · 1.0 · L48–L55 · Independently verify supplier payment changes]] · [[40_Sources/S-C15#Lines 43|S-C15 · 1.0 · L43–L48 · 5. Independent contact and an inspectable trail]]

## Work through it

Preserve the original request and active master version. Have the authorized analyst document the trusted-source contact and actual result, then route the exact effective version to a separate reviewer. Record rejected or pending requests without substituting new details. Keep effective dates and Treasury protection explicit. [[40_Sources/S-C18#Lines 45|S-C18 · 1.0 · L45–L52 · 6. A bank-change request requires its own independent evidence]] · [[40_Sources/S-C18#Lines 53|S-C18 · 1.0 · L53–L60 · 7. Separate worked bank case WBANK]] · [[40_Sources/S-R8-CONTACT#Lines 7|S-R8-CONTACT · Part C v1.0 trusted-contact packet · L7–L19 · 1. Supplied onboarding and contact-source evidence]]

## Check the result

Require review of the authorized master change and separate approval before payment. CONTACT-CP01 is evidence for the old ClearPath framework branch, and the continuing Cobalt or Meadow branch has its own trusted record.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Confirm supplier identity and financial evidence|Confirm supplier identity and financial evidence]] · [[10_Knowledge/Disclose conflicts and protect supplier information|Disclose conflicts and protect supplier information]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[30_Cases/C18-WBANK verification of a proposed payee change|C18-WBANK verification of a proposed payee change]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[30_Cases/C18-WBANK verification of a proposed payee change|C18-WBANK verification of a proposed payee change]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
