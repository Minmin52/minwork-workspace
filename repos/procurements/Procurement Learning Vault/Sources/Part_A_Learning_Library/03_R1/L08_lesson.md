# L08 - Goods receipt, service acceptance and invoice review

Version 1.0 | R1: Lifecycle and controlled P2P | Prerequisite: L07 | Core time: 300 minutes.

All transactions, tests, approvals, prices and tax assumptions are **SIMULATED**. Open [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|policy/framework source records]], [[Sources/Part_A_Learning_Library/05_shared/acceptance_evidence.md|supplied acceptance evidence]] and [[Sources/Part_A_Learning_Library/07_templates/T05_receipt_acceptance_invoice.md|T05 forms]]. Use your PR/PO drafts. Keep [[Sources/Part_A_Learning_Library/03_R1/L08_solutions.md|solutions]] closed until feedback. The evidence extracts represent supplied observations; you did not personally inspect real goods or sign a real acceptance.

## Objectives and timing

You will distinguish physical arrival from accepted quantity, record rejected goods and replacements without double counting, assess service evidence by period, match an invoice to the authorized order and acceptance, and prepare a controlled Finance handover. These tasks support accurate receipts, appropriate payment holds and clear communication about what remains unresolved.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Receipt/acceptance, matching, monetary checks and payment clock |
| Analyze | 60 | Retrieval 15; opening 20; worked evidence review 25 |
| Produce/practice | 120 | Guided goods pack 45; independent service pack 55; exception 20 |
| Feedback | 30 | Compare models and inspect error causes |
| Revise/explain | 30 | Correct version and explain release limits |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

Calculate PO-G01's discounted each price, total goods, delivery, net, tax and gross. Name which source approves the commitment and which confirms funding. Check: USD 686/each, USD 13,720 goods, USD 180 delivery, USD 13,900 net, USD 1,390 assumed tax, USD 15,290 gross; AP-G01 and FUND-G01 are distinct. Which of these proves acceptable delivery? None: actual receipt/testing evidence is needed.

## Opening problem - 20 minutes

DN-G01 says 20 delivered. Ben's signed extract says 18 pass and two have cracked housings. The supplier bills all 20 and says, “The delivery note is proof; please mark the invoice cleared.” Identify which fact is a supplier claim, which is an independent observation and which action is within your role. The source pack requires a hold; you must not fabricate a receipt or silently alter the invoice.

Weak record: “Everything received.” Improved: “20 physically arrived;18 accepted C001-C018; two damaged/rejected C019-C020, segregated; T-G01/E-G01; Ben; November 16.” This makes both quantity and disposition visible. Quantity arrival does not establish condition, specification or performance.

## Receipt and acceptance answer different questions

**Receipt** records what arrived or what work was recorded. **Acceptance** records whether it meets the agreed requirement, according to an authorized check. A delivery note is the supplier's statement; compare it with the receiver's count and test. For simple goods the checks can be close together, but preserve the distinction when some units fail. Never fill missing evidence from the quantity on the PO.

The case's Ben checks serial identity, casing,16 GB RAM/512 GB storage, stated license/accessories and supplied test workflow for every unit. The test account opens the teaching page/spreadsheet, saves, connects a display and restarts. These are fictional IT tests, not a full real cybersecurity standard. Record only the supplied result and route actual technical/safety questions to the appropriate specialist.

SAP illustrates order-to-receipt-to-invoice comparison and quantity/price checks. Its postings and configuration are vendor specific, so we use the document reasoning without claiming a live system check occurred. [R1S04: SAP, Exploring the Procure-to-Pay Process](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc)

## Partial acceptance and replacement tracking

On November 16, C001-C018 pass:18 accepted. C019-C020 remain rejected. On November 20, replacements C021-C022 pass under T-G02/GR-G02. Cumulative accepted quantity is `18 + 2 =20`. Across the two physical-arrival events 22 distinct serials appeared, but only 20 were accepted. Counting DN-G01's20 and adding two replacements would overstate accepted completion. Likewise counting 18 tests as one batch sample would misread the supplied inclusive serial-range record: it represents 18 individually logged units.

