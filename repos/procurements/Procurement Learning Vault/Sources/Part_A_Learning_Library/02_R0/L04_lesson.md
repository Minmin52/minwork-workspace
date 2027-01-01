# L04 - Clean data and check spreadsheet analysis

Version 1.0 | R0: Data and business foundations | Prerequisite: L03 | Core time: 300 minutes.

All records are **SIMULATED**. The 30-row training history is independent of the R1 framework orders: never combine its quantities, charges or credit with PR-G01/PO-G01 or PO-S01. Read the [[Sources/Part_A_Learning_Library/06_datasets/data_dictionary.md|data dictionary]], [[Sources/Part_A_Learning_Library/06_datasets/transaction_source_notes.md|source cards]], [[Sources/Part_A_Learning_Library/06_datasets/practice_transactions_raw.csv|raw CSV]], [[Sources/Part_A_Learning_Library/06_datasets/item_master.csv|item master]], [[Sources/Part_A_Learning_Library/06_datasets/supplier_master.csv|supplier master]] and [[Sources/Part_A_Learning_Library/06_datasets/fx_rates.csv|dataset FX]]. Keep [[Sources/Part_A_Learning_Library/02_R0/L04_solutions.md|solutions]] and model CSVs closed until feedback.

## Objectives and timing

You will preserve raw records, make only supported corrections, distinguish an unresolved fact from a zero, detect candidate duplicates without deleting valid lines, compute checked net USD amounts, and produce reconciled supplier/item summaries. You will use formulas, filtering, SUMIFS, exact lookups and a useful PivotTable or manual equivalent. These skills support trustworthy comparison inputs, document tracing and a clear data-quality handover.

| Activity | Minutes | Work |
|---|---:|---|
| Read/explain | 60 | Data workflow, formulas, source decisions and summaries |
| Analyze | 60 | Retrieval 15; opening problem 20; plan checks 25 |
| Produce/practice | 120 | Guided rows D01-D08: 45; independent completion: 55; exception: 20 |
| Feedback | 30 | Compare row dispositions and totals with separate model |
| Revise/explain | 30 | Preserve v0.1, correct v0.2 and explain limits |
| Total | **300** | Five hours |

## Retrieval - 15 minutes

From memory, explain pack-to-each conversion, FX direction, the percentage base and the difference between cash and a net cost subtotal. Write the calculation for two computers at USD 700 each, 2% goods discount and USD 20 delivery: `2 x 700 x.98 +20 = USD 1,392`. Add a second check: `2 x 686 +20 =1,392`. State one reason a perfectly written formula could still produce an unusable procurement decision. A wrong unit or unsupported input is sufficient.

## Opening problem - 20 minutes

Dana receives an exported ledger and asks for supplier totals. It contains numeric text, a missing currency, an unclear unit, a missing price, a confirmed negative credit and a repeated export row. A colleague deletes every repeated transaction ID, replaces all blanks with zero and uses the master pack size for every keyboard row. The result looks tidy but loses a valid second line of T023 and hides unconfirmed facts.

