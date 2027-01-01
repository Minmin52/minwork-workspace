# Simulated transaction source and correction cards

Version 1.0 | **SIMULATED** | For the independent R0 30-row analysis dataset only. This transcribed evidence pack supplies all confirmations needed for the designed resolvable errors. It is not a real invoice archive or authority to pay. Keep [[Sources/Part_A_Learning_Library/06_datasets/practice_transactions_raw.csv|raw rows]] unchanged.

## Scope and source rule

The raw export contains 30 rows from an independent synthetic transaction history for data-cleaning practice. It is neither the PR-G01/PO-G01 20-computer order nor the PO-S01 annual service. Its shipment charges, credit and repeated transaction line IDs are separate fictional records; never combine this set with the R1 framework pack. Every SRxx source card confirms the unaltered raw fields except the explicit corrections below. These are **provided simulated source facts**, not observations of real documents. Transaction date for every resolved record is November 4, 2026. Dataset FX-DATA-01 uses 1.10 USD/EUR and 1.00 USD/USD on that date. Prices/discounts apply to the row purchase unit; delivery is a one-time row charge. No tax is included in these net analytical amounts.

## Source confirmations and holds

| Source | Row | Evidence provided | Required treatment |
|---|---|---|---|
| SR01 | D01 | T001, S01, PC, 2 EACH at USD700,2%discount, delivery USD20 | Include after computation |
| SR02 | D02 | T002 ordinary cleaning,1 MONTH at USD1,200 | Include |
| SR03 | D03 | Supplier master ID is S01; export added spaces/lowercase | Standardize supplier to S01; log old/new |
| SR04 | D04 | Keyboard supply 3 PACK5 at USD50, delivery USD10 | Include;15 keyboards |
| SR05 | D05 | Original quantity is 2 packs; PACK5 confirmed | Store numeric quantity 2, not text"2 packs" |
| SR06 | D06 | T006 is a distinct valid monthly service line | Include; repeated supplier/price alone is not duplicate |
| SR07 | D07 | Price is 700 USD per EACH; export retained currency symbol | Store numeric 700; preserve source text |
| SR08 | D08 |1 PACK5 at EUR45; rateFX-DATA-01 | Include at USD1.10 per EUR |
| SR09 | D09 | Source currency USD; export field missing | Fill USD from confirmation, not from neighboring rows |
| SR10 | D10 | T010 is a distinct valid service line | Include |
| SR11 | D11 | Date is November 4,2026, not April 11 | Normalize to 2026-11-04; do not guess locale |
| SR12 | D12 | T012 PC line,1 EACH at USD700,2%discount | Include |
| SR13 | D13 | Source says 2 packs of 5 keyboards | ChangeUOM fromPACK to PACK5; factor 5 confirmed |
| SR14 | D14 | T014 PC line has no discount | Keep 0%; do not copy another row's 2% |
| SR15 | D15 | Service price is USD1,200, with comma as thousands separator | Convert price text to numeric 1200 |
| SR16 | D16 | T016 PC line is distinct and valid | Include |
| SR17 | D17 | Discount is 5 percent, not 0.05 percent | Store 5 in discount_pct; formula divides by 100 |
| SR18 | D18 |2 PACK5 at EUR45; rateFX-DATA-01 | Include at USD1.10 per EUR |
| SR19 | D19 | SupplierID S02; embedded export space is erroneous | Change"S 02" to S02; do not create new supplier |
| SR20 | D20 | T020 PC line is distinct and valid | Include |
| SR21 | D21 | Approved analytical credit for one previously billed cleaning month; signed quantity -1, price USD1,200; delivery 0 | Include USD-1,200; preserve sign and credit evidence |
| SR22 | D22 | T022 keyboard line is distinct and valid | Include |
| SR23 | D23 | T023 has line 1 PC1 EACH at USD700,2%discount | Include as PC line of multiline transaction |
| SR24 | D24 | T023 has line 2 KB1 PACK5 at USD50, no discount | Include; same transactionID does not duplicate D23's different item |
| SR25 | D25 | Currency is USD; lowercase is export variation | Standardize"usd" to USD |
| SR26 | D26 | Missing supplierID confirmed S02 by source | Fill S02 with source, not price-based guess |
| SR27 | D27 | T027 PC line is distinct and valid | Include |
| SR28 | D28 | Supplier wrote 2"UNIT"; no pack-content response received | HOLD; do not force item-master PACK5 onto source; base quantity and net amount remain blank pending clarification |
| SR29 | D29 | Price field absent; request to source owner is unanswered | HOLD; do not infer USD700 from other PC lines; amount remains blank |
| SR30 | D30 | T001 row was re-exported from SR01; no additional supply or liability | EXCLUDE_DUPLICATE from totals while retaining row and linked disposition |

These held facts are intentional outputs of the exercise, not missing authoring work. A complete analysis identifies the uncertainty, its potential impact, its owner and next action. The learner cannot close the holds by inventing a source response. Dana/source owner follows up; the assistant records a dated request and leaves dependent analysis conditional.

## Expected process evidence

Retain raw 30 rows; create a working 30-row table; record 11 field corrections with source; document 2 holds and 1 duplicate exclusion. Distinguish screening from a final decision. The final included-row total is a subtotal of verified usable records, not a claim that the original export is fully reconciled or that any amount is payable. Original raw totals are unsafe because units, numeric text, currency and missing amounts are mixed.
