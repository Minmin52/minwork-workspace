# B02 — Clean and reconcile the 100-row spend file

Version 1.0 | Package verified October 28, 2026 | Global L18 | R3, week 9 | SIMULATED

## 1. Prerequisite and time

Prerequisite B01 and its raw-control charter. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checks 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. Raw records remain unchanged. See the [[Sources/Part_B_Learning_Library/06_datasets/data_dictionary.md|dictionary]] for field meanings.

## 2. Objectives and workplace tasks

You will produce a 100-row disposition log, source-backed normalization/correction log and currency-specific reconciliation bridge. You will handle legitimate invoice lines, reimports, credits, missing fields, pack sizes and FX without hiding their effects. These outputs allow Finance and a sourcing analyst to reproduce a cleaned spend view.

## 3. Retrieval — 10 analysis minutes

Without notes, define grain and source control; explain why two lines with the same invoice number may be legitimate; write EUR×USD/EUR; and explain why a negative credit should not be removed as an outlier. Check B01 and correct one explanation before proceeding.

## 4. Opening problem — 20 analysis minutes

A colleague uses “Remove Duplicates” on invoice number, then deletes blank supplier names and negative amounts. The spreadsheet now looks tidy. Would you trust it? Identify three ways valid expenditure could have disappeared and name evidence that would establish the right treatment. The objective is an auditable analysis, not the cleanest-looking table.

## 5. Explanation

**Cleaning** makes data usable while preserving its original meaning. Keep raw values and add analytical fields. A transformation log records original value, revised value, evidence, reason, owner and review status. A matching name is an alert; it is not proof of legal identity. Use the supplied exact alias master to normalize to a canonical supplier. A similar name without master/document support remains unresolved. Spend-method guidance stresses normalized dimensions and retained lineage. [R3-S15, ISM, trusted foundation](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/).

A **duplicate candidate** becomes an analytical exclusion only after evidence shows the same liability was exported twice. Different invoice lines remain separate. Excel's deletion tool acts on selected columns, so the result depends on the key you choose; preserve the original before using it. We use a disposition field instead of deleting records. [R3-S03, Microsoft, Find and remove duplicates](https://support.microsoft.com/en-us/excel/find-and-remove-duplicates).

The Northstar analytical dispositions are **INCLUDE** (essential evidence supports principal analysis), **HOLD** (essential evidence unresolved) and **EXCLUDE_DUPLICATE** (confirmed repeated import). HOLD preserves known amount/currency outside the principal denominator, with an owner and evidence request. It is neither zero expense nor proof of invalid payment. Missing category can remain “Unclassified” without destroying otherwise supported spend; missing supplier identity or invoice identity is material under this teaching rule. Different missing fields need different treatment. Completeness, validity and accuracy are separate checks. [R3-S02, UK Government, data-quality dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework).

**Unit normalization** expresses comparable quantities/prices in a base unit. If two packs contain 10 items each, quantity becomes 20 EACH and pack price is divided by 10; the line amount stays unchanged. Never sum HOUR, MONTH, TRIP and EACH as a meaningful total quantity. A credit is kept negative once. Do not subtract the original invoice again merely because its linked credit already reduces the signed total.

A text-cleaning helper such as **TRIM** removes ordinary excess spaces, but Excel TRIM does not remove the nonbreaking-space character 160 by itself. **=TRIM(SUBSTITUTE(cell, CHAR(160)," "))** can prepare a comparison string; it still does not verify identity. Use the source-backed alias after any text preparation. [R3-S04, Microsoft, Trim Remarks](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.trim).

A **reconciliation bridge** explains every monetary change: raw signed total minus confirmed duplicate amounts minus held amounts plus signed monetary corrections equals included analytical net. Build it per currency; only then translate included EUR at 1.10 USD/EUR. Display the difference between bridge result and independent included-row sum; it must be zero. Monetary corrections occur once even when both unit price and extended amount are updated. Normalizing category, spelling or pack units normally has zero monetary effect.

## 6. Step-by-step workflow