The weak control is "clean until the sheet has no blanks." Improve it to "retain every source row; correct only with evidence; classify usable, duplicate and held records; total only usable rows; report the scope and unresolved facts." A blank can be truthful. A value of zero claims something different. Microsoft recommends preserving the original and checking data types before analysis; software cleanup does not verify commercial facts. [R0S10: Microsoft, Top ten ways to clean your data](https://support.microsoft.com/en-us/excel/top-ten-ways-to-clean-your-data)

## Decide the grain and keep the evidence

**Grain** means what one row represents. Here it is an exported transaction **line**, not necessarily an entire invoice. The immutable row ID D01-D30 is your bridge back to the original. Transaction T023 legitimately has a PC line and a KB line. Those lines share a transaction ID but have different items. The candidate business key is normalized supplier ID + transaction ID + item ID. It is a screening rule for this exercise, followed by source review, not a universal duplicate-invoice rule.

Never edit the only raw file. Work on a separate copy or table. Keep the original value, corrected value, field, source reference, reason, author and version in a change log. Source card SR09 confirms D09's USD currency; the blank can therefore be filled. SR29 does not confirm D29's price; it must remain held. Copying USD 700 from a nearby row would fabricate evidence. The fact that most PC prices are 700 is not confirmation that this price is 700.

Use three dispositions. **INCLUDE** means usable for this net analysis, not payment approved. **HOLD** means an essential fact is unresolved; leave dependent base quantities and values blank and describe the issue. **EXCLUDE_DUPLICATE** means a confirmed repeated export, excluded from totals while retained in the file. D30's re-export is confirmed by SR30. Candidate duplicate highlighting alone does not prove the business event is duplicate. Excel's Remove Duplicates can permanently remove records; review and preserve originals first. [R0S11: Microsoft, Find and remove duplicates](https://support.microsoft.com/en-us/excel/find-and-remove-duplicates)

## Clean the representation without inventing facts

Separate formatting from substance. D03's ` s01 ` can become `S01` using the source/master confirmation. D19's `S 02` contains an internal space; do not assume all spaces can be removed from every identifier. D11's `11/04/26` could mean two dates until SR11 confirms November 4, 2026. Normalize to `2026-11-04` after reading that card. D21's negative quantity is a confirmed credit, so do not turn it positive because negatives look untidy.

Numbers stored as text may sort or aggregate differently. D07's `$700`, D15's `1,200` and D05's `2 packs` need carefully supported numeric conversion. A comma in a quoted CSV field is part of the price text, not an extra column. Discount_pct stores whole percentages: a value of 5 means 5%, and the formula divides by 100. If software imports `5%` as the decimal 0.05, normalize it to the defined whole-percent representation using SR17; do not multiply every discount by 100 indiscriminately. Microsoft describes these text, space, number and date problems and tools such as TRIM, CLEAN, SUBSTITUTE and VALUE. [R0S10: Microsoft data-cleaning guidance](https://support.microsoft.com/en-us/excel/top-ten-ways-to-clean-your-data)

Optional helpers include `=UPPER(TRIM(D2))` for a source-confirmed identifier and `=VALUE(SUBSTITUTE(H2,"$",""))` for a source-confirmed USD price string. A helper is a proposal, not evidence. TRIM does not remove all possible Unicode spaces. Inspect the result, retain the source and document the adopted value. In this small exercise, manual entry of a confirmed corrected value with a change-log entry is equally acceptable.

## A controlled workflow - 25-minute planning block

| Role/step | Inputs/actions | Outputs/checks |
|---|---|---|
| Assistant, preserve | Count raw rows and retain immutable IDs and source text | 30-row original; versioned working table |
| Assistant, profile | Filter blanks/odd units, inspect numeric text, check master keys and candidate duplicates | Issue list; do not delete or impute yet |
| Source owner/Dana | Read provided SR confirmations; separate unsupported facts | Evidence-backed corrections or named holds |
| Assistant, transform | Normalize confirmed fields; record all old/new values; assign status | Complete working table with retained 30-row trace |
| Assistant, calculate | Apply validated unit factor, rate and net formula to INCLUDE rows | Calculated amounts; no false zeros for holds |
| Reviewer, reconcile | Check row counts, manual samples, supplier/item totals and grand total | Checked summary, limitations and follow-up log |

The raw file has A-L source fields and M simulation label. For the following optional spreadsheet recipe, copy A-L into a worksheet named `Work`, retain the simulation label in R, and add M status, N disposition reason, O base_quantity, P FX, Q net_USD, S supplier_name and T base_factor. This explicit layout matches the model's financial columns and keeps the simulation label. Masters use their supplied column order; use worksheets `Suppliers`, `Items` and `FX`. Data rows are 2:31. Preserve the raw file separately.

## Formula, filtering and lookup instructions

Excel formulas begin with `=`. Relative references such as F2 move when filled down; absolute ranges such as `$A$2:$A$4` stay fixed. Keep inputs in cells and inspect the first, middle and last filled formulas. [R0S06: Microsoft, Overview of formulas in Excel](https://support.microsoft.com/en-us/excel/get-started/overview-of-formulas-in-excel)

After source-supported normalization and disposition:

- S2: `=XLOOKUP(D2,Suppliers!$A$2:$A$4,Suppliers!$B$2:$B$4,"UNMAPPED",0)` returns supplier name by exact ID.
- T2: `=XLOOKUP(E2,Items!$A$2:$A$4,Items!$E$2:$E$4,"UNMAPPED",0)` returns base units per purchase unit. Use it only after confirming source purchase UOM agrees with the master. D28 does not meet that condition.
- P2: `=XLOOKUP(I2,FX!$A$2:$A$3,FX!$B$2:$B$3,"UNMAPPED",0)` returns USD per currency unit.
- O2: `=IF(M2="INCLUDE",F2*T2,"")` computes included base quantity.
- Q2: `=IF(M2="INCLUDE",ROUND((F2*H2*(1-J2/100)+K2)*P2,2),"")` calculates net USD. Amounts use each row's purchase unit, discount base, delivery and FX. Fix unmapped inputs before classifying a row INCLUDE.

XLOOKUP defaults to exact matching and searches from the first entry; it can return a plausible first match even if the master key is duplicated. Check master uniqueness first. XLOOKUP is unavailable in Excel 2016/2019. The documented older exact-match alternative is VLOOKUP with FALSE: for supplier names use `=VLOOKUP(D2,Suppliers!$A$2:$B$4,2,FALSE)`; a missing key should remain a visible error for investigation. Do not convert it silently to zero. [R0S08: Microsoft, XLOOKUP function](https://support.microsoft.com/en-us/excel/functions/xlookup-function)

For supplier S01's included net amount, use `=SUMIFS($Q$2:$Q$31,$D$2:$D$31,"S01",$M$2:$M$31,"INCLUDE")`. SUMIFS begins with the range to sum, followed by matching criterion-range/criterion pairs. Use aligned ranges and the USD calculated column, not a mixture of quote currencies. [R0S07: Microsoft, SUMIFS function](https://support.microsoft.com/en-us/excel/functions/sumifs-function)

Select the full table and use Data > Filter to inspect blank price/currency, HOLD status or a specific supplier. Filtering hides unmatched rows; it does not delete or repair them. Clear filters before counting the complete source population, and label intentionally filtered summaries. [R0S12: Microsoft, Filter data in a range or table](https://support.microsoft.com/en-us/excel/get-started/filter-data-in-a-range-or-table-in-excel)

## Worked rows and manual checks

D01: inputs 2 EACH, USD700/EACH, discount 2%, delivery USD20, FX1. Formula `(2 x 700 x(1-.02)+20)x 1 = USD1,392`. Base quantity 2 computers. Check discounted each price 686;2 x 686+20=1,392.

D08:1 PACK5 at EUR45, no discount/delivery, FX1.10 USD/EUR. Net `1 x 45 x 1.10 = USD49.50`; base quantity `1 pack x 5 keyboards/pack =5 keyboards`. Check 1 EUR is more than 1 USD here, so 45 EUR becomes more than 45 USD. Do not multiply the pack price by five again.

D17:2 PACK5 at USD50 with 5%discount, no delivery. Net `2 x 50 x.95=USD95`; quantity 10 keyboards. A mistaken decimal 0.05 in the whole-percent field gives 99.95, so correct representation matters.

D21: confirmed credit quantity -1 MONTH at USD1,200. Net `-1 x 1,200=-USD1,200`; base quantity -1 month. Negative is intentional. D28's unclear UNIT and D29's missing price remain held; a correct arithmetic expression cannot verify an ambiguous commercial input.

## Summarize usefully: PivotTable or manual grouping

Use a PivotTable after cleaning: select the complete Work table, Insert > PivotTable, put supplier_id in Rows, item_id in Columns, net_USD in Values and status in Filters; select INCLUDE and confirm Values uses **Sum**, not Count. If a numeric column is interpreted as text, Excel may count entries instead of summing them. Refresh after editing source values and ensure the source range still includes all intended rows. [R0S09: Microsoft, Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data)

Tool-free equivalent: make one supplier/item grid, place every included net amount in its matching cell, sum each cell, then row/column/grand totals. Both routes must produce the same supplier and item totals. Do not sum PCs, keyboards and months as a useful physical quantity; report quantities separately by item/UOM.

CSV is a text/value exchange format. It does not preserve a working formula model, formatting or an interactive PivotTable; a learner-created spreadsheet must be saved in a suitable workbook format to retain those features. The delivered model CSV is values, not a claimed live workbook. [R0S13: Microsoft, Excel formatting and features not transferred to other formats](https://support.microsoft.com/en-us/excel/excel-formatting-and-features-that-are-not-transferred-to-other-file-formats)

## Guided practice - 45 minutes

Situation: Dana wants a reliable subtotal. Role: assistant; no invoice/payment approval. Inputs: raw 30 rows, masters, FX and source cards. Output: `L04_clean_v0.1.csv` or handwritten table plus change log. Begin with D01-D08. For D01 follow the worked calculation; for D03/D05/D07 use SR confirmations and log each correction; for D08 convert without a formula prompt. Create an issue list and a duplicate-screen key without deleting rows. Check that the eight raw IDs survive. Success: correct numeric fields, visible source evidence, D08 amount 49.50 and no row loss.

## Independent workplace practice - 55 minutes

Complete D09-D30 with reduced support. Preserve all 30 rows, document every correction and classify every record. Produce a supplier/item USD summary and separate quantity-by-item report. Reconcile disposition counts to 30; independently recalculate D01, D17 and D21; compare supplier and item grand totals. Submit a short data-quality handover naming the two unresolved facts, their impact, owner and next action. No zero replacement for unknowns, no silent deletion, no invented price or UOM. Suggested allocation:25 minutes source decisions,15 calculations and summaries,15 checks and memo. Success includes an honestly limited subtotal, not a forced "complete" total.

## Exception/module-change check - 20 minutes

Dana says, "Use the master PACK5 for D28, copy 700 into D29, remove the negative credit and delete the repeated T023 line so this is finished today." Prepare a respectful response with a decision log. Identify which proposed actions contradict supplied evidence, which fact owners should clarify and which totals could change. No new source reply is available. Explain why the production task can be complete while two real-data-style facts remain held. Keep original data and the source-confirmed credit/multiline transaction intact.

## Mistakes, assessment, feedback and revision

| Mistake | Detect and repair |
|---|---|
|Blank price becomeszero | Compare source SR29; retain HOLD and blank dependent amount |
|All matching transaction IDs deleted | Check item grain and SR23/24; restore valid second line |
|Credit becomespositive | Read SR21; preserve signed quantity and evidence |
|Lookup picks first duplicate master | Check unique keys before mapping; investigate duplicates |
|SUMIFS uses quoted amounts | Mixed USD/EUR field cannot be totaled consistently; use net USD |
|Pivot showsCount | Check numeric type and Values settings, then reconcile to manual amount |
|Only visible rows treated as the population | Clear filters; count all 30 raw IDs and report subset scope |

Submit raw copy,30-row working file, correction log, disposition decisions, supplier/item summary, quantity report, three hand checks, data-quality memo and exception response. Internal practice score 20: source-backed corrections 5; disposition/traceability 5; calculations/summary reconciliation 6; judgment/communication 4. Target 16/20 and correct any decision-changing formula, unit, duplicate or invented-data error. This is an internal lesson target, not G1.

Feedback 30 minutes: open solutions/model CSVs, compare row by row and explain discrepancies before changing numbers. Revision 30 minutes: save v0.2 beside v0.1; log old/new values and downstream totals. Give a two-minute explanation of why this output is a subtotal of usable records and why 27 included rows do not prove 27 invoices are payable. A transcript is acceptable; check for grain, evidence, held facts, reconciliation and authority limits.

## Recap, glossary and next step

Reliable analysis keeps originals, states row grain, changes values only with evidence and reports uncertainty visibly. Formula checks, master-key checks and manual reconciliations work together; none replaces the others.

**Grain:** meaning of one row. **Master data:** controlled mapping of identifiers to defined attributes. **Exact lookup:** match on the full specified key. **Disposition:** included, held or excluded treatment with a reason. **Reconciliation:** proof that component counts/totals agree. **SUMIFS:** sum of numeric values satisfying declared criteria. **PivotTable:** interactive grouped summary in spreadsheet software. **Provenance:** trace from result back to source and transformation. **Imputation:** filling missing data; not authorized for unresolved commercial facts here.

Next: [[Sources/Part_A_Learning_Library/03_R1/L05_lesson.md|L05]] places these records and checks inside the procurement lifecycle. Short references: R0S06-R0S13 linked beside their substantive explanations; full dates and limitations in [[Sources/Part_A_Learning_Library/09_quality/research_r0.md|R0 research register]]. Reusable quality-check and decision fields are in [[Sources/Part_A_Learning_Library/07_templates/template_library.md|template library]].
