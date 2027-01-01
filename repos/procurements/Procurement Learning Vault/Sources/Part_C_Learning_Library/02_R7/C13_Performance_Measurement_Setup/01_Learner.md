# C13 — Define measurement before operation

## Outcomes and purpose

You will write a metric that two people can reproduce, calculate service/support clocks, distinguish an obligation from a diagnostic threshold, and allocate data/exit responsibilities without claiming realized benefits. A supplier dashboard can look green because the denominator changed. Your job is to preserve the population, evidence and source promise so an exception remains visible.

Use [[Sources/Part_C_Learning_Library/02_R7/C13_Performance_Measurement_Setup/03_Inputs/01_Measurement_Design_Brief.md|the canonical measurement brief]], [[Sources/01_Shared/Case_Master/R7_Mock_Contract_Extract_v1.0.md|the reviewed draft]] and [[Sources/01_Shared/Case_Master/C00_Practice_Baseline_v1.0.md|the original case]]. These metrics are implementation setup. They are not an operating SRM program, a contract penalty scheme or evidence that Northstar actually received goods/services. No actual learner performance result is supplied.

## 1. Four different things

An **obligation** is a required result: twenty complete kits by the specified date, or ordinary recheck by 12:00. A **measure** describes how to observe it. A **target/trigger** says what prompts action. A **remedy** is a separately supported contractual/authorized response. Do not jump from a lower percentage to an invented deduction. Performance definitions need to be clear and proportionate; [R7-S01, Cabinet Office Playbook, KPI/SLA sections, printed pages 53–54](https://assets.publishing.service.gov.uk/media/69c15da17e02b81c0d1c7682/20.47_CO_Contract_Management_Playbook_Final_Web.pdf) informs that method, not a statutory reporting/penalty rule for this private simulation.

S-FIRST's 95% is explicitly a new classroom diagnostic trigger, not a lower acceptance standard. A 98% first-pass month can still have failed mandatory items that need correction/retest. G-ACK's four business hours is acknowledgment, not repair. S-VISIT completion is distinct from quality acceptance. S-ACCESS cannot be traded away to achieve visit completion. Payment eligibility and the valid-undisputed-invoice clock remain separately evidenced.

## 2. Specify the population and units

A metric definition needs purpose/source, unit, numerator, denominator, eligible population, exclusions, period/timezone, data/owner, due/review, missing/duplicate treatment and action. “Excellent cleaning 95%” lacks nearly all of these. S-FIRST counts unique inspected task/location checks; S-VISIT counts scheduled ordinary visits; neither counts monthly invoices or staff hours. Mixed units produce meaningless rates.

Lock the denominator to the source population. A missed scheduled visit stays in S-VISIT's denominator. Initial failed checks remain initial failures even when a later retest passes. A missing record is not an authorized exclusion. With zero eligible events show N/A; with missing required evidence show UNVERIFIED and describe known counts. Deduplicate by stable event identity while retaining the original and correction trail. Government-source guidance on monitoring and performance review in [R7-S02, Victoria contract management guide, performance section](https://www.buyingfor.vic.gov.au/contract-management-goods-and-services-guide) supports deliberate review; its government policy settings do not supply these scenario thresholds.

## 3. Calculate clocks, not impressions

For acknowledgment, consume only 09–17 Mon–Fri business minutes. An isolated example: a report Friday 16:00 has one business hour that day, then three on Monday; deadline Monday 12:00. A Monday 11:30 ack uses 3.5 business hours and passes. A repair completed Wednesday does not retrospectively change whether acknowledgment was timely. No jurisdiction holiday exclusion is supplied for this clock.

For service, next open day comes from NS-CAL-01; inspect 08:00, ordinary request 09:00, recheck 12:00 that same day. Do not extend recheck to the next day because the rework request was late. Record the actual event and route disputed facts; do not alter the source clock unilaterally. Unsafe conditions are immediately isolated/escalated, not held until 08:00. G-UPD's newly explicit full-ticket/day convention must not erase partial-day update duties.

## 4. Worked example and weak/improved report

Use an isolated teaching population of 40 inspected task/location checks with 38 first passes and 2 first failures. First-pass rate=38/40×100=95%. If both later retests pass, the first-pass rate remains 95%; retest pass rate=2/2=100% is a different measure. A 95% diagnostic trigger is met, but both original failures still needed correction/retest. The case's independent fixture uses different numbers.

Weak: “100% compliant, because we removed failures and all remaining checks passed.” Improved: “First inspection 38/40=95%; 2 initial failures preserved, 2/2 later retests passed; no missing checks in this toy population. Required correction evidence is linked; no automatic credit or acceptance waiver follows the rate.” The improvement is not more decoration; it lets another reviewer reproduce the result and see what remained wrong.

## 5. Data ownership and exit

The supplier may create task/ticket logs; the buyer owner checks them against source/calendar/inspection/access evidence. Define the join key: contract, event ID, date, serial or fictional person ID as appropriate. Keep only necessary operational information. Paper-only service records do not authorize a photo app. Separate creator/checker and control edits, especially where logs support acceptance, payment or a dispute.

Design exit now: who inventories keys/credentials/records/supplier property, who confirms deactivation/return, how unresolved issues and continuing warranty are tracked, and who authorizes a new continuity arrangement. January 31, 2028 service expiry does not automatically renew or destroy records. Goods warranty dates are per-serial under the later reviewed new wording and may continue after payment. Do not invent a statutory retention term or claim a liability cap is universally enforceable. Route actual legal/security retention, disclosure and termination questions to the appropriate specialist. These are implementation capabilities, consistent with [R7-S04, professional standards foundation B3/B4](https://assets.publishing.service.gov.uk/media/5d35940240f0b604d21a892a/Contract_Management_Professional_Standards_v2.pdf), not a real professional certification.

## 6. Repeatable workflow

Freeze source/version→define one metric's population/unit→write formula/clock/exclusions→assign data creator/checker/access→test known normal/late/missing/zero/duplicate cases→define review/action without inventing remedy→approve the simulation dictionary separately→handover with ongoing owners and exit controls. Preserve definition versions; a changed denominator needs explicit review, not a silent edit.

## Glossary and recap

**KPI:** a selected performance measure supporting a decision. **SLA:** an agreed service-level definition, not a label for an unagreed target. **Denominator:** eligible population. **Diagnostic trigger:** prompts investigation/action; not automatic waiver/remedy. **N/A:** no eligible events. **UNVERIFIED:** required evidence is absent/uncertain. **Lineage:** trace from result through transformed records to original event/source. Explain one rate, one clock and one control that a high rate cannot waive.


## Short references

- R7-S01 — UK Cabinet Office, [The Contract Management Playbook – March 2026](https://assets.publishing.service.gov.uk/media/69c15da17e02b81c0d1c7682/20.47_CO_Contract_Management_Playbook_Final_Web.pdf). Accessed 2026-11-13.
- R7-S02 — Victoria State Government, Department of Government Services, [Contract management: Goods and services guide](https://www.buyingfor.vic.gov.au/contract-management-goods-and-services-guide). Accessed 2026-11-13.
- R7-S04 — UK Cabinet Office, Civil Service and Government Commercial Function, [Contract management professional standards, Version 2.0](https://assets.publishing.service.gov.uk/media/5d35940240f0b604d21a892a/Contract_Management_Professional_Standards_v2.pdf). Accessed 2026-11-13.
