# L15 - Model acceptance, KPI and urgent-change responses

Version 1.0 | **SIMULATED** | Attempt [[Sources/Part_A_Learning_Library/04_R2/L15_lesson.md|L15]] before opening this file. Models are complete review drafts, not actual acceptance or authority to commit. Equivalent evidence-based wording is acceptable.

## Retrieval and worked-card checks

NG-27 has 20 net computers; MOQ five each does not impose multiples of five. Latest indicative chain: December 23, 2026 08:00 authorized release → January 6, 2027 08:00 delivery (14 calendar days) → January 8 08:00 test/deployment (two days) → January 11 08:00 contingency (three days) → January 11 09:00 first use. No actual release or supplier promise is supplied for this new cycle. NS-27 needs approval and access readiness before ten elapsed mobilization days. Ben tests; Cora inspects service; Dana releases after authority checks; Eli handles eligible commitments over USD 5,000 through USD 20,000 under P-01.

For KPI-W15 only: completion `12/12 × 100 = 100%`; first-pass `11/12 × 100 = 91.67%`; timely ordinary rework `1/1 × 100 = 100%`. First-pass misses 95% by 3.33 percentage points. One failed initial inspection stays failed after correction; 11/12 is below 95%, and 12 whole passes would be needed at that sample size. The worked card is not the 20-visit pilot.

## Guided acceptance matrix - completed model

Control header: `L15-GUIDED | Learner, procurement assistant | Exercise review, v0.1 | Internal draft for Ben/Cora/Dana | NG-27/NG-D01, NS-27, pilot rows 01–10, P-01 | Initial test/evidence plan; no actual future acceptance asserted`.

| Requirement | Observable criterion | Method and coverage | Evidence record | Owner and timing | Failure/status action |
|---|---|---|---|---|---|
| NG-F01 | All 20 complete supplied teaching workflow without error and join managed network | On every serial: test-account sign-in, course page, 100-row practice spreadsheet, save to test folder, connect existing display, restart/sign in; network check | Per-serial configuration, steps/results, time and tester; test data only | Ben; within test/deployment milestone January 8 08:00 following complete January 6 08:00 delivery, with staffing/feasibility validation | Record failed serial/step; correct/retest; unresolved units not accepted. This defines testing, not 20 claimed passes |
| NG-A01 | 20 computers, 20 keyboards and 20 mice arrive undamaged; no new monitors included | Count/condition/serial check of all units/accessories at annex reception; match supply scope | Receipt/serial/accessory list and shortage/damage observations | Ben at complete receipt; supplier delivery planned January 6 08:00 | Identify shortage/damage, segregate as appropriate and refer to Dana for controlled resolution; do not accept missing/damaged items. Existing displays remain Northstar input under NG-D01 |
| NS-A01 | All defined annex floor/bin/surface/restroom checklist tasks pass at each specified location | Cora inspects checklist against each scheduled visit; no attendance-only acceptance | NS-A01 date/location/task pass-fail and image or observation note; no people/personal information | Cora by 08:00 next open-site Mon–Fri excluding NS-CAL-01 closures | Preserve first failure; request ordinary rework by 09:00 and recheck by 12:00 on same inspection day; open gaps remain visible. Targets proposed, not yet agreed |
| NS-SAF01 | Unsafe condition is dealt with under the site's approved procedure and responsible specialist direction | Immediate site route, incident identification and authorized follow-up; no numeric KPI waiver | Incident reference, observed condition and recorded actions/owner; no invented technical instruction or clearance | Cora/site safety contact immediately under site procedure | Isolate/escalate under supplied procedure and await specialist resolution; good average cannot clear unsafe condition |

Annotation: every row identifies what would support acceptance. The learner does not sign as Ben/Cora, create an actual test timestamp or infer future pass results. An alternative format is acceptable if criterion, method, coverage, evidence, owner, timing and failure status are all present.

## Guided first-ten-row pilot calculations

Population: NS-OBS-01–NS-OBS-10 inclusive, ten distinct scheduled visits at NS-27. All ten are completed and inspected. Nine initially pass; NS-OBS-04 is the sole initial failure and required ordinary rework, flagged timely. Blanks for the other nine reworks are not applicable.

