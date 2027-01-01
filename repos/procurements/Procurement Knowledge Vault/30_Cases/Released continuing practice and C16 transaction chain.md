---
id: "C-C16-BASE"
type: "case"
domain: "P2P and exceptions"
module: "R8"
case_id: "C16-BASE"
aliases: ["C16-BASE", "C-CON-NG-01", "C-CON-NS-01", "PO-C-NG-01", "PO-C-NS-01"]
source_ids: ["S-C16", "S-C16-PACK", "S-R8-BRANCH"]
requires: ["[[10_Knowledge/Verify the contract release state before ordering]]", "[[10_Knowledge/Follow the purchase order line through Finance]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Released continuing practice and C16 transaction chain

SIMULATED. C16-BASE is the selected continuing practice branch. Read the actual baseline contract, change and release evidence for each transaction. [[40_Sources/S-C16#Lines 11|S-C16 · 1.0 · L11–L18 · 1. Use a stable line key, not a matching total alone]] · [[40_Sources/S-C16#Lines 41|S-C16 · 1.0 · L41–L48 · 5. Invoice verification and the Finance boundary]]

## Work through it

For goods, C-CON-NG-01 and PO-C-NG-01 line 10 bind the 20 complete kits at EUR 525 delivered, EUR 10,500 net. For services, C-CON-NS-01 and PO-C-NS-01 lines 10 and 20 bind the 12-month price and one-time mobilization. [[40_Sources/S-C16-PACK|S-C16-PACK · C16-INPUT-01 v1.0 · C16-BASE learner source packet; check opening sequence]] · [[40_Sources/S-R8-BRANCH#Lines 5|S-R8-BRANCH · Part C v1.0 branch guide · L5–L23 · R8 branches and evidence boundaries]]

## Check the result

Trace each acceptance and invoice to its proper line and version. Keep worked WEX-C16-G/S and alternative C17/C18 events separate. Preserve actual evidence scopes and open payment actions.

## Related work

- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Verify the contract release state before ordering|Verify the contract release state before ordering]] · [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
