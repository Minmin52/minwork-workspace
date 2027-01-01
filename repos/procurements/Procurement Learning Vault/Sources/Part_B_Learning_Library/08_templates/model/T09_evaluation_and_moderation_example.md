# T09 — Completed eligibility, weighted evaluation, and robustness example

Version 1.0 | SIMULATED worked model | Final R5 correspondence and workbook bindings verified

Use after your own attempt. The model demonstrates a reasoned evaluation, not a real award or sole acceptable subjective grade. All prices, supplier evidence and reviews are fictional. [[Sources/Part_B_Learning_Library/08_templates/T09_evaluation_and_moderation.md|Blank T09]] explains the method and completion fields.

## A. Frozen source and eligibility record

The live method is R5-METHOD-01 v1.0, SG2-DEC-01 December 8, 2026, 11:00 before RELEASE-01 at 11:15. RFQ-NG-27 and RFP-NS-27 v1.0 use the reviewed SP-NGNS-01 plan/SG1 closure. Originals O-G-A/B/C-01 and O-S-A/B/C-01 v1.0 were received before December 15,12:00UTC+07:00. Retain original appendices and restricted receipts. O-G-B-02 is the late revision and is excluded; it never replaces O-G-B-01. Exact source records: [[Sources/Part_B_Learning_Library/05_shared/R5_release_and_method.md|method]], [[Sources/Part_B_Learning_Library/05_shared/R5_goods_offers.md|goods]], [[Sources/Part_B_Learning_Library/05_shared/R5_services_offers.md|services]] and [[Sources/Part_B_Learning_Library/05_shared/R5_correspondence.md|correspondence]].

| Offer | Qualification/submission conclusion | Mandatory conclusion and remaining limits |
|---|---|---|
| G-A Maple | Q-01 Pass for this evaluation on dossier/IC/Q1–Q3, SG1 stock and signed changes declaration; timely original. | M-G01–06 Pass on signed BOM, complete price/date/warranty/data/acceptance declarations. Current stock/finance and future actual acceptance remain conditions. |
| G-B Harbor | Q-01 Pass for evaluation only on Q2 no advance/default acceptance and current supplied evidence; financial concern persists; timely original. | M-G01–06 Pass; PACK5 complete scope, default 30 days accepted unchanged. Requested 14 days is unapproved. Financial/stock rechecks and monitoring required before any commitment. |
| G-C Cobalt | Q-01 Pass on limited hardware/no-remote basis, with Ben restricted and Priya's recorded evaluation appointment; timely original. | M-G01 Pending until CL-G-C-01 is matched to original G-C-BOM-01; then Pass on existing 20OS/adapter inclusion. Other mandatory requirements Pass on original evidence. Future acceptance requires an unaffected authorized owner. |
| S-A Meadow | Q-01 Pass for evaluation with future financial/site/roster checks; timely original. | M-S01–06 Pass: complete one-year outcome, resources/rework, staffing/mobilization, paper/key controls and price/default terms. No future induction claimed. |
| S-B Stonebridge | Q-01 Pass subject to Q2 no advance/current-evidence conditions; thin buffer and agency/relief risk remain; timely original. | M-S01–06 Pass on original commitments. Earlier reference late rework is relevant risk evidence, not an undeclared disqualifier. |
| S-C Riverbend | Q-01 Pass on corrected roster/paper-noapp evidence and signed changes declaration; timely original. | Price/resources item Pending until CL-S-C-01 confirms original S-C-PRICE-APP-01; then Pass. The 600 fixed annual charge already existed at close; no postclose price added. |

Each full checklist records all six requirements individually in the evaluation workbooks; this concise table summarizes their conclusion. Neither a declaration alone nor an invitation guarantees performance. Confirmed-failure VAR-G-C-FAIL-01 is a separate exercise: explicit missing mandatory scope means Fail/no rank. Do not copy that status into the clarified baseline. Pending/failed offers do not set the minimum. If fewer than two comparable eligible responses remain, seek Iris's process/competition review before relying on a comparative recommendation.

## B. Goods calculation and score record

Compare 20 complete computers over 3 years at the published fictional 1.10 USD/EUR, net of assumed recoverable 10%tax. [[Sources/Part_B_Learning_Library/06_datasets/r5_tco_assumptions.csv|Buyer assumptions]] distinguish quoted acquisition, energy estimates, preventive cash, contingent recovery, existing capacity and uncertain terminal receipts. Independent normalization: Harbor 20÷5×3,350+250=13,650 USD. Cobalt(20×515+450)EUR×1.10=11,825 USD. No repair/transport double count or payment-timing discount.

