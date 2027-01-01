---
id: "K-INVOICE-MISMATCH"
type: "exception"
domain: "P2P and exceptions"
module: "R8"
aliases: ["invoice mismatch", "missing receipt", "non-matching invoice", "service attendance", "C17-W3", "price variance"]
source_ids: ["S-C17", "S-WB-R8"]
requires: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]"]
constrains: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[30_Cases/C17-W3 service acceptance and invoice hold]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[30_Cases/C17-W3 service acceptance and invoice hold]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Hold and reconcile an invoice discrepancy

Record the actual invoice and the precise mismatch. Hold the affected eligibility under the applicable process while AP, receiving or the service owner obtains source-linked evidence. [[40_Sources/S-C17#Lines 11|S-C17 · 1.0 · L11–L16 · 1. Start with the original and the precise mismatch]] · [[40_Sources/S-C17#Lines 17|S-C17 · 1.0 · L17–L22 · 2. A consistent exception workflow]]

## Work through it

Check case, contract and PO line/version, unit, price, ordered/arrived/accepted quantity, tax, and duplicate/correction evidence. In C17-W3 attendance did not establish monthly completion. Cora's March 2 recheck and SE-C17-W3-02 supplied the acceptance evidence. Iris recorded the hold resolution, and Finance kept the specifically confirmed March 1 valid-undisputed basis and March 31 due date. [[40_Sources/S-C17#Lines 23|S-C17 · 1.0 · L23–L28 · 3. Price, quantity and acceptance are different questions]] · [[40_Sources/S-C17#Lines 37|S-C17 · 1.0 · L37–L44 · 5. Hold, eligibility, date basis and overall closure]] · [[40_Sources/S-C17#Lines 61|S-C17 · 1.0 · L61–L68 · 8. Worked exception W3 — service attendance without full acceptance]] · [[40_Sources/S-WB-R8|S-WB-R8 · Part C 1.0 learner edition · Transaction review!K9:O13]]

## Check the result

Keep the original, actual correction, arithmetic, owner's closure and remaining separate finance decisions. Expediting a missing item or document does not authorize partial payment or a silent PO change.

## Related work

- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- **Constrains:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
