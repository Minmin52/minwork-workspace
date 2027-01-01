# L07 - From approved request to framework purchase order

Version 1.0 | R1: Lifecycle and controlled P2P | Prerequisite: L06 | Core time: 300 minutes.

Every Northstar agreement, approval, price and transaction is **SIMULATED**. Use [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|P-01/frameworks/Annex A]], the [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|case brief]], [[Sources/Part_A_Learning_Library/07_templates/T04_request_and_order.md|PR/PO forms]], T03/T06 and your role map. Keep [[Sources/Part_A_Learning_Library/03_R1/L07_solutions.md|solutions]] closed until feedback. You are reconstructing supplied records and preparing practice drafts, not signing or sending an actual order.

## Objectives and activity time

You will check whether a requirement fits an approved framework, prepare internally traceable goods/service PRs and POs, calculate net/tax/cash correctly, confirm authority and funding, and handle a supplier change without making an unauthorized commitment. These tasks support accurate order preparation and review by a buyer.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Framework eligibility, PR/PO fields, prices and controlled release |
| Analyze | 60 | Retrieval 15; opening 20; worked checks 25 |
| Produce/practice | 120 | Guided goods documents 45; independent service documents 55; change 20 |
| Feedback | 30 | Compare complete models and score sources/values |
| Revise/explain | 30 | Versioned corrections and oral/transcript explanation |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

Apply P-01 to a USD 14,400 net annual service paid monthly: who authorizes the commitment, what separately supports funding, and who can release the PO? State the exact boundary at USD 5,000.01. Check: Eli, FUND-S01, Dana; USD 5,000.01 exceeds Robin's limit. Then explain why the requester cannot turn an approved budget ceiling into an order without further checks.

## Opening problem - 20 minutes

A draft order says “4 computers at USD 3,150 each” copied from Q-B's four five-unit EUR packs. Another says “cleaning, USD 1,200, term as discussed.” The first mixes quantity, unit and currency; the second omits a twelve-month commitment. Identify the questions a supplier and Finance would each ask. A PO must communicate the approved order basis, not require people to infer it from conversation.

R0 quotations are comparison practice. R1 uses Cedar's approved FA-G01 and ClearPath's FA-S01, with distinct prices. No award is inferred from Q-A's coincidentally equal USD 13,900 total. Weak process: copy the cheapest comparison row into an order. Improved process: verify the permitted agreement, supplier, item, units, period, approvals and funds, then populate the order from that approved source.

## What an approved framework permits

