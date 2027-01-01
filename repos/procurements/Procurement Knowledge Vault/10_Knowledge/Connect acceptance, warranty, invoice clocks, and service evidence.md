---
id: "K-CONTRACT-PAY"
type: "control"
domain: "Contract and mobilization"
module: "R7"
aliases: ["warranty clock", "service credits", "valid invoice", "acceptance conditions", "payment due date"]
source_ids: ["S-C09", "S-R7-DRAFT"]
requires: ["[[10_Knowledge/Check scope, price adjustment, and delivery before release]]", "[[10_Knowledge/Distinguish physical receipt from acceptance]]"]
constrains: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[30_Cases/C17-W3 service acceptance and invoice hold]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Connect acceptance, warranty, invoice clocks, and service evidence

Give receipt, acceptance, warranty, invoice validity and payment approval separate events and responsible roles. Read the current agreement for their dates and evidence triggers. [[40_Sources/S-C09#Lines 11|S-C09 · 1.0 · L11–L18 · 2. Goods acceptance is a serial-level evidence chain]] · [[40_Sources/S-C09#Lines 19|S-C09 · 1.0 · L19–L28 · 3. Invoice timing and eligibility are related but different]]

## Work through it

Link goods serials and rework or replacement records. Link monthly service to eligible tasks and authorized recheck and acceptance. Keep service-level violations and consequences visible after correction. [[40_Sources/S-C09#Lines 29|S-C09 · 1.0 · L29–L36 · 4. Warranty, support and custody need different clocks]] · [[40_Sources/S-C09#Lines 37|S-C09 · 1.0 · L37–L42 · 5. Service acceptance preserves the first failure]] · [[40_Sources/S-C09#Lines 43|S-C09 · 1.0 · L43–L52 · 6. Define a useful SLA/KPI before calculating it]] · [[40_Sources/S-R7-DRAFT#Lines 51|S-R7-DRAFT · v1.0 source-consistent review draft · L51–L54 · D01 — Invoice, acceptance and payment control]]

## Check the result

Ask Finance to confirm the controlling invoice clock on the actual facts. Do not infer eligibility or a deadline reset from a corrected defect, numerical match, or general practice.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Check scope, price adjustment, and delivery before release|Check scope, price adjustment, and delivery before release]] · [[10_Knowledge/Distinguish physical receipt from acceptance|Distinguish physical receipt from acceptance]]
- **Constrains:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
