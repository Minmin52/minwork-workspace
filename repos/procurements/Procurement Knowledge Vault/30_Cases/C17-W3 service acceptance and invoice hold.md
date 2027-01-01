---
id: "C-C17-W3"
type: "case"
domain: "P2P and exceptions"
module: "R8"
case_id: "C17-W3"
aliases: ["C17-W3", "SE-C17-W3-02", "C17-W3-DATE", "C17-W3-REV", "March 31"]
source_ids: ["S-C17"]
requires: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]", "[[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence]]"]
constrains: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# C17-W3 service acceptance and invoice hold

SIMULATED. First February service invoices total USD 1,287.50 net, USD 128.75 tax and USD 1,416.25 gross. Fran holds eligibility because the original packet has attendance but lacks the passed restroom recheck and full monthly acceptance. [[40_Sources/S-C17#Lines 61|S-C17 · 1.0 · L61–L68 · 8. Worked exception W3 — service attendance without full acceptance]] · [[40_Sources/S-C17#Lines 37|S-C17 · 1.0 · L37–L44 · 5. Hold, eligibility, date basis and overall closure]]

## Work through it

Cora's C17-W3-RECHECK and SE-C17-W3-02 on March 2 supply the actual evidence. C17-W3-DATE records Finance's conclusion that the eligible date basis remains the valid-undisputed receipt on March 1, with March 31 as the planned due date. 

## Check the result

C17-W3-REV resolves the acceptance-evidence hold. Retain the missed recheck target and keep ordinary payment approval and execution separate.

## Related work

- [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]] · [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]]
- **Constrains:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review|Record receipt, service acceptance, and invoice review]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
