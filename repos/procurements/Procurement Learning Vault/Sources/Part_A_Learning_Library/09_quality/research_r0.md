# R0 research and evidence checks

Version 1.0 | Access date for every source: October 25, 2026 | Research completed before lesson authoring.

This is an authoring evidence register, not a learner lesson. All listed sources were opened and relevant content read. The roadmap establishes curriculum scope; it does not establish the financial or software claims below. No paywalled sources were used. Dates marked unavailable were not visible in the content read and have not been inferred from crawl dates. All numerical exercises, prices, currency rates, tax rates, charge bases, budgets, and policy thresholds must be labeled simulated instructional assumptions.

## Sources

### R0S01 - consistent units and unit-price checking

- Publisher: National Institute of Standards and Technology (NIST).
- Title: Unit Pricing Guide: A Best Practice Approach to Unit Pricing (NIST SP 1181-2025).
- Direct URL: <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/1181e2025/NIST.SP.1181e2025.html>
- Publication/update: June 2025; editorial approval June 23, 2025; publication record July 9, 2025.
- Read: definitions, Sections 2-3 and 8. Consistent comparison units help comparisons; unit calculations and units should be checked.
- Supports: L01 common comparison basis; L02 normalization checks.
- Limitations: US retail presentation guidance. Do not import its legal-unit, mandatory-labeling, or rounding prescriptions into a general procurement policy. Pack sizes must come from the simulated supplier record. Price per common unit alone does not establish fitness or relevant total cost.

### R0S02 - foreign exchange rates

- Publisher: European Central Bank (ECB).
- Title: What is the role of exchange rates?
- Direct URL: <https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me-more/html/role_of_exchange_rates.en.html>
- Publication/update: unavailable in content read.
- Read: "What are exchange rates?" and "Does the ECB provide exchange rates?" The article explains currency-for-currency rates and their movement; ECB reference rates are informational and need not be actual transaction rates.
- Supports: L02 recording rate direction, source/date and intended comparison use.
- Limitations: no current rate is adopted here. A stated rate such as USD per EUR must be read literally; reversing direction requires reciprocal arithmetic. A course comparison rate is not a guaranteed bank execution rate, accounting policy, or tax conversion rule.

### R0S03 - markup

- Publisher: Queensland Government, Business Queensland.
- Title: Mark-up pricing.
- Direct URL: <https://www.business.qld.gov.au/running-business/marketing-sales/marketing/calculators/mark-up>
- Publication/update: unavailable in content read.
- Read: displayed calculation: price equals cost plus cost multiplied by markup percentage.
- Supports: L03 markup denominator and contrast with margin.
- Limitations: elementary pricing calculator; it does not reveal a fictional supplier's actual costs or profit. Derive the course example independently. Do not call a percentage calculated on selling price a markup percentage.

### R0S04 - profit and financial statements

- Publisher: Queensland Government, Business Queensland.
- Title: Financial statements.
- Direct URL: <https://www.business.qld.gov.au/running-business/finance/essentials/statements>
- Publication/update: unavailable in content read.
- Read: "How to calculate profit," balance-sheet categories, and cash-flow sections. Gross profit subtracts cost of goods sold from revenue; gross margin uses revenue as denominator. Cash-flow reporting concerns cash movements.
- Supports: L03 cost/revenue/gross profit, gross margin and broad cash-flow distinction.
- Limitations: Australian business guidance contains jurisdiction-specific tax/depreciation material, excluded from Part A. Use a simplified instructional income example and explicitly state excluded expenses; do not equate gross profit with final net profit or bank cash.

### R0S05 - working capital and cash versus profit

- Publisher: US Securities and Exchange Commission (SEC).
- Title: Beginners' Guide to Financial Statements.
- Direct URL: <https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements>
- Publication/update: page last reviewed/updated February 6, 2017. Older original investor-publications version is dated February 4, 2007.
- Read: cash-flow statements; ratios/calculations; bringing statements together. Working capital is current assets minus current liabilities. Cash flows and net income are related but differ.
- Supports: L03 simple working-capital computation and timing of cash movements.
- Limitations: introductory investor education, not procurement authority or an accounting standard. Working capital is not all immediately spendable cash; receivables and inventory may be current assets. Avoid liquidity benchmarks and advanced financial analysis.

### R0S06 - formulas and references

