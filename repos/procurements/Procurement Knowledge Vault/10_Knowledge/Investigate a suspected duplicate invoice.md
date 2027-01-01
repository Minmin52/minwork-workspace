---
id: "K-DUPLICATE"
type: "exception"
domain: "P2P and exceptions"
module: "R1"
aliases: ["duplicate payment", "reference collision", "invoice copy", "one liability"]
source_ids: ["S-L10", "S-C18"]
requires: ["[[10_Knowledge/Follow the purchase order line through Finance]]"]
constrains: ["[[10_Knowledge/Follow the purchase order line through Finance]]", "[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]"]
uses_input: ["[[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice]]", "[[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook]]"]
produces: ["[[10_Knowledge/Transfer the verified baseline and open operating evidence]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Investigate a suspected duplicate invoice

Treat a normalized reference match as a candidate. Establish document identity and the underlying liability before releasing any payment. [[40_Sources/S-L10#Lines 30|S-L10 · 1.0 · L30–L37 · A flag begins investigation]] · [[40_Sources/S-L10#Lines 56|S-L10 · 1.0 · L56–L70 · Worked investigation and workflow - 25-minute analysis]]

## Work through it

Compare supplier, purchase order line, amount, currency, tax, billing period, raw reference, prior payments, and correction or cancellation evidence. Preserve each original and place the affected payment route on hold. AP investigates and the appointed reviewer records the resolution. [[40_Sources/S-L10#Lines 71|S-L10 · 1.0 · L71–L76 · Assemble a transaction pack someone can audit]] · [[40_Sources/S-C18#Lines 11|S-C18 · 1.0 · L11–L18 · 1. A document is not automatically another liability]] · [[40_Sources/S-C18#Lines 39|S-C18 · 1.0 · L39–L44 · 5. Worked duplicate WDUP — same monthly liability, two documents]]

## Check the result

Use one liability when the records establish one supply. Reconcile credits or replacements by their actual sign and reference. Keep the retrievable transaction pack and the separate record of any eventual payment.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- **Constrains:** [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]] · [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]]
- **Uses input:** [[20_Playbooks_and_Tools/Resolve a mismatched receipt and invoice|Resolve a mismatched receipt and invoice]] · [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]]
- **Produces:** [[10_Knowledge/Transfer the verified baseline and open operating evidence|Transfer the verified baseline and open operating evidence]]