| Owner/input | Action | Output/check |
|---|---|---|
| Dana: [[Sources/Part_B_Learning_Library/06_datasets/spend_raw_100.csv\|raw 100]], B01 controls | Preserve RawData; create one analytical record per row ID. |100 raw IDs retained; original values unedited. |
| Dana: [[Sources/Part_B_Learning_Library/06_datasets/source_records/invoice_extracts.csv\|invoice extracts]], [[Sources/Part_B_Learning_Library/06_datasets/source_records/import_events.csv\|import events]] | Join by source-document/import identity; assess repeats, blank fields and price/amount differences. | Disposition, evidence ID, reason and owner for every row; no guesses. |
| Dana: [[Sources/Part_B_Learning_Library/06_datasets/source_records/supplier_alias_map.csv\|alias master]], [[Sources/Part_B_Learning_Library/06_datasets/source_records/category_map.csv\|category map]] | Map exact supported aliases; retain source labels; normalize units. | Canonical dimensions plus original fields; line amounts preserved unless source correction supports change. |
| Dana; Fran reviews | Calculate corrected native amount, included signed amount and reporting USD. | Separate native bridge, included-row sum and zero difference. |
| Dana; evidence owners | Publish issues/limitations alongside the result. | Held exposure and next action visible; INCLUDE is not payment authorization. |

Use [[Sources/Part_B_Learning_Library/07_workbooks/R3_Spend_Learner.xlsx|R3_Spend_Learner.xlsx]], original RawData!A1:U101, or a new spreadsheet linked to the CSVs. Enter dispositions and overrides in Decisions!A6:J106; calculate the keyed 100-row analytical table in Prepared!A6:U106. Complete the native bridge at Spend!C7:K9, included reporting total at Spend!D11 and checks at Checks!C6:F19. For a complete manual route create columns row ID, disposition, evidence ID, corrected_native, currency, supplier, category, business_unit, period, quantity_base, uom_base, price_base, included_native, reporting_USD and owner. **included_native=IF(disposition="INCLUDE", corrected_native, 0)**; the 0 is an intentional analytical exclusion backed by a separate disposition, not a replacement for missing source data. Reject blank/invalid FX rather than masking it as zero. **reporting_USD=included_native×IF(currency="EUR", 1.10, 1)** after validating only USD/EUR occur.

