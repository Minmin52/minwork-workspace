# B20 — Normalize the commercial offers

Version: 1.0 — authored lesson/solution; simulation evidence only | Library review: October 29, 2026 | US English

## 1. Identity, prerequisites and time

R5, week 18, global L36; prerequisite B19 and correct originals/clarification decisions. **300 minutes: reading 60, analysis 60, practice 120, feedback 30, revision 30.** This lesson compares fictional offers; no number is a market benchmark or authority to spend.

Inputs: [[Sources/Part_B_Learning_Library/05_shared/R5_goods_offers.md|goods originals]], [[Sources/Part_B_Learning_Library/05_shared/R5_services_offers.md|services originals]], [[Sources/Part_B_Learning_Library/05_shared/R5_release_and_method.md|method/TCO card]], [[Sources/Part_B_Learning_Library/05_shared/R5_correspondence.md|correspondence]], raw [[Sources/Part_B_Learning_Library/06_datasets/r5_goods_offer_inputs.csv|goods]], [[Sources/Part_B_Learning_Library/06_datasets/r5_services_offer_inputs.csv|services]] and [[Sources/Part_B_Learning_Library/06_datasets/r5_tco_assumptions.csv|buyer assumptions]]. Editable tools: [[Sources/Part_B_Learning_Library/07_workbooks/R5_Goods_Evaluation_Learner.xlsx|goods learner workbook]], [[Sources/Part_B_Learning_Library/07_workbooks/R5_Services_Evaluation_Learner.xlsx|services learner workbook]] and [[Sources/Part_B_Learning_Library/08_templates/T09_evaluation_and_moderation.md|T09]]. Preserve an untouched learner copy.

## 2. Objectives and workplace use

Convert EACH/PACK/currency prices and MONTH/VISIT/WORKER_HOUR quotes to the declared comparable scope; distinguish acquisition, economic TCO and project cash; reconcile included/excluded scope; show default-payment and gross-tax timing separately; and explain why an invalid or unresolved price blocks ranking. These tasks prevent a unit error or omitted resource from choosing the wrong supplier.

## 3. Retrieval — 10 minutes of analysis

Write the correct formula for USD per EUR conversion; explain why 20 computers is four packs of five; state the difference between existing-staff capacity and extra project cash; distinguish missing mandatory scope from a clarifiable original appendix. Check against R3/B19.

## 4. Opening problem

USD 640 each looks cheaper than USD 3,350 per pack, while EUR 515 each looks cheaper still. Cleaning rates 1150/month, 54/visit and 13/worker-hour appear incomparable. Headline rates conceal units, fixed charges, scope and payment requests. Your analysis must preserve the original units and translate them into one declared decision basis without inventing missing prices or supplier promises.

## 5. Explanation

**Normalization** means expressing different offers on the same quantity, scope, currency, horizon and tax basis. It does not mean rewriting what a bidder offered. Record the native rate, sale unit, pack size, required source quantity, fixed charges and scope evidence. If packs are indivisible, source quantity is whole packs; do not multiply 20 by a five-unit pack price. Compare a complete delivered kit, not a bare box. A missing mandatory license cannot be priced with a guessed buyer allowance. Hold pending permitted evidence clarification or record confirmed failure.

The fictional SG2 comparison rate is **1.10 USD/EUR dated December 8**. EUR amount×USD/EUR produces USD; multiplying USD allowances again would double-convert them. This is a fixed teaching convention, not observed FX. Tax is explicitly assumed 10% fully recoverable: net evaluated cost excludes it; gross cash adds it. Recovery date is unknown, so no immediate tax-recovery cash offset is assumed. A budget ceiling for net delivered acquisition is different from a three-year economic estimate.

