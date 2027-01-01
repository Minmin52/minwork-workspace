# L10 - Duplicate invoices and the controlled transaction pack

Version 1.0 | R1: Lifecycle and controlled P2P | Prerequisite: L09 | Core time: 300 minutes.

All documents, queue rows, payment references and outcomes are **SIMULATED**. Use [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|the shared framework/source pack]], [[Sources/Part_A_Learning_Library/05_shared/acceptance_evidence.md|acceptance evidence]], [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|case roles]] and [[Sources/Part_A_Learning_Library/07_templates/template_library.md|T05/T06 tools]]. Keep [[Sources/Part_A_Learning_Library/03_R1/L10_solutions.md|solutions]] closed until feedback. No payment or live ERP action is authorized.

## Objectives and timing

You will screen for duplicate submissions without deleting valid invoices, investigate using original evidence and payment status, document holds/escalation/closure, and assemble a traceable goods/service transaction pack. You will explain commercial decisions and authority limits under a changed case. These tasks support avoiding duplicate payment and handing over an inspectable file rather than an unsupported “all clear.”

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain |60|Duplicates, evidence hierarchy, status and pack design|
| Analyze |60|Retrieval 15; opening 20; worked review reasoning 25|
| Produce/practice |120|Guided queue review 45; independent integrated pack 55; change 20|
| Feedback |30|Score against model documents and reconcile gaps|
| Revise/explain |30|Versioned repair and oral/transcript defense|
| Total |**300**|Five hours; includes R1 changed-case check|

## Retrieval - 15 minutes

Without prior solutions, explain the difference between a transaction row, an invoice, a duplicate copy and a payment. Why may two valid monthly bills have the same amount? Name the evidence that resolved the goods receipt hold and the owner who reviewed it. Check: GR-G02/T-G02 plus earlier receipts, reviewed by Iris; a repeated amount is a signal to examine period/reference, not proof of duplication. State one reason a spreadsheet flag cannot authorize deletion or payment.

## Opening problem - 20 minutes

INV-G01-COPY resubmits CD-1107 with “overdue, pay today.” A colleague registers it as a new bill because it arrived by email after the original. Another deletes every invoice with the same amount, which would erase valid recurring service bills. Explain why both shortcuts fail. A document's arrival channel does not create another liability; a common amount does not make two distinct periods the same liability.

