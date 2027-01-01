# T03 - Process map, RACI and authority

Version 1.0 | October 25, 2026 | **SIMULATED policy, roles and limits** | [[Sources/Part_A_Learning_Library/07_templates/template_library.md|Index]]

Use the common header. Map the work before assigning roles. Each arrow should have an output that becomes the next step's input. A process map explains flow; a RACI explains participation; an authority matrix states who can authorize a specific action. They answer different questions.

## Blank process map

| Step / input | Action and responsible role | Output / next step | Required check | Stop/escalation route |
|---|---|---|---|---|
| — | — | — | — | — |

**Instructions:** Step/input names the source triggering work; action says what a role does; output identifies a record; check states the condition for proceeding; stop route identifies owner and unresolved evidence. Add exception branches rather than forcing every case down a happy path.

## Completed goods flow

| Step/input | Action/role | Output/next step | Check | Stop/escalate |
|---|---|---|---|---|
| Ava's need + FA-G01 | Ava prepares clear PR | PR-G01 to approval | 20 each; net USD 13,900; budget USD 14,500 | Missing scope to Ava/Ben |
| PR-G01 | Eli authorizes budget/commitment | AP-G01 to Dana | Full commitment within delegated limit; no self-approval | Conflict/absence to Jordan via recorded delegation |
| PR/AP/FUND/FA | Dana checks release conditions and issues | PO-G01 to Cedar | Scope, agreement validity, permitted route, remaining ceiling, totals | Gap to agreement owner; no dispatch |
| PO + delivery | Ben counts, inspects and tests | GR-G01 to AP | 18 accepted, 2 rejected on November 16 | EX-G01 hold; no invented receipt |
| INV-G01 + receipts | Fran matches | Held invoice pending GR-G02 | Quantity, price, tax, identity and duplicates | Iris/Cora/Dana as relevant |
| GR-G02 + review | Iris confirms hold resolution | Eligible invoice pack to Finance | Cumulative 20 accepted, same price | Evidence gap remains held |
| Eligible pack | Eli approves payment; Grace executes | Payment status and audit record | Correct verified payee and no duplicate | Treasury hold if change unresolved |

This original simplified map uses the document sequence illustrated by [SAP's P2P lesson](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc). The named roles and release rules are P-01.

## Blank RACI

R = performs work; A = answerable owner; C = consulted; I = informed. This template uses one A per row, at least one R, and `R/A` where one role both acts and owns that step. A role may be blank where no participation is needed. Define actual authority separately. These tool definitions follow the [UK Government's NOVA RACI explanation](https://www.gov.uk/government/publications/global-hr-design/global-hr-design-principles-2024-html), applied here as a teaching convention.

| Task/output | Requester | Technical/service owner | Buyer | Budget approver | AP | Treasury | Master custodian | Control reviewer |
|---|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — | — |

**Instructions:** Task is narrow enough for one owner; columns name roles, not departments alone; mark participation; then verify no incompatible duties or missing approver. Split `approve payment` and `execute payment` if a combined row hides the control.

## Completed RACI excerpt

| Task/output | Ava | Ben | Dana | Eli | Fran | Grace | Hugo | Iris |
|---|---|---|---|---|---|---|---|---|
| Prepare PR-G01 | R/A | C | C | I | — | — | — | — |
| Approve aggregate commitment AP-G01 | C | C | C | R/A | I | — | — | — |
| Release PO-G01 | I | C | R/A | I | I | — | — | — |
| Record goods tests/acceptance | I | R/A | I | — | I | — | — | — |
| Register/match invoice and flag hold | — | C | C | I | R/A | I | — | C |
| Review duplicate/hold resolution | — | C | C | I | R | I | — | A |
| Approve eligible payment | — | — | — | R/A | C | I | — | C |
| Execute approved payment | — | — | — | A | I | R | — | C |
| Verify proposed master change | — | — | C | — | I | I | R | A |

For services, Cora replaces Ava as requester and Ben as service-performance recorder; she still cannot approve her own PR. When copying the table, use one Cora column with both functions stated, rather than two columns that suggest two independent people. Supplier performance evidence must support her acceptance. The RACI is a communication aid; it does not replace P-01 or the approval evidence.

## Blank authority matrix

| Decision | Value basis / limit | Authorized role | Exclusions/conflicts | Evidence required | Escalation |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

**Instructions:** Decision distinguishes need, commitment, PO release, master change and payment; basis states net/gross, currency, aggregation and dates; authorized role cites policy; exclusions prevent self-approval; evidence points to a dated authorization; escalation identifies who resolves uncertainty.

## Completed P-01 authority matrix

| Decision | Basis/limit | Role | Restriction | Evidence | Escalation |
|---|---|---|---|---|---|
| Commitment up to USD 5,000 | Net delivered aggregate commitment | Robin | Cannot approve own request | Dated approval and funding confirmation | Eli or recorded authorized alternate |
| Commitment over USD 5,000 through USD 20,000 | Same basis, all months/options committed | Eli | Conflict handled through Jordan; no invented delegation | AP-G01 USD 13,900 / AP-S01 USD 14,400 | Jordan |
| Commitment above USD 20,000 | Same basis | Jordan | Appropriate conflict handling required | Recorded approval | Seek documented alternative authority |
| PO release | Within approved commitment and framework route | Dana | Cannot approve budget or pay | PR/AP/FUND/FA + PO version | Agreement/budget owner |
| Master change | No monetary threshold substitutes for verification | Hugo verifies; Iris releases | Neither AP nor Treasury changes bank data | Independent confirmation/review | Internal incident owner if suspicious |
| Payment | Eligible amount/evidence | Eli approval; Grace execution | Separate from AP registration | Approved finance handover | Iris/Finance |

Control reasoning: no one should control incompatible authorization, custody and recording without an approved alternative control. GAO explains this principle and the need for alternatives where separation is impractical ([2025 Green Book, 10.21-10.23](https://www.gao.gov/assets/gao-25-107721.pdf)). A learner must not invent a compensating control or temporary delegation to solve staff absence.
