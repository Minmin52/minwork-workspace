# C18 — Duplicates, excess returns, credits and bank changes

Version 1.0 | R8, week 29 | 300 core minutes | All records and actions are SIMULATED

Use C17's exception method, C16's line trace and the supplier-specific C15 master/contact packet. Each C18 branch is an alternative view of the same requirement. Do not add its orders, receipts or liabilities to another branch. This lesson supplies fully worked examples, independent variants and a separate payment-master case.

| Activity | Minutes |
|---|---:|
| SAP unit 6 or written equivalent C18-E | 65 |
| Concepts, including five-minute retrieval | 35 |
| Worked examples | 35 |
| Guided C18-G | 25 |
| Independent C18-I | 60 |
| Changed control case C18-D | 20 |
| Oral C18-O | 15 |
| Feedback, revision and recap C18-F | 45 |
| Total | 300 |

Read [the lesson](01_Learner.md) and [practice](02_Practice.md). Begin with the [initial evidence pack](03_Inputs/C18_Initial_Evidence_v1.0.md) and raw [invoice documents](03_Inputs/C18_Invoice_Documents_v1.0.csv). Open the [later return, credit and verification records](03_Inputs/C18_Later_Evidence_v1.0.md) only after saving initial decisions. Use the [blank reconciliation/master annex](04_Templates/C18_Reconciliation_and_Master_Annex_Blank.md) with A T05/T06 blank fields. Save your full attempt before [solutions](90_Solutions/Worked_Solutions.md).

Outputs: C18-RET-01, C18-DUP-01, C18-BANK-01, C18-RECON-01, C18-FINANCE-01, C18-ERP-EVIDENCE-01 and C18-HANDOVER-01 under learner-created `Learner_Work/C18/`. C19 assesses the taught controls on fresh inputs, rather than reusing these answers. C20/C-to-D handover distinguishes the chosen baseline from alternative exception branches. No real bank details, messages, payments, ERP operation or learner pass are involved.

## Exact continuation records and reusable tools

After your saved [C14 rehearsal](../../02_R7/C14_Implementation_Rehearsal/02_Practice.md), use [C-R7-MODEL-IMPL-01 v1.0](../../../01_Shared/Case_Master/90_Model_States/R7_Standardized_Implementation_v1.0.md) as the supplied continuing-practice commitment/release state. Sections 2–6 contain the explicit new classroom review, funds/full-obligation authority, signing and exact PR/PO/line records; section 7 keeps later operational checks pending. No R6 in-principle record or unsigned draft is substituted for those decisions.

Use [C-R8-MASTER-BASE-01 v1.0](../../../01_Shared/Case_Master/R8_Master_and_Contact_Records_v1.0.md) for exact supplier/item/unit/currency/trusted-contact starting versions and [C-R8-BRANCH-MAP-01 v1.0](../../../01_Shared/Case_Master/R8_Branch_and_Evidence_Guide_v1.0.md) to keep alternative exercises separate. A new change never inherits the baseline master approval.

Existing Part A tools: [T05](../../../Part_A_Learning_Library/07_templates/T05_receipt_acceptance_invoice.md), [T06](../../../Part_A_Learning_Library/07_templates/T06_exception_decision_risk_change.md). Reuse their blank field structure, then enter the new C supplier/contract/branch records; old framework content is not authority for these transactions.
