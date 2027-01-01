# C15 — Understand the process before the screen

Version 1.0 | R8 | All Northstar data, approvals and actions are SIMULATED

## Opening problem and objectives

A supplier name has been copied into a draft import with a different currency and a five-kit purchase unit. A colleague says the software will correct it and asks for one shared account that can order, accept, change the payee and pay. If the record is wrong, a fast system can repeat the error across many documents. Your job is to identify what each process stage needs, check the controlled records and keep evidence of who did what.

You will map both transaction chains; distinguish a reusable master record from a transaction; identify unit, identity, currency and access errors; explain an approval versus a system status; and create a truthful written ERP/process evidence record. ERP means **enterprise resource planning**: connected business records and workflows. It does not mean every organization uses the same configuration, approvals or accounting treatment.

## 1. The record chain and its decision gates

A need and purchase requisition (PR) request internal permission. The proper owner checks scope and the full obligation, funds and conflicts. A released purchase order (PO) communicates the authorized requirement under the controlling terms. Goods arrival is counted and inspected; technical acceptance follows the required tests. A service entry records claimed/performed work; an authorized owner accepts it only on the required evidence. Accounts payable (AP) checks the invoice against those records, registers discrepancies and prepares eligible evidence. Payment approval and Treasury execution follow their separate authority. The general relationship is illustrated by [R8-S02: SAP Learning, Outlining a General Procurement Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/outlining-a-general-procurement-process_dfbc33f8-72f1-4d30-a4cd-bd63d48d7a70); the named Northstar roles and holds are simulated P-01 policy.

The sequence is not proof that every item is complete. Put a decision gate beside the arrow: `approval exists for this scope/version?`, `all release conditions closed?`, `accepted evidence exists for the invoiced line?`, `same liability already registered?`, `verified payee unchanged?`. A failed gate leads to a documented hold and owner, rather than a fabricated next document. Receiving a supplier invoice does not prove delivery. A PO is not acceptance; a passed match is not a payment.

Goods NG-27 and services NS-27 have separate actual obligations and records. Do not borrow FA-G01/Cedar or FA-S01/ ClearPath approvals. Cobalt's invoice currency is EUR; Meadow's is USD. A USD reporting conversion is useful for analysis but does not change what the supplier invoices or which payment reference was verified.

## 2. Master records, transaction records and defaults

**Master data** describe reusable entities: legal supplier identity, purchase unit, item description, default currency or a controlled payment reference. A **transaction** records a particular request, order, receipt, entry, invoice or correction. A change to a master may affect later documents without safely correcting earlier ones; inspect the effective version and affected transactions. Never assume a default is correct just because the screen supplied it.

SAP's stock-material example draws on supplier/business-partner and material records ([R8-S03: SAP Learning, Creating a Purchase Order for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-order-for-stock-material_d01052af-3055-4481-92cb-200e70de19f4)). Its direct-consumption example can use an account assignment and may use a free-text item without a material master ([R8-S13: SAP Learning, Creating a Purchase Order for Consumable Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-order-for-consumable-material_ef18e834-009e-4b76-a138-8134b7f7bd53)). Those are vendor-specific process illustrations. Northstar computers are not declared stock, expense or capital assets here; Finance must validate the appropriate accounting treatment. In this written simulation ANNEX-IT-27 and ANNEX-FAC-27 identify cost purpose, not a universal chart of accounts.

Check legal entity and duplicate identity before creating a new vendor. A similar trading name may be an alias or a different entity; neither conclusion follows from spelling alone. The new supplier-specific identity pack gives an exact fictional legal identity and controlled contact source. Preserve the supplier ID, legal identity, evidence and review. A bank-change email is not a new authoritative supplier master.

## 3. Units, currencies and dates carry commercial meaning

One NG-27 complete kit is one EACH, including required license/accessories/adapter. `20 EACH × EUR 525/EACH = EUR 10,500 net delivered`. If an import treats quantity 20 as PACK5, it describes `20 × 5 = 100 kits`; it does not mean twenty kits at the same total. Detect the error by reconciling the purchase unit, conversion factor, quantity and price basis with the released contract/PO and controlled item record. Do not repair it by arbitrarily dividing the invoice amount.

