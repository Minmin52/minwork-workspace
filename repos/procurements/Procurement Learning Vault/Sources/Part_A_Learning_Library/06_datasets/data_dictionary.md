# R0 dataset dictionary and import guide

Version 1.0 | **SIMULATED** | All CSVs in this R0 set have a final `simulation` column equal to `SIMULATED`. Currency rates are teaching assumptions; no current market or tax claim is made.

## Files and grain

- [[Sources/Part_A_Learning_Library/06_datasets/practice_quotes.csv|practice_quotes.csv]]: three original computer offers Q-A/Q-B/Q-C. One row per quote; read alongside [[Sources/Part_A_Learning_Library/05_shared/quote_correspondence.md|quote correspondence]]. Date, quantity and charge values exactly match that source. Quotes compare 20 computers and do not authorize award.
- [[Sources/Part_A_Learning_Library/06_datasets/practice_transactions_raw.csv|practice_transactions_raw.csv]]: exactly **30 source-export rows**, D01-D30. One row represents an exported transaction line, not necessarily one unique invoice or one payable. This independent synthetic history exists only for data-cleaning practice. It is not the PR-G01/PO-G01 20-computer order or PO-S01 annual service. Its charges, credit and repeated transaction line IDs are separate fictional records; never combine them with the R1 framework pack.
- [[Sources/Part_A_Learning_Library/06_datasets/item_master.csv|item_master.csv]]: one row per unique item ID with approved exercise purchase UOM/base factor. PC=computer EACH; KB=keyboard PACK5, five each; CLN=cleaning MONTH. Item masters are mappings, not permission to overwrite an unconfirmed source UOM.
- [[Sources/Part_A_Learning_Library/06_datasets/supplier_master.csv|supplier_master.csv]]: one row per unique supplier ID, used for exact name lookup. S01=Cedar Devices, S02=ClearPath Cleaning, S03=Keyline Accessories. A supplier can supply more than one item.
- [[Sources/Part_A_Learning_Library/06_datasets/fx_rates.csv|fx_rates.csv]]: USD per quoted-currency unit for the dataset's November 4, 2026 comparison. USD1.00, EUR1.10; fictional rate reference FX-DATA-01. These dates differ intentionally from the November 2 quote-comparison dates.
- [[Sources/Part_A_Learning_Library/06_datasets/transaction_source_notes.md|transaction_source_notes.md]]: source-confirmed correction cards, valid credit/multiline explanations and unresolved-field instructions. Read before deciding whether a row can be totaled.
- Model answer outputs are in [[Sources/Part_A_Learning_Library/02_R0/L04_transactions_model.csv|L04_transactions_model.csv]] and [[Sources/Part_A_Learning_Library/02_R0/L04_change_log_model.csv|L04_change_log_model.csv]]. Keep closed until feedback.

## Raw transaction fields, in column order

| Column | Field | Meaning and control |
|---|---|---|
| A | row_id | Immutable export row ID; all 30 must remain traceable |
| B | transaction_id | Commercial transaction reference; can repeat for legitimate different item lines |
| C | date | Transaction date; target ISO YYYY-MM-DD after source confirmation |
| D | supplier_id | Unique master key; retain original text and document standardization |
| E | item_id | Item master key; PC, KB or CLN |
| F | quantity | Signed number of purchase units; negative can be a valid confirmed credit |
| G | purchase_uom | EACH, PACK5 or MONTH when confirmed; UNIT is intentionally unresolved |
| H | unit_price | Price per stated purchase UOM in the row's currency; never infer a missing price |
| I | currency | USD or EUR after confirmation; do not sum mixed currencies directly |
| J | discount_pct | Whole-number percentage of goods/service amount: 2 means 2%, not 0.02%; delivery receives no discount in this dataset |
| K | delivery | One charge in row currency; not a per-unit rate |
| L | source_ref | Simulated source-card reference SR01-SR30 |
| M | simulation | SIMULATED; no real trading or payment evidence |

For included rows: `net quoted currency = quantity x unit_price x (1 - discount_pct/100) + delivery`. Convert the full result using USD per currency unit. This dataset reports net amounts only; no tax field or gross-payment calculation is present. A negative credit's delivery is zero as explicitly recorded. Base quantities can be summed only within the same base UOM/item grouping; do not add computers, keyboards and months into a meaningful physical total.

Candidate duplicate business key: normalized supplier_id + transaction_id + item_id. The key is a screening rule for this dataset, followed by source review; it is not a universal invoice-duplicate rule. D23/D24 are valid different item lines of T023. D30 is a confirmed re-export of D01. Similar amounts from one supplier alone do not prove duplication.

## Learner-clean and model fields

Retain raw columns, then add disposition status, reason, base quantity, FX and net USD in a separate working table. The model file has status, disposition_reason, base_quantity, fx_usd_per_currency_unit and net_usd before its final simulation column. It preserves all 30 rows. `INCLUDE` means usable for this analysis, not authorized for payment; `HOLD` means essential fact unconfirmed and amount left blank; `EXCLUDE_DUPLICATE` means excluded from totals with preserved evidence. Zero and blank are different.

The model's change log lists 11 source-supported field corrections. Status decisions for D28-D30 are visible in the model file and its solutions; a learner may include them as additional decision-log rows. At least old value, new value, field, source, reason, author and version must remain traceable.

## Import and tool-free route

Preserve a read-only raw copy before working. Import CSV as UTF-8 comma-delimited text with headers; inspect dates/IDs before allowing automatic conversion. A quoted `1,200` is one price field containing a comma, not two fields. CSV stores text/values, not a working formula model, formatting, or an interactive PivotTable. Save a learner-created workbook in a suitable workbook format if you want to retain those features. [Microsoft: CSV format limitations](https://support.microsoft.com/en-us/excel/excel-formatting-and-features-that-are-not-transferred-to-other-file-formats)

Without spreadsheet software, draw the same columns, copy the 30 rows, annotate corrections using the source cards, calculate the 27 included values with a calculator, and group them by supplier/item. L04 supplies the same reasoning and checks for both routes. No paid product is required.