- Publisher: Microsoft Support.
- Title: Overview of formulas in Excel.
- Direct URL: <https://support.microsoft.com/en-us/excel/get-started/overview-of-formulas-in-excel>
- Publication/update: unavailable in content read.
- Read: formula creation, formula parts, constants/references, relative and absolute references. Formulas begin with =. Copied relative references adjust; dollar-marked absolute references remain fixed when filled.
- Supports: L01 basic multiplication/division; L02 separate input cells; L04 formulas and fill checks.
- Limitations: Excel documentation; user interfaces and localized separators vary. Use plain arithmetic explanations first. A formula can faithfully calculate an incorrect input or assumption, so a hand check remains necessary.

### R0S07 - conditional totals

- Publisher: Microsoft Support.
- Title: SUMIFS function.
- Direct URL: <https://support.microsoft.com/en-us/excel/functions/sumifs-function>
- Publication/update: unavailable in content read.
- Read: syntax, argument definitions and examples. SUMIFS takes the sum range first, then criterion-range/criterion pairs and adds qualifying numeric values.
- Supports: L04 summing approved or accepted transactions by supplier/status.
- Limitations: choose equal, aligned ranges and use the actual course column names. A subtotal does not validate currency, duplicate status, or record completeness. Do not sum multiple currencies without conversion and labeling.

### R0S08 - exact lookups

- Publisher: Microsoft Support.
- Title: XLOOKUP function.
- Direct URL: <https://support.microsoft.com/en-us/excel/functions/xlookup-function>
- Publication/update: unavailable in content read.
- Read: availability note, syntax, match/search modes, example 1 and VLOOKUP equivalent. Default matching is exact and default search starts with the first item; XLOOKUP is unavailable in Excel 2016/2019.
- Supports: L04 supplier/item master mapping using a unique key, explicit missing-result text, and duplicate-key checking.
- Limitations: finding the first match is not proof that keys are unique. For older Excel, documented exact-match VLOOKUP uses FALSE. For a tool-free path, use a manually checked mapping table. Do not silently turn unmatched IDs into zero.

### R0S09 - PivotTables

- Publisher: Microsoft Support.
- Title: Create a PivotTable to analyze worksheet data.
- Direct URL: <https://support.microsoft.com/en-us/excel/get-started/create-a-pivottable-to-analyze-worksheet-data>
- Publication/update: unavailable in content read.
- Read: Windows creation, building fields, values and refresh. Use columns and one header row; verify Sum versus Count when numbers are stored as text; refresh after source changes.
- Supports: L04 supplier/category summaries and reconciliation.
- Limitations: an actual PivotTable requires spreadsheet software and is not stored in a CSV. A hand-prepared grouping table can demonstrate the same reasoning without a paid product. A correct-looking pivot does not repair dirty source data.

### R0S10 - data cleaning

- Publisher: Microsoft Support.
- Title: Top ten ways to clean your data.
- Direct URL: <https://support.microsoft.com/en-us/excel/top-ten-ways-to-clean-your-data>
- Publication/update: unavailable in content read.
- Read: basics, duplicate rows, text case, spaces/nonprinting characters, numbers and dates. Make an original-data backup; use tabular columns; helper columns can transform values. TRIM/CLEAN/SUBSTITUTE address different character issues; VALUE converts suitable numeric text.
- Supports: L04 preserving raw data, documenting transformations and checking text/numeric/date issues.
- Limitations: software transformation cannot establish missing commercial facts. Ambiguous dates, amounts, supplier identities and pack definitions require source confirmation; do not invent replacements. Retain row-level provenance rather than overwrite the only source.

### R0S11 - duplicate review

- Publisher: Microsoft Support.
- Title: Find and remove duplicates.
- Direct URL: <https://support.microsoft.com/en-us/excel/find-and-remove-duplicates>
- Publication/update: unavailable in content read.
- Read: duplicate highlighting, review and removal. Removal permanently deletes matching data; copy the original first.
- Supports: L04 flagging candidate duplicates and recording their disposition.
- Limitations: Excel's value-matching feature does not determine whether an invoice or transaction is commercially a duplicate. Use the specified key and source evidence. Repeated legitimate line items must survive cleaning; mark confirmed duplicates excluded from totals while preserving their raw rows.

### R0S12 - filtering

- Publisher: Microsoft Support.
- Title: Filter data in a range or table in Excel.
- Direct URL: <https://support.microsoft.com/en-us/excel/get-started/filter-data-in-a-range-or-table-in-excel>
- Publication/update: unavailable in content read.
- Read: applying filters, number/text/date choices, clearing filters and "Learn more about filtering." Unmatched rows are hidden.
- Supports: L04 finding blanks, outliers, exception statuses and subsets.
- Limitations: hidden rows remain records. Clear filters for whole-dataset checks and record whether a reported subtotal is for all rows or an intentional subset. A filter is not a deletion or correction operation.

