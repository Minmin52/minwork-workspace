# C18 — Preserve the evidence and count each liability once

Version 1.0 | R8 | Original Northstar written simulations, not actual transactions

## Opening problem, retrieval and objectives

A second invoice arrives with different capitalization and spaces. Two extra computers arrive without an order. A supplier-looking message asks for a new payment reference and tells you to use its new callback route. Each may look administrative, but an incorrect response can create a second payable, accept unauthorized goods or divert a payment. In the first five minutes retrieve C17's detection, hold, correction and closure sequence.

You will investigate duplicate candidates without deleting originals; distinguish required accepted quantity from unrequested excess and replacements; apply a credit with the correct sign once; verify a payment-detail change through an independently established route; preserve maker/checker and payment roles; and hand Finance an inspectable balance and remaining conditions.

## 1. A document is not automatically another liability

Register the raw invoice number exactly before preparing a separate normalized search key. Comparing case, spaces or punctuation can find candidates, but it does not establish a duplicate by itself. Cross-check supplier/legal identity, currency, gross amount, PO/line, service period, original/copy/cancellation/replacement references, credits and payment history. Different numbers can describe the same liability; similar numbers can describe different legitimate invoices. Investigate, attribute the conclusion and preserve the evidence.

For a confirmed copy of an existing invoice, retain a document row linked to the original liability and prevent a second payable. Do not delete the copy or assume the original has not already been paid. A canceled original and a valid replacement need an explicit cancellation/replacement trail; do not add both as active liabilities or exclude a real replacement merely because its amount matches. Northstar's duplicate controls are simulated company practice. The underlying factual/price/arithmetic invoice checks are illustrated by [R8-S05: SAP Learning, Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a); no universal automatic duplicate algorithm or tolerance is adopted.

Weak entry: “Looks the same; deleted.” Improved: “Document R2 is a confirmed resubmission of invoice R1 for the same supplier, PO, period, currency and amount; supplier confirmation and AP/payment search are linked. Preserve R2 as a copy of liability R1 and block a second payable. The original still needs its own eligibility and payment controls.” The second record explains both the decision and its limits.

## 2. Required goods, rejected goods and unrequested excess

Twenty required kits can produce more than twenty physical arrivals when a failed unit is replaced or excess units are shipped. Count unique acceptance events and dispositions. A replacement for a rejected unit completes the original need; it is not another approved purchase. An unrequested excess unit is segregated and not used or accepted as authorized scope. Confirm ownership/disposition, safe storage and supplier return instructions through the proper owner; do not treat possession as purchase approval or invent a universal legal rule about unsolicited goods.

Retain serials, arrival, condition, accepted/rejected/excess classification, return authorization, transport/custody and supplier receipt. For a return that changes a recorded receipt or financial balance, preserve the controlled reversal/correction instead of erasing the original event. Nia controls technical/custody evidence; Dana coordinates the commercial correction; Finance and the proper reviewer check liability and credits. Buyer erasure/data-custody restrictions still apply to used hardware; no remote handling or production credentials are authorized by a return.

## 3. Reconcile invoice and credit with explicit signs

For this learning ledger a supplier invoice is a positive liability and a supplier credit reducing that liability is negative. State this convention, original invoice reference, currency and tax basis. `Remaining gross liability = original invoice gross + applicable signed credit gross − actual authorized payments already made`. No payment is supplied in the examples, so that last term is zero. Do not subtract a negative credit a second time, add it as a new charge, or also add an uncanceled replacement invoice.

A supplier promise to issue a credit is not an issued credit. Match the actual credit to the original supplier, invoice/line, reason, quantity, net, tax and gross. Check that the same credit has not already been applied. A physical return does not prove the supplier has issued a financial correction; a credit does not prove the goods were returned. Each has its own evidence and closure conditions. Refer uncertain tax treatment to Finance; the 10% fully recoverable rate here is a fictional teaching convention.

## 4. Worked return/credit WRET — two unrequested kits

In **C18-WRET**, the authorized order remains twenty EACH at EUR 525 net all-in. Twenty-two arrive; Nia accepts only the twenty required complete conforming units and segregates excess WRET-G021/G022 unused. Invoice WRET-INV bills 22: `22×525=EUR11,550 net`; teaching tax EUR 1,155; gross **EUR 12,705**. The currency is EUR; the coincident earlier USD reporting figure does not change it.