E-G01 is a written damage observation, not actual photographs. Retain the rejection and original acceptance log even after replacements arrive. A replacement does not erase a supplier performance issue or create a second charge. No extra delivery fee is authorized. Record links so the later reviewer can distinguish replacement of rejected units from an additional purchase.

## Service acceptance needs observable work evidence

For a service, ask what was done, where, during which period, against what agreed scope, and who checked it. Attendance or a supplier's invoice alone may not prove the required output. A service entry records work performed; approval/acceptance is a separate status. SAP's service-entry example illustrates the distinction and links it to the PO; its automatic/manual release choices are configurations, not Northstar's policy. [R1S17: SAP, Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c)

CP-NOV records 21 scheduled weekday visits at the existing 500-square-meter site, all completed. The service price is one fixed monthly unit of USD 1,200 net, not USD 1,200 per visit. On November 30 at19:30, two restrooms fail the draft check; they are reworked by19:50 and Cora rechecks both pass at20:00. She signs SE-S01 at20:10, supported by E-S01/CP-NOV. Keep both initial failure and recheck. Do not claim the month passed first time or invent a credit. Final acceptance supports this month only.

Do not apply NS-27's new-annex next-working-day inspection/rework targets retroactively. Those are proposed requirements for a different site in R2. The existing framework's supplied same-visit resolution is the relevant evidence here. Distinguishing baselines prevents a correct-looking form from judging the wrong obligation.

## Match substance before passing an invoice to Finance

Three-way matching commonly compares PO, receipt/acceptance and invoice. It asks whether the billed supplier/items/quantity/price align with authorized and accepted work. It does not replace budget/funding, duplicate review, tax review or payee verification. A correct arithmetic total can still bill unaccepted or unauthorized scope. [R1S04: SAP three-step verification](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc)

| Role and step | Inputs/actions | Output/check |
|---|---|---|
| Ben/Cora, record | PO plus actual observations -> count/test or service check | Dated evidence with failures/disposition and authorized acceptance |
| Fran, register | Original invoice -> capture supplier, number, dates, site/period | Traceable invoice record, not automatic eligibility |
| Fran, match | Order/approval/acceptance -> compare identity, units, quantities, price, charges, tax | Eligible or held status with reason; original invoice retained |
| Dana/service owner | Resolve scope/performance issues with evidence | Corrected invoice or documented authorized resolution |
| Iris, review | Hold plus new evidence -> independently confirm closure | Dated release/rejection; unresolved items remain held |
| Finance/Treasury | Eligible pack and verified payee -> approval/execution | Separate statuses; no invented payment |

Northstar allows no known quantity/price mismatch to pass automatically in these exercises. Real tolerances are company/system specific; do not generalize this policy into a law. If a supplier invoice is wrong, retain it and request correction or documented resolution through the owner. Do not edit its amount so that it merely appears to match.

## Worked review - 25-minute analysis

INV-G01 bills 20 at USD 686 discounted each plus USD 180 delivery. Arithmetic matches the PO, but on November 17 only 18 are accepted. The full invoice is held under EX-G01. On November 20 GR-G02 supplies the two accepted replacements and Iris's documented re-review releases the receipt mismatch at unchanged price. This is the supplied resolution; it is not permission to fabricate an earlier receipt or partial payment.

For a manual diagnostic only, the two unaccepted goods have net value `2 x686=USD 1,372`; assumed tax equivalent `1,372 x10%=137.20`; gross difference `1,509.20`. This helps explain materiality. It does not authorize paying a reduced invoice: the case holds the original in full pending resolution.

PC-01 explicitly starts the goods 30-calendar-day payment clock on November 20 when the invoice becomes valid/undisputed: planned due December 20, next day counted as day 1. INV-S01 is valid/undisputed December 1, planned due December 31. A bank-verification hold does not restart the clock; AP flags due-date risk to Finance while preserving controls. These are simulated contract assumptions, not legal payment rules. During analysis, draw separate status/date columns for invoice receipt, validity, hold, release, planned due, approval and execution.