| Measure | Inputs/formula/substitution | Result and proposed-target interpretation | Reasonableness check |
|---|---|---|---|
| Completion | 10 completed/10 scheduled × 100 | **100%**, meets proposed 100% | All ten scheduled rows counted once |
| First pass | 9 first passes/10 performed inspections × 100 | **90%**, below proposed 95% by five percentage points | Nine passes plus one initial failure = ten inspections |
| Timely ordinary rework | 1 timely/1 required × 100 | **100%**, meets proposed 100% on one case | Denominator is one, not ten; no rework blanks counted as late |

Do not combine this ten-row result with the separate 12-row worked card or claim it represents all 250 annual planned visits.

## Independent NS-27 acceptance matrix

Control: `L15-SERVICE | Assistant | Pilot review v0.1 | Cora/Dana, internal only | NS-27, NS-CAL-01, NS-A01, pilot CSV | Monitoring design and synthetic-pilot results; no monthly invoice acceptance`.

| Requirement and version | Pass criterion | Method/coverage | Evidence | Owner/timing | Failure action and status |
|---|---|---|---|---|---|
| NS-VIS01, proposed schedule | Each of 250 baseline scheduled visits occurs at annex in approved weekday 18:00–20:00 window over February 1, 2027–January 31, 2028 | Reconcile current NS-CAL-01 schedule to visit log; monitor every scheduled visit, separately from task quality | Schedule/visit ID, site/date, completion flag and owner-supported record | Cora reviews after each visit; proposed monthly summary, final frequency to agree | Missing/unsupported visit logged, investigate with Dana/supplier; no invented visit, event or remedy. Pilot covers only 20 synthetic visits |
| NS-A01, proposed task checklist | Floors visibly clean/no loose debris, bins emptied/relined, classroom work surfaces wiped, restrooms stocked/visibly clean in all scoped areas | Location/task inspection for each scheduled visit: two floors, six restrooms, four classrooms, reception/corridors within 600 square meters | Date/visit/location/task result, image or observation note; no people or personal information | Cora by 08:00 next open-site weekday excluding approved closures; location/task detail to validate | Retain initial result; ordinary failure enters rework route; unresolved evidence is not a pass or whole-period acceptance |
| NS-RW01, proposed ordinary rework | Required ordinary rework is requested by 09:00 and rechecked by 12:00 on that same inspection working day | Link original failed task/visit to request/recheck; check every required ordinary rework | Initial failure, request/recheck times when actually recorded, result, owner and due-met flag; no invented timestamps from binary pilot flags | Cora requests/rechecks; supplier corrects; access/staffing subject to validation | Keep first failure, flag late/incomplete/missing recheck and refer to Cora/Dana; no unilateral credit deduction |
| NS-SAF01, site procedure | Unsafe condition receives immediate response under approved site procedure/specialist direction | Route each observed unsafe condition to site safety contact; ordinary KPI report cannot close incident | Incident reference, observation, directed actions and specialist closure evidence | Cora/site safety contact immediately | Isolate/escalate through procedure; hold affected acceptance pending proper resolution; no course certification of safety |

These derived draft row IDs organize the NS-27 teaching plan; they do not create an approved agreement. An equivalent matrix separating floors/bins/surfaces/restrooms into more rows is acceptable within the same scope and time.

## Three completed KPI definition cards

All cards use **one scheduled visit** as their unit and the synthetic 20-row NS-27 pilot as the calculation period. Dates are not supplied; do not invent calendar dates for the pilot. A future monthly review is a proposed design, not evidence of monthly acceptance. Cora owns the underlying checklists/visit evidence; Dana reviews summary/action and Fran uses actual accepted evidence for invoice review separately.

### NS-K01 - Scheduled-visit completion

- Purpose/scope: test whether scheduled annex service occurred; include the 20 distinct scheduled pilot visits at NS-27, not 250 future visits, extra events or the R1 existing site.
- Numerator: count scheduled visits with supported `completed_visit = 1`; here **20**.
- Denominator: count scheduled visits in the same population with `scheduled_visit = 1`; here **20**. Do not add an unscheduled event to either side without a controlled scope update.
- Formula/units/rounding: `20 visits / 20 visits × 100 = 100.00%`; show counts and round final percent to two decimals.
- Zero/missing rules: no scheduled visits → not applicable; missing expected completion evidence → evidence gap, not automatic success. State supported counts and coverage if verification is incomplete.
- Source/owner/reviewer: pilot stable row IDs and completion evidence/notes; Cora owns, assistant calculates, Dana reviews.
- Target/status: proposed simulated **100%**, requiring owner/commercial/supplier validation; the original pilot meets it.
- Review/action: proposed monthly summary with prompt investigation of missed/unverified visits; Cora assigns cause/remedy and Dana tracks unresolved service/commercial issues. No automatic credit or payment follows.

