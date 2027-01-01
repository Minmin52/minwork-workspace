# L05 - The procurement lifecycle and process map

Version 1.0 | R1: Lifecycle and controlled P2P | Prerequisite: L04 | Core time: 300 minutes.

All Northstar cases, records and policies are **SIMULATED**. Open the [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|case brief]], [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|approved frameworks and source records]], [[Sources/Part_A_Learning_Library/05_shared/acceptance_evidence.md|acceptance evidence]] and [[Sources/Part_A_Learning_Library/07_templates/T03_process_raci_authority.md|process template]]. Keep [[Sources/Part_A_Learning_Library/03_R1/L05_solutions.md|solutions]] closed until feedback. No live supplier or enterprise system is needed.

## Objectives and time

You will distinguish procurement, sourcing and purchasing; classify direct/indirect examples with a stated business context; place Source-to-Contract (S2C) and Procure-to-Pay (P2P) in a wider lifecycle; and draw goods/service flows with document links, roles and exception branches. These tasks support routing requests and answering “what happens next, who does it, and what evidence is needed?”

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Vocabulary, lifecycle, document purposes and workflow |
| Analyze | 60 | Retrieval 15; opening 20; flow reasoning 25 |
| Produce/practice | 120 | Guided goods map 45; independent service map 55; change 20 |
| Feedback | 30 | Compare evidence and logic with separate solutions |
| Revise/explain | 30 | Versioned revision and oral/transcript explanation |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

Without reopening L04, write three checks that protect an analysis from plausible but false results. Include original records, unit/quantity basis and unresolved facts. Calculate the net goods call-off: `20 x USD 700 x 0.98 + USD 180`; state why knowing this answer cannot authorize a purchase. Then list one difference between profit and cash availability from L03. Check: net USD 13,900; a correct calculation is evidence for a decision, not spending authority or proof of cash.

## Opening problem - 20 minutes

Ava says, “The manager likes the computers, so tell Cedar to deliver. Finance can approve when the invoice arrives.” Meanwhile Cora says, “Cleaning is a service, so we cannot record receipt; just pay the monthly invoice.” Write the two missing links. Approval must precede an authorized commitment, and service performance needs evidence and acceptance even though nothing arrives in a carton. Do not claim a universal legal consequence of Ava's proposed message; recognize its unauthorized-commitment risk under P-01.

Weak process: `request -> invoice -> pay`. Improved process: `clear need -> budget authorization and funding -> authorized order -> evidenced delivery/acceptance -> reviewed invoice -> approved payment -> execution/status`. The improvement reveals checks before money leaves and who must act when evidence is missing. The detailed Northstar control route is simulated company policy; SAP's public example similarly connects requisitioning, ordering, receiving, invoice reconciliation and payment. [R1S05: SAP, Define the Purchase Order Lifecycle](https://learning.sap.com/courses/managing-purchase-orders-in-sap-ariba-buying-and-invoicing/define-the-purchase-order-lifecycle)

## Procurement, sourcing and purchasing in plain language