One service MONTH is a complete monthly outcome under its calendar, not one visit or one hour. Twelve monthly amounts of USD 1,137.50 plus one USD 150 mobilization fee give USD 13,800 net over the authorized year. The 250 visits vary by month. A formula that multiplies the monthly fee by 250 instead of 12 is a unit error, even if every cell is numeric. Copying an old framework's pack or service unit silently changes the new order.

Keep case-event timestamps separate from study times. PO release by December 23 at 07:45 precedes the goods valid-order cutoff at 08:00 only if the explicit supplied records support it; a planned slot is not the actual release. Later arrival, testing, invoice and acceptance have their own event times. Never backdate a record to fit a sequence.

## 4. Access, authority and segregation

An access right permits an operation in a system; delegated business authority permits a decision within stated limits. They must agree. A person who can type a PO is not necessarily allowed to release it. A screen's approved label does not resolve missing funds or a conflicted approver. SAP's self-service illustration distinguishes a requisition from follow-on ordering and uses configured workflows ([R8-S08: SAP Learning, Creating a Purchase Requisition via Self-Service Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-requisition-via-self-service-process_f60912b7-a44b-4344-85d1-ccb9a8e73365)); no optional automatic approval is imported into Northstar.

Preserve the division: Dana orders after authorization; Nia receives/tests the goods under her appointment; Cora accepts services; Fran registers/matches invoices; Eli approves eligible payment; Grace executes; Hugo verifies master changes; Iris independently reviews/releases them. The same learner may act out these roles sequentially in a written exercise, but must retain each role's authority and supplied evidence. Calling it solo study does not make one real user entitled to all incompatible rights.

Weak control: “Fran can change bank data and approve payment while every one is away.” Improved: “Fran records the request and the affected hold. Hugo verifies through the established independent route; Iris reviews the exact change; Eli and Grace retain payment roles. If the required people are unavailable, the authorized owner must approve an explicit alternative arrangement or the hold remains.” The improvement identifies evidence and authority instead of inventing an emergency exception. No alternative delegation is supplied by this sentence.

## 5. Independent contact and an inspectable trail

Payment-detail changes can be used to redirect funds. Verify through independently established contact information, rather than a number or link supplied by the change message. This prevention principle is supported by [R8-S10: Federal Bureau of Investigation, Business Email Compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise). The company-specific maker/checker route is a simulation policy, not an FBI-mandated workflow or a legal conclusion that a particular request is fraud.

For Cobalt use C-CONTACT-G01; for Meadow use C-CONTACT-S01. CONTACT-CP01 belongs to ClearPath and cannot authenticate either. Store original request, old/new symbolic reference, source origin, verification actor/time/outcome, independent reviewer decision, effective version, affected transactions and Treasury status. “Called supplier” omits the independent route and result. A signature without underlying evidence is insufficient. Do not enter real account numbers or contact anyone.

## 6. Worked example: repair a draft, preserve the original

Teaching-only WEX-C15 shows a draft for four complete kits, quantity `4 PACK5`, unit price EUR 525. Quantity interpretation is `4 packs × 5 EACH/pack = 20 EACH`, while the intended four kits would be `4 EACH`. If price EUR 525 is per complete EACH, the current draft's implied goods amount is `20 × 525 = EUR 10,500`, not `4 × 525 = EUR 2,100`. The inconsistent fields must be held for correction; the analyst cannot guess which was intended merely from the attractive total. This is a separate illustration, not a second purchase or an amendment to the twenty-kit practice case.

Workflow: preserve draft v1; cite the intended requirement and controlled unit record; identify quantity/price-unit/currency fields; send a local correction request to Dana/master owner; prepare corrected v2 only on supplied source authority; have the proper reviewer check it; record which version may feed a PO. An analyst's recommendation to correct a draft is not Hugo/Iris's actual master release. Check the corrected quantity × unit × price independently and retain both versions.

## 6A. Worked isolated example: a documented temporary compensating control

**WEX-C15-CC is a hypothetical teaching branch only. It grants no E15/E18 or continuing-case authority.** Northstar normally separates custody from asset-register maintenance. Suppose its separate asset clerk is unavailable for two days, so Nia would both receive the goods and enter their asset records. That combination increases the risk that a missing or substituted unit is hidden in her own record.

