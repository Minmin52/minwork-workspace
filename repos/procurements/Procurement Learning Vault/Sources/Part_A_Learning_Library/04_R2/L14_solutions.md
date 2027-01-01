# L14 - Worked planning answers and model tables

Version 1.0 | **SIMULATED** | Attempt [[Sources/Part_A_Learning_Library/04_R2/L14_lesson.md|L14]] first. Alternatives are acceptable when source-supported and clearly proposed; dates are not supplier promises.

## Guided calculations

Retrieval check: NS-27 is February 1, 2027–January 31, 2028 at the 600-square-meter annex. Its 261 weekdays less 11 approved closures give `261 − 11 = 250 scheduled visits`. Each two-hour window gives `250 visits × 2 hours/visit = 500 visit-window hours`; this is not 500 paid labor hours because crew size, effort and supervision are unvalidated. `2 possible events/month × 12 months = 24 possible events` is a scenario count, not an approved addition. A functional test demonstrates the defined teaching task; a delivery count alone does not.

- Gross demand `20 seats × 1 = 20 computers`; usable available supply zero; net 20. The two old web-only units fail the required application need. Existing displays do not reduce computer demand.
- Need 23, MOQ 5 EACH with each-unit supply: order 23, zero forced surplus. Need 23, sealed packs of 5: `23/5 = 4.6`, round up to five packs = 25, surplus two. Need three, MOQ five EACH: minimum five, surplus two if approved; seek an alternative/need confirmation rather than automatically overbuy. NG-27 uses the first rule, not a multiple-of-five rule.
- OPT-14: buy `2 × 700 + 20 = USD 1,420`; six-month lease `2 × 80 × 6 + 40 = USD 1,000`; internal incremental configuration estimate `10 × 25 = USD 250`. Differences alone do not prove equivalence or savings. Internal devices may be unsuitable/unavailable; lease support/return/data/extra payments and buy support/end-of-trial handling remain unvalidated. Tax is excluded by this separate card.

## Completed goods timeline NG-27 v0.1

| Milestone/output | Predecessor and duration/calendar | Latest planned finish | Owner | Evidence needed / risk |
|---|---|---|---|---|
| Demand, technical scope and funding/approval ready | Before release; internal effort unknown | Before December 23 release | Ava/Ben/Finance/Dana | Confirmed need/validated scope/supported amount/authority; no approval duration invented |
| Authorized order released | Above approvals plus supplier confirmation | December 23, 2026 at 08:00 | Dana | Correct route/funds and recorded release; indicative lead time confirmed |
| Complete goods arrival | Release + 14 elapsed calendar days | January 6, 2027 at 08:00 | Supplier/Dana | Complete delivery timestamp/serials; holidays/capacity risk |
| Tests and IT deployment complete | Complete arrival + 2 elapsed calendar days | January 8 at 08:00 | Ben | Per-unit tests/deployment; confirm people/access |
| Contingency complete | Testing + 3 elapsed calendar days | January 11 at 08:00 | Ava/Ben | Recovery readiness, not assumed automatic success |
| Handover/first use | Accepted ready seats + 1 hour handover allowance | January 11 at 09:00 | Ava/Ben | 20 functioning seats and recorded readiness |

Backward check: use 09:00 minus one hour = January 11 08:00; minus three days = January 8; minus two = January 6; minus 14 = December 23. Forward check gives the same chain. Earlier validated delivery is an acceptable alternative. Five elapsed days after delivery are not five working days; no staff/holiday guarantee is implied.

## Completed service timeline NS-27 v0.1

| Milestone/output | Dependency/calendar | Latest planned finish | Owner | Evidence/validation |
|---|---|---|---|---|
| Scope/calendar/price/funds/authority and site readiness | Before mobilization; actual internal effort unknown | By January 22, 2027 at the corresponding planned start time | Cora/site owners/Finance/Dana | NS-CAL-01, agreed supported scope/amount, authorization, access/storage/induction/product readiness |
| Mobilization complete | Both approval and access readiness + 10 elapsed calendar days | February 1, 2027; exact readiness time to confirm | Supplier/Cora | Validated resources, supervision, safe products/access, reporting and inspection arrangements |
| Baseline service delivered | February 1, 2027–January 31, 2028; 250 visits, weekdays excluding closures | Each scheduled window 18:00–20:00 | Supplier; Cora monitors | Calendar-to-visit/task evidence; no unconfirmed event work |
| Inspect and ordinary recheck | Next open-site Mon–Fri excluding closures | Inspect 08:00; request 09:00/recheck 12:00 same inspection day | Cora | Proposed target validation; initial failures and rework retained |

Check January 22 + 10 calendar days = February 1. If either approval or access becomes ready later, the ten-day window starts later unless a validated authorized alternative changes it. Inspection working days and mobilization calendar days are different clocks.

## Completed preliminary option table

