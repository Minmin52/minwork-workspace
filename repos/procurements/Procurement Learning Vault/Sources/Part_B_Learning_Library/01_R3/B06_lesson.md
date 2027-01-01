# B06 — Test volume, useful life and exchange rates

Version 1.0 | Package verified October 28, 2026 | Global L22 | R3, week 11 | SIMULATED

## 1. Prerequisite and time

Prerequisite B05's checked base TCO. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checking 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. Optional 40-unit extension is outside the core if attempted beyond these tasks.

## 2. Objectives and workplace use

You will vary material inputs without changing the comparison boundary, explain a ranking reversal, account for replacement/terminal value over a common three-year horizon and identify the evidence most valuable for a sourcing decision. You will distinguish a scenario from a forecast probability and a sensitivity result from approval of a scope change.

## 3. Retrieval — 10 analysis minutes

State B05's common quantity/horizon, which C costs are EUR, what residual means and why fixed transition is not multiplied by every computer. Explain why the lowest acquisition need not produce the lowest TCO.

## 4. Opening problem — 20 analysis minutes

A manager asks, “Will the preferred option stay cheapest if we need five more computers, replace them sooner or pay a different exchange rate?” List which quantities, fixed charges, annual amounts and exit values would change in each question. Label assumptions that cannot be guaranteed, including a future replacement at today's estimated price. CH-01's five extra computers remain unapproved.

## 5. Explanation

**Sensitivity analysis** tests how results respond when an uncertain input changes. Change one input first, holding others constant, so you can explain the cause. A **scenario** combines assumptions to examine a possible future. Neither exercise tells you how likely that future is. A **ranking reversal** occurs when the option with the lowest modeled cost changes; it signals dependence on assumptions, not that a live evaluation method may be altered retrospectively. NIST discusses one-variable, scenario and break-even analysis; we adapt the methods without its federal rates/rules. [R3-S09, NIST HB135e2025, sections 8.2–8.3](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf).

Volume changes variable acquisition and per-computer annual/exit amounts; fixed delivery and fixed initial transition stay constant only within the supplied teaching assumption. A supplier might actually quote different discounts or capacity limits; that needs new evidence. The base remains 20. The 25-unit CH-01 case is an unapproved request, and acquisition-ceiling flags must be recalculated. Optional 40 is a separately proposed second room, not an approved fact. A model ranking does not authorize either change.

Useful life differs from horizon. Keep three years of service. For **life 2**, replace the full batch at end of year 2 using the same simulated unit price/delivery/FX; add 25% of original transition capacity for repeat deployment. The original batch exits at year 2, the replacement at year 3 after one year. Pay disposal/data handling for both exits and use the supplied year 2 and year 1 residual values respectively. Three total service-years of annual allowances remain. No replacement purchase is currently authorized. For **life 4**, no replacement occurs within the three-year horizon, but use supplied higher terminal values after three years; do not add a fourth operating year. Common-period treatment prevents an artificially cheap two-year option from delivering only two years of a three-year need. [R3-S09, section 2.4.2](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf).

FX direction matters: C acquisition EUR amount×USD/EUR. A lower USD/EUR rate makes that EUR acquisition cheaper in reporting USD; the already-USD recurring/capacity/exit amounts do not change. Tested 0.95 and 1.25 are fictional scenarios, not exchange-rate predictions. A missing/nonpositive rate is invalid, not free acquisition.

A **break-even** input makes two modeled totals equal. If totals have the form variable rate×quantity+fixed amount, solve the equality, then test nearby whole units. The answer depends on constant prices, ranges, scope and feasibility. It is a useful question for market work, not a commitment to a different volume. Whole-life comparison should disclose assumptions and relevant uncertain drivers. [R3-S08, NZ MBIE, change and cost-boundary discussion](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4).

Use [[Sources/Part_B_Learning_Library/08_templates/T02_cost_TCO_sensitivity.md|T02 cost, TCO and sensitivity template]] to record assumptions and checks; open its model example after your attempt.

## 6. Workflow and workbook binding

Use [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Learner.xlsx|R3_TCO_Learner.xlsx]]. Assumptions!D4 selects case 1–7: BASE; VOL-25-CH01; VOL-40-OPTIONAL; LIFE-2; LIFE-4; FX-095; FX-125. Active values are quantity D8, useful life D18 and USD/EUR D28. The single active build is Cost Build!C7:F42. Reusable life/option coefficients are Cost Build!C47:J56; the simultaneous scenario summary is TCO!C17:J24. Checks!C6:F20 tests components, horizon, coefficients and ranks. Supplied drivers remain at Inputs!C7:F31. Preserve a BASE copy before scenario work.

| Owner/input | Action | Output/check |
|---|---|---|
| Dana: base model and source CSV | Reproduce BASE first; list one changed input for each scenario. | Scenario log with held-constant assumptions. |
| Dana; Ben validates | Calculate 25-unit, life 2, life 4 and FX cases from the same model. | All options still deliver the same three-year service. |
| Dana; Fran reviews | Independently expand one changed case and compare with grid. | No parallel hand-edited forecasts; arithmetic agreement. |
| Ava/Ben/Fran | Review volume/funding, life evidence and FX assumptions. | Conditional action, not approval inferred from rank. |

Manual formulas: life 3/4 TCO = acquisition + q×3×(operation+maintenance+quality) + initial transition + q×disposal − q×applicable terminal value. For life 2 add a second acquisition and 0.25×initial transition, use 2×q×disposal, and subtract q×(salvage_year 2+salvage_year 1). Validate quantity as positive integer; FX positive; life only 2/3/4; source costs present and nonnegative where required. Blank is not zero. Keep the same currency treatment as B05.

## 7. Explicit guided reversal demonstration — 30 analysis minutes