Procurement organizes how an organization meets an external supply need responsibly across its life. It includes understanding need, considering supply options, arranging agreements, executing purchases, managing performance and deciding what happens at completion. Sourcing is the part concerned with finding and assessing suitable supply options; purchasing concerns carrying out a transaction. Job titles vary, so ask about responsibilities rather than assuming a “buyer” owns every decision. [R1S01: CIPS, What is procurement?](https://www.cips.org/intelligence-hub/procurement/what-is-procurement) [R1S03: CIPS, Sourcing](https://www.cips.org/intelligence-hub/sourcing)

For example, deciding what teaching capability Northstar needs is need development; identifying capable computer providers is sourcing; releasing an approved order under an existing agreement is purchasing. Paying that order belongs to Finance's controlled process. Reviewing whether the equipment worked and planning its eventual replacement still belongs in the wider lifecycle. A learner must understand these boundaries even though advanced sourcing, negotiation and contracting are taught later in the roadmap.

**Direct procurement** commonly concerns inputs incorporated into an organization's goods/output, such as flour in a bakery's bread. **Indirect procurement** supports operations, such as that bakery's office cleaning. The same item can change category with context: computers bought for resale are different from computers used as office equipment. Northstar treats the training-computer assets and cleaning in this introductory map as operational support/indirect purchases; this is a case convention, not a universal accounting conclusion. Goods versus services is a different distinction: one describes physical items versus work performed, not whether the purchase is direct. [R1S01: CIPS procurement types](https://www.cips.org/intelligence-hub/procurement/what-is-procurement)

## A whole lifecycle and two useful boundaries

Use this simplified teaching map: `need -> requirements/options -> source/agree -> request/order -> deliver/accept -> review/pay -> monitor -> renew/replace/exit`. Monitoring can feed back into requirements; an observed defect may lead back to acceptance or corrective work. CIPS's fuller cycle has 13 steps and extends from specification through performance and asset management. Our compressed map supports Part A; it is not a replacement official CIPS model. [R1S02: CIPS Procurement and Supply Cycle](https://www.cips.org/intelligence-hub/procurement/procurement-supply-cycle)

In this course **S2C** names work from needs and supply options to an approved agreement. **P2P** names the request/order, receipt or service acceptance, invoice and payment sequence. Systems and organizations draw boundaries differently, and P2P may include source determination. State your map's boundary rather than arguing over a label. SAP uses source-to-pay as an umbrella connecting sourcing/contracting to purchasing/payment. [R1S18: SAP, What is source-to-pay?](https://www.sap.com/uk/resources/what-is-source-to-pay)

R1 starts with two already-approved frameworks. You do not need to invent a tender or supplier selection. A framework sets permitted terms for subsequent orders; its existence does not mean every new need is within scope. Here direct call-offs are explicitly permitted only for the stated existing-site quantities and prices. In real work, read the agreement and applicable rules. UK guidance illustrates why framework-specific award mechanisms matter, but its public-sector legal rules do not govern this fictional private company. [R1S12: UK Cabinet Office, Guidance: Frameworks](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-frameworks-html)

## What the records mean

| Record | Plain purpose | What it does not prove |
|---|---|---|
| Purchase requisition (PR) | Internal request for a defined need | Approval, delivery or payment |
| AP approval record | Budget/commitment permission within authority | Separately confirmed funds or receipt |
| FUND record | Finance's cash funding plan | Invoice eligibility or executed payment |
| Purchase order (PO) | Authorized communication of what to supply | That goods/services were acceptable |
| Delivery note (DN) | Supplier's delivery claim | Independent acceptance |
| Goods receipt/test (GR/T) | Actual count, condition and acceptance evidence | That a different invoice is valid |
| Service entry/acceptance (SE) | Recorded performance and authorized acceptance | Acceptance of future months |
| Invoice (INV) | Supplier's bill/request for payment | Entitlement without supporting checks |
| Finance handover | Reviewed eligible amount and source trail | A completed bank transfer |

These abbreviations identify the supplied simulation. `AP-G01` is a budget approval record; **accounts payable** is also abbreviated AP in ordinary prose. Use full labels to avoid confusion. An ID links records but does not prove that their contents agree.

## Worked workflow and reasoning - 25-minute analysis

| Role | Input and action | Output/check |
|---|---|---|
| Ava | Need/FA-G01 -> describe 20 C16 each, date and price | PR-G01; check unit and scope |
| Eli | PR/budget -> authorize aggregate; separately confirm funding | AP-G01 and FUND-G01; check no assumed equivalence |
| Dana | PR/approval/funding/framework -> check route/ceiling and release | PO-G01; no unsupported extra scope |
| Ben | PO/DN -> count, inspect and test | GR-G01/T-G01/E-G01; 18 accepted, two rejected |
| Fran/Iris | Invoice plus evidence -> match, hold and review | EX-G01; later GR-G02 completes 20 accepted |
| Finance/Treasury | Eligible pack -> separate approval/execution | Traceable status; no duplicate liability |

For the 25-minute reasoning block, spend the first eight minutes writing short definitions of procurement, sourcing and purchasing, plus one reasoned direct/indirect classification using a stated business context. Use the remaining 17 minutes to draw the November 17 hold as a branch back to replacement/acceptance, then rejoin the invoice review. Mark the November 21 duplicate copy as a branch to investigation, not another payment arrow. The map must preserve what actually happened rather than concealing the interruption.

## Guided practice - 45 minutes

**Situation/role:** You are the procurement assistant explaining the computer transaction to Dana. **Inputs:** shared FA-G01 and Annex A, evidence extracts, and T03. **Output:** a one-page process table or diagram plus a document-link table. **Constraints:** use supplied IDs; do not add a supplier competition, signature or actual payment.

First 15 minutes: copy the six worked stages but add dates and source IDs. Next 15: remove the role labels and restore them from the case brief, explaining each choice. Last 15: add the partial-acceptance and duplicate branches without copying the model. Success means every invoice can be traced to an authorized request and evidence; the hold stops payment until its stated resolution; Finance's role is visible. Use arrows, numbered rows or accessible prose, provided the sequence and branches are clear.

## Independent workplace practice - 55 minutes

**Situation:** A new colleague must understand the twelve-month cleaning call-off. **Role:** assistant preparing an internal handover. **Inputs:** FA-S01, PR-S01, AP-S01, FUND-S01, PO-S01, CP-NOV/E-S01, SE-S01, INV-S01 and BANK-01. **Task:** create a service process map with input/action/output/check/role for each step; a seven-link source trail; and a 120-word handover identifying what is accepted and what remains controlled.

**Constraints:** annual commitment is USD 14,400 net; November acceptance is one month, not all twelve; bank change is unresolved as of December 2; no imaginary payment. **Success:** approval precedes PO release; service evidence is linked; verified payee details and separate payment approval remain necessary. Spend 35 minutes on the map, 10 on links and 10 on the handover. Explain why a goods warehouse receipt is replaced by service evidence rather than removed from the control logic.

## Exception/change - 20 minutes

**Fresh simulated card L05-X:** On November 3 Dana forwards an annex request for five additional computers and asks whether FA-G01 allows immediate release. No new approval, funding confirmation or amended framework permission is supplied. Produce a decision-log entry and a three-sentence reply. Check the stated 20-unit existing-site scope and exhausted authorized ceiling; identify who must clarify and approve. Do not assume unused budget headroom enlarges framework authority. Compare “stop and clarify” with an authorized future route after review; do not invent the outcome.

## Common mistakes and corrective checks

- Starting at the PO hides unclear need and missing authorization. Add the PR/approval/funding inputs.
- Treating a supplier claim as independent acceptance hides defects. Trace to the receiver's record.
- Mapping all twelve months as accepted because a year was ordered confuses commitment with performance. Show period-specific evidence.
- Making procurement approve and pay every step hides other owners. Label the responsible function and authority limit.
- Drawing a single smooth arrow after an exception hides the stop decision. Add the hold, owner and closure evidence.

## Submit, receive feedback and revise

Submit the short vocabulary/context note, goods/service maps, two document-link tables, the 120-word handover and L05-X response in versioned files. Internal scoring is 20 points: vocabulary/context 4; sequence/document linkage 4; role boundaries 4; exception/control reasoning 4; clear traceable communication 4. Full marks require accurate evidence and an actionable explanation; half credit is appropriate for an understandable map with a noncritical omission. Target at least 16/20 with no unresolved invented approval, false acceptance or unauthorized commitment. This is lesson guidance, not the G1 rubric or professional certification.

During 30-minute feedback, compare with solutions and log evidence of two strengths/two gaps. During 30-minute revision, correct v0.2 and give a two-minute oral explanation or transcript: “Follow one invoice backward and identify the point that would stop payment.” If a critical link is missing, rebuild the service trail without the model, then recheck it before L06.

## Recap, glossary and next connection

A lifecycle explains why work exists; the transaction flow explains how an authorized need becomes evidenced payment. **Lifecycle:** connected stages including completion. **Sourcing:** finding/assessing supply options. **Purchasing:** transaction execution. **Framework:** agreed conditions for permitted later orders. **Call-off:** an order/contract under that arrangement. **Audit trail:** linked records showing what happened and why. **Handover:** evidence passed to the next responsible role. L06 uses your maps to assign responsibility, spending authority and independent checks.

## References and evidence check

Research completed before drafting; public relevant content read October 25, 2026. R1S01 CIPS, [What is procurement?](https://www.cips.org/intelligence-hub/procurement/what-is-procurement); R1S02 [Procurement and Supply Cycle](https://www.cips.org/intelligence-hub/procurement/procurement-supply-cycle); R1S03 [Sourcing](https://www.cips.org/intelligence-hub/sourcing); R1S05 SAP [PO lifecycle](https://learning.sap.com/courses/managing-purchase-orders-in-sap-ariba-buying-and-invoicing/define-the-purchase-order-lifecycle); R1S12 UK [framework guidance](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-frameworks-html); R1S18 SAP [source-to-pay](https://www.sap.com/uk/resources/what-is-source-to-pay). Dates and limitations: [[Sources/Part_A_Learning_Library/09_quality/research_r1.md|source register]]. The role map and examples are original simulation designs.
