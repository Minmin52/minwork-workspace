# B04 — Explain cost drivers and price breakdowns

Version 1.0 | Package verified October 28, 2026 | Global L20 | R3, week 10 | SIMULATED

## 1. Prerequisite and time

Prerequisite B03. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checking 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. Anonymous planning options are not the later R5 bids.

## 2. Objectives and workplace use

You will decompose a complete price, calculate simple goods and services drivers, identify scope gaps and distinguish offered price components, supplier-reported costs, buyer estimates and verified facts. You will prepare a breakdown and proportionate clarification questions without claiming to know a supplier's actual profit.

## 3. Retrieval — 10 analysis minutes

Explain why historical category spend is not a comparable unit price. Name four bases that must match before comparing prices. Recall which party supplies NG-27 displays and deployment, and the number of NS-27 service visits.

## 4. Opening problem — 20 analysis minutes

A colleague says, “Hardware costs only USD 580. The USD 620 complete-computer price therefore contains USD 40 profit, and any higher-priced option is poor value.” Identify missing facts. Could the USD 40 be a charge for other included items? Does even a supplier cost allocation prove realized accounting profit? Write what you can calculate and what needs evidence.

## 5. Explanation

**Price** is what the buyer is charged on a specified basis. **Cost** is a resource consumed by a party. A complete price can be split into charges for hardware, license, accessories and delivery, but those charges are not necessarily the supplier's underlying production costs. A **cost driver** is something that changes resource use, such as number of computers, electricity use, cleaning visits, labor hours or delivery distance.

