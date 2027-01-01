# Dataset and input catalog
Version 1.0 | October 25, 2026 | **All records are SIMULATED**

CSV files contain editable source or model values. They do not store a working formula model, formatting or PivotTables. Formula recipes and manual methods are taught in L01-L04. Preserve originals and save learner work separately. Model files are solutions: keep them closed until feedback.

| Resource | Purpose and boundary | Read with |
|---|---|---|
| [[Sources/Part_A_Learning_Library/06_datasets/practice_quotes.csv\|practice_quotes.csv]] | Three offers Q-A/Q-B/Q-C for 20 computers; numerical comparison, no award authority | [[Sources/Part_A_Learning_Library/05_shared/quote_correspondence.md\|Quote correspondence]], L01-L02 |
| [[Sources/Part_A_Learning_Library/06_datasets/practice_transactions_raw.csv\|practice_transactions_raw.csv]] | Exactly 30 independent synthetic history rows for cleaning; not the R1 orders | [[Sources/Part_A_Learning_Library/06_datasets/data_dictionary.md\|Data dictionary]] and [[Sources/Part_A_Learning_Library/06_datasets/transaction_source_notes.md\|source cards]], L04 |
| [[Sources/Part_A_Learning_Library/06_datasets/supplier_master.csv\|supplier_master.csv]] | Confirmed mapping IDs/names for the 30-row practice | L04 source cards; check keys before lookup |
| [[Sources/Part_A_Learning_Library/06_datasets/item_master.csv\|item_master.csv]] | Item/UOM/base factor mapping; does not resolve an unconfirmed UNIT | L04 source cards and held-row decisions |
| [[Sources/Part_A_Learning_Library/06_datasets/fx_rates.csv\|fx_rates.csv]] | Dated simulated USD-per-currency-unit rates for transaction history | L04 dictionary; distinct from a live bank quote |
| [[Sources/Part_A_Learning_Library/02_R0/L04_transactions_model.csv\|L04 model data]] | All 30 rows retained; 27 included, 2 held, 1 excluded confirmed duplicate | L04 solutions; net USD 14,433.50 is an included subtotal |
| [[Sources/Part_A_Learning_Library/02_R0/L04_change_log_model.csv\|L04 model correction log]] | Eleven field changes with source and reason | L04 solutions; disposition decisions are additional to field corrections |
| [[Sources/Part_A_Learning_Library/06_datasets/annex_closure_calendar.csv\|annex_closure_calendar.csv]] | Eleven fictional approved weekday closures; 261 weekdays minus 11 = 250 visits in NS-27 service year | NS-CAL-01 clarification in [[Sources/Part_A_Learning_Library/05_shared/case_brief.md\|case brief]] |
| [[Sources/Part_A_Learning_Library/06_datasets/annex_cleaning_observations.csv\|annex_cleaning_observations.csv]] | Twenty-visit synthetic NS-27 pilot to test KPI definitions, not payment evidence | [[Sources/Part_A_Learning_Library/06_datasets/annex_evidence_dictionary.md\|Pilot dictionary]], L13/L15 |
| [[Sources/Part_A_Learning_Library/06_datasets/diagnostic_transactions_raw.csv\|diagnostic_transactions_raw.csv]] | Fresh 30-row entry diagnostic dataset, independent of L04 | [[Sources/Part_A_Learning_Library/01_diagnostic/diagnostic.md\|Diagnostic]], source cards inside instructions |
| [[Sources/Part_A_Learning_Library/01_diagnostic/diagnostic_transactions_model.csv\|Diagnostic model data]] | Thirty preserved rows with dispositions and corrected values | Diagnostic solutions; open after attempt |

The linked R1 transaction records are readable Markdown inputs rather than CSV: [[Sources/Part_A_Learning_Library/05_shared/policy_and_frameworks.md|policy/frameworks and source documents]] and [[Sources/Part_A_Learning_Library/05_shared/acceptance_evidence.md|underlying acceptance evidence]]. Do not sum the independent histories, R1 orders and new-annex pilot together as company spend.

Use USD as the declared reporting currency only after applying a stated rate. Keep computer, keyboard, month, visit and labor-hour quantities separate. A deliberately held row has unresolved evidence; it is neither zero spend nor proof that the library's production is unfinished. The learner's required output is a transparent qualified subtotal and an owner/action for missing facts.