Weak rule: “The system will catch duplicates.” Improved rule: “Screen several identity/value fields, compare original documents and actual work/period, review payment history, hold candidates, and record an authorized outcome while retaining evidence.” SAP documents that duplicate checks depend on configuration; changed references can evade a chosen check and warning/error behavior differs. A public cloud support article also describes supplier-level activation and message settings. These are vendor examples, not a promise about any live system. [R1S15: SAP, Checking for Duplicate Invoices](https://learning.sap.com/courses/invoice-verification-in-sap-s-4hana/adjusting-further-customizing-settings-in-invoice-verification) [R1S16: SAP KBA 3395075](https://userapps.support.sap.com/sap/support/knowledge/en/3395075)

## A flag begins investigation

A useful screening combination is supplier identity plus invoice reference, supplemented by currency, gross/net amount, invoice date, PO, service period and receipt evidence. Exact identifiers help, but typing, spacing, punctuation, duplicate supplier records and changed dates can defeat exact comparison. Broader amount/date screens also produce false positives. Define the screening rule and manually investigate the result instead of pretending it proves a business fact.

Keep original text. A separate search copy can trim spaces, standardize case or remove a hyphen to find `CP-1201` and `cp1201`; this is a candidate rule, not permission to merge every similar reference. Compare issuer, underlying order/work, period, amount and supplied confirmation. Different invoices can share a net amount; a changed currency can be a serious inconsistency rather than a safe new invoice. No algorithm substitutes for missing authority or acceptance.

An exception log records candidate pair, reason, immediate hold, owner, investigation evidence, payment status, decision and closure source. **Confirmed duplicate copy** means no additional payable is created, while both original and copy remain linked. **Distinct bill** still needs its own authority, acceptance and invoice checks. **Unresolved** remains held. If already paid, prevent another payment and escalate to Finance for reconciliation/recovery decisions; do not invent a supplier refund or erase the original to unlock a new payment.

## Supplied screening queue and source cards

This is an original six-row training screen, not a complete AP ledger. REG01-03 restate the continuing-case invoices; REG04-06 add explicit practice records. Dates below are invoice dates, not necessarily received/payment dates. Payment execution evidence is not supplied except in the later standalone change card. Do not infer every bill is unpaid or overdue.

| Row | Supplier | Reference as shown | Invoice date | PO / period | Currency | Net | Tax | Gross |
|---|---|---|---|---|---|---:|---:|---:|
| REG01 | Cedar Devices | CD-1107 | November 17, 2026 | PO-G01 /20 C16 | USD |13,900|1,390|15,290|
| REG02 | Cedar Devices | `CD-1107 ` | November 17, 2026 | PO-G01 /20 C16 | USD |13,900|1,390|15,290|
| REG03 | ClearPath Cleaning | CP-1201 | December 1, 2026 | PO-S01 /November 2026 | USD |1,200|120|1,320|
| REG04 | ClearPath Cleaning | `cp1201` | December 1, 2026 | PO-S01 /November 2026 | USD |1,200|120|1,320|
| REG05 | ClearPath Cleaning | CP-0102 | January 2, 2027 | PO-S01 /December 2026 | USD |1,200|120|1,320|
| REG06 | Cedar Devices | CD-1107 | November 17, 2026 | PO-G01 /20 C16 | EUR |13,900|1,390|15,290|

- **SC-L10A:** REG02 is INV-G01-COPY received November 21; shared records confirm it resubmits the original CD-1107 liability. Original is REG01; preserve both.
- **SC-L10B:** ClearPath's supplied simulation confirmation identifies REG04 as a resend of REG03 for the same November work, with reference punctuation/case changed. No additional charge or period exists.
- **SC-L10C:** REG05 is explicitly a separate December bill, not a November copy. No December performance/acceptance evidence is supplied. Do not fabricate it or pay merely because the annual PO exists.
- **SC-L10D:** No source confirms why REG06 shows EUR instead of the USD order/original. Treat it as a possible duplicate or erroneous currency record requiring Fran/Iris and supplier clarification through Dana; do not convert it using R0's unrelated rate or treat it as an additional approved payable.

## Worked investigation and workflow - 25-minute analysis

REG01/REG02 share supplier/reference/PO/amount and underlying goods; the trailing space is immaterial to the supplied source confirmation. Record REG02 as duplicate submission linked to REG01, not a new invoice. REG03/REG05 share USD 1,320 but different periods/references; SC-L10C identifies distinct work, while its acceptance remains missing. One case is a duplicate-handling decision; the other is an eligibility hold. They need different explanations.

| Role/step | Inputs/actions | Outputs/checks |
|---|---|---|
| Fran/assistant, preserve | Queue and originals -> retain raw references/row IDs | No destructive deduplication |
| Fran, screen | Identity/reference/currency/value/period -> flag candidates | Screening reason and related rows |
| Fran/Dana/Iris, investigate | Originals, source cards, PO, acceptance, payment history | Confirmed copy, distinct bill or unresolved issue |
| Fran, protect | Candidate/unsupported bill -> hold affected new payment | Existing original not erased or silently changed |
| Iris, review | Evidence and proposed outcome -> authorize exception disposition | Dated result/closure or next owner/date |
| Finance/Treasury, reconcile | Eligible unique liability + verified payee + approval | Controlled payment status, not inferred transfer |

For the analysis block, create a draft three-status decision table for REG02, REG05 and REG06, naming evidence that would change each status. Explain why even an authentic distinct December invoice does not prove accepted December service. Use the final five minutes to list the minimum documents needed for a goods and service pack.

## Assemble a transaction pack someone can audit

An index should identify record ID, date/version, purpose, related IDs, status, owner and evidence location. The pack includes clear need/PR, agreement, approval, separate funding, PO/revisions, actual receipt/service acceptance, invoice review, exception decisions, verification and Finance handover/status. “Approved” must say what was approved: budget, order release, acceptance, exception or payment. GAO describes documentation and separation as supports for effective control; exact file structures and Northstar's controls are simulated design. [R1S06: GAO, 2025 Green Book](https://www.gao.gov/assets/gao-25-107721.pdf)

For goods, retain GR-G01's rejection even after GR-G02 completes 20 accepted. For services, include only November's CP-NOV/E-S01/SE-S01, not imagined future-month acceptance. At this lesson you may use E5: on December 3 Hugo's established CONTACT-CP01 denies BANK-01; Iris rejects the change, preserves evidence and reports suspected impersonation internally; Treasury confirms no affected payment was sent. That closes the false change request, not every invoice/payment check. Verified unchanged master data and separate eligible-payment approval are still required. Record E5's date honestly; do not backdate it into a December 2 report.

## Guided practice - 45 minutes

**Situation/role:** You assist Fran in screening the six rows. **Inputs:** queue, SC-L10A-D, source pack and T06. **Outputs:** original-preserving screening table and two duplicate exception records. **Constraints:** no automatic deletion, currency conversion of unresolved records or assumption of payment status.

First 15 minutes review REG01/02 using the worked logic. Next 15 review REG03/04 with only the source card, then independently classify REG05/06 in the final 15. Success means every disposition has source/reason/owner; confirmed copies create no new liability; valid distinct bills and unknowns remain separate; payment history is a required check rather than guessed data. Send no supplier message; draft any needed question for Dana.

## Independent workplace practice - 55 minutes

**Situation:** Dana asks for a complete existing-site goods/service handover. **Role:** assistant preparing a reviewable pack. **Inputs:** both framework transactions, supplied acceptance extracts, E1-E5/PC-01, templates and queue decisions. **Outputs:** two pack manifests; goods/service invoice review summaries; a combined exception/decision log; and a150-word Finance handover explaining amounts, due dates, verified status and limits.

Use 20 minutes indexing,20 matching/exception review and 15 handover/self-check. **Constraints:** do not add actual payment approval/execution where absent; no photos, signatures or future acceptance invented; keep R0 dataset and R2 annex separate. **Success:** each invoice traces backward; AP/FUND/acceptance/payment statuses differ; one goods liability and one accepted November service liability are visible without counting copies; REG05/06 remain appropriately held. Assign every open item an owner, requested evidence and review trigger.

## Changed case/module-end check - 20 minutes

**Fresh standalone variant L10-X:** Treasury supplies a simulated record `SIM-PAY-G01 | December 20, 2026 | original CD-1107 | USD 15,290 executed after normal approval`. A copy arrives December 21. A colleague says to delete the original and pay the copy because it has a new received date. This evidence exists only in this variant, not the continuing pack. Record the response, reconciliation and escalation. Explain what changes when payment is confirmed, and why a supplier statement or later receipt date cannot create a second liability. Include a60-90-second oral explanation or transcript within this 20-minute task.

## Common errors, submission and feedback

Common errors are trusting an exact-match flag alone, merging same-amount monthly bills, deleting original evidence, assuming a new currency means a new approved invoice, accepting future work from an annual PO, or equating exception closure with payment execution. Detect each by tracing underlying work, sources, status and authority.

Submit queue dispositions, duplicate logs, two manifests/review summaries, combined log, Finance handover and L10-X oral/transcript response. Internal 20-point criteria: duplicate reasoning 4; complete traceability 4; amounts/dates/data status 4; risk/ethics/authority 4; usable explanation 4. Target 16/20 with no unresolved false evidence, concealed conflict, decision-changing error or unauthorized action. This checkpoint does not establish G1 success.

Use 30 minutes feedback with solutions and T10. Use 30 minutes revision to correct v0.2 and give a three-minute defense: follow one invoice backward, explain one changed assumption, name two stop conditions and state your authority limit. If a critical gap remains, redo the targeted remediation before R2; further time may be needed outside the planned 80 hours.

## Recap, glossary and next connection

Duplicates are about the same underlying obligation, not merely identical cells. **Candidate:** possible match needing review. **False positive:** flagged records that are distinct. **False negative:** a duplicate the screen misses. **Disposition:** documented handling outcome. **Liability:** obligation under review, not every copy received. **Manifest:** indexed evidence list. **Reconciliation:** explaining differences across records/statuses. L11 begins a new requirements cycle: use what you learned about evidence to ask clear questions before a purchase starts.

## References and evidence check

Read before drafting; accessed October 25, 2026: R1S15 SAP [duplicate-check settings](https://learning.sap.com/courses/invoice-verification-in-sap-s-4hana/adjusting-further-customizing-settings-in-invoice-verification); R1S16 SAP [public KBA 3395075](https://userapps.support.sap.com/sap/support/knowledge/en/3395075); R1S06 GAO [2025 Green Book](https://www.gao.gov/assets/gao-25-107721.pdf). Version/limits: [[Sources/Part_A_Learning_Library/09_quality/research_r1.md|R1 register]]. Vendor configuration is not a universal guarantee; source cards, queue, controls and learning criteria are original simulation designs.
