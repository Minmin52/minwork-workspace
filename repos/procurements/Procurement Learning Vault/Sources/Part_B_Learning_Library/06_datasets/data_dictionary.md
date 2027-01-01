# R3 learner data dictionary

Version 1.0 | NS-HIST-20261031-v1.0 | SIMULATED | Period November 2025-October 2026

## Scope and grain

The 100 raw records are exported invoice or credit-note **lines**. They are historical data, not the new NG-27/NS-27 supplier bids. `row_id` identifies an export record; an invoice may have several legitimate lines. Use source-document and import evidence before deciding whether apparently similar records are duplicate imports or separate liabilities. Preserve all raw records, including held items, credits and exclusions.

| Field | Meaning and required check |
|---|---|
| row_id | Immutable export identity SP001-SP100. Keep it through sorting/filtering. |
| invoice_id; invoice_line | Source invoice/credit and line. Missing essential identity needs investigation. |
| invoice_date; period | ISO invoice date and YYYY-MM period; neither is a payment date. |
| supplier_id_raw; supplier_name_raw | Original identifiers/names. Validate aliases against supplied evidence rather than guessing identity. |
| category_raw; business_unit_raw | Original reporting dimensions; normalize with the supplied mapping and retain unresolved labels. |
| description | Line context, not independent proof of missing identity. |
| quantity_raw; uom_raw; pack_size_raw | Signed source quantity, source unit and number of base units per pack. Do not sum incompatible quantities. |
| unit_price_native_raw | Price per stated source unit, not necessarily per EACH. |
| currency; net_amount_native_raw | Known native currency and signed net line amount. Credits remain negative. Sum currencies separately. |
| record_type; credit_for_invoice | Invoice/credit classification and originating invoice; investigate support and avoid applying a credit twice. |
| source_document_line_id; import_event_id | Original document line and separate export/import event for traceability. |
| data_status | SIMULATED; no real supplier/payment details. |

## Supplied evidence

[[Sources/Part_B_Learning_Library/06_datasets/source_records/invoice_extracts.csv|Invoice extracts]] contain documentary fields, including explicit gaps. [[Sources/Part_B_Learning_Library/06_datasets/source_records/import_events.csv|Import events]] link exports to original liabilities. [[Sources/Part_B_Learning_Library/06_datasets/source_records/supplier_alias_map.csv|Supplier aliases]] and [[Sources/Part_B_Learning_Library/06_datasets/source_records/category_map.csv|category map]] support controlled normalization. [[Sources/Part_B_Learning_Library/06_datasets/source_records/raw_source_control_totals.csv|Raw control totals]] are a source tie-out, not completed analytical totals. Use the evidence to build your own row dispositions and correction log; the completed results are in the separate model material after your attempt.

Use INCLUDE for the principal analysis only when essential evidence supports the row, HOLD for an unresolved essential field and EXCLUDE_DUPLICATE for a supported repeated import. INCLUDE never means payment approved. Log the source, original value, proposed change, reason and owner. Unit normalization may change quantity and unit price without changing the original total. A corrected amount needs a separate monetary bridge; do not count a linked price correction twice.

Report the raw signed total, evidenced duplicate exclusions, held amounts and signed corrections in each native currency. Then convert included EUR using the explicitly simulated October 31, 2026 rate of 1.10 USD per EUR. The rate is an analytical convention, not an observed market rate or proof of Finance's historical booking rates. Use the included reporting total as a disclosed denominator; show held exposure separately.

## Planning-cost inputs

[[Sources/Part_B_Learning_Library/06_datasets/goods_tco_inputs.csv|TCO inputs]], [[Sources/Part_B_Learning_Library/06_datasets/goods_price_breakdown.csv|offered-price components]], [[Sources/Part_B_Learning_Library/06_datasets/goods_estimate_ranges.csv|estimate ranges]] and [[Sources/Part_B_Learning_Library/06_datasets/fx_assumptions.csv|FX assumptions]] describe three anonymous planning options. They are not the later R5 submissions. Each supplies the same 20 complete-computer basis; Northstar supplies displays and performs image deployment. Acquisition includes the stated operating-system license, accessories, compatible adapter and bundled warranty. Do not add a second cost for work already included.

The input CSV's `currency` column applies to **acquisition price components and fixed delivery only**. The remaining monetary allowances are denominated in USD as specified below; do not translate them again for option C.

| Input fields | Unit/basis |
|---|---|
| unit_hardware, unit_os, unit_accessories, unit_price | Source currency per complete computer: USD for A/B, EUR for C |
| delivery | Fixed amount per initial delivery in that source currency |
| operation, maintenance, quality | USD per computer per year; separate estimated cost categories |
| transition_hours; transition_rate | Hours for the whole initial project; USD per hour |
| disposal; salvage_year1, salvage_year2, salvage_year3 | USD per computer; terminal receipts are uncertain, not guaranteed discounts |
| terminal_value_after3_if_life4 | USD per computer at the three-year horizon under the explicit life-four estimate |
| replacement_transition_fraction | Fraction of the initial internal-capacity estimate incurred again if replacement is needed |
| requested_deposit_pct | Percentage points in this source CSV (20 means 20%); use the separate cash_terms_inputs fraction of 0.20 in calculations |
| supplier_maintenance_committed_native | Additional contractual maintenance commitment in source currency; zero for all three options, distinct from buyer allowances |

The reporting rate is 1.10 USD/EUR in the base case. Each recurring USD allowance already has a USD basis. Prices, energy estimates and tax treatment are fictional teaching inputs, not market observations.

Annual operation is device kWh per computer-year times the teaching electricity tariff. Maintenance covers expressly excluded consumables/logistics rather than bundled repair. Quality allowances are bounded planning scenarios, not measured probabilities or precise expected losses. Internal transition hours times USD 50/hour represent existing capacity opportunity cost; they are not a second supplier invoice or incremental salaries. End-of-life cost and uncertain residual receipts are separate. Economic TCO, forecast project cash and supplier commitments are different views.

The base horizon is three years. A useful-life change still needs three years of service; include any replacement and its own terminal value rather than quietly comparing fewer service years. A longer service-cost illustration assumes later annual renewal/reprocurement and stated future rates; NS-27 itself remains a 12-month requirement.

[[Sources/Part_B_Learning_Library/06_datasets/cash_terms_inputs.csv|Cash terms]] give fractions and days rather than derived payment answers. The default deposit fraction 0 means no deposit. Requested fractions are unapproved scenario inputs, not authorizations. The 10% recoverable-tax assumption is simulated, not a legal determination. Model CSVs under `model/` contain completed analytical answers and should remain closed until feedback.