In this isolated example, Jordan expressly approves CC-WEX-01 on January 5 at12:00, after Iris's independence/control review, for NG-27 receipt and asset entry only during January 6–8. The record names Nia's limited combined tasks and two new fictional unaffected review-only staff: Lee West checks the complete twenty-serial physical/configuration and NG-A01 test trail against released scope; Mara Stone independently reconciles the physical count, serial-to-asset register and source documents. Neither reviewer has a supplier interest or prepares Nia's entries. They must record actual findings, discrepancies, corrections and their dated review before Fran/AP relies on the combined record. A sample or a promise to check later is insufficient in this example.

The approved record states scope, reason, actors, independence, exact sources/evidence, prospective authorization, review timing, discrepancy hold, owner and expiry January 9 at17:00. Iris checks completion and closes or escalates the exception. A failed or missing independent review leaves AP reliance held; it does not generate a pass. Normal separation resumes at expiry; further use needs a new explicit decision.

This compensating control reduces a specified temporary custody/recording risk. It does **not** let Nia approve funds, change scope, alter supplier payment details, approve/execute payment, waive any serial test, use Ben or Priya beyond their roles, or backdate evidence. No extra paid service or real appointment is created. “Nia checks her own work” and “the system logs it” alone would not provide the independent check. Save the example within the existing concepts/worked time; E15 still has no approved substitute control and must remain held where evidence/authority is absent.

## 7. Workflow and common errors

| Input and owner | Action | Output and check |
|---|---|---|
| Released terms and PR/approval evidence; Dana | Map need-to-payment stages and each gate. | C15-PROCESS-01, both cases and exact record/version links. |
| Supplier/item master evidence; analyst/Hugo/Iris | Check identity, unit/conversion, currency, duplicate entity and effective version. | C15-MASTER-REVIEW-01; preserve draft and authorized correction route. |
| Role/appointment policy; control reviewer | Compare requested rights with allowed actions and incompatible duties. | C15-ACCESS-01; no self-granted emergency role. |
| Public vendor text or written equivalent; learner | Record exactly what was read, simulated, observed or operated. | C15-ERP-EVIDENCE-01; never claim an unperformed system action. |
| Change/exception message; affected owner | Record facts, interim hold, evidence/authority needed and closure condition. | C15-DEC-01 and next-use handover. |

Common errors: treating supplier name as unique identity; assuming all PO items require a material master; confusing MONTH and VISIT; changing invoice currency to the reporting currency; accepting software defaults as permission; copying a contact from a different supplier; and calling a written ledger a real SAP transaction. Detect them by tracing each field to the case/source version, role and event. Correct visibly without deleting the raw import.

## Recap, glossary and references

The process creates connected evidence; master data and access can preserve or corrupt that connection. Check the meaning of fields and the authority behind each state before using a system illustration. **Master:** controlled reusable data. **Transaction:** a particular business event record. **Default:** a proposed value to check. **Account assignment:** the specified consumption/cost purpose in the relevant system. **Audit trail:** attributed chronological evidence and versions. **Segregation:** separation of incompatible actions. **Written simulation:** original teaching records, with no actual system operation claimed.

Complete the staged practice. C16 uses your exact unit/currency and record map for the goods and service chains. References above are the actually inspected SAP and FBI primary content, accessed November 13, 2026; R8-S01 is the exact six-unit course overview. Policies, prices, dates, tokens and approvals are fictional case inputs.


## Short references

- R8-S02 — SAP Learning, [Outlining a General Procurement Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/outlining-a-general-procurement-process_dfbc33f8-72f1-4d30-a4cd-bd63d48d7a70). Accessed 2026-11-13.
- R8-S03 — SAP Learning, [Creating a Purchase Order for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-order-for-stock-material_d01052af-3055-4481-92cb-200e70de19f4). Accessed 2026-11-13.
- R8-S08 — SAP Learning, [Creating a Purchase Requisition via Self-Service Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-requisition-via-self-service-process_f60912b7-a44b-4344-85d1-ccb9a8e73365). Accessed 2026-11-13.
- R8-S10 — Federal Bureau of Investigation, [Business Email Compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise). Accessed 2026-11-13.
