---
id: "K-AI-AP"
type: "method"
domain: "P2P and exceptions"
module: "M09"
aliases: ["OCR", "AI invoice extraction", "document parsing", "quality checks", "human review"]
source_ids: ["S-AI-AP", "S-C15", "S-C17", "S-MGMT-V3"]
requires: ["[[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices]]", "[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]", "[[10_Knowledge/Follow the purchase order line through Finance]]"]
constrains: ["[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]", "[[10_Knowledge/Hold and reconcile an invoice discrepancy]]"]
uses_input: ["[[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook]]"]
produces: ["[[10_Knowledge/Hold and reconcile an invoice discrepancy]]", "[[10_Knowledge/Investigate a suspected duplicate invoice]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Pilot AI document extraction with Finance controls

Use extraction to propose invoice fields from authorized documents. Ground each proposed field in its source and keep arithmetic, duplicate screening, permission checks and transaction actions in the controlled workflow. [[40_Sources/S-AI-AP|S-AI-AP · November 2, 2026 · Invoice-processing illustration at original lines 567–575; authenticated source with its own access boundary]] · [[40_Sources/S-C15#Lines 11|S-C15 · 1.0 · L11–L18 · 1. The record chain and its decision gates]]

## Work through it

Test diverse synthetic or approved invoices against verified source fields and matched PO, receipt and supplier records. Track complete-document correctness, false acceptance, exception workload and elapsed review time. Route uncertain fields and mismatches to AP. [[40_Sources/S-C17#Lines 17|S-C17 · 1.0 · L17–L22 · 2. A consistent exception workflow]] · [[40_Sources/S-MGMT-V3#Lines 1233|S-MGMT-V3 · V3, November 10, 2026 · L1233–L1256 · M09 — Applied AI With Verifiable Outputs]]

## Check the result

Keep actual posting, hold release and payment approval dependent on the existing human authority and evidence. The HowTo_AI example documents a design and evaluation approach for invoice processing.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Turn recurring work into auditable SOPs, RACI, and control matrices|Turn recurring work into auditable SOPs, RACI, and control matrices]] · [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]] · [[10_Knowledge/Follow the purchase order line through Finance|Follow the purchase order line through Finance]]
- **Constrains:** [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]] · [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]]
- **Uses input:** [[20_Playbooks_and_Tools/Inspect the R8 transaction review workbook|Inspect the R8 transaction review workbook]]
- **Produces:** [[10_Knowledge/Hold and reconcile an invoice discrepancy|Hold and reconcile an invoice discrepancy]] · [[10_Knowledge/Investigate a suspected duplicate invoice|Investigate a suspected duplicate invoice]]
