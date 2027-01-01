# L14 - Demand, lead time, options and the initial timeline

Version 1.0 | R2: Needs, stakeholders and acceptance | Prerequisite: L13 | Core time: 300 minutes

All quantities, dates and option cards are **SIMULATED**. Use the latest [[Sources/Part_A_Learning_Library/05_shared/case_brief.md|NG-27/NS-27 case]], [[Sources/Part_A_Learning_Library/06_datasets/annex_closure_calendar.csv|NS-CAL-01]], and [[Sources/Part_A_Learning_Library/07_templates/template_library.md|T07/T09]]. These are planning drafts, not orders or finished sourcing decisions. Keep [[Sources/Part_A_Learning_Library/04_R2/L14_solutions.md|solutions]] closed until feedback.

## Objectives and time

You will calculate net need from usable supply; distinguish minimum order quantity (MOQ) from order increment/pack size; plan backward from required use and check forward; identify service-capacity dependencies; and frame make/buy/lease options as hypotheses needing evidence. These support a feasible request quantity and a reviewable initial readiness plan.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Demand, order constraints, time and preliminary options |
| Analyze | 60 | Retrieval 15; opening 20; worked schedule/options 25 |
| Produce/practice | 120 | Guided calculations 45; independent plans 55; earlier-use exception 20 |
| Feedback | 30 | Check quantities, calendar arithmetic and assumptions |
| Revise/explain | 30 | Revise plan and explain a trade-off |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

State NS-27's service term, calendar and scope. Why are 250 visits different from 500 visit-window hours or a staffing requirement? What does a goods functional test add beyond receipt? Check: 261 weekdays less 11 closures gives 250 visits; two-hour windows give 500 window-hours but headcount/capacity must be validated. Recall which technical and funding facts remain open for NG-27.

## Opening problem - 20 minutes

Ava needs functioning seats on January 11. A colleague requests supplier arrival January 11, forgetting deployment/testing. Another buys 25 computers because the source says “MOQ 5,” even though each-unit supply is permitted and confirmed demand is 20. These are planning failures that can create a late start or unnecessary stock without any arithmetic mistake.

Weak plan: “Order as soon as possible; supplier takes two weeks.” Improved: “Work backward from January 11 at 09:00 through handover, contingency, testing/deployment and supplier lead time; confirm approvals, staffing and capacity before releasing.” The improved plan shows what must be true to use the equipment.

## Demand and usable supply

**Demand** is the required volume of usable goods or service over a defined period. **Gross need** is the total demand before existing suitable supply. **Net need** deducts confirmed usable supply available when needed; it is not a reason to deduct unsuitable or double-allocated stock.

NG-27: `20 seats × 1 computer/seat = 20 gross computers`. No usable spares meet the application need, so `20 − 0 = 20 net computers`. Two old web-only units do not reduce that number. Existing displays are a separate buyer-provided input, not computers. A stock label “two available” would require condition, compatibility, allocation and availability checks before deducting two.

Services require volume and capacity thinking. NS-27 has 250 scheduled visits, not 250 units of inventory to store. Ask whether people, supervision, equipment, access and rework capacity support the required schedule. Two possible events per month would be `2 × 12 = 24 possible event occasions` if all occur, but the case has not confirmed visits, areas or hours for them. Do not add 24 free visits or convert the possibility into approved baseline demand.

## MOQ is not a pack increment