## Guided practice - 45 minutes

**Situation/role:** You assist Fran with the computer invoice review. **Inputs:** PO-G01, DN-G01, GR-G01/T-G01/E-G01, INV-G01, then GR-G02/T-G02/EX-G01 and T05. **Output:** two dated receipt summaries and a November 17/November 20 review showing each check, status and owner. **Constraints:** no fake photos/signatures, no extra delivery charge, no replacement double count.

First 15 minutes complete the November 16 record using prompts: arrived/accepted/rejected/evidence. Next 15 reconcile quantities and money without prompts. Last 15 complete the dated invoice review and closure trail using the later sources. Success means another reviewer can see why a numerically correct invoice was initially held and exactly what changed to permit handover.

## Independent workplace practice - 55 minutes

**Situation:** Fran needs the November cleaning pack reviewed. **Role:** assistant compiling evidence, not approving payment. **Inputs:** FA-S01, PR/AP/FUND/PO-S01, CP-NOV/E-S01/SE-S01, INV-S01, BANK-01 and T05. **Outputs:** service acceptance form, invoice review, monetary/date check and 150-word finance handover as of December 2.

Use 20 minutes on acceptance,20 on invoice/date review and 15 on handover. **Constraints:** one month accepted; retain initial failed restroom check; no R2 inspection clock; bank change unresolved as of December 2; no future-month evidence or payment imagined. **Success:** net 1,200/tax 120/gross 1,320 USD, December 31 planned due, matching evidence plus payee hold clearly separated. State what Hugo/Iris must verify before affected payment proceeds.

## Exception/change - 20 minutes

**Fresh standalone variant L08-X:** Instead of the normal invoice, a first November service bill CP-X01 includes the agreed USD 1,200 plus USD 60 “extra deep-clean” and 10%tax on the USD 1,260 subtotal. No extra scope approval, price agreement or acceptance is supplied. It does not replace the continuing case facts outside this activity. Identify the difference, calculate claimed gross versus baseline, log a hold and write a clarification request. Do not silently delete the fee, invent a credit, or assume Cora can approve extra spending because she accepted ordinary cleaning.

## Mistakes, submission and feedback

Common mistakes: counting arrival as acceptance; deleting the failed inspection; billing 21 monthly units because 21 visits occurred; paying a correctly totaled but unsupported extra; treating due date as automatic release; applying the annex's proposed targets to the existing site. Detect each by tracing unit, period, source version and status.

Submit goods receipt/review versions, service acceptance/review, handover and L08-X log/request. Internal 20-point scoring: acceptance evidence 4; quantities/money/dates 4; matching/holds 4; authority/Finance handover 4; clear traceability 4. Target 16/20 with no unresolved fabricated acceptance, decision-changing calculation error or unauthorized payment. Use 30 minutes feedback with solutions and T10; then 30 minutes revision/oral explanation: “Why did a correct invoice total fail eligibility?” If you confuse accepted quantity or service period, complete remediation before L09.

## Recap, glossary and next connection

Receipt and acceptance establish what actually meets the order; invoice review establishes whether a particular bill is supported. **GR:** goods receipt record. **SE:** service entry/acceptance. **Three-way match:** order/accepted work/invoice comparison. **Hold:** recorded stop pending resolution. **Valid/undisputed:** contract-specific eligibility status. **Rework:** correction of failed work. **Cumulative accepted:** accepted quantity across linked events. L09 adds ethical judgment and supplier payment-detail verification to the controlled process.

## References and evidence check

Research read before drafting, accessed October 25, 2026: R1S04 SAP, [Exploring the Procure-to-Pay Process](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc); R1S17 SAP, [Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c). Dates/limits: [[Sources/Part_A_Learning_Library/09_quality/research_r1.md|R1 register]]. Vendor process illustrations do not set Northstar policy; tests, targets, tax and clock are explicitly simulated.
