---
id: "D-P2P-EXCEPTION"
type: "playbook"
domain: "P2P and exceptions"
module: "R8"
aliases: ["invoice does not match receipt", "hold release", "payment mismatch"]
source_ids: ["S-C17", "S-C18"]
requires: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]", "[[10_Knowledge/Reconcile returns and signed credits to the original invoice]]", "[[10_Knowledge/Independently verify a supplier or bank detail change]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[30_Cases/C17-W3 service acceptance and invoice hold]]", "[[30_Cases/C18-WBANK verification of a proposed payee change]]"]
uses_input: ["[[30_Cases/C17-W3 service acceptance and invoice hold]]", "[[30_Cases/C18-WBANK verification of a proposed payee change]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Resolve a mismatched receipt and invoice

Preserve documents, identify the affected PO line and invoice, and record the interim control on the specific unresolved issue. [[40_Sources/S-C17#Lines 17|S-C17 · 1.0 · L17–L22 · 2. A consistent exception workflow]] · [[40_Sources/S-C17#Lines 37|S-C17 · 1.0 · L37–L44 · 5. Hold, eligibility, date basis and overall closure]]

## Work through it

Ask the owner for the actual missing price, quantity, acceptance or correction evidence. Trace receipts versus accepted quantities and the signed remaining liability. Document the date basis separately. [[40_Sources/S-C18#Lines 25|S-C18 · 1.0 · L25–L30 · 3. Reconcile invoice and credit with explicit signs]] Protect master and payee/bank detail changes with independent verification through a previously trusted contact. [[40_Sources/S-C18#Lines 45|S-C18 · 1.0 · L45–L52 · 6. A bank-change request requires its own independent evidence]] · [[40_Sources/S-C18#Lines 53|S-C18 · 1.0 · L53–L60 · 7. Separate worked bank case WBANK]]

## Check the result

Close only the reviewed discrepancy when the correct evidence exists. Carry any contractual, eligibility, payment or execution issues to their next role.

## Related work

- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- [[10_Knowledge/Reconcile returns and signed credits to the original invoice|Reconcile returns and signed credits to the original invoice]]
- [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]]
- [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]
- [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]] · [[10_Knowledge/Reconcile returns and signed credits to the original invoice|Reconcile returns and signed credits to the original invoice]] · [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]] · [[30_Cases/C18-WBANK verification of a proposed payee change|C18-WBANK verification of a proposed payee change]]
- **Uses input:** [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]] · [[30_Cases/C18-WBANK verification of a proposed payee change|C18-WBANK verification of a proposed payee change]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