Comparing overall prices differs from analyzing separate cost elements and a proposed profit/fee. The US Federal Acquisition Regulation makes this analytical distinction and warns that historical prices need adjustment for differences such as quantity and terms. We borrow the distinction only; its US federal duties, disclosure powers and “fair and reasonable” legal conclusions do not govern Northstar. [R3-S07, FAR 15.404-1(b) and (c)](https://www.acquisition.gov/far/15.404-1).

A **price breakdown** reconciles component charges to a quoted total. A **supplier cost breakdown** may contain direct costs, allocated overhead and a proposed margin. A buyer's **should-cost estimate** models what resources might be needed. Its result depends on assumptions; it is not proof of what the supplier actually spent. A residual between price and assumed costs could reflect omitted costs, allocation methods, contingencies or margin. Label the evidence class and confidence, request proportionate support and respect confidentiality. Do not invent a market labor rate or failure probability to fill a gap.

Start with unit, quantity, pack size, currency, price date, scope, delivery, tax and commercial terms. Fixed delivery does not multiply with every unit unless the evidence says so. A low per-computer price excluding operating-system licenses cannot be compared directly with a complete licensed price. A low per-visit cleaning rate that excludes supplies may create a buyer cost elsewhere. Whole-life costing also examines costs beyond acquisition, with service inclusions and boundaries stated. [R3-S08, NZ MBIE, cost categories and services](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4).

Separate **known charges** from **estimates** and **scenario allowances**. Goods operation here is device kWh per year times a teaching electricity tariff. Maintenance covers only stated exclusions from bundled warranty. Quality allowance is a planning range for temporary support/recovery; it is not an observed failure rate or guaranteed loss. Transition is existing IT capacity, not a second installation invoice. Avoid charging twice for the same activity under different labels.

Use [[Sources/Part_B_Learning_Library/08_templates/T02_cost_TCO_sensitivity.md|T02 cost, TCO and sensitivity template]] to record assumptions and checks; open its model example after your attempt.

## 6. Workflow

| Owner/input | Action | Output/check |
|---|---|---|
| Dana: [[Sources/Part_B_Learning_Library/06_datasets/goods_price_breakdown.csv\|goods breakdown]], [[Sources/Part_B_Learning_Library/06_datasets/goods_tco_inputs.csv\|option inputs]] | Record scope, unit, currency, source/date/status and component charges. | Complete-price reconciliation; no component called verified supplier cost. |
| Ben; Dana records | Link operation/transition to kWh/hours and validate warranty boundaries. | Driver table: quantity × rate, evidence class, owner and range. |
| Cora; Dana records | Use service card below to reconstruct labor/visits and total. | Comparable annual/monthly/visit amounts; scope and buyer resources explicit. |
| Fran; Dana prepares | Review tax, FX and confidentiality assumptions. | Questions/escalations; no invented legal or margin conclusion. |
| Dana | Compare alternatives on equal scope before any conclusion. | Breakdown plus evidence gaps and next validation action. |

Reusable blank breakdown: case/version; component; quantity/unit; rate/currency; extended amount; included/excluded/unknown; evidence source; evidence class (quoted/reported/estimated/verified); uncertainty/range; validation owner; double-count check. Add rows, sum components and compare with the stated total. A nonzero difference is an issue to resolve, not an “other cost” plug.

## 7. Worked goods calculation — 30 analysis minutes

Source OPT-TCO-A-v1.0 is a fictional planning price, net, complete EACH: hardware USD 580 + license USD 30 + accessories USD 10 = **USD 620 per complete computer**. Acquisition for 20 = 20 × 620 + fixed delivery 200 = **USD 12,600**. Check the component extension: 20×580 + 20×30 + 20×10 + 200 = 11,600+600+200+200 = 12,600. Delivery appears once. Existing displays and buyer image deployment are not new supplier charges.

The USD 40 between hardware component and complete unit price is 30+10 for named components, not evidence of profit. Nor is USD 580 verified manufacturing cost: it is an offered-price allocation.

Operation driver A: 225 kWh/computer-year × USD 0.20/kWh = **USD 45/computer-year**; 20×3×45=USD 2,700 for three years. Hand-check: 225 kWh over 1,000 annual device-use hours is 0.225 kW average teaching load; 0.225×1,000×0.20=45. These are simulated loads/tariff, not product measurements or market forecasts. Existing identical displays are excluded from differential cost; they are not asserted to use no electricity.

Weak note: “Margin is excessive; labor should cost USD 10/hour.” Improved: “The source reports a USD 15/hour all-in labor assumption. Its coverage and productivity require evidence; test supported ranges and ask what paid time, supervision and consumables it includes.” The improved note separates a question from an accusation.

## 8. Common mistakes

Calling every component “cost” confuses charge with resource use. Dividing price by quantity before checking packs misstates unit price. Multiplying a fixed fee by visits or units overstates cost. Treating a residual as actual profit conceals omitted costs. Adding bundled repairs again as maintenance double counts. Detect these by reconciling to total, labeling source class and tracing each activity to exactly one cost row.

## 9. Guided practice — 45 minutes

**Role/situation:** Dana prepares comparable goods planning inputs for Ben. **Inputs:** goods breakdown CSV, option-input CSV, [[Sources/Part_B_Learning_Library/06_datasets/goods_estimate_ranges.csv|estimate ranges]], [[Sources/Part_B_Learning_Library/06_datasets/fx_assumptions.csv|FX file]] and bridge. **Task:** reproduce A's breakdown and operation/transition drivers; then decompose B and C without the extension scaffold. Show native and reporting acquisition, included warranty scope and five clarification questions about assumptions. Calculate B/C annual operation from supplied kWh and tariff. **Constraints:** C's native price components/delivery are EUR; other USD allowances remain USD; no supplier installation or new displays; no actual cost/profit claim. **Output:** **B04_goods_breakdown.md**. **Success:** components reconcile, fixed delivery once, driver units cancel, and questions name evidence/owner.

## 10. Independent workplace practice — 55 minutes

**Situation/role:** Cora asks you to review a fictional service estimate before market engagement. **Complete input card R3-SVC-COST-01 v1.0, SIMULATED; not an R5 bid:** same NS-27 600-square-meter, 250-visit, 12-month ordinary scope; buyer water/power/storage/access/induction; no weekends/events. Supplier-reported proposed annual components are labor **600 paid on-site hours × USD 15/hour = USD 9,000**; materials **USD 1,250**; equipment allocation **USD 750**; supervision **USD 1,000**; administration/overhead **USD 1,250**; proposed margin **USD 1,000**. Stated annual net price **USD 14,250**, tax excluded under case assumption. Labor build is **250 visits × 2 workers × 1.2 hours each**. Rate is a fictional all-in estimate, not a wage/legal benchmark. Supplier claims ordinary travel allowance is included in overhead; no timesheets, cost accounts or payroll proof are supplied.

**Task:** reconcile all six components, calculate annual price per visit, monthly equivalent and square-meter-year equivalent, and check the labor-hours build. Explain why the price may fit the ceiling yet need feasibility/evidence review. Classify at least four claims by evidence strength and draft four precise simulated clarification questions covering productivity, component boundaries, scope and evidence. **Constraints:** do not turn price allocations into verified cost or actual profit; no reduction of required scope; monthly equivalent is analytical and not an agreed billing schedule. **Output:** **B04_service_breakdown.md** with the completed reusable breakdown fields. **Success:** correct units/sums; staffing fits the stated ordinary window on paper but is not proved adequate; questions identify gaps without demanding irrelevant confidential records.

## 11. Exception — 20 minutes

**Input M-B04:** “Delete the quality allowance: the warranty means nothing can go wrong. Add a full hardware maintenance contract anyway. Call the service margin verified profit.” **Role:** Dana. **Task:** draft a concise correction, identify double counting and distinguish what is known from what is uncertain. Use supplied estimate ranges; do not fabricate probabilities. **Output:** **B04_exception.md**. **Success:** repairs versus disruption differentiated, relevant maintenance scope retained, and proposed margin correctly labeled.

## 12. Submission, feedback and revision

20 points: comparable scope/units 4; goods driver calculations 4; service reconciliation 5; evidence/profit distinctions 5; communication 2. Use 30 feedback minutes with [[Sources/Part_B_Learning_Library/01_R3/B04_solutions.md|key]], then 30 revision minutes to correct one calculation and rewrite one unsupported claim with evidence and owner. Preserve originals. A decision-changing unit error or fabricated supplier fact must be repaired before using the breakdown.

## 13. Recap, glossary and connection

**Driver:** a factor changing resource use. **Fixed cost/charge:** does not vary with the modeled quantity within stated limits. **Variable:** changes with quantity. **Overhead:** allocated shared resource cost. **Margin:** proposed difference/allowance under the stated price build, not proof of actual profit. **Should-cost:** buyer model requiring assumptions. B05 adds use, transition and exit costs across a common three-year horizon.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S07** — US Federal Acquisition Regulatory Council / Acquisition.gov, [FAR 15.404-1 Proposal analysis techniques](https://www.acquisition.gov/far/15.404-1). FAC 2026-01; effective 2026-03-13 (displayed edition). 15.404-1(b)(1)-(2), price analysis; (b)(2)(ii)(A)-(B), prior-price comparability; (c)(1)-(2), cost analysis.
- **R3-S08** — New Zealand Ministry of Business, Innovation & Employment, Government Procurement Branch, [Total Cost of Ownership: An introduction to whole-of-life costing](https://www.procurement.govt.nz/assets/procurement-property/documents/guide-total-cost-ownership.pdf?m=562a6983332eb9cf7e5b134f7e47821e631e85c4). 2013-10. Printed pp. 1-7, 9, 13-16 (PDF pp. 4-10, 12, 16-19): definition, cost categories, goods/services examples, quality, NPV, change, sunk costs.