This is a fully shown sensitivity demonstration; the independent life/volume answers remain for your attempt. B05's checked base B total is USD 16,550. C's USD non-acquisition components net to 3,300+3,800+500−1,200=USD 6,400. Its acquisition native amount is EUR 10,300. Therefore C total as a function of rate f is **10,300 f+6,400**. At f=1.10:11,330+6,400=17,730; B is lower by 1,180. At f=0.95:9,785+6,400=**16,185**; C becomes lower than B by 365. A stays 19,300 because its inputs are USD.

Break-even FX:10,300 f+6,400=16,550; f=(16,550−6,400)/10,300=**0.9854369 USD/EUR**. Check at 0.98 C=10,094+6,400=16,494, below B; at 0.99 C=10,197+6,400=16,597, above B. These nearby tests verify direction. The scenario is plausible as a mathematical teaching range; no current-market probability is asserted. Finance should investigate rate exposure before relying on a narrow preference.

For volume methodology, A at life 3/base FX has variable coefficient 620+3×(45+35+30)+25−50=USD 925/computer and fixed amount 200+600=USD 800. Thus TCO-A(q)=925 q+800; at q=20 it gives 19,300. Independently construct B/C coefficients and test them against your checked base before using them for volume.

## 8. Common mistakes

Reducing useful life to 2 and counting only two years understates the required service. Replacing at year 2 but forgetting the replacement's year 1 terminal value misstates exit. Life 4 does not mean four operating years. Converting all C costs with FX double translates USD. Keeping the acquisition ceiling flag unchanged at q=25 hides funding effects. Calling low/high bounds a 95% confidence interval invents probabilities. Detect by timelines, dimensions, parameter-change logs and independent expanded checks.

## 9. Guided practice — 45 minutes

**Role/situation:** Dana tests whether an exchange-rate assumption could change the planning preference. **Inputs:** option CSV, [[Sources/Part_B_Learning_Library/06_datasets/goods_estimate_ranges.csv|ranges]], [[Sources/Part_B_Learning_Library/06_datasets/fx_assumptions.csv|FX assumptions]], checked base workbook and worked example. **Task:** reproduce FX-095, calculate the break-even rate, test 0.98/0.99 and write a concise interpretation including which costs remain USD. Then construct A's volume coefficient yourself and check q=25 without using the scenario grid answer. **Constraints:** no live criteria changes, no rate forecast or approval claim. **Output:** **B06_guided_sensitivity.md** and workbook. **Success:** reversal explained by changed acquisition only; independent hand-check and uncertainty stated.

## 10. Independent workplace practice — 55 minutes

**Role/situation:** analyst preparing a robustness note. **Inputs:** checked base, exact option drivers including year 1/year 2/life 4 residuals and replacement fraction; scenario IDs above; bridge. **Task:** calculate all three options for VOL-25-CH01, LIFE-2, LIFE-4 and FX-125; compare ranks and initial acquisition ceiling. Derive B/C life 3 volume coefficients, solve their break-even quantity and test the neighboring whole units. Prioritize three validation questions and explain why different options could be credible under different evidence. **Constraints:** three-year service fixed; unchanged prices/FX outside each scenario explicitly assumed; extra five unapproved; no replacement commitment. **Outputs:** completed workbook and **B06_robustness_note.md**, including one expanded non-base hand calculation. **Success:** all required scenarios reconcile, reversal/threshold reasoning is clear and scope/funding limits remain visible.

Optional extension outside core: use VOL-40-OPTIONAL to test a proposed second room, label extra time and no approval. The provided key covers it; it is not required to complete the 55-minute core task.

## 11. Exception — 20 minutes

**Input CH-B06:** a draft grid treats blank FX as 0, uses life 2 without replacement, and claims “C's low-cost range is 95% likely.” **Role:** Dana. **Task:** correct the three errors and calculate one combined stress comparison: B uses all supplied high cost bounds and low salvage; C uses all low cost bounds and high salvage, at base volume/life/FX. Explain why this deliberately uneven stress is a question, not a fair new base or confidence estimate. **Output:** **B06_exception.md**. **Success:** invalid input held, common horizon repaired, combined assumptions labeled and no invented probability.

## 12. Submission, feedback and revision

20 points: parameter/boundary control 4; scenario arithmetic 6; break-even/checks 4; interpretation/authority 4; communication 2. Use 30 minutes with [[Sources/Part_B_Learning_Library/01_R3/B06_solutions.md|key]], then 30 to repair one material assumption/formula and rerun BASE plus its affected scenario. Record evidence, consequence and unresolved question. A ranking-changing error must be fixed before reliance.

## 13. Recap, glossary and connection

**Sensitivity:** effect of an input change. **Scenario:** stated combination of assumptions. **Break-even:** equality point under a model. **Ranking reversal:** preferred modeled option changes. **Robustness:** how well a conclusion survives plausible assumptions. **Terminal value:** value at horizon exit. B07 adds dated cash requirements without confusing timing with a reduction in nominal economic TCO.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S08** — New Zealand Ministry of Business, Innovation & Employment, Government Procurement Branch, [Total Cost of Ownership: An introduction to whole-of-life costing](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4). 2013-10. Printed pp. 1-7, 9, 13-16 (PDF pp. 4-10, 12, 16-19): definition, cost categories, goods/services examples, quality, NPV, change, sunk costs.
- **R3-S09** — National Institute of Standards and Technology (NIST), [Life Cycle Costing Manual for the Federal Energy Management Program, NIST HB 135 e 2025](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf). 2025-08. Sections 2.4.2 (printed pp. 17-19); 3.2 / Figure 3-1 / 3.2.1 (pp. 24-26); 5.1.1 (p. 69); 8.2-8.3 (pp. 117-121); Appendix 17.2.1 (p. 251).
