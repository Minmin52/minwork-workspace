# L05 - Solutions and feedback

Version 1.0 | **SIMULATED model responses** | [[Sources/Part_A_Learning_Library/03_R1/L05_lesson.md|Lesson]]. Open after your attempt. Different diagrams and wording are acceptable if they preserve the essential control logic.

## Retrieval and opening answers

Preserve originals and versions, verify units and distinguish unsupported inputs from zeros. Computer net: `20 each x 700 USD/each x 0.98 + 180 USD = USD 13,900`. Cross-check: goods discount `14,000 x 2% = 280`; `14,000 - 280 + 180 = 13,900`. Gross at assumed 10% is USD 15,290. An approval authorizes a commitment; a calculation alone cannot. Profit concerns income less expense over a period; cash availability concerns money available when obligations fall due.

Ava's proposed supplier instruction skips recorded authority/funding and Dana's controlled PO release. Cora's proposal skips evidence of service completion and acceptance. Both need clarification of process, not a claim that services are unreceiptable. Weak `invoice -> pay` should become a linked eligible-invoice review followed by separate payment approval/execution.


## Vocabulary/context submission model

Procurement organizes the wider need-to-completion supply process; sourcing identifies and assesses suitable supply options; purchasing carries out the authorized transaction. Example: flour incorporated into a bakery's bread is a direct input, while cleaning its office supports operations and is indirect. For this case, Northstar treats training-computer assets and cleaning as operational support/indirect procurement; that convention does not assert a universal accounting classification. A reseller's computers bought for resale would have a different role. Essential evidence is a correct distinction plus an explained business context; alternative reasoned examples are acceptable. This note earns the vocabulary/context rubric points within the original 25-minute analysis block, with no added time.

## Annotated goods model

| Step / source input | Action/owner | Output and check |
|---|---|---|
| FA-G01 + Ava's need | Ava describes 20 each and November 16 date | PR-G01 October 30; net 13,900, gross 15,290 USD |
| PR/budget | Eli approves aggregate commitment | AP-G01 November 1, distinct from funding |
| Cash plan | Eli/Finance confirms eligibility-dependent funding | FUND-G01 November 1, not permission to pay now |
| All above + FA validity/route/ceiling | Dana releases exactly stated order | PO-G01 November 2; existing site only |
| PO + DN-G01 | Ben counts/tests all listed units | GR-G01 November 16: 18 accepted; two damaged/rejected; T-G01 and written E-G01 |
| INV-G01 November 17 | Fran matches to order/acceptance | EX-G01 holds bill for 20 while only 18 accepted |
| Replacement evidence | Ben accepts C021-C022 November 20; Iris checks both receipts | GR-G02; cumulative 20; unchanged price; hold release |
| Duplicate copy November 21 | Fran/Iris compare same Cedar/CD-1107/PO/amount | One liability; preserve duplicate copy without another payable |
| Eligible pack | Fran hands over; Eli separately approves; Grace executes if authorized | No actual approval/execution record supplied, so status remains not evidenced |

Annotation: the supplier's DN claim does not overwrite Ben's evidence. The map rejoins review after the hold is resolved; a map that erases the hold is incomplete. No real photos are supplied; E-G01 is a written damage observation. Payment-clock PC-01 gives December 20 planned due date, not proof that payment occurred.

Essential document trail: `FA-G01 -> PR-G01 -> AP-G01 + FUND-G01 -> PO-G01 -> GR-G01 + T-G01/E-G01 -> GR-G02 + T-G02 -> INV-G01/EX-G01 -> finance eligibility/approval/execution status`. A separate lookup table can carry links if the diagram is too crowded.

## Annotated service model

