---
id: "T-P2P"
type: "tool"
domain: "P2P and exceptions"
module: "R8"
aliases: ["R8 workbook", "transaction review", "invoice reconciliation worksheet"]
source_ids: ["S-WB-R8", "S-C17", "S-C18"]
requires: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]", "[[10_Knowledge/Independently verify a supplier or bank detail change]]"]
uses_input: ["[[30_Cases/Released continuing practice and C16 transaction chain]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Inspect the R8 transaction review workbook

Use the blank learner workbook to align quantities, price, credit and date calculations with source evidence for the currently opened branch. The original workbook keeps the typed fields for exercise inputs blank. [[40_Sources/S-WB-R8|S-WB-R8 · Part C 1.0 learner edition · Transaction review!A8:O13; Transaction review!A18:O23; Transaction review!A28:A31; Transaction review!A40:H46]] · [[40_Sources/S-C17#Lines 79|S-C17 · 1.0 · L79–L85 · Optional functional transaction workbook]]

## Work through it

Transaction review!B9:J13 records input values and K9:O13 calculates gross amounts and quantity or credit differences. L20:N20 compares candidate extra exposure and O23 flags a collision for investigation. Bank verification remains a recorded human control. E42:E46 computes the date from a confirmed basis supplied in the row. [[40_Sources/S-C18#Lines 81|S-C18 · 1.0 · L81–L87 · Optional functional transaction workbook]]

## Check the result

Record roll-forward quantities and signed amounts. Keep worked C17-W3 separate from learner row C17-I3. Hold release, authority and payment require separate evidence.

## Related work

- [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]] · [[10_Knowledge/Independently verify a supplier or bank detail change|Independently verify a supplier or bank detail change]]
- **Uses input:** [[30_Cases/Released continuing practice and C16 transaction chain|Released continuing practice and C16 transaction chain]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
