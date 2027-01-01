# L04 - Model data, calculations and review guidance

Version 1.0 | **SIMULATED** | Open after attempting [[Sources/Part_A_Learning_Library/02_R0/L04_lesson.md|L04]].

The completed [[Sources/Part_A_Learning_Library/02_R0/L04_transactions_model.csv|30-row model]] retains every raw row and records its disposition. The [[Sources/Part_A_Learning_Library/02_R0/L04_change_log_model.csv|field change log]] records 11 supported corrections. Its values are not working spreadsheet formulas; the lesson supplies formula recipes and a manual route. Essential requirements are correct evidence-backed treatment, reproducible arithmetic and clear limits, not one particular software layout.

## Source decisions and corrections

| Row | Correction or decision | Source/reason |
|---|---|---|
| D03 | supplier_id ` s01 ` -> `S01` | SR03 confirms ID; formatting normalization |
| D05 | quantity `2 packs` -> numeric 2 | SR05 confirms 2 PACK5; quantity field must be numeric |
| D07 | unit_price `$700` -> numeric 700 | SR07 confirms price and USD |
| D09 | currency blank ->USD | SR09 supplies confirmation |
| D11 | date `11/04/26` ->`2026-11-04` | SR11 confirms November 4, not an assumed locale |
| D13 | purchase_uom `PACK` ->`PACK5` | SR13 confirms five keyboards per pack |
| D15 | unit_price `1,200` -> numeric 1200 | SR15 confirms thousands separator |
| D17 | discount_pct `5%` -> numeric 5 | SR17; schema stores whole percentages |
| D19 | supplier_id `S 02` ->`S02` | SR19 confirms embedded space error |
| D25 | currency `usd` ->`USD` | SR25 confirms standard currency code |
| D26 | supplier_id blank ->`S02` | SR26, not inference from price |
| D21 | Keep quantity -1 and net -1,200 | SR21 confirms a valid credit |
| D23/D24 | Keep both T023 lines | SR23/24 confirm PC and KB different item lines |
| D28 | HOLD; leave base quantity/amount blank | SR28 UNIT content unconfirmed; master factor cannot verify source |
| D29 | HOLD; leave price/amount blank | SR29 missing price unanswered; no invented 700 |
| D30 | EXCLUDE_DUPLICATE, preserve row | SR30 confirms re-export of D01 |

The 11 changes are field corrections; the three disposition decisions and valid credit/multiline decisions also need visible reasons. It is acceptable to record all decisions in one expanded log rather than split correction and exception logs. The number of log entries can then exceed 11; the same source-supported outcomes must remain.

Annotated model change entry: "D09; currency; original blank; corrected USD; source SR09; reason source-confirmed export omission; author learner; version v0.2; downstream effect: permits validated USD conversion, not automatic payment." Annotation: names old/new field, evidence and limit. "Filled USD because most rows are USD" is not equivalent evidence.

## Complete included-row numerical answers

Each calculation uses `[(quantity x purchase-unit price x (1-discount_pct/100)) + delivery] x USD/currency-unit`. Report cents; base quantities remain within their named item/UOM. Prices are per PACK5 for KB rows, not per keyboard.

| Row | Calculation in row currency, then FX | Net USD | Base quantity |
|---|---|---:|---|
| D01 | `(2 x 700 x.98+20)x 1` |1,392.00 |2 PC |
| D02 | `1 x 1200` |1,200.00 |1 MONTH |
| D03 | `1 x 700 x.98` |686.00 |1 PC |
| D04 | `3 x 50+10` |160.00 |15 KB |
| D05 | `2 x 50` |100.00 |10 KB |
| D06 | `1 x 1200` |1,200.00 |1 MONTH |
| D07 | `1 x 700 x.98` |686.00 |1 PC |
| D08 | `1 x 45 EUR x 1.10 USD/EUR` |49.50 |5 KB |
| D09 | `1 x 700 x.98` |686.00 |1 PC |
| D10 | `1 x 1200` |1,200.00 |1 MONTH |
| D11 | `2 x 50` |100.00 |10 KB |
| D12 | `1 x 700 x.98` |686.00 |1 PC |
| D13 | `2 x 50` |100.00 |10 KB |
| D14 | `1 x 700` |700.00 |1 PC |
| D15 | `1 x 1200` |1,200.00 |1 MONTH |
| D16 | `1 x 700 x.98` |686.00 |1 PC |
| D17 | `2 x 50 x.95` |95.00 |10 KB |
| D18 | `2 x 45 EUR x 1.10 USD/EUR` |99.00 |10 KB |
| D19 | `1 x 1200` |1,200.00 |1 MONTH |
| D20 | `1 x 700 x.98` |686.00 |1 PC |
| D21 | `-1 x 1200` | -1,200.00 | -1 MONTH |
| D22 | `1 x 50` |50.00 |5 KB |
| D23 | `1 x 700 x.98` |686.00 |1 PC |
| D24 | `1 x 50` |50.00 |5 KB |
| D25 | `1 x 50` |50.00 |5 KB |
| D26 | `1 x 1200` |1,200.00 |1 MONTH |
| D27 | `1 x 700 x.98` |686.00 |1 PC |

Independent checks: D01 has a USD 28 goods discount from USD 1,400, leaving USD 1,372 plus USD 20 delivery, or USD 1,392. D17 is USD 100 less USD 5, or USD 95. D21 remains minus USD 1,200, so six positive cleaning-month amounts of USD 7,200 less the credit give USD 6,000. The eight single discounted PC rows (D03, D07, D09, D12, D16, D20, D23 and D27) total USD 5,488. Add D01's USD 1,392 and D14's USD 700 to obtain the PC subtotal of USD 7,580. Explicit row counts protect against a plausible but incorrect manual subtotal.

