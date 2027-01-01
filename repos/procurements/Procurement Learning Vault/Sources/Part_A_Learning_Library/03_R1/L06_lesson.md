# L06 - Responsibilities, authority and control design

Version 1.0 | R1: Lifecycle and controlled P2P | Prerequisite: L05 | Core time: 300 minutes.

All named people, amounts, policies and scenarios are **SIMULATED**. Use the [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|case roles]], [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|P-01 and source records]], your L05 maps and [[Sources/Part_A_Learning_Library/07_templates/T03_process_raci_authority.md|T03]]. Keep [[Sources/Part_A_Learning_Library/03_R1/L06_solutions.md|solutions]] closed until feedback.

## Objectives and activity plan

You will assign performers and accountable owners to a transaction, apply an approval matrix to the correct total, distinguish spending authority from participation, identify incompatible duties, and create a traceable approval/audit record. These skills support knowing whose action is needed and stopping when your authority or evidence is insufficient.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | RACI, authority, separation, preventive/detective controls, records |
| Analyze | 60 | Retrieval 15; opening 20; worked control reasoning 25 |
| Produce/practice | 120 | Guided RACI 45; independent control pack 55; changed case 20 |
| Feedback | 30 | Score and compare with separate models |
| Revise/explain | 30 | Repair records and defend a role boundary |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

From memory, trace INV-G01 backward to the PO, budget approval, funding and acceptance evidence. Name who records receipt, registers invoices, approves payment and executes it. Explain why FUND-G01 is not proof of payment. Answer check: Ben receives/tests; Fran registers/matches; Eli approves eligible payment; Grace executes; all are separate from a funding plan.

## Opening problem - 20 minutes

A colleague proposes a shortcut: “Let the person who requests the computers approve the request, mark everything received, enter the invoice and release payment. They understand the need best.” Write what could go wrong at each step. Knowledge of need does not independently verify that spending is authorized, goods exist, prices agree or a payee is correct. Concentrated control can conceal an error or abuse; being trusted does not remove the need for evidence.

Weak rule: “The buyer checks everything.” Improved rule: “The requester defines need; authorized approver approves the full commitment; buyer releases within that authority; receiver documents actual acceptance; AP reviews the invoice; Finance separately authorizes payment; Treasury executes it.” This is Northstar's simulated design. GAO's internal-control standard explains separating incompatible authority, custody and accounting functions, with alternative controls when separation is impractical; it also recognizes that collusion can defeat separation. The US federal standard informs the principle, not Northstar's monetary limits. [R1S06: GAO, 2025 Green Book, 10.21-10.23](https://www.gao.gov/assets/gao-25-107721.pdf)

## Use RACI to explain participation

