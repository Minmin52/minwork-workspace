# C16 — One requirement, connected evidence

Version 1.0 | R8 | All case documents and events are SIMULATED

## Opening problem, retrieval and objectives

An invoice carries the correct supplier name and an old PO version. Is it payable? The answer depends on the released amendment, exact line/unit/price, actual goods or service acceptance, invoice identity, tax, payee and separate Finance authority. The same total can conceal different scope. In the first five minutes of concepts, retrieve C15's stages and explain which record authorizes each transition.

You will trace both cases from PR through released terms/PO/amendment to acceptance and invoice; reconcile line quantities, currencies and signed amounts; preserve amendment history; distinguish acceptance eligibility from the invoice clock; and prepare an evidence-based Finance handover without claiming payment.

## 1. Use a stable line key, not a matching total alone

A useful trace key combines branch, supplier, PO, version and line, then the relevant serial or service period. NG-27 line 10 is twenty complete EACH at EUR 525 all-in delivered. NS-27 line 10 is twelve monthly outcomes at USD 1,137.50; line 20 is one USD 150 mobilization fee with the first accepted-service month. Those are different units and currencies. Do not join on price alone, or join the same PO number across alternative teaching branches as though all receipts belong to one purchase.

The PRstates the approved need and requested scope; its later approval record is a separate event. A PO draft can exist without authorization or dispatch. SAP's self-service illustration shows how a requisition leads to follow-on ordering and confirmation ([R8-S08: SAP Learning, Creating a Purchase Requisition via Self-Service Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-requisition-via-self-service-process_f60912b7-a44b-4344-85d1-ccb9a8e73365)); its button names or automatic workflow do not establish Northstar authority. Read the actual release evidence, date and governing version.

When a supplier invoice cites PO v1 but the same unchanged line is controlled by a later v2 location amendment, trace v1→v2 and check that no price, quantity, currency or acceptance term changed. The older reference is a question to reconcile, not automatic proof of a duplicate or automatic permission to reject/pay. Preserve it, request a correction if needed and document the applicable version.

## 2. Amend the authorized order for a supported reason

An amendment preserves the original, states the exact change and reason, assesses scope/price/date/acceptance/risk/funds effects, records the required decision, and releases the new version through the buyer's role. Supplier acknowledgment is useful evidence of the understood change; it cannot supply missing buyer authority. A system edit is not itself change approval.

Weak: “Invoice is higher, so increase the PO to make the match pass.” Improved: “Preserve the supplier original and PO baseline, identify the discrepancy, hold the affected invoice route and obtain either a supported supplier correction or a genuinely authorized change to the underlying requirement. Release any actual PO amendment only after the proper impact/authority review.” The improved workflow preserves the reason for the difference. It does not turn every invoice error into a commercial variation.

In C16-BASE a newly supplied location change moves the receiving point from annex Dock A to Dock B with the same scope, quantity, price and date. Explicit owner/control review, Dana's v2 release and supplier acknowledgment are supplied. They justify that limited amendment within this branch. They do not authorize an additional five computers, a late date or a weaker warranty. The full original commitment remains visible.

## 3. Arrival, technical acceptance and remaining quantity

Physical arrival records what reached the site. Acceptance records whether the required tests and scope were met by the authorized owner. A delivery note can claim twenty while only eighteen arrived, or twenty may arrive while two fail tests. Keep ordered, arrived, accepted, rejected and still-outstanding quantities distinct. A replacement for a rejected unit does not increase the required accepted total beyond twenty. Retain the rejected serial and replacement link.

SAP's PO-referenced goods receipt creates linked history ([R8-S04: SAP Learning, Posting a Goods Receipt for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/posting-a-goods-receipt-for-stock-material_ed2c23f1-b874-4f21-8b87-f6063bde0dd4)). That system illustration is not Northstar's full technical acceptance. NG-A01 requires each serial/configuration, date/time, tester and all six script results: sign in, course page, 100-row spreadsheet, save, display connection, restart/sign in. Nia is the supplied unaffected owner; a sample, supplier certificate or invoice cannot replace the per-serial evidence.

