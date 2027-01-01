# B05 — Compare three options over three years

Version 1.0 | Package verified October 28, 2026 | Global L21 | R3, week 11 | SIMULATED

## 1. Prerequisite and time

Prerequisite B04's complete-price and driver checks. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checking 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. Use anonymous planning options, not later RFx offers.

## 2. Objectives and workplace use

You will build a transparent three-year total cost of ownership (TCO) comparison for three options, explain its boundary, distinguish acquisition funding from whole-life resources and independently check representative calculations. You will recommend a planning preference with conditions rather than authorize an award.

## 3. Retrieval — 10 analysis minutes

Explain price versus supplier cost; list items bundled in the complete computer; identify what the buyer supplies; and calculate A's annual device operation from kWh and tariff. Name a double count to avoid.

## 4. Opening problem — 20 analysis minutes

The lowest initial acquisition may require more internal transition work; a higher acquisition may use less electricity and need fewer excluded consumables. If you choose only by purchase price, what resource effects are hidden? Sketch a timeline from acquisition through three years of use to exit. Put a source, owner and uncertainty label beside every proposed cost.

## 5. Explanation: compare the same service, not just the invoice

TCO adds relevant costs of acquiring, using and exiting an option within a defined boundary. A useful comparison states quantity, required performance, horizon, currency, tax, timing and exclusions. Include acquisition, operation, maintenance, quality-failure consequences, transition and end-of-life costs where relevant; deduct estimated residual receipts once. A purchase price alone may miss material differences. [R3-S08, NZ MBIE, whole-life categories and quality](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4).

Use a **common study period**: all options must supply the same required service for the same horizon. An asset's **useful life** is how long it is expected to serve; the **horizon** is how long this decision requires service. A shorter life may require replacement within the horizon; a longer life may leave terminal value. NIST's common-period method supports this distinction. Its federal facility rates/rules are not adopted here. [R3-S09, NIST HB135e2025, section 2.4.2](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf).

Our required core is **nominal, undiscounted economic TCO**: a simple sum of forecast monetary resource values, including existing internal capacity used. Future unit rates and FX are assumed unchanged unless a scenario says otherwise; that is a teaching assumption, not an inflation/market forecast. This is not NIST's discounted present-value result. No depreciation is added to acquisition, because that would count the asset twice. Prior sunk expenditure that cannot change with the decision is outside differential comparison, while a material common cost can be disclosed separately.

The NG-27 base is 20 complete computers for three years. Only C's acquisition components and delivery are EUR; operation, maintenance, quality allowances, transition, disposal and residual values are already USD. Translate acquisition at the simulated 1.10 USD/EUR. The 10% fully recoverable teaching tax is excluded from net economic TCO; actual recovery or funding is not established.

Maintenance covers expressly excluded consumables/logistics; hardware repairs are bundled in warranty. Quality allowance covers incremental temporary-support/recovery effects, using supplied low/base/high ranges rather than a made-up precise failure probability. Transition hours×USD 50/h value existing IT capacity. No extra supplier installation, salary or new headcount payment is assumed. Disposal/data handling and uncertain residual receipt are distinct exit items. These boundaries prevent the same work appearing twice.

Economic TCO, project cash and supplier commitment answer different questions. Capacity opportunity cost belongs in economic TCO but creates no extra cash in this case. Operating/quality/exit forecasts are not all committed supplier payments. The USD 14,500 ceiling covers initial net delivered acquisition; it does not fund or authorize all three years of economic costs. An economic preference remains conditional on technical feasibility, risks, funding and the later controlled process.

NS-27 remains a 12-month requirement. An isolated three-year service illustration might assume three successive annual renewal/reprocurement decisions at unchanged USD 14,250 per year, plus USD 300 one-time transition capacity and USD 200 final exit cost: 3×14,250+300+200=USD 43,250 economic resources. This is a labeled forecast assumption, not a three-year cleaning contract, guaranteed future rate or expansion of NS-27. The annual ceiling and each later approval remain separate.