| Case/option | Hypothesis and known evidence | Missing validation | Owner/next check | Status |
|---|---|---|---|---|
| NG-27 internal provision/reuse | Could meet need if suitable devices exist; current reply says no usable spares, old two support only web | Any different suitable supply/capacity, configuration cost/time, data handling | Ava/Ben check only if credible new evidence emerges | Current stock cannot meet baseline; no unsupported reuse recommendation |
| NG-27 buy | Could supply 20 functioning owned devices | Actual comparable price, license/support/scope, availability, all readiness/approval evidence | Dana/Ben/Finance validate before commitment | Preliminary hypothesis, not selected supplier |
| NG-27 lease | Could provide use for an appropriate term/payment pattern | Full payments, support, ownership, return/data, extras, compatibility, funding/authority | Finance/Ben/Dana test scope and terms | No offer or approval supplied |
| NS-27 internal | Could perform ordinary service with resources | Actual capacity, skills, supervision, cover, equipment/consumables, incremental cost and site review | Cora/Finance/site owners assess feasibility | Hypothesis only; no staff reassigned by assistant |
| NS-27 external | Could provide labor/equipment/supervision for 250 visits | Supported scope/price, capacity, products/access, performance evidence, approval | Cora/Dana/Finance validate | Requirements draft; no award |

No final make/buy/lease conclusion is required without evidence. A reasoned view that existing internal computers cannot meet the baseline is justified by the supplied facts; an unsupported assertion that outsourcing or leasing is always better is not.

## Completed planning risk log and email

| Risk ID | Cause and impact | Source/status | Action/owner | Review/closure check |
|---|---|---|---|---|
| R14-G01 | Fourteen-day supply or two-day deployment may be infeasible around holidays/staffing, putting January 11 use at risk | Indicative shared plan, not confirmed promise | Dana obtains supply confirmation; Ben confirms staffing; Ava reviews earlier delivery/validated contingency | Before proposed release; close only with feasible evidenced plan or authorized alternative |
| R14-S01 | Late access/readiness prevents ten-day mobilization despite nominal approval | NS-27 dependency, readiness open | Cora/site owners validate access/storage/induction/products; Dana tracks dependencies | By latest January 22 point at confirmed time; replan if either prerequisite late |

Specialist question included in the model plan: “Cora/site safety and security owners, what evidence must confirm approved products, secure storage and site induction before the ten-day mobilization can start? Please identify owner, readiness date and unresolved restrictions.” It is a validation request; it neither certifies safe operations nor invents handling instructions. An equivalent question to Ben about lease-return data handling or to Dana about packaging take-back is acceptable.

**Email:** “Ava/Ben/Dana, the NG-27 backward plan indicates December 23 at 08:00 release for January 6 complete delivery under 14 calendar days, then testing/deployment and contingency before January 11 use. Please validate supply and staffing; calendar arithmetic is not a promise. Cora/site owners, NS-27 requires approval and access readiness by January 22 for ten-day mobilization to February 1 at the corresponding time. Finance, scope/price/funding and any lease/internal option need validation. MOQ five does not impose five-unit increments on NG-27. I will retain open assumptions and submit any changed plan for the proper authorization; no commitment is made by this note.”

## Earlier-use exception L14-EX

Required use January 8 at 09:00, less one-hour handover → January 8 at 08:00 contingency finish. Less three calendar days → January 5 at 08:00 testing finish; less two → **January 3 at 08:00 complete delivery**; less 14 → **December 20, 2026 at 08:00 release**. Check forward: December 20 +14 = January 3; +2 = January 5; +3 = January 8; +1 hour = 09:00. Both planned goods milestones move three days earlier than the original. January 3 and December 20 are Sundays; no weekend capability or earlier authorization is provided.

| Change ID | Baseline/proposal | Impact/evidence gap | Owner/action | Status/closure |
|---|---|---|---|---|
| L14-EX, alternative exercise | NG-27 original January 11 09:00 use → proposed January 8 09:00; buffers unchanged | Required delivery/release three days earlier; weekend/staffing/supply/approval not confirmed | Ava confirms priority; Ben/Dana assess actual feasible plan; Finance/authorized owner review effects | Proposal only; do not backdate release or delete buffers. Close with validated plan/authority, preserving original |

Reply: “Keeping the stated testing, contingency and handover allowances requires January 3 delivery and December 20 release, not the original dates. Those points need weekend/supplier/staffing and authorization checks. I cannot promise the earlier start or imply an order already existed. Please confirm the business priority so the owners can assess a feasible authorized alternative.” A supported earlier-delivery or revised-use proposal is acceptable; an unapproved buffer deletion is not.

## Scoring, errors and remediation

Twenty points: demand 4 (20 net 2, unsuitable stock/service volume 2); MOQ 3 (23 each 1, sealed packs 1, below-MOQ surplus 1); timeline 6 (goods chain 3, service dependencies 2, calendar distinction 1); options 4 (reasonable hypotheses 2, missing evidence/owners 2); traceability 3 (sources/status 1, risk/action 1, authority/change communication 1). Target 16/20 with important errors corrected.

Common errors: round 23 to 25 under MOQ alone; deduct unusable stock; count 24 possible events as approved visits; start lead time at draft PR; treat holiday staffing as confirmed; select USD 250 internal option without suitable devices; backdate an order. Repair source/constraint/dependency, then recalculate downstream dates and conclusions.

**Fresh remediation:** 17 items needed, MOQ five with each-unit supply: 17 is permitted. If supplied instead only in sealed packs of six: three packs = 18, surplus one. A fictional ready-use date April 20 at 09:00, two elapsed testing days, one contingency day and ten supply days implies delivery April 17 at 09:00 and release April 7 at 09:00 (no extra handover allowance in this card). Show the backward/forward check and ask for feasibility/approval; do not invent a supplier promise. Reapply to the failed main task and retain both versions.