Goods' price criterion uses three-year nominal **total cost of ownership (TCO)**: net acquisition + energy + preventive maintenance + contingent quality recovery + existing-staff deployment capacity + disposal − uncertain year 3 receipts. The [NZ TCO guide](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf), printed pages 3–4/7–9, supports a common lifecycle boundary and visible assumptions. The case values are buyer estimates, not supplier fees or measured failure probabilities. Do not add repair parts/labor/return transport again: they are bundled in warranty. Preventive cleaning/consumables and temporary-hire/alternative-room recovery are expressly separate. Internal deployment uses 8 fixed hours+0.4 hour/unit at USD 50/hour existing capacity; include economically once, exclude from extra project cash. Do not add depreciation or existing salary again.

Annual energy is quoted kWh/computer at 1000 usehours. Energy cost = quantity×years×annualkWh×USD/kWh. Useful life and common use must be the same across offers. Terminal receipts are uncertain estimates, not guaranteed supplier buybacks. Use the supplied ranges to test them, without invented precision/probability. This is nominal arithmetic, not discounted cash flow. A longer payment request is not a known saving without justified financing/timing assumptions.

For services compare **one complete 12-month/250-visit outcome**, not three years or the lowest rate. Two workers×two hours×250 visits =1000 worker-hours; the service window totals 500 elapsed hours. An hourly proposal needs explicit full-scope annual cap and resources/rework inclusion to be comparable. Price decomposition is not verified wage cost, profit or legal-compliance evidence. Fixed charges must be added once, and mobilization/fixed amounts are invoiced with accepted service under the published no-advance basis.

Default goods and services terms are 30 calendar days after receipt of a valid undisputed invoice, with acceptance a separate eligibility condition. G-B14 days and G-C60 days are requested alternatives; each original accepts the default at the same price. Log the request without changing evaluated cost or claiming approval. FranAP checks/matches, Eli approves eligible payment and Grace executes; Finance resolves any disputed due-date handling. The purchase recommendation is no payment authorization.

## 6. Workflow and spreadsheet checks

| Input/action | Owner | Output/check |
|---|---|---|
| Original IDs/appendices and CL decisions | Dana/evaluator | Immutable source table; G-C/S-C pending until documented permitted resolution. |
| Native units/quantity/charges/scope | Commercial analyst with technical/site owner | Comparable acquisition/full-year price; unit cancellation and all resources checked. |
| Published TCO card | Analyst/Finance | Economic and cash bridges; estimates separated from quoted charges. |
| Default terms/tax | Finance | Net comparison and gross cash schedule; no invented rate/recovery date. |
| Independent recalculation | Unaffected checker | One formula from each quote basis plus totals checked outside owning formula. |

In the learner workbook, **Assumptions!B4 is the single case selector**:1 preclarification, 2 clarified baseline, 3 unapproved volume; goods 4 hypothetical FX and 5 weights, services 4 weights. Read active drivers before interpreting results. Offers retain native inputs. Goods Cost/Service Price contains owning normalization; Evidence captures your assessments; Evaluation aggregates. Enter your independent recomputations in Summary!C17:C19 with explanations E17:E19. Do not force a rank while essential evidence is blank. Manual formulas/CSV plus T09 are an accessible alternative if no spreadsheet application is available.

## 7. Worked calculation

Harbor source units =20 complete computers÷5 computers/PACK=4 PACK. Acquisition =4 PACK×USD 3350/PACK+USD 250 delivery =USD 13,650 net. At assumed 10% recoverable tax, gross acquisition cash =13,650×1.10=USD 15,015. Interpretation: acquisition is below the net 14,500 ceiling; that does not establish all three-year costs are funded. Check: unit equipment price 3350/5=USD 670 each; 20×670+250=13,650 independently.

Separate training service example:3 workers×1.5 hours×200 visits=900 worker-hours. AtUSD 12/hour+USD 400 fixed, annual price=900×12+400=USD 11,200. Dividing 200×1.5 without workers would halve the labor quantity incorrectly. This example does not change NS-27's two-worker/two-hour proposals or scope.

Weak commercial note: “C is cheapest and offers 60 days, so saves money.” Improved: “Normalize C's original complete scope using the fixed published FX and buyer TCO assumptions. Record the 60-day request separately because default 30 days is accepted at unchanged price; no financing saving or approved exception is established.” Evidence and a common basis replace unsupported savings claims.