### R0S13 - CSV limitations

- Publisher: Microsoft Support.
- Title: Excel formatting and features that are not transferred to other file formats.
- Direct URL: <https://support.microsoft.com/en-us/excel/excel-formatting-and-features-that-are-not-transferred-to-other-file-formats>
- Publication/update: unavailable in content read.
- Read: opening workbook-format note and CSV subsection. CSV saves displayed text/values from the active worksheet; formulas displayed as formulas become text and workbook features are lost.
- Supports: L04 explaining raw CSV inputs versus a saved working workbook.
- Limitations: do not promise preserved formulas, formatting, or an interactive PivotTable in a CSV. Deliver original arithmetic/formula recipes in Markdown and raw values in CSV. If a learner wants a working spreadsheet, they must save a suitable workbook format.

## Lesson-specific readiness checks

| Lesson | Verified claims and basis | Authoring checks before package acceptance |
|---|---|---|
| L01 Ratios, percentages, units and packs | R0S01 provides the consistent-unit comparison principle; R0S06 supports basic spreadsheet formulas. Ratios/percentage arithmetic and simulated pack examples are independently derived, not copied. | Show numerator/denominator, units, pack count, conversion factor, ordered quantity and unused surplus; distinguish a 5 percentage point change from a 5% relative change. Do not assume every pack is divisible or every vendor's "unit" means each. Give goods and service-hours examples and hand checks. |
| L02 Comparable quotes and FX | R0S01 and R0S02 support comparison units and explicit FX basis. Charge and tax treatment are simulation-specific assumptions. | Three complete quotations need common scope, currency, rate date/direction, quantity, discount base, delivery basis, tax assumption and missing-data log. Check reciprocal FX direction by units. State whether tax is assumed recoverable or unrecoverable. Show a changed assumption that actually reverses the ranking by recalculation. No jurisdictional tax claim is needed. |
| L03 Business foundations | R0S03-R0S05 verify markup/margin, profit/cash difference and working-capital formula. | Show cost 80 and price 100 gives markup 25% and margin 20%; label independently derived example. Include dated receipts/payments and opening/closing cash. A computer purchase's entire cash payment is not automatically the same period's operating expense; keep any profit example to explicit resale/consumed-service assumptions and flag asset treatment for finance. |
| L04 Data and spreadsheets | R0S06-R0S13 verify formulas, exact mapping, conditional totals, pivot behavior, backups, cleaning and CSV limits. | Supply 30 raw rows with row IDs, master mappings and source notes sufficient to resolve designed errors. Preserve raw rows; separate confirmed clean, excluded-duplicate and unresolved records. Include reconciliation, changed-row log, manual spot check, SUMIFS, exact lookup, filtering and a useful pivot/grouped summary. Verify every stated control total against the generated dataset. |

## Source boundaries and resolved differences

- The task sets 16 lessons and hours; none of the sources establishes an official CIPS/ISM lesson count, pass threshold or professional qualification.
- NIST's consistent-unit principle is useful; its retail labeling rules are context-specific. The course should teach a buyer comparison table using clearly declared units and arithmetic.
- ECB reference rates are not executable quotes. A dated simulated rate provides a controlled teaching comparison; no live market-price claim is made.
- Gross profit, markup and margin have different bases. A seller's gross profit cannot be derived solely from a purchase quotation when seller cost is unknown.
- Working capital includes noncash current assets. Paying cash for fixed assets can reduce working capital while paying down an existing payable can reduce cash without changing working capital, all else equal. These are algebraic applications, not blanket financial advice.
- Software cleanup has no authority to infer missing facts. An unresolved field is an output that triggers clarification, not an invitation to guess.
- Microsoft's software instructions govern Excel behavior. An independent learner may use a free spreadsheet or manual tables, with the same checks; interface/function parity must not be promised without verification.
- Queensland's cash-flow-payments URL timed out twice. It is not a verified cited source in this register. SEC and the readable Queensland financial-statements page replace it for the essential concepts.

## Research status

L01-L04: factual research complete and ready for original drafting. Lesson files, exercises, datasets, numerical checks, solutions and learner assessment remain the parent's production task. This research file does not certify that those future artifacts have been verified.
