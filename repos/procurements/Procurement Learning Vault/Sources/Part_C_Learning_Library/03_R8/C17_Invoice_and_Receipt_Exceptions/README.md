# C17 — Price, short delivery, acceptance and expediting

Version 1.0 | R8, week 29 | 300 core minutes | SIMULATED alternative branches

Build on C16's exact line/version trace and C15's master/access controls. Keep C16-BASE unchanged. This lesson provides three fully worked exceptions, then three independent variants; each is another view of the same NG-27/NS-27 requirement, not another purchase. Use the [[Sources/01_Shared/Case_Master/R8_Branch_and_Evidence_Guide_v1.0.md|branch guide]].

| Activity | Minutes |
|---|---:|
| SAP unit 5 or written equivalent C17-E | 96 |
| Concepts, including five-minute retrieval | 40 |
| Three worked exceptions | 30 |
| Guided C17-G | 30 |
| Independent C17-I | 60 |
| Changed/expediting case C17-D | 20 |
| Oral C17-O | 10 |
| Feedback/revision and recap C17-F | 14 |
| Total | 300 |

Read [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/01_Learner.md|the lesson]] and [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/02_Practice.md|practice]]. Use [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/03_Inputs/C17_Independent_Initial_Pack_v1.0.md|independent initial facts]], [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/03_Inputs/C17_Independent_Lines_v1.0.csv|raw case lines]] and [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/03_Inputs/C17_Initial_Test_Rows_v1.0.csv|per-serial test evidence]]. Open [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/03_Inputs/C17_Later_Correction_Evidence_v1.0.md|later correction evidence]] only after saving your initial detection/hold response. It contains new source events, not a completed learner exception decision. The [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/04_Templates/C17_Exception_Reconciliation_Blank.md|blank review annex]] reuses the A T05/T06 control fields.

Save C17-EX-I1/I2/I3, C17-RECON-01, C17-EXPEDITE-01, C17-ERP-EVIDENCE-01 and C17-HANDOVER-01 in learner-created `Learner_Work/C17/`. Preserve initial and revised states separately. Open [[Sources/Part_C_Learning_Library/03_R8/C17_Invoice_and_Receipt_Exceptions/90_Solutions/Worked_Solutions.md|solutions]] after your full attempt. C18 consumes the exception/reconciliation method for separate duplicate, return/credit and payment-master branches. Actual payments, sustained performance and learner gate results are not supplied.

## Exact continuation records and reusable tools

After your saved [[Sources/Part_C_Learning_Library/02_R7/C14_Implementation_Rehearsal/02_Practice.md|C14 rehearsal]], use [[Sources/01_Shared/Case_Master/90_Model_States/R7_Standardized_Implementation_v1.0.md|C-R7-MODEL-IMPL-01 v1.0]] as the supplied continuing-practice commitment/release state. Sections 2–6 contain the explicit new classroom review, funds/full-obligation authority, signing and exact PR/PO/line records; section 7 keeps later operational checks pending. No R6 in-principle record or unsigned draft is substituted for those decisions.

Use [[Sources/01_Shared/Case_Master/R8_Master_and_Contact_Records_v1.0.md|C-R8-MASTER-BASE-01 v1.0]] for exact supplier/item/unit/currency/trusted-contact starting versions and [[Sources/01_Shared/Case_Master/R8_Branch_and_Evidence_Guide_v1.0.md|C-R8-BRANCH-MAP-01 v1.0]] to keep alternative exercises separate. A new change never inherits the baseline master approval.

Existing Part A tools: [[Sources/Part_A_Learning_Library/07_templates/T05_receipt_acceptance_invoice.md|T05]], [[Sources/Part_A_Learning_Library/07_templates/T06_exception_decision_risk_change.md|T06]]. Reuse their blank field structure, then enter the new C supplier/contract/branch records; old framework content is not authority for these transactions.