Use [[Sources/Part_B_Learning_Library/08_templates/T02_cost_TCO_sensitivity.md|T02 cost, TCO and sensitivity template]] to record assumptions and checks; open its model example after your attempt.

## 6. Workflow and editable route

| Owner/input | Action | Output/check |
|---|---|---|
| Dana; Ava/Ben | Freeze 20-unit service basis, three-year horizon and current scope using [[Sources/Part_B_Learning_Library/05_shared/part_a_bridge.md\|bridge]]. | Assumption record; CH-01 extra five remain unapproved. |
| Dana: [[Sources/Part_B_Learning_Library/06_datasets/goods_tco_inputs.csv\|option inputs]], [[Sources/Part_B_Learning_Library/06_datasets/goods_price_breakdown.csv\|breakdown]], [[Sources/Part_B_Learning_Library/06_datasets/goods_estimate_ranges.csv\|ranges]], [[Sources/Part_B_Learning_Library/06_datasets/fx_assumptions.csv\|FX]] | Build acquisition; extend annual USD allowances; add transition and exit; subtract residual once. | Visible component formulas with sources and units. |
| Ben; Fran validates | Check bundle boundaries and estimates; independently reconstruct A and a foreign-currency line. | Check log; no arbitrary balancing item. |
| Dana | Compare three totals and initial acquisition against its ceiling separately. | Planning recommendation and unresolved conditions. |

Use [[Sources/Part_B_Learning_Library/07_workbooks/R3_TCO_Learner.xlsx|R3_TCO_Learner.xlsx]]: Inputs!C7:F31 contains source drivers (options A/B/C in D:F); Assumptions!D4 selects a case, initially 1 BASE. Active quantity D8, life D18, USD/EUR D28 and fixed horizon/ceiling/tax/date inputs D38:D42 show the active basis. Cost Build!C7:F42 is the single active component build. TCO!C7:H10 displays economic TCO, forecast project cash, acquisition, rank and ceiling result. Complete B/C derived cells; A is the labeled guided example. Use Checks!C6:F20. Do not type derived totals over formulas.

Manual route: for option i, acquisition=(quantity×native complete price+native fixed delivery)×FX_i; annual cost=quantity×3×(operation+maintenance+quality); capacity=hours×USD 50/h; exit=quantity×disposal; receipt=quantity×year 3 residual. **TCO=acquisition+annual cost+capacity+exit−receipt**. USD FX_i=1; C FX_i=1.10 for acquisition only. Calculate each component separately before summing. Reject missing inputs, nonpositive quantity/FX and invalid currency rather than using zero.

## 7. Worked option A — 30 analysis minutes

All inputs are from OPT-TCO-A-v1.0 and labeled planning estimates. Units and substitution:

| Component | Formula and substitution | USD |
|---|---|---:|
| Acquisition |20 computers×620/computer+200 delivery|12,600|
| Operation |20×3 years×45/computer-year|2,700|
| Maintenance |20×3×35|2,100|
| Quality scenario allowance |20×3×30|1,800|
| Transition capacity |12 hours×50/hour|600|
| Disposal/data handling |20×25/computer|500|
| Estimated residual receipt |20×50/computer, subtract once|−1,000|
| Nominal economic TCO |12,600+2,700+2,100+1,800+600+500−1,000|**19,300**|

Hand-check annual recurring totals:20×3×(45+35+30)=6,600. Acquisition plus recurring=19,200; capacity 600 and net exit−500 produce 19,300. This total exceeds acquisition because relevant use costs exceed exit receipts. It does not imply that 19,300 is an approved supplier commitment. Acquisition 12,600 is within the 14,500 net acquisition ceiling; funding for future resources still needs review.

Weak conclusion: “A is approved because it fits budget.” Improved: “A's initial acquisition estimate fits the ceiling; its three-year economic resources and evidence gaps require review. Compare all options before a planning preference.”

## 8. Common mistakes

