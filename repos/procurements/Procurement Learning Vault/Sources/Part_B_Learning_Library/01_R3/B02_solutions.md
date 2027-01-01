# B02 — Solutions, completed bridge and remediation

Version 1.0 | Package verified October 28, 2026 | SIMULATED | Separate answer material

## Guided examples

SP004:20 EACH at USD 2 =USD 40. SP012:3×10=30 EACH; 23÷10=USD 2.30/EACH; 30×2.30=USD 69. Both monetary adjustments are 0. SP010/011 remain included: different document lines total USD 710. SP025 stays−USD 120; it is not converted to positive or applied again to the original. SP058 similarly stays−EUR 110, reporting−USD 121. No payment/refund is proved.

## 100-row disposition and normalization model

Complete row-level answers are in [[Sources/Part_B_Learning_Library/06_datasets/model/spend_dispositions_model.csv|spend_dispositions_model.csv]] and [[Sources/Part_B_Learning_Library/06_datasets/model/spend_correction_log_model.csv|correction log]]. Read them after your attempt. The following is the decision logic, not a license to replace your evidence trail with copied totals.

| Rows | Treatment and supporting reason |
|---|---|
| SP001–SP092 | INCLUDE; source-backed invoice/credit lines; retain signed credits SP025/SP058. Normalize using exact master/category maps; pack conversion has zero monetary effect. |
| SP093 | EXCLUDE_DUPLICATE; IMP-SP093 shows same liability/document line as SP018; EUR 630. |
| SP094 | EXCLUDE_DUPLICATE; IMP-SP094 same as SP042; EUR 765. |
| SP095 | EXCLUDE_DUPLICATE; IMP-SP095 same as SP076; USD 282. |
| SP096 | INCLUDE; SRC-SP096 and LEG03 master recover BrightMop Legacy; USD 970 unchanged. A recoverable blank is not automatically a HOLD. |
| SP097 | HOLD; essential invoice ID absent in SRC-SP097. Known USD 875 retained as exposure; Finance document recovery needed. |
| SP098 | HOLD; supplier identity absent in SRC-SP098. Known EUR 730 retained; master/document custodian must identify it. No supplier/category inference substitutes for identity. |
| SP099 | INCLUDE; 2 PACK×10=20 EACH; USD 40/PACK÷10=USD 4/EACH; USD 80 unchanged. |
| SP100 | INCLUDE with source correction:3 EACH×USD 150=USD 450, raw 540; signed adjustment−USD 90. Unit price 180→150 has no additional separate monetary adjustment. |

Supplier aliases map exactly to eight canonical legacy suppliers. Category mappings: IT Equip.→IT hardware; IT Support→IT support; Cleaning→Facilities cleaning; Office Supplies→Office consumables; Training Material→Training materials; Power→Utilities; Facilities Repair→Facilities repair; Travel→Business travel. Keep unknown held identity visibly unresolved. Preserve raw business-unit/period labels when valid. All records remain in the raw file:95 INCLUDE+3 EXCLUDE_DUPLICATE+2 HOLD=100.

## Fully worked bridge

| Component | USD | EUR |
|---|---:|---:|
| Raw row count |64|36|
| Raw signed amount |26,191.00|12,734.00|
| Less confirmed duplicate amounts |282.00|1,395.00=630+765|
| Less held amounts |875.00|730.00|
| Plus signed amount correction |−90.00|0.00|
| Included analytical amount |24,944.00|10,609.00|
| Included rows |62|33|
| Difference to independent included-row sum |0.00|0.00|

USD:26,191−282−875−90=**24,944**. EUR:12,734−1,395−730=**10,609**. Reporting USD=24,944+(10,609×1.10)=24,944+11,669.90=**36,613.90**. Hand-check currency movement: raw reporting 40,198.40 minus duplicates[282+1,395×1.10=1,816.50] minus held[875+730×1.10=1,678] minus 90 =36,613.90. Rows 100−3−2=95. Independent analytical subtotal should agree, not be forced to match by a plug.

The held exposure table is USD 875 and EUR 730 (USD 803), combined reporting USD 1,678 at the stated convention. It is excluded from the principal denominator, not erased or declared invalid. If later documents resolve it, create a new analytical version, revise controls/denominators and retain the prior result.

## Exception model and annotated communication

“I will retain all 100 raw records and use documented dispositions in the analytical view. Removing confirmed reimports from the principal sum avoids counting the same liability twice; deleting the raw evidence would weaken traceability. I cannot assign unresolved identity to the largest supplier merely to produce a total. The principal result excludes known held USD 875 and EUR 730, with their USD 1,678 reporting exposure disclosed separately. Finance should obtain the missing invoice reference for SP097; the supplier-master/document owner should identify SP098. I can also show a separately labeled total-exposure view without assigning supplier shares, but it is not the validated principal spend denominator. After evidence review I will issue a new version with the resulting monetary and concentration effects. Analytical inclusion is not payment authorization.”

Essential: raw preserved; no imputation; held amounts/owners; revision trace. Optional: whether the clearly labeled exposure view is presented alongside the main analysis.

## 20-point scoring

Traceability 5: one record per raw ID, correct repeat/legitimate-line treatment and evidence references; 3–4 if a minor log field missing. Normalization 4: controlled aliases/categories 1, pack checks 1, credit signs 1, correction once 1. Bridge 6: two native bridges 2, row counts 1, correct conversion 1, independent zero checks 1, source preservation 1. Judgment 3: no guessed fields 1, held disclosure/owner 1, authority limits 1. Communication 2: usable filenames/version and concise limitations. Award partial credit for correct process with a localized arithmetic error, but resolve any decision-changing error before reliance.

Common wrong answers: subtracting 540 rather than 90; excluding all MULTI-01; losing credits; converting PACK quantities but leaving pack price; counting both original and reimport; using IFERROR(..., 0) to hide missing FX. Feedback prompt: “Can another person reproduce the difference without asking what you deleted?”

Fresh remediation: a simulated export contains USD 500 original line, a confirmed USD 500 reimport, USD 80 credit and unresolved USD 60 invoice identity; raw signed total 980. Correction to original amount is−20. **Check:**980−500−60−20=USD 400 included; hold 60 separate. Negative 80 credit remains. Repeat with your own log before reopening this answer. Optional further remediation is outside core time.

The [[Sources/Part_B_Learning_Library/08_templates/model/T01_spend_controls_example.md|completed T01 example]] supplies a reusable annotated format.

## References

See [[Sources/Part_B_Learning_Library/01_R3/B02_lesson.md#14. Verified references|B02 verified references]]: R3-S02 UK Government; R3-S03/S04/S05 Microsoft; R3-S15 ISM. All documentary values and dispositions are simulated training evidence.