| Result/points | Maple G-A | Harbor G-B | Cobalt G-C |
|---|---:|---:|---:|
| Net acquisition USD |13,000.00 |13,650.00 |11,825.00 |
| Nominal economic TCOUSD |16,460.00 |15,730.00 |16,085.00 |
| Forecast net cash excluding existing capacity USD |15,660.00 |14,930.00 |15,285.00 |
| G-TCO45:15,730/ownTCO×45 |43.0043 |45.0000 |44.0068 |
| G-QI25:grade/5×25 |20.0000 (4) |15.0000 (3) |25.0000 (5) |
| G-DEL15:grade/5×15 |15.0000 (5) |12.0000 (4) |9.0000 (3) |
| G-AF15:grade/5×15 |12.0000 (4) |9.0000 (3) |15.0000 (5) |
| Total, display 2 decimals |90.00 |81.00 |93.01 |
| Baseline comparison rank after permitted clarification |2 |3 |1 |

Full-precision totals are 90.0042527/81/93.0068387; display rounding does not alter calculation. Check: price points≤45; weights 45+25+15+15=100; grade 0–5 contribution≤its allocated points. Lowest acquisition is C, lowest economic TCO is B, and highest weighted result is C. A decision-changing invalid input must stop comparison rather than generate a plausible-looking total.

Evidence/descriptor reasons:

- **Maple:** G-A-IMP-01 gives detailed serial/BOM/accessory checks, five-kit second-review sample, buyer handoff and correction route; the complete revised-list-to-retest loop is not rehearsed, supporting G-QI4 rather than 5. G-A-DEL-01 supports January 4 whole delivery with credible local/loading/contingency controls, so G-DEL5. G-A-SUP-01 gives one-working-day acknowledgment/RMA/data/transport/escalation but limited routine-update detail, so G-AF4.
- **Harbor:** G-B-IMP-01 is a credible baseline checklist/issue route, lacking a populated handoff example, sampling rule and rehearsal, supporting G-QI3. G-B-DEL-01 supports January 5 whole delivery/one-day buffer with credible controls, so G-DEL4. G-B-SUP-01 meets exact minimum acknowledgment/claim/transport/tracking/escalation, without enhanced response/regular update, so G-AF3. Lower TCO does not erase liquidity or Elm dependence.
- **Cobalt:** G-C-IMP-01 documents integrated serial/BOM/entitlement/adapter mapping, two-role counts and a complete exception rehearsal through retest/notification, supporting G-QI5. G-C-DEL-01 meets January 6 latest delivery with credible logistics but no earlier whole-delivery buffer, so G-DEL3. G-C-SUP-01 provides four-business-hour acknowledgment plus daily progress/escalation and controlled RMA/data/transport roles, so G-AF5. The warehouse certificate does not authorize desktop remote help.

## C. Services calculation and score record

Common scope remains 12 months/250 ordinary visits. A1,150×12+300=14,100; B54×250+450=13,950; C13×1,000+600=13,600 USD, where 2 workers×2 hours×250=1,000 worker-hours. All are complete annual caps on the original evidence; fixed charges are not advances. Gross annual cash envelopes are 15,510/15,345/14,960 at assumed 10%tax, separate from net scoring.

| Points | Meadow S-A | Stonebridge S-B | Riverbend S-C |
|---|---:|---:|---:|
| S-PRICE45:13,600/annualprice×45 |43.4043 |43.8710 |45.0000 |
| S-MQ25 |25 (grade 5) |20 (4) |15 (3) |
| S-ST20 |16 (4) |12 (3) |20 (5) |
| S-RW10 |10 (5) |6 (3) |8 (4) |
| Total, display 2 decimals |94.40 |81.87 |88.00 |
| Baseline comparison rank after permitted clarification |1 |3 |2 |

S-A-METH-01 maps tasks to acceptance, daily self-check, independent supervisor sample and demonstrated trend/correction loop: MQ5. STAFF-01 has four evening headroom hours and separate morning resources, but no complete absence/handover rehearsal: ST4. REWORK-01 provides timed rehearsal/backup/repeated-failure review: RW5. S-B-METH-01 is detailed mapped method with supervisor checks but limited trend cycle: MQ4. Its two-hour evening headroom/narrow morning backup supports ST3 and its minimum ordinary-rework process without timed dispatch rehearsal supports RW3. S-C-METH-01 is complete adequate method but lacks task-to-inspection mapping/separate supervisor sample, so MQ3; corrected STAFF-01 adds absence/travel/qualified-reserve scenario checks, supporting ST5; REWORK-01 has clear sequence/morning capacity but no full rehearsal/trend loop, supporting RW4. Prior reference results inform confidence and risk, not an unannounced mandatory threshold.

## D. Moderation worked record

Preserve the original independent records. All other initial grades agree with the final goods/services tables above; the two disputed cells are completed below. Case times are UTC+07:00. An initial mistaken interpretation stays in the trail alongside the correction.