### NS-K02 - First-inspection pass rate

- Purpose/scope: measure whether ordinary cleaning was right at its first inspection, same 20-visit pilot/site/grain.
- Numerator: supported `first_inspection_pass = 1` with inspection performed; **17** initially pass.
- Denominator: supported `first_inspection_performed = 1`; **20** in the original extract. Required rework does not remove the failed inspection or add a new first inspection.
- Formula/units/rounding: `17 / 20 × 100 = 85.00%`; three failures (NS-OBS-04/11/18) reconcile `17 + 3 = 20`.
- Zero/missing rules: zero performed inspections → not assessed. Missing expected inspection evidence remains unresolved; report supported subset and coverage without claiming complete-period acceptance. Never label a missing sheet a pass.
- Source/owner/reviewer: pilot first-inspection flags/notes/evidence IDs; Cora owns, assistant calculates, Dana reviews.
- Target/status: proposed simulated **at least 95%**. Original 85% is below by **10 percentage points**. At 20 fully evidenced inspections, 19 whole first passes would be required to reach 95%; actual is 17.
- Review/action: proposed monthly review; Cora examines failure locations/tasks and agrees corrective action with Dana/supplier, checks future evidence and preserves initial failures.

### NS-K03 - Timely ordinary rework

- Purpose/scope: check whether required ordinary corrections meet the proposed rework/recheck target; same pilot, only visits flagged as requiring ordinary rework.
- Numerator: required ordinary reworks with supported `rework_due_met = 1`; **2**, NS-OBS-04/11.
- Denominator: `ordinary_rework_required = 1`; **3**, NS-OBS-04/11/18. Exclude 17 blanks belonging to no-rework visits as not applicable, not failures.
- Formula/units/rounding: `2 / 3 × 100 = 66.67%`; two timely plus one late = three required. Do not report `2/20` or `19/20`.
- Zero/missing rules: no required reworks → not applicable; a required rework without supported timing is an evidence gap. Do not silently count a missing required result as a normal not-applicable blank.
- Source/owner/reviewer: original failure, linked ordinary rework and due-met flag/observation; Cora owns, assistant calculates, Dana reviews. Binary pilot flags do not provide exact request/recheck timestamps.
- Target/status: proposed simulated **100%**, requiring validation; pilot falls below it by 33.33 percentage points after rounding. One late ordinary rework is known.
- Review/action: proposed monthly summary plus prompt follow-up on late/unverified rework; Cora/Dana investigate NS-OBS-18 and define owner/action/effectiveness evidence. No credit rate is supplied.

Annual boundary check: `261 weekdays − 11 NS-CAL-01 closures = 250 planned visits`. These KPI results concern 20 synthetic observations, not annual completion, actual supplier performance or future accepted months.

## L15-M01 missing-inspection amendment

Retain the original CSV and original report. Add a dated learner amendment with actual preparation date/version, citing L15-M01 rather than pretending NS-E-07 was never recorded. The card says only inspection evidence is now unavailable; completion evidence remains available and other evidence is unchanged.

| Record/change | Original extract | New supported status | Result/impact | Owner and next check |
|---|---|---|---|---|
| L15-M01 / NS-OBS-07 / NS-E-07 | Original row flags performed/pass; included in original 17/20 = 85% calculation | Inspection sheet cannot be located; preserve original flags but mark verification unresolved in amendment | Supported inspection subset 19; supported initial passes 16; one unresolved inspection. Do not invent pass, fail, signature or photograph | Cora retrieves/reconciles source and records outcome; Dana tracks gap before period acceptance; actual recovery is not supplied |

