# T09 - Acceptance matrix, KPI definitions and timeline

Version 1.0 | October 25, 2026 | **SIMULATED proposed criteria, targets and dates** | [[Sources/Part_A_Learning_Library/07_templates/template_library.md|Index]]

Use the common header and a validated requirement ID. Acceptance determines whether a particular delivery/service meets its requirement. A key performance indicator (KPI) summarizes performance over a defined scope or period. A good average does not waive a mandatory acceptance failure. The field design below is original; CIPS supports agreeing and reviewing performance against defined KPIs ([Procurement and Supply Cycle, performance step](https://www.cips.org/intelligence-hub/procurement/procurement-supply-cycle)).

## Blank acceptance matrix

| Requirement ID and version | Observable pass criterion | Test/inspection method | Sample/coverage | Evidence record | Tester/acceptance owner | Timing | Failure action and status |
|---|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — | — |

**Instructions:** ID/version aligns test to the actual requirement; criterion makes pass/fail objective; method describes the check; coverage says every unit or an approved sampling plan; evidence records results rather than planned work; owner identifies who may accept; timing supports use/payment decisions; failure action records hold/rework/retest and prevents erasing failures.

## Completed draft NG-27/NS-27 acceptance entries

| Requirement | Criterion | Method/coverage | Evidence | Owner/time | Failure action |
|---|---|---|---|---|---|
| NG-F01 | Every unit completes supplied teaching workflow without error | Test account: sign in; course page; 100-row spreadsheet; save; display; restart/sign in. All 20 units | Per-serial configuration/test result/time/tester | Ben; after complete receipt before handover | Record failed serials; correct/retest; unresolved units not accepted |
| NG-A01 | 20 units, 20 keyboards, 20 mice present and undamaged | Count/inspect all cartons and items | Receipt, serial/accessory list, exceptions | Ben; receipt | Log shortage/damage; seek controlled resolution |
| NS-A01 | Each defined area passes floor/bin/surface/restroom checklist | Cora's daily next-working-day inspection | Date/location/pass-fail plus image or observation note | Cora; by 08:00 | On same inspection day, ordinary rework request by 09:00; recheck by 12:00; retain initial failure |
| NS-SAF01 | Unsafe condition managed under approved site procedure | Immediate safety escalation; specialist direction | Incident reference and actions, no invented technical instruction | Site safety contact/Cora; immediately | Isolate/escalate under site procedure; no average-score override |

These entries are test definitions, not completed proof of actual deliveries. R1's GR-G01/GR-G02 and SE-S01 are separate supplied acceptance evidence at the existing site.

## Blank KPI definition

| Field | Learner entry |
|---|---|
| KPI ID/name and business purpose | — |
| Scope, unit of observation and period | — |
| Numerator and inclusion/exclusion rules | — |
| Denominator and inclusion/exclusion rules | — |
| Formula, units and rounding | — |
| Zero denominator and missing-evidence handling | — |
| Data source, evidence owner and reviewer | — |
| Proposed/agreed target and validation status | — |
| Review frequency, action trigger and owner | — |

**Instructions:** Name/purpose prevents vanity metrics; scope/grain/period prevents mixing sites; numerator/denominator define exactly what counts; formula states percent or count; zero/missing rules prevent division errors or false passes; evidence ownership makes recalculation possible; target status separates proposed from agreed; review/action creates a useful response instead of a decorative number.

## Completed pilot KPI cards

Data are the [[Sources/Part_A_Learning_Library/06_datasets/annex_cleaning_observations.csv|NS-27 synthetic 20-visit pilot]], interpreted under its [[Sources/Part_A_Learning_Library/06_datasets/annex_evidence_dictionary.md|data dictionary]]. They test definitions, not actual supplier performance or payment entitlement.

| KPI | Purpose / numerator / denominator | Formula/result | Exceptions | Proposed target / response |
|---|---|---|---|---|
| NS-K01 visit completion | Did scheduled service occur? Completed scheduled visits / scheduled visits in same site/sample | `20 / 20 x 100 = 100%` | Zero scheduled = not applicable; unverified completion stays an evidence gap | 100%; Cora reviews missed visit cause and remedy |
| NS-K02 first-inspection pass | Was work right the first time? Initial passes / performed first inspections | `17 / 20 x 100 = 85%` | Zero inspected = not assessed; rework does not turn first failure into first pass | At least 95%; Cora reviews failure pattern and corrective action |
| NS-K03 timely ordinary rework | Was recorded ordinary rework checked by target? Timely reworks / reworks required | `2 / 3 x 100 = 66.67%` | Zero reworks = not applicable; exclude blanks marked not applicable, never count as failures | 100%; Cora escalates late rework and checks effectiveness |

Cora owns signed checklists, Dana reviews the summarized result and action. Proposed monthly review and these targets require service-owner, safety, commercial and supplier validation; they are not established benchmarks. Record the final agreed review frequency before use. Keep full underlying evidence; do not approve invoices from a KPI percentage alone.

Missing-evidence example: if NS-OBS-07's checklist cannot be found, do not quietly retain a fully verified 85%. State `16 verified passes / 19 verified inspections = 84.21%` for the observed subset, `19 / 20 = 95%` evidence coverage, and one unresolved inspection. The subset does not establish complete-period acceptance.

## Blank initial timeline

| Milestone / output | Predecessor | Duration and calendar basis | Proposed start/finish | Owner | Evidence/approval needed | Contingency / change trigger |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

**Instructions:** Milestone/output states completed work; predecessor shows dependency; duration specifies elapsed calendar or working days; dates/times avoid hidden boundary assumptions; owner must confirm capacity; evidence/approval prevents committing from a draft schedule; contingency/change trigger shows remaining uncertainty. Work backward from required use, then check forward.

## Completed NG-27 milestone plan

| Milestone | Dependency/duration | Latest planned finish | Owner/validation |
|---|---|---|---|
| Confirm demand, technical draft, funding and approvals | Before release; actual effort not established | Before December 23 release | Ava/Ben/Finance; seek actual confirmation |
| Authorized PO release | Approval and supplier commitment ready | December 23, 2026 08:00 | Dana; 14-day indicative lead time not yet a promise |
| Complete delivery | Release + 14 elapsed calendar days | January 6, 2027 08:00 | Supplier/Dana; validate holiday and delivery capability |
| Test and IT deployment complete | Receipt + 2 elapsed calendar days | January 8, 2027 08:00 | Ben; validate staff availability |
| Contingency complete | Testing + 3 elapsed calendar days | January 11, 2027 08:00 | Ava/Ben; only one-hour handover remains |
| Handover / first use | Accepted and ready seats | January 11, 2027 09:00 | Ava/Ben |

Check: January 6 minus 14 calendar days = December 23; January 6 + 2 + 3 elapsed days = January 11. This is not five full working days. Earlier delivery is acceptable if justified and approved; delays or unconfirmed holiday staffing trigger replanning. Do not present the latest dates as a safe guarantee.

**Service adaptation:** For February 1 start and ten elapsed calendar days of mobilization, approval and access readiness are needed by January 22 at the same time of day. Validate supplier resources, site induction, products/storage, calendar and opening access before promising the date. Later approvals or unavailable access move the earliest feasible start unless an authorized alternative is validated.
