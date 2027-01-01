---
id: "K-P2P-CHAIN"
type: "procedure"
domain: "P2P and exceptions"
module: "R8"
aliases: ["three-way match", "ERP", "goods receipt", "service entry", "invoice match"]
source_ids: ["S-C15", "S-C16", "P-SAP-IV"]
requires: ["[[10_Knowledge/Verify the contract release state before ordering]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence]]"]
constrains: ["[[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]", "[[10_Knowledge/Independently verify a supplier or bank detail change]]", "[[10_Knowledge/Reconcile returns and signed credits to the original invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook]]", "[[30_Cases/Released continuing practice and C16 transaction chain]]"]
produces: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Follow the purchase order line through Finance

Match documents at the proper case, supplier, contract/PO version and line, item or service and acceptance period. Retain item, unit, currency and tax meaning. [[40_Sources/S-C15#Lines 11|S-C15 · 1.0 · L11–L18 · 1. The record chain and its decision gates]] · [[40_Sources/S-C15#Lines 19|S-C15 · 1.0 · L19–L26 · 2. Master records, transaction records and defaults]]

## Work through it

Trace approval and supplier acknowledgment to physical arrival or service evidence, independent acceptance, invoice registration and the Finance gate. Keep amendments and master records versioned. Compare ordered, arrived, accepted and invoiced quantities or scope rather than only totals. [[40_Sources/S-C15#Lines 27|S-C15 · 1.0 · L27–L34 · 3. Units, currencies and dates carry commercial meaning]] · [[40_Sources/S-C15#Lines 35|S-C15 · 1.0 · L35–L42 · 4. Access, authority and segregation]] · [[40_Sources/S-C16#Lines 11|S-C16 · 1.0 · L11–L18 · 1. Use a stable line key, not a matching total alone]] · [[40_Sources/S-C16#Lines 19|S-C16 · 1.0 · L19–L26 · 2. Amend the authorized order for a supported reason]] · [[40_Sources/S-C16#Lines 27|S-C16 · 1.0 · L27–L34 · 3. Arrival, technical acceptance and remaining quantity]] · [[40_Sources/S-C16#Lines 35|S-C16 · 1.0 · L35–L40 · 4. A service entry needs authorized acceptance]] · [[40_Sources/S-C16#Lines 41|S-C16 · 1.0 · L41–L48 · 5. Invoice verification and the Finance boundary]] · [[40_Sources/P-SAP-IV|P-SAP-IV · S/4HANA course web edition · Invoice verification and payment blocking dependent on configuration]]

## Check the result

Route a mismatch to its evidence owner with the affected hold and retain Finance review, approval, and execution as distinct events. Keep C16-BASE apart from independent or worked branches.

## Related work

- [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]]
- **Constrains:** [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]] · [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]] · [[10_Knowledge/Reconcile returns and signed credits to the original invoice|Reconcile returns and signed credits to the original invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]] · [[30_Cases/Released continuing practice and C16 transaction chain|Released continuing practice and C16 transaction chain]]
- **Produces:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