Using acquisition as the entire TCO omits use/exit. Converting C's USD recurring amounts again overstates costs. Adding full repair maintenance over warranty doubles coverage. Subtracting both residual value and depreciation distorts the boundary. Calling an allowance a measured expected loss invents certainty. Multiplying fixed transition hours by 20 creates an unsupported driver. Check formula dimensions and one-time versus annual labels.

## 9. Guided practice — 45 minutes

**Role/situation:** Dana checks A before filling the comparison. **Inputs:** exact option CSVs above, worksheet sources and A worked table. **Task:** reproduce A's formulas, annotate each cost as price/estimate/allowance/capacity/uncertain receipt and perform the compact hand-check. Then construct C's acquisition translation and B's transition formula without full scaffolding. Add a boundary note identifying five double counts avoided. **Constraints:** no model workbook or expected-results CSV yet; unchanged 20-unit baseline. **Output:** **B05_guided_checks.md** and saved learner workbook. **Success:** A reproduces 19,300, dimensions visible, and other formulas use the correct currency/capacity basis.

## 10. Independent workplace practice — 55 minutes

**Role/situation:** analyst preparing a three-option planning comparison. **Inputs:** supplied input/breakdown/range/FX files; bridge; your guided workbook. **Task:** complete B/C component formulas and all three outputs; independently hand-check one non-A total from expanded terms; compare initial acquisition, economic TCO and major drivers. Write a concise conditional planning recommendation naming at least three evidence priorities and a reason an alternative could remain credible. **Constraints:** all options provide 20 complete units for three years; no payment, supplier commitment or guaranteed saving; no invented failure probabilities. **Outputs:** completed workbook and **B05_TCO_recommendation.md**. **Success:** three checked totals, initial acquisition ceiling separate from whole-life funding, visible sources and a supported conditional preference.

## 11. Exception — 20 minutes

**Input CH-B05:** the estimates of residual receipts are withdrawn because no resale evidence is available. All other inputs stay at base. **Role:** Dana. **Task:** calculate a zero-residual scenario for all three, state whether the planning preference changes and explain what evidence would justify reinstating a receipt. Do not add a disposal charge twice. **Output:** **B05_exception.md**. **Success:** noncash/accounting concepts not substituted for a receipt; decision consequence and uncertainty visible. This is sensitivity, not a change to actual bids.

## 12. Submission, feedback and revision

20 points: scope/assumptions 4; component arithmetic/formulas 6; independent checks 3; economic/cash/authority distinctions 4; recommendation 3. Use 30 feedback minutes with [[Sources/Part_B_Learning_Library/01_R3/B05_solutions.md|key]], then 30 revision minutes to fix the most material model/wording issue and rerun its independent check. Record before/after and evidence. Unresolved decision-changing unit/formula errors prevent reliance regardless of self-score.

## 13. Recap, glossary and connection

**TCO:** relevant whole-life resource comparison. **Horizon:** period requiring service. **Useful life:** expected asset service duration. **Residual/terminal value:** uncertain value remaining at an exit date. **Opportunity cost:** value of capacity used instead of an alternative use. **Nominal:** undiscounted forecast amounts under stated rate assumptions. B06 tests whether the planning preference survives changed volume, life and FX.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S08** — New Zealand Ministry of Business, Innovation & Employment, Government Procurement Branch, [Total Cost of Ownership: An introduction to whole-of-life costing](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4). 2013-10. Printed pp. 1-7, 9, 13-16 (PDF pp. 4-10, 12, 16-19): definition, cost categories, goods/services examples, quality, NPV, change, sunk costs.
- **R3-S09** — National Institute of Standards and Technology (NIST), [Life Cycle Costing Manual for the Federal Energy Management Program, NIST HB 135 e 2025](https://nvlpubs.nist.gov/nistpubs/hb/2025/NIST.HB.135e2025.pdf). 2025-08. Sections 2.4.2 (printed pp. 17-19); 3.2 / Figure 3-1 / 3.2.1 (pp. 24-26); 5.1.1 (p. 69); 8.2-8.3 (pp. 117-121); Appendix 17.2.1 (p. 251).