Dana's supplied WRET-RETURN-AUTH, January 9, records supplier agreement to take the two excess kits back at no buyer charge. WRET-CUSTODY, January 10, records the actual pickup/serials; WRET-SUP-REC, January 11, confirms receipt. The actual supplier credit CN-WRET references the invoice/line: `−2×EUR525=−EUR1,050 net`; tax−EUR 105; gross **−EUR 1,155**. Check `12,705+(−1,155)=EUR11,550 gross`, the same liability as twenty required kits. Accepted quantity stays 20; returned unrequested excess is 2, not two accepted units removed from the need.

Fran holds the affected invoice pending actual quantity/return/credit reconciliation; Iris's WRET-REV records review of the source-linked correction. Normal invoice eligibility, date-basis confirmation, eligible payment approval and execution remain separate. No payment is claimed. Closure of the excess/credit issue requires the actual custody/receipt/credit and reviewer decision, not merely a proposed return or a spreadsheet difference. No legal conclusion about unsolicited goods is supplied.

## 5. Worked duplicate WDUP — same monthly liability, two documents

In **C18-WDUP**, original invoice MFS-C18-001, received March 1, bills February's accepted first monthly outcome and one-off fee: USD 1,287.50 net, USD 128.75 tax, **USD 1,416.25 gross**. A March 2 document shows `mfs c18 001`, same supplier/PO/period/currency/amount. The normalized candidate key agrees, but Fran still checks exact underlying identity, service acceptance, existing registration, cancellation/credit and payment history.

The supplied March 3 supplier statement WDUP-CONF confirms a resubmission of the same invoice, with no additional service, replacement or cancellation. AP search WDUP-SEARCH records the original liability once and no payment. Retain both document rows, link the second as a confirmed copy and prevent another payable. Liability remains **USD 1,416.25**, not USD 2,832.50. Iris's WDUP-REV records the duplicate treatment; the original invoice still follows its own eligibility/master/payment route. Neither deletion nor a second credit is needed merely to cancel an unposted copy.

## 6. A bank-change request requires its own independent evidence

