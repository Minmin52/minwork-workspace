---
id: "K-ACCEPT"
type: "control"
domain: "Purchasing controls"
module: "R1"
aliases: ["goods receipt", "service entry", "accepted quantity", "rework"]
source_ids: ["S-L08", "S-L15", "S-C16"]
requires: ["[[10_Knowledge/Specify complete goods and the acceptance test]]", "[[10_Knowledge/Write a service scope that can be accepted]]"]
constrains: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Define receiving evidence for food supply in Vietnam]]", "[[10_Knowledge/Reconcile returns and signed credits to the original invoice]]"]
uses_input: ["[[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review]]", "[[30_Cases/C17-W3 service acceptance and invoice hold]]"]
produces: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Distinguish physical receipt from acceptance

Record arrival or attendance as an observation. Accept only the quantities or service outcomes the appointed role can support with the relevant inspection, test, or completion evidence. [[40_Sources/S-L08#Lines 30|S-L08 · 1.0 · L30–L37 · Receipt and acceptance answer different questions]] · [[40_Sources/S-L08#Lines 38|S-L08 · 1.0 · L38–L43 · Partial acceptance and replacement tracking]]

## Work through it

Match the order line, version, unit, dates, actual quantity, rejects and serials. For services, link task and inspection/rework evidence to the accepted billing period. Preserve partial acceptance and later corrected events separately. [[40_Sources/S-L08#Lines 44|S-L08 · 1.0 · L44–L51 · Service acceptance needs observable work evidence]] · [[40_Sources/S-L15#Lines 32|S-L15 · 1.0 · L32–L43 · Acceptance is a decision supported by evidence]] · [[40_Sources/S-C16#Lines 23|S-C16 · 1.0 · L23–L26 · 2. Amend the authorized order for a supported reason]]

## Check the result

Hold the unsupported portion for the appropriate owner and record the release decision. Verify the goods and service cases using their own units and evidence rather than assuming one acceptance format.

## Related work

- [[10_Knowledge/Confirm mobilization and incumbent transition evidence|Confirm mobilization and incumbent transition evidence]]
- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Specify complete goods and the acceptance test|Specify complete goods and the acceptance test]] · [[10_Knowledge/Write a service scope that can be accepted|Write a service scope that can be accepted]]
- **Constrains:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Define receiving evidence for food supply in Vietnam|Define receiving evidence for food supply in Vietnam]] · [[10_Knowledge/Reconcile returns and signed credits to the original invoice|Reconcile returns and signed credits to the original invoice]]
- **Uses input:** [[20_Playbooks_and_Tools/Record receipt, service acceptance, and invoice review|Record receipt, service acceptance, and invoice review]] · [[30_Cases/C17-W3 service acceptance and invoice hold|C17-W3 service acceptance and invoice hold]]
- **Produces:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Connect acceptance, warranty, invoice clocks, and service evidence|Connect acceptance, warranty, invoice clocks, and service evidence]]