Use cumulative accepted quantity to determine completion: `prior accepted + newly accepted − genuinely reversed acceptance`, with each event identified and no duplicate count. Do not subtract a return merely because a shipping note exists; identify whether it was accepted, rejected or unrequested excess and the authorized disposition. C17/C18 supply those distinct exception cases.

## 4. A service entry needs authorized acceptance

For services identify site, month, scheduled scope, actual task/location evidence, exceptions, requested rework, recheck and the authorized owner's decision. An attendance list supports presence, not automatically satisfactory output. A saved draft entry is not an approval. SAP's service-entry lesson explicitly separates recording and release, with workflow dependent on configuration ([R8-S07: SAP Learning, Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c)). Northstar still requires Cora's evidence under NS-A01; no automatic approval or unplanned-service limit is assumed.

February 2027 has twenty Monday–Friday weekdays; NS-CAL-01 excludes the fictional February 15 closure, leaving nineteen scheduled ordinary visits. They are delivered at 18:00–20:00. The fixed monthly outcome amount is still USD 1,137.50. It is not `19 ×1,137.50`, and the one-off fee is not charged every month. A March month has a different scheduled count; maintain the same monthly contract basis unless an actual authorized change says otherwise.

## 5. Invoice verification and the Finance boundary

Check issuer/legal identity and supplier key; exact invoice number/date/receipt date; contract and PO line/version; quantity/unit, price, discounts/charges, currency; actual authorized acceptance; tax basis/arithmetic; duplicates/cancellations/credits; verified payment master; and outstanding holds. A mathematically correct invoice can still lack acceptance. SAP invoice verification distinguishes factual/price/arithmetic checks and Finance payment, with blocks depending on configuration ([R8-S05: SAP Learning, Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a)). There is no universal matching tolerance adopted here.

Fran registers and matches; Iris reviews the required hold resolution; Eli approves an eligible payment; Grace executes separately. Invoice eligibility, payment approval and execution are different states. The raw C16 evidence ends before payment approval/execution. A Finance handover says what is supported, what is held and why, the governing clock and required next decisions. It does not write an invented payment reference.

The simulated default is thirty calendar days from receipt of a valid, undisputed invoice, with acceptance separately controlling eligibility. Determine validity/dispute/date facts from the supplied case record and Finance review. Do not automatically restart the clock when a hold clears or assume a universal next-business-day adjustment. For C16-BASE explicit Finance date-basis records are provided; other exceptions need their own facts.

## 6. Worked goods chain — isolated WEX-C16-G

This worked illustration uses the same twenty-kit specification/terms and unit price but an expressly separate **WEX-C16** teaching snapshot. It is not an additional purchase and does not supply the independent C16-BASE invoice date or review decision. Reset before the independent task.

Trace the requirement → full-quantity PR → actual full-obligation authority → executed terms → released PO line → controlled location amendment → physical receipt → all-serial NG-A01 acceptance → invoice/AP checks → separate Finance payment stages. In this isolated snapshot the source records establish all twenty required accepted kits and a valid, undisputed invoice **WEX-C16-G-INV received January 12, 2027 at10:00**. The price remains `20EACH × EUR525/EACH + EUR0 extra freight = EUR10,500net`; teaching tax is `10,500×10%=EUR1,050`, gross `EUR11,550`. These known contract values are not evidence of future payment.

Thirty calendar days from the explicitly stipulated January 12 valid receipt gives **February 11, 2027**; January 13 is day1. Nia's independent acceptance supports eligibility, while the invoice date basis is a separate Finance fact. A later acceptance hold would not automatically restart the clock. Check accepted20−ordered20=0, invoice20−accepted20=0 and gross11,550−tax1,050=net10,500. Preserve EUR invoicing even though an earlier USD reporting amount uses the same digits. Do not add old freight or count a test row as a new twenty-unit receipt. Matching evidence supports the next review; Eli's payment approval and Grace's execution remain separate.

## 7. Worked service chain — isolated WEX-C16-S

