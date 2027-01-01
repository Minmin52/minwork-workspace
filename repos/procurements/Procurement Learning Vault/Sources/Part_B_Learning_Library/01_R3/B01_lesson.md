# B01 — Spend questions, readiness and source controls

Version 1.0 | Package verified October 28, 2026 | Global L17 | R3, week 9 | SIMULATED Northstar case

## 1. Prerequisites and five-hour schedule

Prerequisite: prior study of Part A R0–R2. This lesson does not certify a G1 pass; no learner attempt evidence was supplied. Read the [[Sources/Part_B_Learning_Library/00_course/course_guide.md|course guide]] and [[Sources/Part_B_Learning_Library/05_shared/part_a_bridge.md|Part A bridge]]. B01–B08 are a curriculum-design subdivision, not an official CIPS or ISM sequence.

Allow 60 minutes reading, 60 analysis, 120 practice, 30 feedback and 30 revision. Analysis contains 15 module-opening retrieval, 15 focused [[Sources/Part_B_Learning_Library/00_course/readiness_check.md|readiness work]], 20 opening-problem analysis and 10 worked-example checking. Practice contains guided work 45, independent work 55 and exception work 20. Optional remediation is outside these 300 minutes.

## 2. Objectives and workplace use

You will define an analysis question and population, state what one record represents, distinguish missing from inaccurate information, establish source controls by currency and explain who can correct data or approve spending. These tasks support an analyst's opening brief before a sourcing recommendation.

## 3. Module-opening retrieval and readiness

Use tasks 1–4 of the [[Sources/Part_B_Learning_Library/00_course/readiness_check.md|readiness check]] for the first 15 minutes as the module-opening retrieval: units, currency, spreadsheet controls and authority. Use tasks 5–7 for the next 15 minutes as focused readiness work: need, specification/statement of work (SOW) and acceptance gaps. Do not add a second retrieval or repeat the entire check. Record answers and one repair action in **B01_readiness.md**. Open the [[Sources/Part_B_Learning_Library/00_course/readiness_solutions.md|separate readiness solutions]] during feedback. Completion is evidence of work, not certification.

## 4. Opening problem

Dana receives a 100-record historical export and the instruction, “Tell us how much we can save on the annex.” It contains invoice lines, different currencies and supplier spelling variants. NG-27 is a separate future need for 20 computers; NS-27 is 12 months of cleaning for 600 square meters and 250 scheduled visits. Historical data can identify questions; it cannot establish a future feasible offer or avoidable saving.

During 20 analysis minutes, draft three questions: one answerable after data checks, one needing other evidence and one the export cannot answer alone. Name the decision owner and harm from answering too early. Keep the goods USD 14,500 net acquisition ceiling separate from economic whole-life cost. The cleaning ceiling is USD 15,000 net for its full year. All case amounts are fictional.

## 5. Explanation: establish meaning before adding