| Record and original views | Evidence/descriptor tested | Completed moderated decision and approval limit |
|---|---|---|
| EVAL-G-DANA-01, December 16, 15:00: Cobalt G-QI4 because of pricing-row ambiguity and certificate scope. EVAL-G-PRIYA-01, 15:10: G-QI5 on the original BOM and full implementation rehearsal. | CL-G-C-01 only confirms signed preclose inclusion. G-C-IMP-01 documents serial/BOM links, quarantine, replacement, corrected record, retest and buyer notification, matching G-QI5. Remote-help certificate scope remains a distinct access/qualification limit; the baseline needs no remote help. | MOD-G-01, December 17, 10:00, Dana/Priya with Iris's independent control: final G-QI5. Dana agrees; preserve her initial4 and reason. No dissent remains after review. Other goods grades retained. No averaging to4.5 or new criterion. |
| EVAL-S-DANA-01, December 16, 15:20: Riverbend S-MQ4, relying on strong roster/absence evidence. EVAL-S-CORA-01, 15:30: S-MQ3 because task-to-inspection mapping and separate supervisor sampling are not evidenced. | S-C-STAFF-01 supports staffing S-ST5. S-C-METH-01 is an adequate complete method, but lacks the distinct detail needed for S-MQ4. Strong staffing cannot supply missing method evidence. | MOD-S-01, December 17, 11:00, Dana/Cora with Iris's independent control: final S-MQ3. Dana agrees; preserve her initial4 and reason. No dissent remains. Other services grades retained; no hidden gift penalty or new requirement. |

EVAL-ENDORSE-01, December 17, 16:00, endorses the analysis for conditional recommendation only. It creates no contract, order, access or payment. Do not average where the released scale is integer0–5, bargain grades, remove initial notes or import a new bid fact. Every retained or changed mark needs its evidence/descriptor reason. A supported adjacent judgment is assessed consistently and requires recalculation, not a copied benchmark.

## E. Robustness and decision limits

| Scenario | Checked effect | Decision implication |
|---|---|---|
| Goods 25 at same conditional rate basis | AcquisitionA16,200/B17,000/C14,657.50; economic TCO20,425/19,500/19,882.50 USD | All acquisitions exceed existing 14,500 cap; C's 24 stock leaves one short. Unapproved scope/process/funds; no award-ready result. |
| GoodsFX1.25 USD/EUR | C economic TCO17,697.50 and weighted 88.9972; A90.0043, B81 | Preference changes C→A; this is a stress test, not retrospective replacement of fixed live 1.10. |
| Goodsweights 30/10/50/10 | A94.6695/B82/C79.3379 | Preference changes C→A because delivery influence increases. Live 45/25/15/15 remains frozen. |
| Services 280 same-task visits | A14,700/B15,570/C15,160 USD | Lowest-price order changes toA; B/Cexceed 15,000 cap. New calendar/access/capacity/scope unapproved for all; curve is conditional. |
| Servicesweights 30/15/45/10 | A89.9362/B74.2473/C92 | Preference changes A→C on staffing emphasis. Live 45/25/20/10 remains unchanged. |

The baseline supports conditional recommendation of goodsC and servicesA, with strong alternatives and material risks retained. CH-01-OWNER-01 later confirms the unchanged 20-seat/250 ordinary-visit baseline still meets the approved current need; extras remain separate and unapproved. If the genuine minimum becomes 25, pause the affected recommendation for revised need/funding/market/process review. No forecast becomes realized savings and no calculation authorizes commitment. Continue with the [[Sources/Part_B_Learning_Library/08_templates/model/T10_recommendation_and_handover_example.md|T10 decision example]].

## Final workbook bindings

Open these completed models only after your own attempt: [[Sources/Part_B_Learning_Library/07_workbooks/R5_Goods_Evaluation_Model.xlsx|goods evaluation model]] and [[Sources/Part_B_Learning_Library/07_workbooks/R5_Services_Evaluation_Model.xlsx|services evaluation model]]. They retain the source records, formulas and evidence behind this concise document.

| Evidence | Exact model sheet/range |
|---|---|
| Goods acquisition, cost components and three-year total | `Goods Cost!A7:Z10` in the goods model |
| Full-year services price and worker-hour basis | `Service Price!A7:S10` in the services model |
| Eligibility, price points, criterion points, total and rank | `Evaluation!A7:R10` in each model |
| Individual qualification/mandatory decisions | `Evidence!A7:J28` in each model |
| Criterion grades, source reasons and moderation | `Evidence!A32:K41` in each model |
| Independent checks and conditional recommendation | `Summary!C17:F19` and `Summary!B23:B29` in each model |

Use `Assumptions!B4` to select the published baseline or a clearly labeled hypothetical case. Scenario results do not amend the live method or authorize a changed requirement, award or commitment. Native Calc recalculation, source comparisons, boundary tests and representative visual views were checked; Excel Desktop was not directly opened.