Supported first-pass subset: `16 verified passes / 19 verified inspections × 100 = 84.2105… = 84.21%`. Check: three supported failures plus 16 supported passes = 19. Evidence coverage: `19 supported inspections / 20 expected inspections × 100 = 95.00%`, with **one unresolved inspection**. Report both. The 84.21% is the observed subset, not a replacement complete-period rate or proof that the missing observation failed. Do not confuse its coverage of 95% with meeting the first-pass target of 95%.

Completion stays `20/20 = 100%` under the explicit remaining completion evidence. Timely ordinary rework stays `2/3 = 66.67%` because NS-OBS-07 was not a required-rework visit and the three rework records are unchanged. Qualify the review's acceptance status because inspection evidence is incomplete even though these other KPI calculations remain supported. If recovery later changes a fact, preserve both versions and recalculate all affected measures; no recovery outcome is provided here.

## Completed independent action log and email

| Action ID | Evidence/problem and impact | Action/owner | Review point | Closure evidence/status |
|---|---|---|---|---|
| L15-A01 | Three first failures, including one late ordinary rework; proposed quality/rework targets missed | Cora reviews restroom failure pattern and NS-OBS-18 with supplier through Dana; validate target/access feasibility and corrective action | Before next planned performance review; exact date assigned by Cora, not invented | Corrective-action record, owner/due date and subsequent check; still open, no outcome supplied |
| L15-A02 | NS-E-07 unavailable; one inspection unresolved and only 95% inspection coverage | Cora retrieves/reconciles source; assistant records amendment; Dana tracks acceptance impact | Before Cora can support complete-period acceptance | Recovered authentic source or documented unresolved disposition by authorized owner; not closed by guessing |

**Email model:** “Cora/Dana, the original 20-visit synthetic pilot gives completion 20/20 = 100%, first-inspection passes 17/20 = 85%, and timely ordinary rework 2/3 = 66.67%. Proposed first-pass/rework targets are missed. Following L15-M01, NS-E-07 is unavailable: report 16/19 = 84.21% only for the verified inspection subset, alongside 19/20 = 95% coverage and one unresolved inspection. Completion/rework evidence is unchanged. Please investigate the failure pattern/late rework and recover the missing sheet; this report does not establish complete-period acceptance or an invoice deduction. Site owners, please confirm privacy-safe evidence and approved waste/product procedures before the monitoring design is agreed. I will retain both report versions and update affected results on supported evidence.”

Acceptable alternatives include a separate missing-evidence register or an evidence-status column in a copied working file, provided the original is preserved and unresolved status is explicit. A wider corrective-action review is reasonable; an invented completed remedy is not.

## CH-01 - Fully populated change log and response

| Change/source | Baseline versus request | Scope/quantity/time/cost/acceptance impact | Evidence and authority route | Immediate action/status/closure |
|---|---|---|---|---|
| CH-01-G; Ava, December 18, 2026 | NG-27: 20 computers for January 11 use, USD 14,500 net delivered ceiling; asks five extra → proposed total **25** | Five more computers/keyboards/mice and corresponding functional tests; display supply/need for extra seats not confirmed. No added unit price, funding, revised supply/deployment capacity or confirmed deadline. Original 14-day indicative supply and milestones must be revalidated | Ava confirms need/date/priority; Ben validates specification/display/test/deployment capacity; Dana obtains supported scope/price/lead time; Finance confirms total funds and proper aggregate approver under P-01. No actual new total/approval known | Acknowledge urgent proposal and assess; no commitment/release. Preserve 20-unit baseline until properly decided; close only with recorded authorized decision and consistent scope/timeline/budget versions |
| CH-01-S; Cora, December 18, 2026 | NS-27: 250 ordinary weekday visits, annex February 1, 2027–January 31, 2028, USD 15,000 net annual ceiling; requests weekend cleaning from January 2027 | Earlier start and added weekends outside baseline. January annex access, exact areas/tasks/hours/frequency/term, capacity/products/security, price and acceptance clock not supplied. Cannot count visits or promise same fee | Cora clarifies business requirement; site safety/security owners validate access/readiness; Dana obtains service/cost/capacity evidence; Finance checks full revised commitment/funds and correct authority. R1 FA-S01 excludes new site/weekends | Hold any January/weekend work promise; continue unaffected baseline analysis. Close through supported scope/calendar/evidence, authorized decision and controlled revision; no implied amendment of existing framework |