**Spend analysis** organizes historical expenditure to show where money goes and prompt commercial investigation. Views include supplier, category, period and organizational unit. “Spend” could mean invoice activity, cash paid or orders committed; those are different populations. Here it means signed net invoice/credit-line activity for November 2025–October 2026, not a payment ledger. [R3-S01, CIPS, Spend analysis](https://www.cips.org/intelligence-hub/finance/spend-analysis); [R3-S15, ISM, trusted foundation](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/).

**Grain** means what one row represents. Here it is one exported invoice/credit-note line, including repeated imports. Row_id identifies an export record, not a unique liability. Hardware and adapters may legitimately occupy two lines of one invoice. Keep record identity and source-document line identity through sorting and filtering.

A complete file can be wrong. **Completeness** asks whether needed values are present; **accuracy** asks whether they match reality; **validity** asks whether they obey defined rules. **Uniqueness**, **consistency** and **timeliness** provide further checks. A filled supplier field may be wrong, while a blank may be recoverable from a source document. Checks should suit the decision and risk; a completed checklist cannot prove every value correct. These dimensions adapt a government method without importing a legal duty. [R3-S02, UK Government, quality dimensions](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework).

A **source control total** is supplied independently of your transformations. Tie the imported copy to controls before changing anything. Keep USD and EUR totals separate; they have different units. Later build a bridge explaining exclusions and corrections. The supplied foreign exchange (FX) rate of 1.10 USD per EUR on October 31 is an analytical convention, not an observed market rate or Finance's historical booking rate. Net recoverable-tax treatment is also a simulation assumption, not a tax-law conclusion.

Dana can propose corrections and request evidence; Fran/Finance reviews monetary evidence; owners validate needs; authorized approvers decide commitments. “Included in analysis” does not mean “approved for payment.” All communications in this library are drafts inside a simulation.

Use the reusable [[Sources/Part_B_Learning_Library/08_templates/T01_spend_controls.md|T01 spend-controls template]] for the charter, issue log and bridge; its completed example is feedback material.

## 6. Workflow

| Step/owner | Inputs and actions | Output and check |
|---|---|---|
| Dana: define | Read bridge and [[Sources/Part_B_Learning_Library/06_datasets/data_dictionary.md\|dictionary]]; specify question, population, period and grain. | Charter avoids unsupported saving claims. |
| Dana: preserve | Copy [[Sources/Part_B_Learning_Library/06_datasets/spend_raw_100.csv\|raw CSV]] without changing 100 records or 21 original fields. | Raw copy retained; stable row IDs survive sorting. |
| Dana; Fran reviews | Compare raw counts/totals by currency to [[Sources/Part_B_Learning_Library/06_datasets/source_records/raw_source_control_totals.csv\|source controls]]. | Import tie-out; differences investigated before transformation. |
| Dana: plan evidence | Read [[Sources/Part_B_Learning_Library/06_datasets/source_records/invoice_extracts.csv\|invoice extracts]] and [[Sources/Part_B_Learning_Library/06_datasets/source_records/import_events.csv\|import events]]. | Check plan with field, source, owner and unresolved status. |
| Ava/Ben/Cora | Relate historical questions to the future needs. | Scope note separates history, framework transactions and new awards. |

Use the raw CSV directly or the [[Sources/Part_B_Learning_Library/07_workbooks/R3_Spend_Learner.xlsx|Spend learner workbook]], whose original export contract is RawData!A1:U101. Use Spend!C7:K9 for the currency bridge, Spend!D11 for the included reporting total and Checks!C6:F19 for checks. Decisions!A6:J106 and Prepared!A6:U106 are completed in B02; this lesson verifies the raw import first. Amount is raw column P and currency O. Formula **=SUMIFS(RawData!$P$2:$P$101, RawData!$O$2:$O$101,"USD")** sums USD; **=COUNTIF(RawData!$O$2:$O$101,"USD")** counts rows. Range sizes must align; valid syntax does not establish valid business meaning. [R3-S05, Microsoft, SUMIFS](https://support.microsoft.com/en-us/excel/functions/sumifs-function).

## 7. Worked example

Use SP001–SP008 only. USD amounts:240+850+40+145+50=**USD 1,325**. EUR amounts:180+100+80=**EUR 360**. Reporting amount = USD 1,325+(EUR 360×USD 1.10/EUR)=**USD 1,721**. The EUR unit cancels. USD entries are not translated again.

Hand-check: EUR 360 becomes slightly more than USD 360; total should be slightly above 1,685. Result 1,721 fits. Filter by these exact row IDs and add each currency independently. This demonstration is not the 100-row cleaned result.

Weak question: “Which supplier should win because its historical spend is lowest?” Improved question: “Which supplier/category shares warrant investigation of scope, performance, capacity and alternatives before sourcing?” The second fits the evidence and identifies a next decision.

## 8. Common mistakes

| Mistake/cause | Detection and repair |
|---|---|
| Calling 100 lines 100 invoices | Compare invoice and line IDs; state the grain. |
| One mixed-currency native total | Label every unit and recalculate separately. |
| Treating blank as zero | Trace source and assign an evidence owner; zero is a value. |
| Complete equals accurate | Compare a sample and exceptions to documents. |
| Budget ceiling equals saving baseline | Identify what would otherwise be bought on equal scope. |

## 9. Guided practice — 45 minutes

**Situation/role:** Dana prepares Fran's starting brief. **Inputs:** dictionary, all raw rows, raw controls, bridge and eight-row worked example. **Task:** complete the charter below, reproduce the small example, calculate full raw counts and signed totals by currency, compare to controls and explain why a zero difference is insufficient. Use the demonstrated USD formula, then construct the EUR criterion yourself. **Constraints:** no deletions, raw edits or analytical exclusion decisions; no mixed native total. **Output:** **B01_control_charter.md** with currency, imported/source counts, imported/source amounts and differences. **Success:** source tie-out, correct grain/period/tax/FX, and one remaining quality limitation.

Blank reusable charter: purpose; decision/owner; dataset/version; grain; period; population/exclusions; currency/tax; dimensions; controls; limitations; evidence owner; next review. Complete each with a statement or an explicit question.

## 10. Independent practice — 55 minutes

**Situation/role:** junior analyst advising Ava and Cora. **Inputs:** bridge, dictionary, raw export, controls and guided charter. **Task:** write two answerable historical questions and two future-sourcing questions needing other evidence. For each specify fields, aggregation grain, check, limitation, owner and follow-up. Design five tests covering identity/duplicates, completeness, monetary accuracy, currency/units and scope. Draft a concise simulated request to Fran using document IDs. **Constraints:** no invented supplier fact or saving; retain 20 computers and 12-month/250-visit service scope. **Output:** **B01_analysis_brief.md**. **Success:** four decision-linked questions, five executable tests and a precise evidence request.

## 11. Exception — 20 minutes

**Input M-B01:** “The export reconciles, so publish it as paid spend and promise a 10% saving. Missing names are probably the usual suppliers.” **Role:** Dana. **Task:** draft a concise response explaining what can be reported now, remaining uncertainty and needed evidence. **Output:** **B01_exception.md**. **Constraints/success:** no invented saving rate; distinguish invoice activity from cash, tie-out from accuracy, forecast opportunity from realized benefit and missing identity from spelling variation. Escalate pressure without alleging fraud.

## 12. Submission, feedback and revision

Submit the four named files and preserve first attempts. Criteria: scope/grain 4; controls/units 5; executable evidence tests 5; decision/authority limits 4; communication 2 =20. A decision-changing mixed-unit error, fabricated identity or unauthorized commitment must be corrected before relying on the analysis.

Use 30 minutes with [[Sources/Part_B_Learning_Library/01_R3/B01_solutions.md|solutions]]: mark criteria, identify the consequential difference and its cause. Spend 30 revision minutes correcting it, repeating one control independently and adding an evidence/reason/effect change note. Self-assessment is not independent practitioner review.

## 13. Recap, glossary and next connection

Define the question, population and controls before calculation. **Grain:** one record's meaning. **Native currency:** source currency. **Reporting currency:** common comparison currency. **Control total:** independent tie-out amount. **Lineage:** route back to source. **P2P:** purchase-to-pay. **Net:** excluding the explicitly assumed recoverable tax. B02 builds an auditable bridge instead of silently deleting inconvenient records.

## 14. Verified references

Relevant content in the following primary sources was opened and read on October 27, 2026. Public-sector methods are adapted for this private simulation; their laws, rates and reporting obligations do not apply by implication.

- **R3-S01** — Chartered Institute of Procurement & Supply (CIPS), [Spend analysis](https://www.cips.org/intelligence-hub/finance/spend-analysis). Publication date not stated. What is spend analysis in procurement?; How do you analyse procurement spending? Main article.
- **R3-S02** — UK Government, Government Data Quality Hub, [The Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework). 2020-12-03. Core data quality dimensions; Prepare, store and maintain; User needs and trade-offs. Main text.
- **R3-S05** — Microsoft, [SUMIFS function](https://support.microsoft.com/en-us/excel/functions/sumifs-function). Publication date not stated. Syntax and arguments; examples; Common Problems / Best Practices, especially same-sized ranges.
- **R3-S15** — Institute for Supply Management (ISM), Inside Supply Management, [AI-Driven Spend Analytics: From Visibility to Verified Value](https://www.ismworld.org/supply-management-news-and-reports/news-publications/inside-supply-management-magazine/blog/2026/2026-10/ai-driven-spend-analytics-from-visibility-to-verified-value/). 2026-10-06. Start With a Trusted Foundation; Move From Reporting to Opportunity Discovery; Connect Analytics to Procurement Execution; Measure Value, Not AI Activity.
