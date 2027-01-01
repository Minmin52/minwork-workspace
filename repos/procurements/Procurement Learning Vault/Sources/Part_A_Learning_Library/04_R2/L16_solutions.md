# L16 - Integration micropractice models and feedback route

Version 1.0 | **SIMULATED** | Attempt [[Sources/Part_A_Learning_Library/04_R2/L16_lesson.md|L16]] first. This file fully solves the separate MP-16 preparation case. Actual fresh G1 answers belong in [[Sources/Part_A_Learning_Library/08_G1/G1_solutions.md|G1 solutions]]; do not open them until the assessment feedback stage. This file does not report a learner pass.

## Retrieval and opening analysis

A sound chain is need/clarification → specification/SOW and acceptance plan → supported comparison/approved route → request and aggregate authorization/funding → Dana's authorized PO release → Ben/Cora's actual receipt/acceptance → Fran's invoice/duplicate/payment-data review → eligible Finance handover → Eli's payment-release approval → Grace's execution. Keep source IDs, versions and exceptions linked. An unknown unit, unmet mandatory condition, missing approval, unresolved rejection, duplicate or unverified bank change can stop the affected step while unaffected analysis continues.

The R1 opening service trace supports only November accepted service under the stated existing-site annual call-off. CP-NOV/E-S01 retains initial failure and correction; SE-S01 supports that period. BANK-01 is a separate payment-data hold, resolved in the supplied E5 evidence by rejecting the unverified change. It does not prove extra scope, future-month acceptance or payment execution. The NS-27 proposed inspection clock belongs to a new annex requirement and cannot silently replace R1's evidence.

An acceptable opening annotation might circle site/period/PO across PO-S01/SE-S01/INV-S01, underline the initially unresolved bank-change verification, and name Hugo/Iris as verification/review owners with Fran/Treasury holding affected payment. After E5, use unchanged verified details only with normal eligibility/payment approvals. Equivalent goods-pack analysis is valid if it uses actual source evidence and separates 18 initially accepted units from two later accepted replacements.

## MP-16 model need and stakeholder reasoning

Control header: `MP16-REVIEW | Learner, procurement assistant | Micropractice v0.1, actual preparation date | Internal review for Ava/Ben/Dana/Finance | MP-N16/S16/T16/QA/QB/MF16/PR16/AP16/FUND16/PO16/GR16/E16/INV16/EX16 | Initial integrated review; no payment or retest asserted`.

**Need statement:** “Provide eight additional working, teaching-setup-compatible headsets for the temporary pod's 11 learner seats by January 15, 2027 at 09:00, using the three already confirmed suitable and allocated headsets, within USD 350 net delivered budget and the supplied approval/release conditions; all new headsets must pass Ben's playback and microphone test with test data.”

Calculation: `11 seats × 1 headset/seat = 11 gross headsets`; `11 gross − 3 suitable available/allocated = 8 net headsets`. Check: `3 existing + 8 new = 11 seats`. Existing units are deducted because MP-N16 explicitly confirms suitability, availability and allocation. Do not deduct an unverified spare or replace eight with eleven merely because the gross seat count is prominent.

Stakeholder implications: Ava owns need/date; Ben owns compatibility and independent per-unit test; Dana checks MF16/release conditions; Robin's supplied eligible approval covers USD 328; Finance's supplied funding is separate; Fran owns invoice review/hold and Iris the exception-review route. Silver is only a preference. None of those facts establishes H08 acceptance after a failure.

## Completed normalized quotation comparison

Comparison basis: eight base-unit headsets, supplied equally scoped/confirmed date, USD, no discount or FX, delivery as quoted; assumed 10% fully recoverable tax is excluded from relevant net cost and included in gross cash. Inputs are instructional offers, not market prices.

| Field/calculation | MP-QA | MP-QB |
|---|---|---|
| Purchase unit and base conversion | One sealed pack = 2 headsets; whole packs | One each = 1 headset |
| Required purchase quantity | `8 headsets / 2 headsets per pack = 4 packs` | `8 headsets / 1 = 8 each` |
| Delivered base units/surplus | `4 × 2 = 8 headsets`; surplus zero | `8 × 1 = 8 headsets`; surplus zero |
| Goods | `4 packs × USD 78/pack = USD 312` | `8 each × USD 42/each = USD 336` |
| Delivery | USD 16/order | Included, USD 0 additional |
| Net relevant delivered cost | `312 + 16 = USD 328` | `336 + 0 = USD 336` |
| Assumed tax | `328 × 0.10 = USD 32.80` | `336 × 0.10 = USD 33.60` |
| Gross cash | `328 + 32.80 = USD 360.80` | `336 + 33.60 = USD 369.60` |
| Ceiling/mandatory check | USD 328 ≤ USD 350; supplied scope/date validation | USD 336 ≤ USD 350; supplied scope/date validation |
| Comparative interpretation | Lower comparable net amount by `336 − 328 = USD 8` | USD 8 higher on stated scope/terms |