## Reconciliations and useful summary

Disposition count: 27 INCLUDE + 2 HOLD + 1 EXCLUDE_DUPLICATE = 30 raw rows. All 30 row IDs remain in the model. The two held included-calculation fields are blank, not zero. D28 has a nominal extension of `2 UNIT x USD 50/UNIT = USD 100` as entered, but its base-unit contents are unconfirmed and it remains outside the normalized included subtotal. D29 also has a missing price, so its extension cannot be calculated from the supplied facts. Different missing facts can justify a hold for different reasons. No complete original-export total is certified.

| Supplier | PC net USD | KB net USD | CLN net USD | Included total USD |
|---|---:|---:|---:|---:|
| S01 Cedar Devices | 7,580.00 | 50.00 | 0.00 | 7,630.00 |
| S02 ClearPath Cleaning | 0.00 | 0.00 | 6,000.00 | 6,000.00 |
| S03 Keyline Accessories | 0.00 | 803.50 | 0.00 | 803.50 |
| Item totals | 7,580.00 | 853.50 | 6,000.00 | **14,433.50** |

Supplier sum: 7,630 + 6,000 + 803.50 = USD 14,433.50. Item sum: 7,580 + 853.50 + 6,000 = USD 14,433.50. Sum included row amounts independently to the same total. SUMIFS for S01 returns USD 7,630; S02 returns USD 6,000; S03 returns USD 803.50. A PivotTable with status INCLUDE, supplier in Rows, item in Columns and Sum of net_USD must match this grid. If it returns Count, correct numeric types and the value setting. After a source amount changes, refresh, verify the range and reconcile again.

Separate quantity report: PC 11 EACH; KB 85 EACH; CLN 5 net MONTH after credit. Those are different item quantities, not 101 interchangeable units. KB quantity check: 3 + 2 + 1 + 2 + 2 + 2 + 2 + 1 + 1 + 1 = 17 PACK5, or 85 keyboards. PC quantity is two plus nine singles, or 11. Cleaning quantity is six positive months minus one credit, or five. These quantities do not replace the R1 order for 20 computers or the annual cleaning service.

## Model data-quality handover

"The checked subset contains 27 usable exported lines with net USD 14,433.50 at the simulated November 4, 2026 dataset rates. All 30 raw IDs remain. Eleven field corrections have source cards. D30 is excluded as a confirmed re-export; D21 is a valid credit; D23 and D24 are different items on T023. D28 has unconfirmed UNIT content and D29 has an unconfirmed missing price, so their dependent amounts remain blank and contribute to no subtotal. Dana and the source owner should obtain the written pack definition and price evidence. The assistant should record reply status and rerun totals only after verified correction. This is an analytical subtotal, not a complete ledger reconciliation or payment authorization. The synthetic history is separate from the R1 framework pack."

Essential requirements: correct total and scope, raw preservation, held facts, reasons, owners, next actions and authority limit. An acceptable alternative uses separate included-subtotal and unresolved-record sections. Do not fabricate a full total. An optional guess must be prominently labeled a sensitivity and must never replace the held disposition or be represented as source evidence.

## Exception response

Model reply: "I can finish the supported analysis today, but I cannot record an unconfirmed pack definition or price as fact. SR28 and SR29 provide no confirmation. SR21 confirms the negative credit and SR23/SR24 confirm two valid item lines, so removing them would contradict evidence. I will retain the holds, send clarification requests to the source owner, and report the included subtotal with its limits. Changes need source evidence, review and a versioned log."

Each following impact is independent of the others:

- Dropping the valid negative USD 1,200 credit raises the subtotal to USD 15,633.50.
- Including D30 again raises it to USD 15,825.50.
- Dropping only D24's valid KB line reduces it to USD 14,383.50.

Check each by adding to or subtracting from USD 14,433.50. These impacts show why tidy-looking data can change a commercial conclusion. No amount for D28 or D29 is accepted until clarification. Although 2 x 50 is a numerical expression, its commercial unit meaning in D28 is unverified.

## Scoring, errors and remediation

Twenty internal practice points:

- Source-backed corrections, 5: all 11 supported field corrections earn five points; deduct half a point for each missed or unsupported correction, to a minimum of zero.
- Disposition and traceability, 5: retain all 30 rows (1); hold D28 and D29 correctly (2); exclude D30 with a source (1); preserve the credit and multiline transaction (1).
- Calculations and summary, 6: correct row amounts (2); FX and discount basis (1); supplier/item grand totals agree (2); separate quantity UOMs (1).
- Judgment and communication, 4: honest limited subtotal (1); owner and action (1); refusal to invent evidence (1); revision trail and authority limit (1).

Target 16/20, with fabricated evidence and decision-changing formula, unit or duplicate errors corrected. Score a correct manual equivalent the same as a spreadsheet.

Frequent incorrect responses include treating D30 as a new payable; deleting D24 because T023 repeats; making the credit positive; treating five keyboards as five packs; assigning D28 a master factor without confirmation; copying 700 into D29; summing EUR 45 as USD 45; dividing a five-percent discount twice by 100; and calling 27 included lines 27 approved invoices. Repair the input or logic, rerun affected totals and explain the change in scope.

Remediation mini-set, independent of the 30-row history: X1 is invoice AA, item PC, one EACH at USD 100. X2 is a confirmed re-export of X1. X3 is a confirmed credit of minus one EACH at USD 20. No discount, delivery, tax or FX applies. Retain all three rows; include X1 at USD 100 and X3 at minus USD 20; exclude X2 with its reason. Included subtotal is USD 80. If a fourth row X4 with a missing price is added, retain it on hold with a blank amount. The subtotal stays USD 80 and does not become a complete four-row total. Explain why source confirmation determined treatment, then redo the failed part of the main exercise without looking at its model.