A responsibility matrix lists work down the rows and roles across columns. **Responsible (R)** performs the task. **Accountable (A)** owns completion and is answerable for the result. **Consulted (C)** provides input through two-way communication. **Informed (I)** receives updates. This library uses at least one R and exactly one A per sufficiently narrow row; one role may be R/A. These are useful conventions, not a law of organizational design. [R1S07: UK Government, NOVA RACI](https://www.gov.uk/government/publications/global-hr-design/global-hr-design-principles-2024-html)

Avoid a row called “buy computers” with every person marked A. Split it into prepare need, authorize commitment, release order, accept, match and pay. If nobody is responsible, work may not happen; if several people appear accountable, each may assume another has decided. For example, Ben can be R/A for recording technical tests while Dana is consulted about order terms. That does not make Ben the spending approver.

RACI is not authority. A project coordinator could be accountable for assembling a submission while a delegated budget holder has the authority to approve it. Define the task carefully and consult the actual delegation. In the Northstar model, rows explicitly labeled “approve commitment” have the authorized approver as A. Preparing a PR can have Ava as R/A without allowing her to approve that PR. For services Cora can request and record performance under P-01, but cannot approve her own request; do not invent a second person simply by putting her in two columns.

## Apply authority to the right value

Authority answers “may this role authorize this action, value and scope now?” P-01 uses total net commitment including delivery and committed linked periods/options: Robin up to USD 5,000; Eli over USD 5,000 through USD 20,000; Jordan above USD 20,000. Gross cash is still relevant to funding but is not the threshold basis here. These limits are simulated company policy, not statutory or CIPS/ISM standards.

Worked example: 20 computers at USD 700 less 2% goods discount plus USD 180 delivery gives `20 x 700 x 0.98 + 180 = USD 13,900 net`. Threshold check: `5,000 < 13,900 <= 20,000`, so Eli approves the commitment. Gross cash is `13,900 x 1.10 = USD 15,290`, separately supported by FUND-G01. Both numbers must be right, even though only net is used in this authority test.

For cleaning, `12 months x 1,200 USD/month = USD 14,400 net`; therefore Eli approves the annual commitment. Monthly invoices of USD 1,200 do not turn a known annual obligation into twelve unrelated small approvals. Splitting the order to change the approver violates P-01. Legitimate phased delivery can be approved against the entire known commitment, with later receipts recording actual phases; a delivery schedule is different from approval avoidance.

An approval is limited by scope and conditions as well as amount. AP-G01 does not permit substitutions or extra scope. Having USD 600 of net budget headroom does not permit an assistant to order additional items. An absent approver does not transfer authority automatically to a convenient colleague. Obtain a recorded delegation/authorized alternative through the stated process, or hold the commitment. Keep the request moving through clarification while the dependent release waits.

## Separate related decisions and control types

| Decision/check | Northstar owner | Evidence/meaning |
|---|---|---|
| Need and specification | Ava/Ben or Cora | Why, what, how much, when and acceptance basis |
| Budget authorization | Eligible approver under P-01 | AP record for full net commitment |
| Funding | Finance | FUND record supports cash plan, not current payment |
| Order release | Dana | PO after scope/route/authority checks |
| Acceptance | Ben or Cora | Actual test/performance results, failures retained |
| Invoice eligibility | Fran with exception review by Iris | Match plus hold/resolution and duplicate review |
| Master-data change | Hugo verifies; Iris reviews/releases | Independent evidence, not an invoice match |
| Payment | Eli approval; Grace execution | Separate authorized actions/status |

A **preventive control** acts before an error or unauthorized action, such as blocking PO release without approval. A **detective control** identifies a problem, such as comparing an invoice with accepted quantity. Both need an owner, evidence and a response. Detecting a mismatch but paying anyway defeats the control. GAO describes verification, reconciliation, authorization and supervisory activities as transaction controls; our exact form and stop rules are simulated. [R1S06: Green Book, 10.14-10.20](https://www.gao.gov/assets/gao-25-107721.pdf)

## Build an audit trail - 25-minute reasoning block

An audit trail lets another person reconstruct who did what, when, why and from which evidence. Keep original documents, unique linked IDs, author/role, timestamps where supplied, versions, approval scope/conditions, old/new values, reason, and review/closure evidence. A polished latest document without its history can hide the very issue a reviewer needs to understand. GAO identifies documentation as part of effective internal control; retention periods and access rules remain organization/jurisdiction specific. [R1S06: Green Book, OV2.10-OV2.13](https://www.gao.gov/assets/gao-25-107721.pdf)

Weak approval: “OK, go ahead,” copied into a PR without sender/date/value. Improved case record: `AP-G01 | Eli, CFO | November 1 | approve PR-G01 USD 13,900 net against USD 14,500 budget | FA-G01 stated scope only; no substitution/extra scope`. Add FUND-G01 as a separate source, not a rewritten approval. A learner may transcribe this supplied simulated record but may not create a signature or claim Eli approved a different amount.

For the reasoning block, build a control card for the November 17 mismatch: risk of paying for two unaccepted units; Ben records actual rejection; Fran holds INV-G01; Dana arranges replacement; Iris checks GR-G02 before hold release; retain T-G01/E-G01/T-G02 and the review. Decide what each control prevents or detects and which record proves it operated.

## Guided practice - 45 minutes

**Situation/role:** Dana wants a clear responsibility matrix for the computer flow. **Inputs:** L05 map, P-01 and T03. **Output:** RACI for eight narrow tasks: prepare PR; approve commitment; release PO; record tests/acceptance; register/match invoice; review hold/duplicate; approve payment; execute payment.

**Support fades:** first 15 minutes use the first three worked owner assignments; next 15 assign the remaining tasks from P-01 without the example; last 15 review every row for R/A and annotate three separation checks. **Constraints:** do not assign authority by title alone, allow self-approval or treat Dana as payer. **Success:** each row has a performer/owner; delegated approval and Finance execution are distinct; unclear roles trigger a question, not an invented delegation.

## Independent workplace practice - 55 minutes

**Situation:** Northstar's service requester wants to know whether a monthly amount permits Robin approval. **Role:** assistant preparing a controlled handover. **Inputs:** FA-S01, PR-S01/AP-S01/FUND-S01, P-01 and T03/T06. **Outputs:** (1) authority table for USD 5,000, USD 5,000.01, USD 14,400 and USD 20,000.01 net; (2) service RACI for request, approval, acceptance, invoice review and payment; (3) two control cards and a 100-word explanation of the annual approval basis.

Use 20 minutes on authority/calculations, 20 on matrix/control cards and 15 on explanation/checks. **Constraints:** no amount is rounded down to avoid a limit; Cora cannot approve her own PR; FUND-S01 remains separate from AP-S01. **Success:** exact boundary values route correctly and every proposed control has input, action, owner, output and stop condition.

## Exception/change - 20 minutes

**Fresh card L06-X:** Eli is unavailable when a USD 6,500 net computer-support request needs a decision today. Robin offers to approve “temporarily,” Dana proposes to receive the items herself, and no recorded delegation or funding confirmation is supplied. Create an exception/risk log and a response naming missing evidence and permitted next actions. Under current P-01 Robin's limit is USD 5,000; urgency does not change it. Identify the route through Jordan for recorded alternate authority and independent acceptance review; do not invent that either has been granted. Compare delaying release with a properly authorized alternative after review.

## Common errors and self-checks

Marking all participants R/A obscures accountability: narrow the task. Applying gross when policy states net misroutes an approval: write the basis beside the threshold. Treating funding as payment permission skips acceptance/invoice review: maintain separate statuses. Treating two columns with Cora's name as independence invents a second person: use one column. Giving a small team an assistant-invented “exception” defeats authority: escalate for an approved alternative control instead.

## Submission, feedback and revision

Submit goods/service RACI, authority table, three control cards, approval/audit record and L06-X response. Score internally out of 20: RACI clarity 4; correct value/authority 4; separation and alternatives 4; traceable evidence 4; clear exception communication 4. Full marks require accurate boundaries and actionable controls; use partial credit for a noncritical omission. Aim for 16/20 and no unresolved self-approval, invented delegation or false evidence. These are internal lesson criteria.

Use 30 minutes feedback with solutions to identify one role error and one evidence weakness. Use 30 minutes revision to preserve v0.1, create v0.2 and explain for two minutes why budget approval, funding and payment are distinct. If you still route an unauthorized approval, complete the remediation in solutions before L07.

## Recap, glossary and next connection

Assign work clearly, then verify authority independently. **RACI:** participation matrix. **Delegation:** recorded authority given under an approved process. **Segregation of duties:** separation of incompatible tasks. **Preventive/detective control:** check before an action versus identification of a problem. **Compensating control:** authorized alternative addressing a separation gap. **Audit trail:** reconstructable evidence/history. L07 applies these checks when preparing the actual simulated PR/PO packages.

## References and evidence check

Public relevant content read before drafting, accessed October 25, 2026: R1S06 GAO, [2025 Green Book](https://www.gao.gov/assets/gao-25-107721.pdf), OV2 and 10.14-10.23; R1S07 UK Government, [Global HR Design Principles 2024, NOVA RACI](https://www.gov.uk/government/publications/global-hr-design/global-hr-design-principles-2024-html). Dates, contexts and limitations are in the [[Sources/Part_A_Learning_Library/09_quality/research_r1.md|R1 register]]. US federal standards and UK HR conventions inform the concepts; all Northstar limits, task assignments and activity thresholds are simulated.
