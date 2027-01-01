# B03 — Classify spend and investigate concentration

Version 1.0 | Package verified October 28, 2026 | Global L19 | R3, week 10 | SIMULATED

## 1. Prerequisite and time

Prerequisite B02's corrected analytical population and bridge. Five hours: reading 60; analysis 60 (retrieval 10, opening 20, worked checking 30); practice 120 (guided 45, independent 55, exception 20); feedback 30; revision 30. If your B02 bridge does not reconcile, repair the cause before making concentration claims.

## 2. Objectives and workplace use

You will apply an explicit category taxonomy, summarize corrected spend by supplier/category/period/business unit, calculate shares with a disclosed denominator and separate a historical finding from a commercial hypothesis. Your short spend report will identify proportionate market questions without asserting a saving or automatic consolidation strategy.

## 3. Retrieval — 10 analysis minutes

State B02's bridge formula in words. Explain why credits remain signed, why held exposure is outside the principal denominator and why a normalized supplier name requires more than similar spelling. Identify two checks that should survive any summary or chart.

## 4. Opening problem — 20 analysis minutes

A manager sees many supplier spellings and says, “We have too many suppliers. Buy everything from the largest and save 20%.” List assumptions hidden in this proposal. Which fields can show recorded concentration? Which evidence would establish capacity, substitution, switching cost and future competition? Record answers before reading further.

## 5. Explanation

