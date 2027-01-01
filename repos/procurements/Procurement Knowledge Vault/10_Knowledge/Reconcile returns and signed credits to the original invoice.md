---
id: "K-RETURNS"
type: "exception"
domain: "P2P and exceptions"
module: "R8"
aliases: ["returns", "excess delivery", "credit note", "negative liability", "wrong price"]
source_ids: ["S-C18", "S-C17"]
requires: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]", "[[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness]]", "[[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Reconcile returns and signed credits to the original invoice

Preserve the original order, custody, return receipt and invoice. Place unauthorized excess or a disputed amount under the applicable hold while receiving and AP reconcile the branch. [[40_Sources/S-C18#Lines 19|S-C18 · 1.0 · L19–L24 · 2. Required goods, rejected goods and unrequested excess]] · [[40_Sources/S-C18#Lines 25|S-C18 · 1.0 · L25–L30 · 3. Reconcile invoice and credit with explicit signs]]

## Work through it

Check ordered versus accepted units, rejected serials, document linkage and the credit sign, net, tax and gross. Reconcile the remaining liability after actual correction. Keep the operational delay or performance issue recorded if it is separately unresolved. [[40_Sources/S-C18#Lines 31|S-C18 · 1.0 · L31–L38 · 4. Worked return/credit WRET — two unrequested kits]] · [[40_Sources/S-C17#Lines 45|S-C17 · 1.0 · L45–L52 · 6. Worked exception W1 — correct arithmetic, wrong goods price]]

## Check the result

Require the reviewer to record the mismatch closure from actual evidence. Leave payment approval and execution to their named roles and do not create another liability from a corrective copy.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review|Record receipt, service acceptance, and invoice review]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]] · [[10_Knowledge/Control perishable lots with FEFO, quality hold, and recall readiness|Control perishable lots with FEFO, quality hold, and recall readiness]] · [[10_Knowledge/Run WBR, MBR, root-cause analysis, PDCA, and continuity drills|Run WBR, MBR, root-cause analysis, PDCA, and continuity drills]]