Manual check: MP-QA goods per base unit `78/2 = USD 39`; `8 × 39 + 16 = USD 328`, agreeing with pack calculation. This identifies a price-basis difference, not realized savings or proof that all received units work. MP-QA's permitted route comes from MF16 plus approval/funding, not from the price ranking alone. MP-QB does not authorize a different route or invalidate the supplied approved call-off conditions.

**Bad draft MP-D16:** eight **packs** would deliver `8 × 2 = 16 headsets`, surplus eight against net need eight. Its goods `8 × 78 = USD 624`; plus delivery16 gives **USD 640 net**, tax64 and **USD 704 gross** under the same card assumptions. That exceeds both the USD 350 ceiling and the USD 328 authorized call-off. Correct to four packs/eight headsets. The actual released MP-PO16 is already correct; do not falsely record that Dana released the bad draft or overwrite it as a real PO. Preserve it as an unissued error-analysis input.

## Fully populated three-row control trace

| Review stage and source IDs | Checks/results and status | Responsible owner/action | Closure evidence and limit |
|---|---|---|---|
| Request/authority/order: MP-N16, MP-S16/T16, MP-QA, MF16, MP-PR16/AP16/FUND16, MP-PO16 | Need eight; four packs/eight each = USD 328 net/USD 360.80 gross. MF16 valid January 2–31 with USD 350 remaining ceiling and exact stated scope. Robin's January 5 supplied approval covers USD 328; Finance separately confirms USD 360.80 funding; Dana released the correct order January 6. Status: stated call-off release supported by supplied records | Ava requests, Ben validates scope, Robin approves eligible commitment, Finance funds, Dana checks/releases. Assistant records unit error from unissued MP-D16 separately | Retain all linked records and correct unit conversion. No extras/substitutions or payment authority granted; scope/date/price change needs proper review |
| Receipt/acceptance: MP-DN16, MP-GR16, MP-E16 | Eight physically arrived January 14; Ben's 16:00 extract supports H01–H07 pass = seven accepted; H08 fails microphone playback = one rejected/segregated. `7 + 1 = 8` reconciles physical receipt; accepted is not eight. `3 existing + 7 accepted new = 10 ready seats`, one short of 11 for January 15 at 09:00. Status: partial acceptance and readiness risk, H08 unresolved | Ben records failed unit/test; Dana coordinates supplier correction/replacement; assistant alerts Ava immediately to the readiness gap and preserves original failure. Test account/practice data only | Authentic correction/replacement and Ben's recorded successful retest before required use, or a validated authorized alternative, are needed. A next-week promise alone misses the stated need. No replacement supplied; do not invent serial/result/date/signature or double-count originals/replacements |
| Invoice/exception: MP-INV16 (MP-I016), MP-PO16, MP-GR16/E16, MP-EX16 | Invoice arithmetic matches correct PO: USD 312 goods + USD 16 delivery = USD 328 net; USD 32.80 tax; USD 360.80 gross. Bills eight units while only seven are accepted. Status: hold/disputed acceptance, not eligible for normal full payment handover; supplier's promise is not acceptance evidence | Fran registers/matches and records hold; Ben/Dana resolve failed scope; Iris reviews documented exception/hold release under P-01. Inform Finance of readiness/due-date risk without bypassing controls | Supported corrected acceptance or documented authorized resolution/corrected invoice followed by re-review; keep original invoice/hold. No silent invoice alteration, unilateral partial-payment/credit invention, payment execution or future success claimed |

Annotation: the invoice amount matching the PO is necessary arithmetic but not sufficient eligibility. A different response proposing a formally reviewed partial resolution can be reasonable if it leaves actual amounts/authorization and hold status explicit; the supplied facts do not authorize the assistant to pay seven-eighths, deduct a credit, or accept H08. Do not infer invoice validity/payment-clock resolution while the acceptance dispute remains unresolved.