A framework establishes conditions for future orders; a call-off applies those conditions to a particular permitted need. Check the agreement's validity, eligible buyer/site, supplier, scope/items, quantities, prices, remaining ceiling, ordering mechanism and release conditions. It may require further competition or allow a particular direct route. The UK government's framework guide illustrates both mechanisms; its public procurement law is jurisdiction specific. Here the exact direct route is supplied simulation policy. [R1S12: UK Cabinet Office, Guidance: Frameworks](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-frameworks-html) [R1S13: Government Commercial Function, The Framework Practice Guide](https://www.gov.uk/government/publications/the-framework-practice-guide/the-framework-practice-guide)

FA-G01 permits only the stated 20 C16 computers at the existing site. Its remaining authorized ceiling immediately before release is USD 13,900 net, exactly the call-off value. Budget ceiling USD 14,500 is a separate constraint. FA-S01 permits the existing-site twelve-month service at USD 14,400 net remaining ceiling. Neither allows the annex, weekends or extras by assumption. An agreement being “approved” does not eliminate need, funding, scope or approval checks.

Check date meaning carefully. FA-G01 is valid October 20, 2026-October 19, 2027; PO-G01 is released November 2, 2026. FA-S01 permits call-off release October 20, 2026-October 31, 2027; its stated call-off service period is November 1, 2026-October 31, 2027. PO-S01's October 29 release therefore fits; service starts later. Release validity and performance period are different fields.

## Build the requisition before the order

A purchase requisition (PR) is an internal request explaining need, quantity/unit, scope, site, date, estimated full commitment, budget/funding, proposed agreement and acceptance owner. An approved PR is an input to an order; it is not proof of supply. SAP illustrates the approvable PR and supplier-facing PO distinction in its Ariba process; automatic generation and editing behavior are system specific. [R1S05: SAP, Define the Purchase Order Lifecycle](https://learning.sap.com/courses/managing-purchase-orders-in-sap-ariba-buying-and-invoicing/define-the-purchase-order-lifecycle)

The assistant can draft and check. Ava/Cora own the request; eligible approver authorizes the commitment; Finance separately confirms funding; Dana checks release conditions and releases. Include the source references rather than replacing them with “approved by management.” A supplied signed simulation extract is evidence for the exercise, not permission to create another person's signature.

For PR-G01 record: Ava, October 30; 20 C16 each; required delivery November 16; existing site; Ben accepts; FA-G01; USD 13,900 net and USD 15,290 gross; budget USD 14,500 net; approval AP-G01 and distinct FUND-G01. For PR-S01 record: Cora, October 27; twelve monthly units, November 1-October 31; FA-S01; USD 14,400 net annual commitment and USD 15,840 gross; budget USD 15,000; AP-S01/FUND-S01. Do not treat an invoice amount as the full requirement.

## Make the PO unambiguous

The purchase order states supplier, order ID/version/date, source links, delivery/service location, line description, quantities and units, prices/currency, discount base, charges, tax/cash amounts, dates/periods, acceptance reference and invoice instructions. Record only agreed terms. A PO can have commercial/legal consequences; whether/how it forms a contract depends on terms and applicable law. This lesson does not supply a universal contract-law conclusion.

Weak line: “20 PCs, USD 700, usual discount.” Improved: “20 each C16 computers under FA-G01; USD 700 list per each; 2% discount on goods only; one USD 180 delivery; no installation.” Weak service line: “cleaning, USD 1,200.” Improved: “12 monthly units of FA-S01 ordinary cleaning at existing 500-square-meter site, November 1, 2026-October 31, 2027, USD 1,200 net/month; invoice monthly against period-specific acceptance.” The improvement clarifies unit, inclusions, period and supporting evidence.

Keep a supplier acknowledgment/confirmation separate from the PO. It may agree, introduce a conflict or be absent. If it changes price, specification or date, resolve before relying on it. A supplier's substitution proposal does not amend the approved order. Dana follows the authorized amendment route; retain original and changed versions plus the reason and approvals. SAP's application-specific order-change workflow should not be misread as a universal ban on controlled amendments.

## Worked calculation and release workflow - 25 minutes

Inputs: 20 each, USD 700/each; discount 2% goods only; USD 180 one delivery; tax assumed 10% on discounted goods plus delivery, fully recoverable. Formula: `Net = quantity x price x (1 - discount) + delivery`. Substitute: `20 x 700 x 0.98 + 180 = USD 13,900`. Goods discount is USD 280; discounted goods USD 13,720. Tax `13,900 x 0.10 = USD 1,390`; cash `13,900 + 1,390 = USD 15,290`. Check: `(700 - 14) x 20 + 180 = 13,900`; the delivery charge is not discounted.

| Role/step | Input and action | Output/check |
|---|---|---|
| Assistant/requester | Need + framework -> prepare complete PR | Correct item/UOM/period and full commitment |
| Approver/Finance | PR -> budget approval and separate funding | AP and FUND evidence; scope/limits checked |
| Dana | Sources -> validate agreement/date/route/ceiling | Release checklist; unresolved gap holds order |
| Assistant/Dana | Populate and independently review PO | Totals/terms match approved inputs |
| Dana | Authorized release -> retain dispatched version and confirmation | PO/source trail; conflicts referred for resolution |
| Receiver/AP | Use PO as future acceptance/matching basis | No receipt/payment inferred from release |

During this reasoning block, complete a two-column release checklist (“source evidence / pass or gap”) for both agreements. Explain why a lower proposed unit price with changed technical scope can still require approval rather than immediate acceptance.

## Guided practice - 45 minutes

**Situation/role:** You assist Dana in reconstructing the computer transaction. **Inputs:** FA-G01, PR-G01, AP-G01, FUND-G01, PO-G01, T04 and calculation above. **Outputs:** a complete PR draft, two-line PO and release-check sheet. **Constraints:** mark supplied authorization as a source, not a new signature; no installation, extra units or substitutions.

First 15 minutes populate quantity/price/source fields using the worked inputs. Next 15 populate dates, authority, funding, site and acceptance fields from the pack without copying the model. Last 15 hide the calculation and cross-check price, discount, tax and ceiling independently. Success means another colleague can reproduce the order and identify every condition for release. Missing a cosmetic document layout is less important than an incorrect quantity or approval basis.

## Independent workplace practice - 55 minutes

**Situation:** Cora asks for an annual service order and expects monthly billing. **Role:** assistant preparing documents for Dana's review. **Inputs:** FA-S01, PR/AP/FUND-S01, P-01, T04. **Task/output:** prepare full service PR and PO, annual/monthly monetary bridge, seven-point release checklist and an 80-120-word handover to AP explaining period-specific acceptance.

Use 25 minutes for documents, 15 for calculations/checks and 15 for handover. **Constraints:** equipment/consumables included, no delivery fee; existing site 500 square meters; weekdays 18:00-20:00; no invented annual visit count or future acceptances. **Success:** twelve months are committed at the annual value; monthly invoices link to the right site/period and acceptance; funding plan does not authorize advance payment. Show whether every release condition is supplied and avoid importing the new annex's requirements.

## Exception/change - 20 minutes

**Fresh card L07-X, November 4:** Cedar acknowledges PO-G01 but offers 20 cheaper C8 computers with 8 GB RAM and delivery November 23. It asks for “confirmed acceptance of the replacement deal today.” No approved amendment, revised need, funding or acceptance plan is supplied. Record the differences against the released C16/16 GB/November 16 baseline and write a reply for Dana's review. Compare retaining the approved requirement while seeking compliance with reviewing an alternative through authorized change. Do not silently overwrite PO-G01 v1 or promise the substitute. A cheaper price does not cure missed mandatory scope/date.

## Common mistakes

Discounting delivery as well as goods changes the approved total: recalculate line by line. Copying R0 quote values imports an unapproved source: identify the actual framework. Calling a twelve-month line “1 month” understates commitment: show annual units plus monthly invoice basis. Treating framework ceiling as interchangeable with budget ignores separate constraints: check both. Sending a draft or email promise before Dana's release creates commitment risk: mark draft and retain authorization. Overwriting the original PO conceals changes: preserve versions and reasons.

## Submission and feedback

Submit goods/service PRs and POs, both release checklists, monetary bridge, AP handover and L07-X decision/reply. Internal 20-point rubric: source/scope accuracy 4; units/calculations 4; authority/funding/release 4; document implementability 4; change/communication 4. Full marks require reproducible values and clear conditions; use partial credit for noncritical missing fields. Target 16/20 without unresolved wrong units, fabricated approval, ignored mandatory requirement or unauthorized promise.

Use 30 minutes feedback against solutions and log every decision-changing error. Use 30 minutes revision to produce v0.2 and explain for two minutes: “What must be true before Dana releases this order?” If your approval basis or unit basis is wrong, complete the targeted remediation before L08. These are internal learning criteria, not CIPS/ISM standards.

## Recap, glossary and next connection

Order accuracy comes from approved inputs plus an explicit review. **PR:** internal purchase request. **PO:** authorized order communication. **Call-off:** permitted order under a framework. **Ceiling:** maximum authorized value/quantity under stated conditions. **Commitment:** whole obligation being authorized, including linked periods. **Acknowledgment:** supplier response requiring review. **Amendment:** controlled change retaining authority/history. L08 follows the order into actual receipt/service acceptance and invoice review.

## References and evidence check

Relevant public content read before drafting, accessed October 25, 2026: R1S05 SAP [PO lifecycle](https://learning.sap.com/courses/managing-purchase-orders-in-sap-ariba-buying-and-invoicing/define-the-purchase-order-lifecycle); R1S12 Cabinet Office [Frameworks](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-frameworks-html); R1S13 Government Commercial Function [Framework Practice Guide](https://www.gov.uk/government/publications/the-framework-practice-guide/the-framework-practice-guide). Read limits/dates in [[Sources/Part_A_Learning_Library/09_quality/research_r1.md|R1 register]]. Northstar's direct route, limits, prices, tax and release requirements are simulated, not external rules.