**Classification** assigns records to controlled groups. A **taxonomy** is the agreed dictionary of those groups. Here NS-CAT-v1.0 maps raw categories to eight categories. Preserve raw labels and taxonomy version so a changed definition can be traced. Category describes the purchase, supplier identifies the counterparty, period identifies timing and business unit identifies the organizational consumer; these are different dimensions. A supplier might span several categories in real work. In this dataset the supplier/category relationship is unusually simple and must not become a general rule. CIPS identifies these views as useful analysis dimensions. [R3-S01, CIPS, Spend analysis](https://www.cips.org/intelligence-hub/finance/spend-analysis).

**Concentration** describes how much of a defined total lies with a few members. Supplier share=that supplier's included signed reporting spend÷all included signed reporting spend. State period, denominator, currency/tax basis, exclusions and whether credits are netted. A share using gross invoices answers a different question from one using net activity. Do not switch denominators to make a message stronger. If the denominator is zero or negative, or credit-heavy activity makes a share negative, do not present a conventional percentage without explaining its meaning and investigating the population.

A high recorded share can justify investigating dependency or alternatives. It does not prove supplier market power, poor value, supplier failure, a universal 80/20 rule or a feasible saving. Fewer suppliers might reduce administration yet increase dependency; more suppliers might support resilience yet complicate coordination. Those tradeoffs need R4 market/capability evidence. A change in total spend may reflect quantity, unit price, product mix or currency, so a period comparison is a question rather than a performance conclusion. [R3-S15, ISM, opportunity discovery and price/volume/mix](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/).

A **PivotTable** is an interactive summary of underlying rows. It can help compare dimensions, but Excel may summarize numeric-looking text by COUNT rather than SUM; source changes also need refresh. Check type, aggregation, source range and grand total. A formula summary is a useful independent check, not proof that the source is correct. [R3-S06, Microsoft, Values and Refreshing](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data).

Use SUMIFS to sum only rows meeting the required dimensions/disposition. Equal-sized ranges are required. A count of lines is not a count of suppliers or invoices. Retain an explicit “Unclassified” category if a supported included row lacks category evidence; investigate rather than excluding its amount to improve the chart. [R3-S05, Microsoft, SUMIFS](https://support.microsoft.com/en-us/excel/functions/sumifs-function).

Use the reusable [[Sources/Part_B_Learning_Library/08_templates/T01_spend_controls.md|T01 spend-controls template]] for the charter, issue log and bridge; its completed example is feedback material.

## 6. Workflow

| Owner and inputs | Action | Output/check |
|---|---|---|
| Dana: B02 analytical rows, [[Sources/Part_B_Learning_Library/06_datasets/source_records/category_map.csv\|category map]], [[Sources/Part_B_Learning_Library/06_datasets/source_records/supplier_alias_map.csv\|alias master]] | Apply controlled mappings, retaining source fields and taxonomy version. | Coverage/unclassified log; no identity guessing. |
| Dana: included signed USD | Group by supplier, category, period and business unit. | Four separate summaries; each grand total equals the corrected included control. |
| Dana | Sort supplier/category amounts descending; calculate shares and top-three cumulative share. | Denominator and net basis displayed; shares reconcile before rounding. |
| Dana; Fran checks | Independently sum selected records and compare to summary/PivotTable. | Source range, SUM versus COUNT and refresh checked. |
| Dana; Ava/Cora review | State findings, limitations and evidence requests. | Decision-linked report distinguishes observation, hypothesis and next test. |

Workbook: [[Sources/Part_B_Learning_Library/07_workbooks/R3_Spend_Learner.xlsx|R3_Spend_Learner.xlsx]]. Input decisions are Decisions!A6:J106; prepared 100-row table Prepared!A6:U106. Supplier summaries Spend!C15:G22; category J15:L22; period C27:D38; business unit G27:H29; concentration/held exposure J27:K30. FX is Spend!D4; included denominator D11. Check ranges at Checks!C6:F19 after completing formulas. The CSV manual route uses your B02 dispositions and formulas **supplier_amount=SUMIFS(reporting_USD, supplier, selected_supplier, disposition,"INCLUDE")** and **share=supplier_amount/SUM(included_reporting_USD)**. The names stand for aligned 100-row columns, not literal Excel defined names. Format shares to one or two decimals only after calculating unrounded values.

## 7. Worked example — 30 analysis minutes

A small separate teaching population has supplier X USD 600, Y USD 300 and Z USD 100, all supported included net amounts. Denominator=600+300+100=USD 1,000. X share=600÷1,000×100=60%; top-two share=(600+300)÷1,000=90%. Check 60%+30%+10%=100%. If a USD 200 X credit arrives in the same population, X net becomes 400 and total 800; X share=400÷800=50%, not 40%. Numerator and denominator both change.

Weak conclusion: “X's 60% proves it is overpriced.” Improved: “X accounts for 60% of this defined net population; investigate substitute requirements, capacity and dependence before a sourcing route is chosen.” Share is an observed pattern; overpricing is an unsupported causal judgment.

Now trace one normalized category from your B02 rows to its source mapping, and hand-add its included amounts. Compare the result to a formula summary. For a services example, a cleaning-month amount cannot be compared directly with a computer-unit amount merely because both are labeled spend; use category totals for expenditure and appropriate unit measures for price questions.

## 8. Common mistakes

Different views accidentally use different populations; compare each grand total. Supplier spellings appear as separate entities; use supported canonical identities. A PivotTable counts text amounts; inspect Values and data type. Monthly figures are read as price trends; check quantity/mix/FX. Shares are presented as market shares; relabel historical invoice concentration. Rounding each line before summing introduces small differences; retain full precision and disclose display rounding.

## 9. Guided practice — 45 minutes

**Situation/role:** Dana prepares an auditable supplier summary. **Inputs:** your B02 corrected rows, category/alias maps and workbook ranges above. **Task:** build the supplier amount/count table, check its total, calculate individual shares, sort and calculate cumulative top-three share. Start with one supplier hand-sum; complete the other suppliers with reduced support. Write a two-sentence finding containing period, net basis and denominator, followed by a limitation. **Constraints:** use only included rows in principal shares; disclose held exposure separately; do not infer market facts. **Output:** **B03_guided_summary.md** plus saved workbook. **Success:** supplier total ties to B02, count means lines, and the conclusion fits the evidence.

## 10. Independent workplace practice — 55 minutes

**Situation/role:** analyst briefing Ava/Cora before market research. **Inputs:** your B02 outputs, raw source controls, mapping files and guide/bridge; do not use model summaries before attempting. **Task:** complete category, monthly and business-unit views; cross-check each grand total. Produce three supported findings, three limitations and three follow-ups with owner/evidence needed. Include one goods and one services implication, and identify a classification limitation. Draft a concise executive note with a concise table; wide details stay in the workbook. **Constraints:** no automatic consolidation or savings percentage; no scope changes; historical invoices are not new bids. **Outputs:** **B03_spend_report.md** and completed workbook. **Success:** four reconciling views, explicit denominator and exposure, observations separated from hypotheses, and actionable evidence requests.

## 11. Exception — 20 minutes

**Input M-B03:** a slide says, “The top three suppliers control the market. Apply the 80/20 rule and consolidate cleaning with the hardware supplier.” **Role:** Dana. **Task:** correct the claim, explain two commercial risks and propose the next evidence check for each. Also state how newly resolved held amounts would affect supplier shares. **Output:** **B03_exception.md**. **Success:** distinguish recorded share from market structure; no unsupported supplier capability; revised denominator/version if evidence changes. All communication is simulated.

## 12. Submission, feedback and revision

20 points: normalized population 4; four-summary reconciliation 5; concentration arithmetic 4; commercial reasoning/limitations 5; communication 2. A fabricated supplier capability or a decision-changing denominator error requires correction before reliance. Use 30 minutes with [[Sources/Part_B_Learning_Library/01_R3/B03_solutions.md|key]] to identify the first divergence from source, then 30 to revise formulas and wording. Record why one alternative interpretation was rejected; preserve your first attempt.

## 13. Recap, glossary and connection

**Taxonomy:** controlled grouping dictionary. **Dimension:** a view such as supplier or period. **Denominator:** total defining a share. **Concentration:** distribution among members. **Mix:** composition of purchases. **PivotTable:** interactive aggregation. A defensible spend report says what happened in the defined data and what evidence is still needed. B04 moves from expenditure totals to comparable prices and cost drivers.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S01** — Chartered Institute of Procurement & Supply (CIPS), [Spend analysis](https://www.cips.org/intelligence-hub/finance/spend-analysis). Publication date not stated. What is spend analysis in procurement?; How do you analyse procurement spending? Main article.
- **R3-S05** — Microsoft, [SUMIFS function](https://support.microsoft.com/en-us/excel/functions/sumifs-function). Publication date not stated. Syntax and arguments; examples; Common Problems / Best Practices, especially same-sized ranges.
- **R3-S06** — Microsoft, [Create a PivotTable to analyze worksheet data](https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data). Publication date not stated. Working with PivotTable Values; Refreshing PivotTables; Before you get started; Data format tips and tricks.
- **R3-S15** — Institute for Supply Management (ISM), Inside Supply Management, [AI-Driven Spend Analytics: From Visibility to Verified Value](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/). 2026-10-06. Start With a Trusted Foundation; Move From Reporting to Opportunity Discovery; Connect Analytics to Procurement Execution; Measure Value, Not AI Activity.