MOQ is the smallest quantity a supplier will accept for an order; lead time describes the order-to-delivery interval in the cited glossary. [R2S08: CIPS, *Glossary of Terms*](https://1prd-dxp.cips.org/intelligence-hub/glossary-of-terms). Clarify the units and start/finish events in the actual record.

An **order increment** says which quantities may be ordered after the minimum is met. A **pack size** states the base units in one purchase pack. These constraints can differ. NG-27 has MOQ **5 computers, supplied as individual units**; it does not say every order must be a multiple of five.

| Hypothetical need | Confirmed ordering constraint | Purchase and check |
|---|---|---|
| 23 computers | MOQ 5 EACH; any whole each quantity at/above 5 | 23 EACH is permitted: 23 ≥ 5; no forced surplus |
| 23 computers | Sealed packs of 5, whole packs only | `23/5 = 4.6`, round up to 5 packs = 25; surplus 2 |
| 3 computers | MOQ 5 EACH; each-unit supply | Minimum 5, surplus 2; ask about an alternative/approved need rather than automatically overbuy |

The 23-unit examples are separate teaching changes, not approved NG-27 demand. R0 Q-B's pack rule is not NG-27's MOQ rule. If two unnecessary computers cost an illustrative USD 600 each, `2 × 600 = USD 1,200` of goods cost would be added before charges. That is an instructional impact, not a supplier quotation. Confirm constraints instead of letting a master pack factor invent them.

## Required use, delivery and elapsed time - worked reasoning 25 minutes

Supplier lead time starts after released PO in this case, not after an assistant drafts a request. Internal need clarification, authorization and supplier confirmation must occur before that release. Inspection/deployment and contingency occur afterward. Write dependencies, units of time, owners and evidence; otherwise a precise date can hide an impossible assumption.

The NG-27 source plan uses elapsed calendar time:

| Milestone | Backward reasoning | Latest planned time |
|---|---|---|
| First use/handover | Confirmed use | January 11, 2027 at 09:00 |
| Contingency complete | One hour before use | January 11 at 08:00 |
| Testing/deployment complete | Subtract 3 calendar days | January 8 at 08:00 |
| Complete delivery | Subtract 2 calendar days | January 6 at 08:00 |
| Authorized release | Subtract indicative 14 calendar days | December 23, 2026 at 08:00 |

Check forward: December 23 + 14 days = January 6; +2 = January 8; +3 = January 11; +1 hour = 09:00. These are five elapsed calendar days after delivery, not five working days. Do not ignore holidays or staff availability merely because calendar arithmetic works. No supplier commitment, approval-processing duration or deployment capacity is invented. Earlier validated delivery may reduce risk.

NS-27 needs ten elapsed calendar days of mobilization **after both approval and access readiness** before February 1. Backward arithmetic gives January 22 at the corresponding planned start time. Confirm that time and actual resources; approval without access does not start a workable mobilization. The service's inspection working days are open-site Monday–Friday excluding NS-CAL-01 closures, a different calendar rule from elapsed mobilization days.

## Preliminary make/buy/lease hypotheses

**Make/internal provision** means doing the required work with suitable internal resources, not necessarily manufacturing a computer. **Buy** obtains external goods/service under an authorized arrangement. **Lease** is a proposed right to use an asset over a term with terms to validate. These are options to investigate, not automatic choices based on one amount. CIPS places make/buy thinking alongside market understanding; UK public-service guidance emphasizes evidence and delivery capability. [R2S01: CIPS, *CIPS Procurement and Supply Cycle*, analysis step](https://1prd-dxp.cips.org/intelligence-hub/procurement/procurement-supply-cycle) [R2S09: UK Government, *The Sourcing Playbook (HTML)*, delivery-model assessment](https://www.gov.uk/government/publications/the-sourcing-and-consultancy-playbooks/the-sourcing-playbook-html). Only the general reasoning is used, not jurisdictional mandates or advanced sourcing models.

Supplemental card OPT-14, unrelated to actual NG-27 prices: a six-month trial needs two temporary devices. Buy estimate USD 700 each plus USD 20 delivery: `2 × 700 + 20 = USD 1,420`. Lease estimate USD 80/device/month plus USD 40 setup: `2 × 80 × 6 + 40 = USD 1,000`. Internal configuration estimate ten incremental paid hours at USD 25: `10 × 25 = USD 250`, but suitability/availability of two internal devices is unverified. Ignore tax for this card; estimates are not offers or approved costs.

The lowest stated amount does not establish a feasible or comparable solution. Validate whether internal devices meet the task and whether ten hours are enough. For lease, check support, all payments, term, ownership, return/data obligations and extra charges; for buy, check included support and what happens after the six-month trial. Do not call the difference a realized saving or teach an advanced lifecycle valuation here. For cleaning, an in-house hypothesis needs actual staffing, supervision, equipment, access and absence cover; outsourcing does not remove Northstar's acceptance duties.

## Repeatable planning workflow

| Role/step | Input/action | Output/check |
|---|---|---|
| Requester/planning owner | Confirm gross demand, period and required use | Quantity with reason, source and date |
| Technical/service owner | Validate usable supply and resource constraints | Net need and excluded unsuitable supply |
| Assistant/Dana | Confirm MOQ, increment, units and supplier lead-time basis | Order quantity or clarification; no pack rule invented |
| Assistant with owners | Work backward, then forward; assign dependencies | Initial timeline with approval/readiness evidence and risks |
| Finance/technical/site owners | Test internal/buy/lease hypotheses | Comparable inputs, missing evidence and owner; no final unsupported choice |
| Authorized owner | Review scope/cost/date changes | Approved next action or recorded hold; preserve baseline |

## Guided calculations - 45 minutes

Role: assistant checking a planning note. Inputs: NG-27 and OPT-14. Output: `L14_planning_checks_v0.1.md`. Constraint: no actual supplier quote or extra demand is inferred.

1. With support, compute NG-27 gross/net computers and explain why two obsolete units are not deducted.
2. With fewer hints, calculate purchase/surplus for all three MOQ/pack examples. State which rule belongs to NG-27.
3. Rebuild the backward milestone plan and verify it forward without looking at the table.
4. Calculate OPT-14 amounts, then list one evidence gap for each option. Explain why USD 250 is not a verified feasible recommendation.

Success: units, calendars and scope agree; missing feasibility/funding is not disguised as a low price.

## Independent workplace plans - 55 minutes

Situation: Dana needs a reviewable initial readiness plan for both new-annex requirements. Role: procurement assistant without commitment authority. Prepare `L14_initial_plans_v0.1.md` with full goods and service milestone tables showing predecessor, duration/calendar, finish, owner, evidence and unresolved risk. State 20 net computers and the 250-visit service volume. Add a preliminary option table for NG-27 (internal/buy/lease) and NS-27 (internal/external), a two-row planning risk log and short clarification email. Inputs: latest shared case and T07/T09; all real case prices/capacity not supplied remain open. Include one question about packaging/waste, device-data handling, or safe service readiness, assigning a specialist rather than inventing an answer. Suggested time: timelines 20, options 15, risk 10, email/check 10. No advanced TCO, market award, guessed staffing or approved lease is needed. Success: another person sees quantity, latest assumptions, responsible owners, feasibility gaps and the action that would validate each hypothesis.

## Exception - 20 minutes

Alternative exercise L14-EX, not a change to the shared baseline: Ava asks for first use January 8, 2027 at 09:00, while retaining two testing days, three contingency days and one-hour handover. Supplier lead time remains 14 elapsed calendar days. Calculate the required delivery and release times, compare them with the original plan, and write a controlled response. Identify weekend/staffing and authorization questions. Do not erase testing/contingency, invent an earlier release or promise an unconfirmed delivery.

## Mistakes, scoring and revision

| Mistake and cause | Detect and repair |
|---|---|
| MOQ treated as pack multiple | Ask minimum and increment separately; test the 23-unit example |
| Unsuitable stock deducted | Check function, condition, allocation and availability |
| Delivery date called use date | Add test/deployment, contingency and handover dependencies |
| Calendar days called working days | State each duration's calendar and confirm staffing/closures |
| Cheapest incomplete estimate selected | Compare required capability, scope, period, all terms and evidence |

Submit guided checks, two timelines, option/risk tables, email, exception and revision. Internal score 20: demand 4; MOQ/pack 3; timeline 6; option reasoning 4; evidence/communication/authority 3. Target 16/20 with material errors corrected; not G1 scoring.

Feedback (30 minutes): spend ten minutes checking all quantities/units against the source, ten checking each dependency forward and backward against the solutions, and ten recording one sound decision and the assumption most likely to break readiness. Revision (30 minutes): spend twenty minutes correcting that assumption's status/owner and affected dates in v0.2, preserving v0.1. Use the final ten minutes to prepare and deliver a two-minute explanation of why 23 each can be valid under MOQ 5 but invalid under sealed packs of five, and what evidence a lease hypothesis still needs. A transcript is acceptable. Self-check that the explanation states the rule, gives the numeric example, distinguishes fact from hypothesis and names the next validation owner.

## Recap and glossary

Order quantities follow validated need and actual purchase constraints. A calendar calculation is only useful when owners can perform the dependent work. Initial options remain hypotheses until evidence supports them.

**Demand:** required volume over a period. **Net need:** gross requirement less confirmed suitable available supply. **MOQ:** minimum order quantity. **Increment:** permitted step between order quantities. **Lead time:** stated interval between specified events. **Required-use date:** when the outcome must be usable. **Contingency:** planned allowance for uncertainty, not spare authority. **Hypothesis:** proposition to test with evidence.

Next: [[Sources/Part_A_Learning_Library/04_R2/L15_lesson.md|L15]] defines acceptance/KPIs and evaluates urgent scope change. References: R2S01/R2S08/R2S09 above; source dates/limits in [[Sources/Part_A_Learning_Library/09_quality/research_r2.md|R2 register]].
