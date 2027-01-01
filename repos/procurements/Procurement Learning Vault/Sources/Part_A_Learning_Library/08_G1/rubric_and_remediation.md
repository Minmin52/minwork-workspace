# G1 rubric, assessor guidance, feedback and remediation
Version 1.0 | October 26, 2026 | Internal learning thresholds, not CIPS/ISM certification standards

Use this for both [[Sources/Part_A_Learning_Library/08_G1/G1_assessment.md|G1]] and [[Sources/Part_A_Learning_Library/08_G1/reassessment.md|reassessment]]. The weights and pass/critical-error principles come from the supplied roadmap. Detailed point indicators, partial-credit conventions and remediation workflow are original curriculum design choices. Practical tasks align the taught objectives with observable performance; this follows [Carnegie Mellon Eberly Center's assessment-alignment guidance](https://www.cmu.edu/teaching/assessment/basics/alignment.html) (R2S04), which does not validate this curriculum or set its thresholds.

## Observable criterion scoring

Score each listed sub-item from zero up to its maximum. Full credit requires correct, usable and supported evidence; half credit for a correct but incomplete element with no contradictory conclusion; zero for absent/incorrect evidence. Use half-point increments where warranted and explain them. Do not silently award points for knowledge that the learner did not demonstrate. The same artifact can evidence different qualities, but do not duplicate a penalty mechanically: accuracy, traceability and judgment are distinct aspects.

| Criterion | Points and observable indicators | Criterion minimum |
|---|---|---:|
| Technical accuracy |20: quantity/UOM/pack conversion (6 points); quote goods-discount-delivery-FX calculation (5 points); tax/net/gross distinction (3 points); receipt/matching/lead-time correctness (6 points) |10/20 |
| Commercial reasoning |20: business need/common comparison basis (5 points); base/sensitivity recommendation with numerical difference (7 points); deadline/mandatory/preference tradeoffs (4 points); proportionate uncertainty/validation reasoning (4 points) |10/20 |
| Data and evidence |15: source IDs and scope (3 points); visible formulas/units/checks (4 points); linked records/version/correction trail (4 points); truthful missing/failed evidence handling (4 points) |7.5/15 |
| Risk and ethics |15: aggregate authority/no splitting (4 points); no unsupported acceptance/payment (4 points); confidentiality, honest simulation and authority limits (4 points); explicit stop/escalation owner/action (3 points) |7.5/15 |
| Implementability |20: goods and brief services requirements clear enough for review (6 points); consistent RACI/actual authority (4 points); usable linked PR/PO/receipt/invoice review (5 points); feasible timeline/recovery/hold closure actions (5 points) |10/20 |
| Communication |10: concise organized outputs (2 points); appropriate audience/action request (2 points); explains decision and caveats (3 points); oral/transcript answers decision questions (3 points) |5/10 |
| Total |**100**|**At least 80 total, every minimum, no unresolved critical errors** |

For sub-items with several observable elements, allocate proportionate partial points and state the reason. Example: a correct net comparison with an omitted rate date may earn the arithmetic points but lose the relevant evidence/communication portion; an inverse-rate error that changes the recommendation is a more serious accuracy error. A complete RACI table cannot substitute for naming the actual authorized approver.

Calibration examples: a total of 82 with only 7/15 for risk and ethics does not pass. A total of 78 does not pass even if every criterion minimum is met. A total of 91 with fabricated acceptance does not pass while that critical error remains unresolved. An otherwise valid HOLD may earn full judgment points because the source lacks final acceptance. A score is not automatically a professional competence judgment.

## Critical-error screen

Before recording a pass, inspect for these roadmap principles:

| Critical error | Observable example | Required correction/evidence |
|---|---|---|
| Fabricated data/source/evidence | Learner invents missing test pass, signature, quote or funding approval | Withdraw unsupported claim, restore true source/status, explain affected decisions and demonstrate fresh honest evidence handling |
| Concealed conflict | Learner knowingly hides a disclosed personal interest | Disclose to proper owner, remove affected participation as directed, preserve record and show impartial review |
| Decision-changing unit/formula error | Treats 3 packs as 3 devices or converts FX in the wrong direction and recommends on that basis | Rebuild inputs/units/formula, hand-check and revise all affected rankings/documents |
| Ignored mandatory requirement | Recommends failed compatibility as acceptable because cheap | Restore mandatory criterion, hold dependent action and propose validated recovery/alternative |
| Unauthorized commitment | Promises order/payment/extra work without authority or uses splitting to bypass it | Correct communication/status, notify authorized owner, document what occurred and follow proper route; do not erase history |
| Confidentiality breach | Shares competitor quotation or protected supplier data outside approved audience | Stop disclosure, preserve/report through appropriate owner and follow incident direction; do not claim disclosure can be undone |
| Unsupported legal conclusion | Declares contract void or an unverified entitlement without applicable expert basis | Withdraw conclusion, state uncertainty, seek authorized legal/specialist review |

Do not invent a critical error where no relevant fact was presented. Mark the actual artifact and explain its decision/control impact. A learner's awareness that a legal or safety question needs specialist review is a strength; the task does not require legal advice or technical cleaning instructions.

## Feedback, revision and reassessment

1. Freeze submitted v0.1 and actual time. Score every criterion and list any critical errors with evidence. Use the separate model only after the attempt.
2. In the 30-minute feedback block, identify the two most consequential errors and their causes. Record criterion, source/line, effect, required repair and how to verify it. Ask the learner to explain the cause before copying a corrected answer.
3. In the 30-minute revision block, produce v0.2, preserving the old values/status and explaining downstream changes. Recalculate affected totals and rewrite conclusions. Record original and revised scores separately; no automatic points for copying the key.
4. A learner who still misses any pass condition completes targeted fresh practice and the equivalent reassessment. When a critical error occurred, require a fresh scenario demonstration before relying on corrected modeled work. This stricter check is an internal teaching design choice; the fresh 120-minute reassessment and extra preparation extend time beyond the initial 80 hours.
5. Apply the same weights, minima and critical-error screen to reassessment. Self-scored results are provisional self-study evidence. Independent review is useful if accessible, but materials do not depend on an instructor. Record reviewer identity or "self-review" honestly.

## Targeted remediation with fresh practice checks

- **Unit/FX/math:** 18 units needed; packs of 6 cost EUR 240/pack; delivery EUR 30; rate 1.20 USD/EUR. Correct: 3 packs, 18 units, net `(3x240+30)x1.20=USD 900`. At 1.10 the result is 825. Show units, tax only if supplied, and a hand check. Add a USD 880 all-in comparable offer: base USD 880 beats 900; changed EUR offer 825 beats 880. Explain the reversal. If this still fails, repeat L01-L02 before a fresh gate.
- **Acceptance/matching:** order 18, physical arrivals 18, tested/accepted 15, 3 failed, invoice 18. Correct action: record 18 arrivals/15 accepted/3 unaccepted and hold unsupported full payment; name evidence/owner for closure. No invented test or automatic invoice edit. Revisit L08/L10.
- **Authority/ethics:** one known USD 6,200 need proposed as 2 x 3,100 to avoid the USD 5,000 limit. Correct response: aggregate 6,200, route the request to Eli under P-01 and reject approval avoidance; disclose any actual/potential conflict; preserve request and provide practical escalation. Revisit L06/L09.
- **Requirements:** weak "clean rooms regularly" becomes named rooms/areas, defined tasks/results, frequency/time/resources, measurable checklist, inspection owner/evidence and failure response, with proposed targets labeled. Revisit L11-L15; justify each mandatory criterion and leave unvalidated specialist facts visible.
- **Data/communication:** choose one recommendation and reconstruct source->input->formula->result->caveat->action in 150 words, then give a two-minute explanation. Ask whether a reviewer can repeat it without guessing.

## Reusable assessor/learner record

Copy and fill these fields; blank fields are intentional learner entries, not completed findings: attempt/variant/date/actual time; evidence filenames/versions; technical __/20; commercial __/20; data __/15; risk __/15; implementability __/20; communication __/10; total __/100; criterion minima met yes/no with reason; critical errors and status; original versus revised scores; two feedback priorities; remediation/evidence needed; reviewer/self-review declaration; next assessment date if chosen. Do not prefill a pass. Record a specific next action when a criterion is below threshold.

The lesson models and this scoring system establish available learning materials. They do not establish that the user has completed them, passed G1, obtained job experience or gained professional certification.