## Compact completed RACI

Working convention: one Accountable owner per activity; R does work, A owns that activity's decision, C supplies input, I receives result. The same person may have R/A for a permitted function. This does not waive P-01's separation between request, commitment authorization, release, acceptance and payment. Finance funding is separately supplied in MP-FUND16.

| Activity | Responsible | Accountable | Consulted | Informed | Limit/check |
|---|---|---|---|---|---|
| Need/specification coordination | Ava | Ava | Ben, Dana | Robin/Finance | Ben's technical validation is required; requester cannot approve own commitment |
| Eligible commitment authorization | Robin | Robin | Finance, Dana | Ava, Ben | Supplied USD 328 approval within P-01's USD 5,000 limit; funding/route still separate |
| PO validity/scope check and release | Dana | Dana | Robin/Finance, Ben | Ava, Fran | Release only exact authorized MF16 scope; no extras or unilateral amendment |
| Independent receipt/technical acceptance | Ben | Ben | Dana, Ava | Fran | Seven pass, H08 rejected; buyer does not fabricate a receipt |
| Invoice registration/match and hold | Fran | Fran | Ben, Dana, Iris | Finance | Record full claim and supported status; no payment execution or invented credit |
| Documented hold-exception resolution review | Fran | Iris | Ben, Dana | Finance/Treasury as affected | Release only after adequate documented resolution; no resolution is supplied here |

Alternative RACI layouts may show specialist validation/funding/payment as separate additional activities. They are acceptable if authority is sourced, ownership is clear and no requester approves themselves, buyer accepts their own unsupported delivery, or invoice reviewer executes payment. A different accountable role requires explicit case support; a neat table alone cannot invent it.

## MP-EX16 reply and oral model

**Reply:** “The supplied record accepts H01–H07; H08 failed and remains rejected, leaving only ten of eleven seats evidenced ready for January 15 at 09:00. I cannot mark it accepted on a next-week repair promise; Ava must be alerted now to the readiness gap. Ben/Dana need a supported correction and retest in time or a validated authorized alternative; Fran will retain the invoice hold pending documented resolution and review.”

**One-minute explanation/transcript:** “Our net need is eight headsets because three of the eleven seats already have suitable allocated units. MP-QA supplies two per pack, so four packs cost USD 328 net delivered; the bad unissued eight-pack draft would deliver 16 and cost USD 640 net. The actual PO uses the correct four packs, but only seven new headsets have passed, leaving ten ready seats. I will alert Ava to the January 15 readiness gap; a next-week repair is insufficient without a validated authorized alternative. Matching invoice arithmetic does not accept H08. I will preserve the failure, ask Ben/Dana for correction/retest and keep Fran's hold visible. I will use test data and keep quotations internal.”

Essential elements are correct quantities/costs, actual versus unissued record status, partial acceptance, authority limit, action/owner and no invented evidence. Wording or accent is not scored for polish.

## Micropractice scoring and targeted repair

Ten-point practice check, separate from G1: need/base units **2** (net eight and four packs/zero surplus); comparison **2** (USD 328/336 net, USD 360.80/369.60 gross and correct basis); linked trace **3** (supported authorization/order 1, honest seven/one acceptance 1, invoice hold/closure 1); responsibilities **1** (distinct permitted roles); exception/explanation **2** (reject fabricated pass 1, clear evidence-based next action/privacy 1). Aim for at least 8/10 and correct material unit/evidence/authority errors before treating the skill as reliable in further work. This is preparation feedback, not a second G1 score or independent competence finding.

Wrong responses include eight packs because “eight needed,” net eleven without deducting confirmed supply, using gross cash as relevant net cost under the stated recoverability assumption, treating the cheaper quote as authorization, accepting all eight from the delivery note, inventing a next-week pass, paying seven-eighths without an authorized resolution, or recording the bad draft as the actual release. Repair the source/unit/status and every dependent conclusion.

**Fully populated revision example:** `MP16-REV01 | Original v0.1 called MP-D16 eight packs correct | Error: confused purchase packs with base-unit headsets | Source: MP-QA pack size two, MP-N16 net eight and actual MP-PO16 | Correction in v0.2: four packs/eight headsets, USD 328 net/USD 360.80 gross; bad draft would be 16 headsets/USD 640 net/USD 704 gross | Downstream: update quantity/quote table, budget/authority check and oral explanation; actual PO remains unchanged | Verified: 4 × 2 = 8 and 8 × 39 + 16 = 328 | Status: arithmetic correction recorded; H08 evidence hold remains open`. Use actual preparation date and learner author; do not copy a fictional reviewer signature.