Treat supplier payment details as controlled master data. A correct invoice and accepted service do not verify a changed payee. Preserve the request and compare it with the currently approved symbolic reference. Use the trusted contact route held before the request, not a new number, link or callback token supplied by the message. The FBI and IC3 independently support secondary-channel verification of such changes: [R8-S10: Federal Bureau of Investigation, Business Email Compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise) and [R8-S11: FBI Internet Crime Complaint Center, Business Email Compromise (BEC)](https://www.ic3.gov/CrimeInfo/BEC). This is prevention guidance, not a finding that every change is fraud or a prescription for Northstar's exact roles.

For Cobalt use C-CONTACT-G01/CB-TRUSTED-CHANNEL-01; for Meadow use C-CONTACT-S01/MF-TRUSTED-CHANNEL-01. CONTACT-CP01 is ClearPath's old framework record and cannot authenticate either. Hugo records identity/authority and the actual verification outcome; Iris independently reviews/releases the exact master version. Fran/AP cannot change it to clear an invoice; Grace/Treasury cannot approve her own payee change or skip eligible payment approval.

A legitimate change can be accepted after adequate evidence and authority. A denied or unverifiable change stays rejected or pending as the facts support. Preserve effective time/version and affected transaction holds; ensure a verified new version does not retroactively rewrite an already executed payment. Where staffing separation is impractical, request an expressly authorized alternative control before use. Urgency or a colleague's absence does not create that delegation.

## 7. Separate worked bank case WBANK

In **C18-WBANK**, a January 8 10:00 message claims Cobalt wants PAYREF-G-B immediately and supplies CB-EMAIL-NEW as callback. The last released master is C-MASTER-G01 v1/PAYREF-G-A. Fran preserves the request and flags the affected payment/master hold; no actual account data is provided.

**WBANK-VERIFY**, Hugo January 8 11:00, uses the pre-existing C-CONTACT-G01 route, not CB-EMAIL-NEW. The supplied fictional Ari Bell role denies authorizing the request. Hugo records that outcome and the original request. **WBANK-REVIEW**, Iris 11:15, rejects the proposed change, retains v1 and refers suspected impersonation to the internal incident owner under SIM-INCIDENT-C18-G01. **WBANK-TREASURY**, Grace 11:30, confirms no affected payment was executed. These are explicit new simulation records, not calls or messages made by the learner.

Closure is supported for rejecting this requested master change: independent origin/outcome, separate review, unchanged effective master and Treasury protection are documented. The bank-change issue does not create or approve an invoice payment; normal matching, eligible payment approval and execution remain separate. Do not declare a statutory offense or actual fraud proved. No real supplier, bank or authority is contacted.

## 8. Vendor service illustration and evidence limits

SAP's lean-service order example distinguishes planned service descriptions/account assignment from separately configured unplanned limits ([R8-S06: SAP Learning, Creating a Purchase Order for Lean Services](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-order-for-lean-services_aa2710a8-8a5a-4945-8ebe-f3c00fc0ee1b)). Its service-entry example distinguishes saving entry from approval, with workflow depending on configuration ([R8-S07: SAP Learning, Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c)). Northstar has no automatically authorized unplanned allowance, no automatic service acceptance and no automatic permission to omit invoice controls. A paper ledger can teach these relationships accurately when labeled written simulation.

The C18 learning route uses the exact course's nominal 65-minute service unit once. Its public text was read; a demo link does not prove a demo was watched, and a course exercise does not prove a training environment was used. Record what actually happened and use the provided original written equivalent when access is unavailable. No fabricated screens, transaction confirmations or certification are needed.

## Workflow, mistakes, recap and glossary

| Source and owner | Action | Inspectable output |
|---|---|---|
| Raw invoice documents; Fran | Register exact identities and investigate duplicate candidates. | One liability per established obligation, preserved copy/replacement history. |
| Order/arrival/serial evidence; Nia/Dana | Segregate excess or failed items; obtain actual disposition and custody evidence. | C18-RET-01 with required accepted quantity still clear. |
| Actual invoice/credit; Fran/Finance | Apply signed net/tax/gross once and reconcile balance. | C18-RECON-01 plus independent arithmetic. |
| Payment-change request/trusted origin; Hugo/Iris | Verify independently, record outcome and release/reject exact version. | C18-BANK-01; affected Treasury protection and normal payment gates. |
| Combined evidence; analyst | Index issue closure and remaining actions without mixing branches. | C18-FINANCE-01 and fresh-assessment readiness handover. |

Common mistakes are normalizing away the raw invoice number; assuming a similar number proves a duplicate; deleting a copy; accepting excess as approved need; subtracting a credit twice; using the message's new callback; copying ClearPath's contact; or treating a verified payee as payment approval. Detect them by tracing original identity, unit, sign, source origin, role and effective version. Correct the working record visibly and preserve the raw evidence.

**Duplicate candidate:** a document needing investigation for a possible existing liability. **Credit:** signed reduction to the referenced liability. **Excess:** physical goods beyond authorized need, not automatically accepted scope. **Trusted channel:** independently established contact origin preceding the change request. **Maker/checker:** preparation/verification and independent review roles under actual authority. **Effective version:** the approved record applicable from the stated time. Recap: preserve both the commercial balance and the evidence behind each control. C19's fresh tasks use the same skills on different documents and amounts; these worked answers are not its solution. Sources above were read November 13, 2026; all exact commercial facts/approvals remain simulations.

## Optional functional transaction workbook

Use the [[Sources/01_Shared/Templates/R8_Transaction_Learner.xlsx|R8 learner workbook]] within the existing guided/independent allocation if useful; the complete written route remains available. `Transaction review`!B9:J13 holds typed numeric/currency inputs for C17-I1/I2/I3 and C18-IRET/IDUP; K9:O13 calculates invoice/expected/post-credit gross, residual and initial invoice-versus-accepted gap. B20:K20 holds duplicate evidence inputs; L20:N20 compares document total, declared unique liability and candidate extra exposure. L23:M23 normalizes separate search keys and O23 warns of a collision only; it never confirms a duplicate. B30:I31 records human bank-control evidence, with no automatic payment formula. B42:D46 records actual later Finance date basis; E42:E46 adds30calendar days, while F42:H46 preserves evidence/remaining controls. `Frozen sources` keeps the supplied baseline/raw initial references separate.

Blank typed learner inputs are intentional. Initial quantity gaps remain distinct from later correction evidence. No formula verifies an account, supplies missing acceptance, releases a hold or approves/executes payment. Use only the stage actually opened; matching [[Sources/Part_C_Learning_Library/03_R8/C18_Duplicates_Credits_and_Bank_Changes/90_Solutions/R8_Transaction_Model.xlsx|model workbook]] belongs to saved-attempt feedback.


## Short references

- R8-S05 — SAP Learning, [Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a). Accessed 2026-11-13.
- R8-S06 — SAP Learning, [Creating a Purchase Order for Lean Services](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-order-for-lean-services_aa2710a8-8a5a-4945-8ebe-f3c00fc0ee1b). Accessed 2026-11-13.
- R8-S10 — Federal Bureau of Investigation, [Business Email Compromise](https://www.fbi.gov/how-we-can-help-you/common-frauds-and-scams/business-email-compromise). Accessed 2026-11-13.
- R8-S11 — FBI Internet Crime Complaint Center, [Business Email Compromise (BEC)](https://www.ic3.gov/CrimeInfo/BEC). Accessed 2026-11-13.
