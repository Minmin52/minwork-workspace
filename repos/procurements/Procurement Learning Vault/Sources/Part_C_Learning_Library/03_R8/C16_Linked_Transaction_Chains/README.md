# C16 — Trace the contract-linked goods and service chains

Version 1.0 | R8, week 28 | 300 core minutes | SIMULATED written records

Prerequisites: saved C15 process/master/access evidence and the standardized R7 implementation after C14. Use PR-C-NG-01/PR-C-NS-01, C-CON-NG-01/C-CON-NS-01 and PO-C-NG-01/PO-C-NS-01 from that exact v1.0 stage. C16-BASE adds explicit new written receipt/acceptance/invoice and a controlled location-amendment branch; it does not claim a real transaction occurred.

| Activity | Minutes |
|---|---:|
| SAP units 3–4 or written equivalent C16-E | 145 |
| Concepts, including five-minute retrieval | 35 |
| Worked examples | 30 |
| Guided C16-G | 15 |
| Independent C16-I | 40 |
| Changed case C16-D | 15 |
| Oral C16-O | 5 |
| Feedback/revision and recap C16-F | 15 |
| Total | 300 |

Read [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/01_Learner.md|the lesson]], follow [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/02_Practice.md|practice]], use the [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Transaction_Source_Pack_v1.0.md|source pack]] and raw [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Order_Lines_v1.0.csv|order lines]], [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Acceptance_Events_v1.0.csv|acceptance events]], and [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Invoice_Lines_v1.0.csv|invoices]]. The [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/04_Templates/C16_Line_Trace_and_Finance_Annex_Blank.md|trace annex]] supplements the existing A T04/T05 blank forms; it does not copy their old framework facts. Save attempts before [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/90_Solutions/Worked_Solutions.md|solutions]].

Outputs: C16-TRACE-G01/S01, C16-AMEND-REVIEW-01, C16-INVOICE-REVIEW-01, C16-FINANCE-01, C16-ERP-EVIDENCE-01 and C16-HANDOVER-01 under learner-created `Learner_Work/C16/`. C17 consumes your line/version/quantity and invoice-control map in separate exception branches. Keep C16-BASE unchanged when those branches open. Actual payment and learner results remain unassessed/unperformed.

The [[Sources/Part_C_Learning_Library/03_R8/C16_Linked_Transaction_Chains/03_Inputs/C16_Mobilization_and_Service_Log_Extract_v1.0.md|new mobilization and service-log extract]], C16-OPS-EXTRACT-01 v1.0, supplies the actual January 22 arrangements check, separate January 25–29 individual permission records, January 31 custody check and all 19 February visit/inspection summary rows. Its January 29 final append is distinct from the earlier readiness milestone. The learner worked examples use isolated WEX-C16 dates; reset them before reviewing the independent C16-BASE sources.

## Exact continuation records and reusable tools

After your saved [[Sources/Part_C_Learning_Library/02_R7/C14_Implementation_Rehearsal/02_Practice.md|C14 rehearsal]], use [[Sources/01_Shared/Case_Master/90_Model_States/R7_Standardized_Implementation_v1.0.md|C-R7-MODEL-IMPL-01 v1.0]] as the supplied continuing-practice commitment/release state. Sections 2–6 contain the explicit new classroom review, funds/full-obligation authority, signing and exact PR/PO/line records; section 7 keeps later operational checks pending. No R6 in-principle record or unsigned draft is substituted for those decisions.

Use [[Sources/01_Shared/Case_Master/R8_Master_and_Contact_Records_v1.0.md|C-R8-MASTER-BASE-01 v1.0]] for exact supplier/item/unit/currency/trusted-contact starting versions and [[Sources/01_Shared/Case_Master/R8_Branch_and_Evidence_Guide_v1.0.md|C-R8-BRANCH-MAP-01 v1.0]] to keep alternative exercises separate. A new change never inherits the baseline master approval.

Existing Part A tools: [[Sources/Part_A_Learning_Library/07_templates/T04_request_and_order.md|T04]], [[Sources/Part_A_Learning_Library/07_templates/T05_receipt_acceptance_invoice.md|T05]]. Reuse their blank field structure, then enter the new C supplier/contract/branch records; old framework content is not authority for these transactions.
