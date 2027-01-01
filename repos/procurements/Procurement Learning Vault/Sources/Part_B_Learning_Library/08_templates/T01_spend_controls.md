# T01 — Spend classification, reconciliation and data quality

Version 1.0 | Reusable blank tool | All Northstar examples are SIMULATED

Copy the blank sections into your working file. Empty cells below are intentional learner fields. Keep raw data unchanged and retain record IDs. Write “unresolved,” an owner and an evidence request when a required fact is unavailable; a blank or a zero must not silently mean the same thing. The separate [[Sources/Part_B_Learning_Library/08_templates/model/T01_spend_controls_example.md|completed example]] is feedback material.

## A. Analysis charter

Complete each field before aggregation. The population and definition of spend determine which decisions the analysis can support.

| Field | Entry |
|---|---|
| Document ID, version, author, review date | |
| Business question and decision owner | |
| Dataset ID, file and source version | |
| Grain: what exactly one record represents | |
| Period, entity, site and population | |
| Meaning of spend: invoice, commitment or paid cash | |
| Native and reporting currencies; FX direction/date | |
| Tax basis and recoverability assumption | |
| Included/excluded/held treatment and reason | |
| Classification dimensions and mapping version | |
| Independent source counts and control totals | |
| Known limitations, evidence owner and next review | |

## B. Source-preserving preparation log

Use one stable row ID per export record. Record source-document line and import-event IDs separately. A source line can have several exports; a legitimate invoice can have several lines.

| Row ID | Source/document line | Import event | Original value | Prepared value | Field/unit | Monetary change in native currency | Evidence ID | Reason | Preparer/reviewer/status |
|---|---|---|---|---|---|---:|---|---|---|
| | | | | | | | | | |

Enter only the **net monetary adjustment once**. If unit price and line amount are two fields affected by one correction, their bridge effect must not be counted twice. A supported pack conversion normally changes quantity and price but has zero extended-amount effect.

## C. Disposition and classification table

| Row ID | Disposition | Invoice/line identity | Canonical supplier ID/name | Category | Business unit | Period | Corrected amount/currency | Quantity/base unit | Evidence/reason | Owner/next action |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

Use INCLUDE, HOLD or EXCLUDE_DUPLICATE under the stated analytical rule. These are analytical treatments, not invoice/payment approvals. Match aliases to the supplied master; text cleanup alone cannot establish identity. Do not aggregate quantities in different units. Keep signed credits.

## D. Native-currency reconciliation

| Currency | Raw count | Raw signed amount | Less confirmed repeated-import amount | Less held amount | Plus signed correction | Bridge included amount | Independent included-row sum | Difference |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| | | | | | | | | |

Formula: **raw − duplicate exclusion − hold exclusion + signed correction = included analytical amount**. Difference = bridge result − independent included-row sum. A zero difference is necessary for reconciliation but does not prove all source data accurate. Check counts: INCLUDE + HOLD + EXCLUDE_DUPLICATE = all raw records. Translate only after reconciling native amounts; currency units must cancel correctly.

## E. Summary and data-quality review

| Dimension/member | Included reporting USD | Share of disclosed included denominator | Rank if meaningful | Finding | Limitation/follow-up |
|---|---:|---:|---:|---|---|
| | | | | | |

Prepare supplier, category, period and business-unit views from the same included population; each returns to the same total. Share = member amount / included total. If the denominator is zero/negative or net credits distort a share, explain it and choose an appropriate alternative view. A historical supplier share is not a market share or proof of dependency.

| Issue ID/row | Quality dimension | Test and expected relation | Evidence/result | Consequence | Owner/due action | Status/closure evidence |
|---|---|---|---|---|---|---|
| | | | | | | |

Method sources: [CIPS, Spend analysis](https://www.cips.org/intelligence-hub/finance/spend-analysis); [Government Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework); [Microsoft, SUMIFS](https://support.microsoft.com/en-us/excel/functions/sumifs-function). The government framework supplies analytical concepts, not Northstar law.

For B01–B03 use [[Sources/Part_B_Learning_Library/06_datasets/spend_raw_100.csv|raw data]], its [[Sources/Part_B_Learning_Library/06_datasets/data_dictionary.md|dictionary and evidence links]], and [[Sources/Part_B_Learning_Library/07_workbooks/R3_Spend_Learner.xlsx|R3 Spend learner workbook]]: RawData!A1:U101; Decisions!A6:J106; Prepared!A6:U106; Spend!C7:K9 and C15:L38. Completed workbook results belong in the separate model file after an attempt.