Five prioritized questions with meaningful owners:

1. Ava/Cora: What business outcome changed, what must be usable/delivered on which exact date, and which priorities can move if the original plan cannot support the request?
2. Ava/Ben: Are five additional seats confirmed; what display/interface/accessory resources exist, and can all 25 meet the complete test/deployment requirement by the validated date?
3. Cora/site owners: Which January/weekend dates, areas, tasks and hours are required, when is annex access actually ready, and what safe access/inspection/rework arrangements apply?
4. Dana/Finance: What supported incremental and total prices, capacity/lead-time commitments and cash/funding are available, and who has authority for the aggregate revised commitment under P-01?
5. Ben/Cora/Dana: What revised acceptance evidence, dependencies and approved contingency or phased alternative would demonstrate readiness, and when can the authorized owner decide?

Route by **supported full commitment**, not presumed extra amount or individual units. If the eventual aggregate is over USD 5,000 through USD 20,000, Eli handles eligible approval; above USD 20,000 goes to Jordan. No new amount is known, so do not claim a revised authorization already exists. Dana separately checks release conditions; the learner cannot order, approve, promise free scope or backdate. A split to Robin does not change the underlying known requirement.

**Reply:** “Ava/Cora, I have logged CH-01 for urgent review today. Five extra computers would make the proposed total 25; January/weekend cleaning changes the annex baseline. Price, funds, capacity, January access and revised acceptance/timeline are not confirmed. Please answer the priority/date and detailed-scope questions so Ben/site owners, Dana and Finance can assess an authorized option. I can continue the impact review and ask for an urgent owner decision; this message does not confirm an order or authorize extra work. The current baselines remain pending any properly recorded revision.”

Phased goods delivery or separately defined event coverage may be proposed for owner review if they satisfy the actual mandatory need. Neither is an approved answer by default. Do not use legal conclusions about variation rights; ask the responsible specialist if that question becomes decision-critical.

## Scoring, feedback and remediation

Twenty points: acceptance **6** (goods/scope 2, service/clock/failure 2, evidence/coverage/owner 2); KPI **5** (three correct original counts/results 3, full definitions/targets/zero rules 2); missing data **3** (16/19 subset 1, 19/20 coverage/unresolved 1, preserved history/other KPI effects 1); change **4** (two accurate baseline impacts 2, full-commitment authority/no commitment 1, questions/controlled closure 1); communication **2** (clear report/source/version 1, actionable owners/limit 1). Target 16/20 and correct material evidence/authority errors before progressing. Do not award the same point twice for repeated wording.

Common incorrect responses: 17/19 without removing the unsupported pass; 16/20 called the measured first-pass rate; 95% coverage called quality success; 2/20 timely-rework rate; blank reworks counted as failures; a missing sheet recreated as signed; future months accepted from a 20-row pilot; automatic credits; approving five separate extra orders; “confirmed, approvals later.” Each changes evidence, meaning or authority. Correct the specific source/count/status and trace all dependent outputs.

Feedback prompts: Can another person reproduce each denominator? Does every required result have actual evidence or an explicit gap? Could the urgent requester misread your message as permission? What action, owner and closure evidence are visible?

**Fresh remediation card RM15:** Six scheduled fictional visits occur; only five have supported inspections, four of those first-pass. One supported ordinary rework is required and is late; the missing inspection is not otherwise known. Completion evidence is intact. Prepare rates plus a two-sentence evidence/authority note. Model: completion `6/6 = 100%`; observed first-pass subset `4/5 × 100 = 80%`; inspection coverage `5/6 × 100 = 83.33%`, one unresolved; timely rework `0/1 = 0%` for the one known required rework, with a warning that missing inspection may reveal another requirement. Complete-period acceptance is unresolved. An urgent request for extra work still needs clarified scope/cost/authority; none is granted by these rates. Reapply the corrected rules to your L15 v0.2 and retain both versions.

**Oral self-check model:** “All visits may occur while some first checks fail or a sheet is missing, so completion alone cannot establish acceptance. Here the inspection subset and coverage must be reported together, with Cora investigating the gap. I can acknowledge CH-01 and route an urgent supported decision, but cannot authorize extra computers or weekend service.” Equivalent clear language is acceptable; fluency cannot offset wrong counts or invented evidence.