For each currency use SUMIFS with both currency and disposition conditions; raw ranges are 100 data rows. Align every criteria range with the sum range. [R3-S05, Microsoft, SUMIFS](https://support.microsoft.com/en-us/excel/functions/sumifs-function). Independent checks: count all dispositions to 100, compare bridge to row sum, hand-check one credit, one pack and one monetary correction.

## 7. Worked examples — 30 analysis minutes

**Pack SP004:** inputs 2 PACK, 10 EACH/PACK, USD 20/PACK. Quantity=2×10=20 EACH. Unit price=20÷10=USD 2/EACH. Check 20×2=USD 40, agreeing with 2×20. Normalization changes no expenditure. For SP012, repeat independently using its 3 packs and USD 23 per pack before checking the key.

**Two invoice lines:** SP010 and SP011 share INV-LEG-MULTI-01, but source lines 1 and 2 and document-line IDs differ. Their USD 500+USD 210=USD 710 are distinct hardware and adapter lines. A duplicate rule using invoice number alone would remove valid cost. Use invoice+line identity and import evidence, not just repeating values.

**Credit SP025:** the source record is−USD 120 linked to INV-LEG-0001. Keeping the signed credit reduces included invoice activity once. It does not establish a cash refund. Check the original USD 240 and this credit give USD 120 net for those two records, before considering other activity.

Weak correction note: “Changed because it looked wrong.” Improved: “RowID; source evidence ID; original and corrected field; signed monetary effect; reason; owner; review status.” The improved note enables another analyst to reproduce the bridge.

## 8. Common mistakes

Deleting repeated invoice numbers loses legitimate lines. Guessing an absent supplier conceals uncertainty. Taking absolute values of credits overstates net activity. Multiplying quantity by pack size without dividing price inflates a reconstructed total. Updating both unit price and amount with two bridge adjustments doubles a single correction. Detect these by retaining lineage and comparing source, reconstructed line amount and bridge effects.

## 9. Guided practice — 45 minutes

**Role/situation:** Dana prepares a reviewable method before processing the full file. **Inputs:** rows SP001–SP012, SP025; the five source-record CSVs linked above; raw controls; worked examples. **Task:** normalize these rows, substantiate both MULTI-01 lines, keep the credit signed, and log changes with zero versus nonzero monetary effects. Use the completed SP004 calculation, then perform SP012 without its arithmetic scaffold. Create the bridge layout by currency with columns raw, duplicate exclusions, hold exclusions, signed correction, bridge total, row sum and difference. **Constraints:** preserve all 100 raw rows; do not extrapolate a sample decision to similar-looking rows. **Output:** **B02_guided_review.md** and the first rows of **B02_dispositions.csv**. **Success:** traceable evidence and unchanged extended pack totals; bridge layout has explicit signs and units.

## 10. Independent workplace practice — 55 minutes

**Role/situation:** you complete the historical 100-row analysis for Finance review. **Inputs:** all raw 100, invoice extracts, import events, alias/category maps, raw controls and [[Sources/Part_B_Learning_Library/06_datasets/fx_assumptions.csv|FX assumptions]]. **Task:** complete one disposition per row; investigate SP093–SP100; normalize all supported aliases/categories/units; build the currency bridges and translated included total. Submit a correction log and a concise limitations note. **Constraints:** no model files before attempt; unresolved essential fields stay HOLD with named role/evidence request; tax and FX remain teaching assumptions. **Outputs:** **B02_dispositions.csv**, **B02_corrections.csv**, **B02_reconciliation.md** and your saved workbook. **Success:** all 100 rows accounted for, every material treatment cites evidence, native bridges agree with independent row sums, credits retained and reporting total traceable.

## 11. Exception — 20 minutes

**Input M-B02:** “To avoid understating spend, assign unresolved records to the largest supplier and include them. Delete the duplicate rows so nobody uses them.” **Role:** Dana. **Task:** write a concise response and a separate held-exposure table in native/reporting currency. State what documentary evidence would allow a later revision. **Output:** **B02_exception.md**. **Success/constraints:** preserve raw; no guessed supplier; distinguish principal analysis from disclosed exposure; propose owner/review/version action. The response is simulated, not sent.

## 12. Submission, feedback and revision

Criteria 20: traceability/dispositions 5; normalization/credits 4; reconciliation/FX 6; uncertainty/authority 3; communication 2. No analysis may be relied on while a decision-changing unit/formula error or fabricated identity remains. Use 30 feedback minutes with [[Sources/Part_B_Learning_Library/01_R3/B02_solutions.md|key]], tracing any difference to a specific row rather than adjusting the final total. Spend 30 revision minutes correcting the cause and rerunning the bridge; record prior result, evidence, revision and effect. Preserve the initial attempt.

## 13. Recap, glossary and connection

**Canonical name:** controlled supplier label. **Disposition:** analytical treatment. **Reimport:** repeated export of an existing liability. **Credit note:** signed reduction linked to prior activity. **Bridge:** explanation of raw-to-analysis changes. **UOM:** unit of measure. **HOLD:** unresolved essential evidence. B03 summarizes only the reconciled population and reports its denominator and limitations.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S02** — UK Government, Government Data Quality Hub, [The Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework). 2020-12-03. Core data quality dimensions; Prepare, store and maintain; User needs and trade-offs. Main text.
- **R3-S03** — Microsoft, [Find and remove duplicates](https://support.microsoft.com/en-us/excel/find-and-remove-duplicates). Publication date not stated. Remove duplicate values; lines 129-160.
- **R3-S04** — Microsoft, [WorksheetFunction.Trim method (Excel)](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.trim). 2022-01-22. Remarks, lines 48-53; last-updated field line 80.
- **R3-S05** — Microsoft, [SUMIFS function](https://support.microsoft.com/en-us/excel/functions/sumifs-function). Publication date not stated. Syntax and arguments; examples; Common Problems / Best Practices, especially same-sized ranges.
- **R3-S15** — Institute for Supply Management (ISM), Inside Supply Management, [AI-Driven Spend Analytics: From Visibility to Verified Value](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/). 2026-10-06. Start With a Trusted Foundation; Move From Reporting to Opportunity Discovery; Connect Analytics to Procurement Execution; Measure Value, Not AI Activity.