## 8. Mistakes to detect/correct

Inspect units beside every multiplication; a factor-of-five error often signals pack confusion. Reconcile every fixed charge once; an omitted or duplicated charge distorts comparability. Keep USD and EUR columns separate; only C's acquisition is EUR. Classify deployment as existing capacity, not a new supplier charge. Compare one-year cleaning scope and cap, not an uncapped hourly estimate. Do not overwrite missing costs with zero or label acquisition difference realized savings: no accepted delivery, paid invoice or validated benefits baseline exists.

## 9. Guided practice — 60 minutes of practice

**Situation/role:** commercial analyst on December 16 after authorized factual replies. **Inputs:** originals/CL records, goods CSV/TCO assumptions and goods learner tool. **Task:** normalize all three goods acquisitions, produce full three-year economic TCO and bridge each to forecast net project cash excluding existing capacity. Show every input/unit/formula/substitution/result and mark quote versus estimate. Start with Harbor's acquisition above; complete the other lines unaided. **Constraints:** three-year common horizon, no bundled repair double count, no invented financing/tax recovery. **Output:** model plus independent checks and 200 word interpretation. **Success:** source scope, unit/FX/tax and cash/economic distinctions are explicit; figures can be reproduced.

## 10. Independent workplace practice — 60 minutes of practice

**Situation/role:** analyst transferring to Cora's service case. **Inputs:** service originals/appendix/CL, services CSV/tool and SOW. **Task:** derive worker-hours, full-year price, net-budget headroom and gross annual cash envelope for each; reconcile monthly/visit/hourly bases to the same 250 visit outcome. Write a scope/payment note and a 90 second oral explanation of the hourly-versus-elapsed distinction. **Constraints:** retain annual cap/ordinary products/rework, no advance or automatic 3 year contract, no statutory wage conclusions. **Output:** normalized schedule with three independent checks, note and oral record. **Success:** a reviewer can reconcile rate→quantity→fixed charge→annual total and see unresolved conditions.

## 11. Exception/analysis — remaining 50 minutes of analysis

Before clarification, run the preclarification case and explain why affected offers cannot set the eligible minimum or rank. Test a copy with zero/missing acquisition or a text grade; record the diagnostic and decision hold, restore originals afterward. Separately analyze an original confirmed exclusion: explain why you cannot simply add a guessed license/product allowance. Draft a six-sentence escalation and identify owner/evidence needed. Sensitivity is not a cure for invalid baseline data.

## 12. Submission/criteria/feedback/revision

Submit source/version list, goods cost bridge, service normalization, independent checks, notes, oral record and exception log. Criteria: correct units/FX; complete common scope/horizon; exact fixed charges; estimates/capacity/cash separated; payment/tax qualified; invalid/pending input holds visible. Each calculation must include interpretation and reasonableness check.

**Feedback 30:** compare [[Sources/Part_B_Learning_Library/03_R5/B20_solutions.md|B20 solutions]], label each variance source, formula or judgment. **Revision 30:** repair the cause, recompute affected totals and save v2/change log. Do not patch only the displayed answer.

## 13. Recap/glossary/next

**Sale unit:** the quoted quantity basis. **Worker-hour:** one worker for one hour. **Economic cost:** resources consumed including existing capacity. **Project cash:** incremental cash flows under stated assumptions. **Nominal:** amounts added without discounting. B21 turns eligible comparable cost and evidenced merits into a documented score/moderation record.

## 14. Verified references

[NZ TCO guide](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf), October 2013, relevant lifecycle/boundary/schedule sections opened/read October 28–29, 2026. Exact units, rates, allowance ranges and terms come from simulated original offers and SG2-TCO-01/FX-01, not the guide or real market research. The [Microsoft SUMPRODUCT documentation](https://support.microsoft.com/en-us/excel/functions/sumproduct-function), Remarks, opened/read October 28–29, 2026, explains why nonnumeric inputs need independent guards; no current update date is displayed.
