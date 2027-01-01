# B07 — Explain payment timing and cash requirements

Version 1.0 | Package verified October 28, 2026 | Global L23 | R3, week 12 | SIMULATED

## 1. Prerequisite and time

Prerequisite B06. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checking 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. No payment schedule here authorizes an order, deposit or payment.

## 2. Objectives and workplace use

You will calculate default and requested acquisition-payment profiles, distinguish net economic TCO from incremental cash and commitment, identify advance-payment exposure and communicate a funding/authority issue. You will explain why later payment does not reduce an unchanged nominal amount or establish accounting profit.

## 3. Retrieval — 10 analysis minutes

Name a TCO resource that creates no extra cash in this case, an uncertain receipt, an uncommitted allowance and the part covered by the USD 14,500 acquisition ceiling. State why supplier-requested terms are not approved terms.

## 4. Opening problem — 20 analysis minutes

A manager sees B's lowest economic TCO and asks, “Can we pay its deposit now? C offers 60 days, so record a 60-day saving.” Identify which records would be needed to answer each question and which comparisons are being confused. Do not assume the recommendation, sourcing-plan approval or budget is a payment authorization.

## 5. Explanation

**Cash flow** tracks money entering/leaving in particular periods. Timing matters for liquidity: an organization may be profitable yet lack cash when an obligation falls due. A payment schedule therefore complements a cost comparison. It is not an accounting profit statement. [R3-S10, British Business Bank, cash flow and timing](https://www.british-business-bank.co.uk/business-guidance/guidance-articles/finance/what-is-cash-flow-how-do-you-manage-it).

Distinguish four questions. **Economic TCO** values all relevant resources, including existing internal capacity. **Incremental project cash forecast** includes extra payments/receipts caused by the project, excluding already-funded salary capacity here. **Supplier commitment candidate** is the priced scope that could become an obligation after proper authorization; in this planning case it is initial complete computers and fixed delivery, with zero separately committed maintenance. **Actual cash** requires payment/receipt evidence. Forecast operation/maintenance, contingent quality allowances and estimated resale are not actual or all committed cash.

The supplied capacity hours use existing IT salaries with no overtime/new headcount payment assumed. Subtracting that capacity from economic TCO produces this case's net project-cash forecast, but only because the other modeled components are assumed cash/contingency/receipt items. Label that forecast carefully: quality may not be spent and residual may not be received. Do not net an uncertain year 3 resale receipt against the initial supplier's invoice. Whole-life guidance distinguishes cost boundaries and timing; the calculation is not an instruction to pay. [R3-S08, NZ MBIE, whole-life costs and NPV distinction](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4).

Under simulated P-01 the default due-date clock is **30 calendar days after receipt of a valid undisputed invoice under the approved agreement**. Acceptance evidence is a separate payment-eligibility control. Do not reset the clock to acceptance automatically. For this calculation card, hypothetical receipt of the valid invoice and completion of acceptance both occur **January 8, 2027**; hence the default balance date is February 7. Hypothetical requested advance date is January 6, 2027. The dates are planning examples, not evidence an order was placed. B requests 20% advance and 30-day balance; C requests no advance and 60-day balance. Both departures remain **REQUESTED_UNAPPROVED**; default terms remain until proper exception authorization. Scope/funding, commitment authority and payment controls are separate.

Acquisition schedules are net plus the explicitly assumed 10% recoverable-tax cash. Recoverable tax can create a temporary funding need even though excluded from net economic TCO; no recovery timing is supplied. Do not invent it or offset gross cash immediately. Tax recoverability is a simulation, not a legal finding. **Gross cash=net cash×1.10**; advance plus balance must equal acquisition net, with corresponding gross checks.

Moving an unchanged amount later changes timing, not its nominal sum. Discounted present value can compare dated amounts only with a stated base date, rate and timing convention: present cost of an outflow at year t is cash/(1+r)^t. No rate is supplied or required here, so no discounted saving is claimed. NIST explains present-value and timing methods separately from our nominal sum. [R3-S09, sections 3.2 and 5.1.1](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf).

Reporting schemes also use different benefit labels. Scottish procurement guidance includes certain payment-term effects under its own categories; that does not make deferral a universal nominal TCO reduction. Northstar reports timing separately unless Finance validates a specific discount or financing effect. No such rate/discount exists in this card. [R3-S11, Scottish Government, BT12](https://www.gov.scot/publications/procurement-benefits-reporting-guidance/).

## 6. Workflow and workbook route

Inputs: [[Sources/Part_B_Learning_Library/06_datasets/cash_terms_inputs.csv|cash fractions/days]], [[Sources/Part_B_Learning_Library/06_datasets/goods_tco_inputs.csv|option costs]], your checked base model and [[Sources/Part_B_Learning_Library/05_shared/part_a_bridge.md|bridge/policy roles]]. Use [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Learner.xlsx|R3_TCO_Learner.xlsx]]. Select BASE at Assumptions!D4. Dates/tax/ceiling are Assumptions!D38:D42; payment inputs Inputs!C36:F41; six default/requested schedules TCO!C30:J36; economic/cash/acquisition outputs TCO!C7:H10; checks Checks!C6:F20.

| Owner | Action | Output/check |
|---|---|---|
| Dana | Confirm the same initial acquisition scope; derive advance and balance for each option. | Net payments sum to acquisition; gross sum equals net×1.10. |
| Dana; Fran checks | Add dates from valid invoice receipt, not assumed acceptance reset. | Default/requested profiles separately labeled; coincident dates stated. |
| Dana; Ben validates | Separate internal capacity from extra project cash; time annual forecasts and exit. | Cash bridge reconciles to economic TCO; uncertainty labels retained. |
| Fran; authorized approver | Review funding, requested exceptions, safeguards and authority. | Draft issue/condition record, no invented approval. |

Manual formulas: advance_net=acquisition_net×deposit_fraction; balance_net=acquisition_net−advance_net; each tax=net×0.10; gross=net+tax; balance_date=invoice_receipt_date+calendar_days. Validate deposit between 0 and 1, days nonnegative, cost/FX present. A blank fraction does not mean an authorized zero deposit. For a cash forecast by year: acquisition in year 0; per-year q×operation/maintenance/quality; exit cost and residual once in year 3; exclude internal capacity because no extra cash assumed.

## 7. Worked A profile — 30 analysis minutes

A acquisition USD 12,600, default deposit 0: advance=12,600×0=0; balance=12,600−0=USD 12,600. Tax cash=1,260; gross balance=**USD 13,860**, hypothetically February 7, 2027, 30 days after January 8 valid-invoice receipt. Requested A terms are identical; no nominal reduction arises.

A economic TCO 19,300 includes 600 existing capacity. Net project cash forecast=19,300−600=**USD 18,700**. Timeline: year 0 acquisition 12,600; year 1 operation 900+maintenance 700+quality allowance 600=2,200; year 2 same 2,200; year 3 same 2,200+exit 500−uncertain receipt 1,000=1,700. Check 12,600+2,200+2,200+1,700=18,700. This is a net forecast including contingency/uncertain receipt, not actual paid cash or a guaranteed funding draw. Initial gross invoice cash 13,860 is shown separately; future tax/recovery timing is not modeled.

Weak statement: “60 days creates a saving.” Improved: “The unchanged net amount moves to a later hypothetical date if approved, changing liquidity/exposure; nominal economic TCO is unchanged. A quantified financing effect would need Finance's rate and timing evidence.”

## 8. Common mistakes

Treating 20 as a fraction instead of 20%=0.20 creates an impossible deposit. Adding a deposit to full balance pays twice. Tax excluded from TCO is forgotten in acquisition cash. An uncertain residual is netted against day 0 supplier payment. Internal capacity is billed again as cash. Invoice receipt and acceptance clocks are conflated. Detect through payment-sum, gross/net, capacity bridge and date-basis checks.

## 9. Guided practice — 45 minutes

**Role/situation:** Dana prepares Fran's default profiles before discussing exceptions. **Inputs:** payment CSV, option inputs, BASE model, dates and worked A. **Task:** reproduce A; calculate B/C default net/gross acquisition profiles at 0 advance/30 days; state invoice receipt and acceptance happen to coincide in this card. Create columns default/requested/status and a check that advance+balance equals acquisition. Then begin B's requested deposit formula without completing its key values from a model. **Constraints:** all requested exceptions unapproved; tax recovery date unknown; no payment instruction. **Output:** **B07_guided_cash.md** and workbook. **Success:** scope and dates explicit; sums/gross checks valid; default terms distinguished from requests.

## 10. Independent workplace practice — 55 minutes

**Role/situation:** analyst briefing Finance about liquidity versus resource value. **Inputs:** exact cash/option CSVs, base outputs, dates and policy roles. **Task:** finish requested B/C profiles; prepare year 0–3 net project-cash forecasts for all three; reconcile each to economic TCO via internal capacity. Compare lowest acquisition, lowest economic TCO and lowest net project-cash forecast, explaining why rankings differ. Draft four proposed conditions/queries covering deposit exposure, invoice/acceptance evidence, tax funding and authority. **Constraints:** quality/exit remain forecasts; no financing saving, realized cash or approval invented; NS-27's annual scope unchanged. **Outputs:** completed workbook, **B07_project_cash.csv** and **B07_finance_note.md**. **Success:** six acquisition profiles, three annual cash reconciliations and a defensible conditional note.

## 11. Exception — 20 minutes

**Input M-B07:** a valid undisputed invoice is received January 8 under the default agreement, but acceptance evidence remains incomplete until February 10. A colleague proposes resetting due date to March 12 and paying B's requested advance immediately. **Role:** Dana. **Task:** draft a concise control response stating the original due-date basis, acceptance/payment-eligibility issue and escalation needed. Identify why neither a unilateral clock reset nor an unapproved advance is justified. **Output:** **B07_exception.md**. **Success:** no invented legal penalties, approval or acceptance; preserve dates/evidence and escalate overdue/eligibility conflict to Finance/authorized owner under the simulated agreement.

## 12. Submission, feedback and revision

20 points: schedule arithmetic 5; economic/cash bridge 5; dates/terms/tax 4; authority/risk 4; communication 2. Use 30 feedback minutes with [[Sources/Part_B_Learning_Library/01_R3/B07_solutions.md|key]], then 30 revision minutes fixing the most consequential cash/date error and repeating its sum check. Retain the first version. A payment instruction without authority or a decision-changing cash formula error must be corrected before reliance.

## 13. Recap, glossary and connection

**Liquidity:** ability to meet payments when needed. **Advance:** payment before the normal completion/invoice basis. **Deposit fraction:** share of acquisition paid in advance. **Gross:** including assumed tax cash. **Commitment:** authorized obligation, distinct from a forecast. **Present value:** discounted dated amount. B08 establishes benefits baselines without calling a funding limit, timing change or forecast an actual saving.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S08** — New Zealand Ministry of Business, Innovation & Employment, Government Procurement Branch, [Total Cost of Ownership: An introduction to whole-of-life costing](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4). 2013-10. Printed pp. 1-7, 9, 13-16 (PDF pp. 4-10, 12, 16-19): definition, cost categories, goods/services examples, quality, NPV, change, sunk costs.
- **R3-S09** — National Institute of Standards and Technology (NIST), [Life Cycle Costing Manual for the Federal Energy Management Program, NIST HB 135 e 2025](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf). 2025-08. Sections 2.4.2 (printed pp. 17-19); 3.2 / Figure 3-1 / 3.2.1 (pp. 24-26); 5.1.1 (p. 69); 8.2-8.3 (pp. 117-121); Appendix 17.2.1 (p. 251).
- **R3-S10** — British Business Bank, [What is cash flow and how do you manage it?](https://www.british-business-bank.co.uk/business-guidance/guidance-articles/finance/what-is-cash-flow-how-do-you-manage-it). Publication date not stated. What is cash flow?; Why is managing cash flow so important?
- **R3-S11** — Scottish Government and sector Centres of Procurement Expertise, [Procurement benefits reporting guidance March 2019, updated 17 June 2024](https://www.gov.scot/binaries/content/documents/govscot/publications/advice-and-guidance/2018/12/procurement-benefits-reporting-guidance/documents/procurement-benefits-reporting-guidance-march-2019/procurement-benefits-reporting-guidance-march-2019/govscot:document/Procurement%2Bbenefits%2Breporting%2Bguidance%2BMarch%2B2019%2B-%2B%2Bupdated%2B17.06.24.pdf). 2019-03; updated 2024-06-17 (landing page). Benefits lifecycle, printed pp. 4-5 (PDF pp. 4-5); Annex 1 BT1 pp. 8-9; BT12 p. 18.