| Stage | Input/action/output/owner | Critical check |
|---|---|---|
| Need | Cora -> PR-S01 October 27 for 12 months | Existing 500-square-meter site;14,400 USD net annual |
| Authorization | Eli -> AP-S01 October 28 | Annual commitment, not twelve small approvals |
| Funding | Finance -> FUND-S01 October 28 | Gross 15,840 plan,12 monthly 1,320; conditional eligibility |
| Order | Dana -> PO-S01 October 29 under FA-S01 | Release within agreement validity and stated direct route/ceiling |
| Performance | Cora reviews CP-NOV/E-S01 |21 scheduled November visits; retain November 30 failure/rework/recheck |
| Acceptance | Cora -> SE-S01 November 30 20:10 | November service only: USD 1,200 net |
| Invoice review | Fran -> INV-S01 December 1 CP-1201 | Net 1,200+120 tax=1,320 USD; period/site/order/acceptance/duplicates |
| Payee exception | BANK-01 December 2 -> Hugo/Iris verification | No changed account on email alone; as of December 2 unresolved |
| Finance | Eligible evidence -> Eli approval -> Grace execution | Separate actions; no invented payment |

Seven-link source trail: `FA-S01 -> PR-S01 -> AP-S01/FUND-S01 -> PO-S01 -> CP-NOV/E-S01 -> SE-S01 -> INV-S01`, with BANK-01 and later verification attached to finance eligibility. The later December 3 outcome is not presumed if the requested status date is December 2.

Model handover: “PO-S01 commits twelve months of existing-site ordinary cleaning at USD 1,200 net per month. Eli's AP-S01 approves the annual USD 14,400 net commitment; FUND-S01 separately confirms the gross funding plan. Cora's CP-NOV/E-S01 evidence supports final November acceptance only, recorded in SE-S01. INV-S01 bills that month at USD 1,320 gross. Fran must check identity, period, price, tax arithmetic and duplicates before finance handover. BANK-01 is unresolved as of December 2, so payment-data changes and affected payment remain held for Hugo's independent verification and Iris's review. No future-month acceptance or completed payment is evidenced.”

## Exception L05-X model

`DEC-L05X | November 3 | Request: five annex units in addition to existing 20 | Facts: FA-G01 permits only 20 stated existing-site units; original order consumes 13,900 USD net ceiling | Decision: no immediate release | Missing: new requirement definition, permitted buying route, approval and funding | Owners: Ava/Ben clarify; Dana checks appropriate route; Finance/authorized approver review | Status: open proposal, no commitment`.

Reply: “FA-G01 authorizes the stated 20-unit existing-site order and does not authorize these five annex units. Please confirm the new need, location, required date and specification so Dana can review the permitted route and obtain the necessary funding/approval evidence. I have logged the request for review and cannot confirm an additional order.”

Acceptable alternatives include considering an appropriately approved new agreement or formal authorized amendment if permitted; neither outcome may be invented. USD 600 budget headroom (`14,500 - 13,900`) is not extra agreement scope or sufficient cost evidence for five units.

## Scoring, common errors and remediation

| Criterion | 4 points | 2 points | 0 points |
|---|---|---|---|
| Vocabulary/context | Correct distinctions and context-dependent direct/indirect example | Mostly correct; one minor label confusion | Procurement equated only with payment/order |
| Sequence/links | Both complete trails, dates/periods and hold branches | Noncritical link omitted but recoverable | Approval/acceptance absent or source invented |
| Roles | Request, approval, funding, review and payment roles distinct | One unclear responsibility | Learner authorizes/pays without authority |
| Exceptions | Correct stop, owner and evidence before restart | Correct stop, weak follow-up | Release despite scope or evidence gap |
| Communication | Readable map plus concise evidence-based handover | Understandable but sources hard to follow | Misleading completed-payment/acceptance claim |

Use 1 or 3 points for performance between descriptions. Target 16/20 with no unresolved critical fabricated approval/acceptance or commitment. This internal lesson checkpoint does not replace G1. Optional diagram styles earn no extra points merely for appearance.

Common wrong answers: “PO means delivered” confuses authorization with performance; “services need no receipt” confuses physical goods with acceptance evidence; “AP approval confirms funds” merges distinct sources; “new email is another invoice” confuses copy with liability. Feedback should point to the exact broken link and ask which record/owner would repair it.

Remediation: close this model and reconstruct only the service acceptance-to-payment path, naming five checks and two stop conditions. Then trace one invoice backward to source records and explain why November acceptance cannot authorize all twelve months. Recheck against the model, record v0.2 changes in [[Sources/Part_A_Learning_Library/07_templates/T10_feedback_revision.md|T10]], and repeat until the critical links are correct. No supplied model establishes that you performed or passed the work.