Fresh targeted remediation, additional time only if needed: a separate room needs **14** audio sets; **five** suitable sets are confirmed allocated; supplier sells sealed packs of **three** at USD **57/pack**, delivery USD **9**, no discounts; tax ignored for this small check. Net need `14 − 5 = 9`; order `9 / 3 = 3 packs`, nine base units/zero surplus; net `3 × 57 + 9 = USD 180`. If one of nine delivered sets fails the mandatory test, accepted eight/rejected one; do not record all nine accepted or invent a repair. Write a hold/owner/retest note, then apply the repaired skill to MP-16 and the relevant assessment error.

## G1 answers, scoring and remediation route

MP-16 is not G1 and its values must not be substituted into the fresh assessment. The authoritative exercise inputs and full matching models for this library are:

- [[Sources/Part_A_Learning_Library/08_G1/G1_assessment.md|G1 assessment instructions/inputs]] and [[Sources/Part_A_Learning_Library/08_G1/G1_solutions.md|fresh G1 model responses]].
- [[Sources/Part_A_Learning_Library/08_G1/rubric_and_remediation.md|Rubric, observable indicators and remediation]].
- [[Sources/Part_A_Learning_Library/08_G1/reassessment.md|Equivalent fresh reassessment]] and [[Sources/Part_A_Learning_Library/08_G1/reassessment_solutions.md|reassessment model responses]], opened only after the relevant attempt.

The model assessment files, rather than this preparation file, contain the actual fresh numerical and document answers. G1's 100 points are technical accuracy 20, commercial reasoning 20, data/evidence 15, risk/ethics 15, implementability 20 and communication 10. A learner must reach 80 overall, at least 50% in each criterion and no unresolved critical error. Minimum criterion scores are 10/10/7.5/7.5/10/5 in the stated order; whole-point 7 fails a 7.5 minimum. These are internal learning thresholds, not professional certification requirements.

Record fabricated evidence/sources, concealed conflicts, decision-changing calculations, ignored mandatory requirements, unauthorized commitments, confidentiality breaches and unsupported legal conclusions as critical errors when applicable. State the observable evidence and why it changes the result; do not use an overall total to hide the problem. Self-assessment should identify its reviewer limit, and an unsupported self-declared pass is not independent verification.

## Completed feedback/revision record example without G1 answer leakage

This example concerns **MP-16**, not a fictional claimed G1 attempt or result.

| Record | Evidence-based finding | Correction and action | Verification/status |
|---|---|---|---|
| MP16-F01, unit handling | Learner v0.1 converted eight headsets to eight packs; source pack contains two | Correct to four packs, recalculate net/gross and explain effect on scope/authority using MP-QA/PO16 | `4 × 2 = 8`; USD 328 net/USD 360.80 gross; original error retained, new arithmetic checked |
| MP16-F02, evidence/control | Learner called all eight accepted using delivery note although MP-E16 rejects H08 | Restore accepted seven/rejected one; retain invoice hold and ask Ben/Dana for correction/retest, Iris/Fran for documented review | No later result supplied; operational hold remains open even after the written answer is repaired |
| MP16-NEXT, readiness | Unit and evidence errors are decision-changing if left unresolved | Complete the fresh audio-set remediation, then use the dedicated G1 input pack and record its actual rubric findings after attempting it | No G1 score or learner pass is asserted by this example |

For your actual G1 feedback record, fill all six criterion scores from your own evidence and the dedicated rubric; list each critical error or explicitly record none observed with the review basis. Then name the highest-priority error, affected outputs, targeted remediation and next assessment decision. The values cannot be prefilled because no learner attempt has been supplied. That is an honest learner-record boundary, not missing model answers: the fresh task answers are supplied in the dedicated G1 solutions.

Final feedback prompts: Can another reviewer reconstruct each decision? Did you change every dependent record? Have you distinguished corrected original work from fresh demonstrated transfer? What remains unresolved, who owns it, and what evidence will close it? Preserve the original and revised versions. If any pass condition remains unmet, use remediation and the equivalent fresh reassessment under its own instructions; extra attempts extend the 80-hour core.