Use the same authorized twelve-month/600-sqm/250-visit outcome. This separate teaching snapshot concerns a **later ordinary monthly outcome**, after the one-off mobilization allocation has already been recorded once with the first accepted month. It does not supply the independent C16-BASE first-month source dates or answers.

The WEX sources stipulate authorized acceptance of the March monthly outcome on April 1 at12:00, with all 22scheduled ordinary March task/location/rework records preserved; no extra scope is added. Invoice **WEX-C16-S-INV arrives April 2 at14:00**, and its Finance record expressly confirms valid, undisputed receipt on that date. Trace full-year PR/authority/contract/PO → line10 one MONTH → actual period acceptance → original invoice → AP duplicate/payee/date review → separate payment controls.

OneMONTH×USD 1,137.50 gives **USD 1,137.50net**, taxUSD113.75 and **USD 1,251.25gross**. No mobilization fee recurs. The first-month known allocation plus eleven later recurring months reconciles to `1,287.50 + 11×1,137.50 = 13,800annualnet`; annual teaching gross isUSD15,180. Equal monthly outcome charges do not imply equal visit counts or a new price per visit. April 2+30calendar days gives **May 2, 2027**. No automatic weekend adjustment or actual payment is supplied. Acceptance, valid invoice date basis, payment approval and execution remain distinct.

Rebuild both worked chains, then reset WEX-C16 and independently review C16-BASE's exact raw records. Its dates, amendment, first-month fee and remaining controls must come from its own source pack, not from these illustration IDs.

## Workflow, common mistakes, recap and glossary

| Owner/input | Action | Output and check |
|---|---|---|
| Analyst; R7 and C15 baselines | Freeze branch, document IDs, versions, lines, units and currency. | C16-TRACE-G01/S01; no old framework authority. |
| Dana/actual reviewers; change request | Assess/reconcile actual amendment and acknowledgment. | Version history and C16-AMEND-REVIEW-01. |
| Nia/Cora; observation records | Distinguish arrival/entry from actual authorized acceptance. | Linked serial or period evidence; cumulative/annual reconciliation. |
| Fran; invoice and master | Recalculate and match identity/line/price/acceptance/duplicate/payee. | C16-INVOICE-REVIEW-01 with explicit remaining controls. |
| Finance route | Confirm date basis and next approval/execution requirements. | C16-FINANCE-01; no fabricated payment. |

Common mistakes include matching just the total; mixing alternative branches; counting replacement units twice; billing the one-off fee twelve times; accepting attendance as output; changing a PO to fit the invoice; or treating a hold as an automatic date reset. Detect them with source/line keys, independent quantity and amount calculations, and explicit authority/state checks. Correct the working record visibly and preserve raw evidence.

**Line key:** the exact record/line/version/branch relationship. **Amendment:** approved controlled revision retaining history. **Cumulative:** total of distinct applicable events. **Service entry:** record of work, requiring the relevant acceptance. **Eligible:** supported for the next payment-control stage, not paid. **Calendar day:** every day in the stated interval; no business-day convention is implied. Recap: trace the obligation and evidence, then explain the remaining gate. C17 applies this method to price, quantity and acceptance exceptions. Sources above were actually read November 13, 2026; quantities, dates, terms and approvals are supplied simulations.


## Short references

- R8-S04 — SAP Learning, [Posting a Goods Receipt for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/posting-a-goods-receipt-for-stock-material_ed2c23f1-b874-4f21-8b87-f6063bde0dd4). Accessed 2026-11-13.
- R8-S05 — SAP Learning, [Entering an Invoice for Stock Material](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/entering-an-invoice-for-stock-material_c5215178-39f9-4023-8c54-2a8976f9566a). Accessed 2026-11-13.
- R8-S07 — SAP Learning, [Processing a Service Entry Sheet](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/processing-a-service-entry-sheet_e42ab0b6-291a-4dad-9f5c-7f508d21ae5c). Accessed 2026-11-13.
- R8-S08 — SAP Learning, [Creating a Purchase Requisition via Self-Service Process](https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-and-procurement/creating-a-purchase-requisition-via-self-service-process_f60912b7-a44b-4344-85d1-ccb9a8e73365). Accessed 2026-11-13.
