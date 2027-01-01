---
id: "K-DATA"
type: "control"
domain: "Data and calculations"
module: "R0"
aliases: ["data quality", "spreadsheet controls", "raw data", "grain", "duplicate rows"]
source_ids: ["S-L04"]
requires: ["[[10_Knowledge/Define the spend question and control total]]"]
constrains: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]", "[[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows]]", "[[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps]]"]
uses_input: ["[[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it]]"]
produces: ["[[10_Knowledge/Clean and reconcile the spend ledger]]", "[[10_Knowledge/Define table grain, unique keys, and data quality dimensions]]"]
review_status: "source_checked"
last_verified: "2026-12-22"
---
# Keep raw data and reconcile a clean analysis

Choose what one row represents and what keys uniquely identify it. Keep an unchanged input snapshot and document transformations alongside the results. [[40_Sources/S-L04#Lines 30|S-L04 · 1.0 · L30–L37 · Decide the grain and keep the evidence]] · [[40_Sources/S-L04#Lines 38|S-L04 · 1.0 · L38–L45 · Clean the representation without inventing facts]]

## Work through it

Profile types, empty values, normalization rules, class mappings, and duplicate candidates. Preserve original identifiers in separate columns. Use a controlled lookup or join with uniqueness and unmatched checks. Record when a row is held for evidence. [[40_Sources/S-L04#Lines 46|S-L04 · 1.0 · L46–L58 · A controlled workflow - 25-minute planning block]] · [[40_Sources/S-L04#Lines 59|S-L04 · 1.0 · L59–L76 · Formula, filtering and lookup instructions]]

## Check the result

Reconcile source and cleaned row counts and monetary control totals. Test a hand-calculated row and review categories that cannot be supported. Keep the output reproducible from the same raw revision.

## Related decisions and evidence

- **Requires:** [[10_Knowledge/Define the spend question and control total|Define the spend question and control total]]
- **Constrains:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]] · [[20_Playbooks_and_Tools/Control Excel, Power Query, and ERP-assisted workflows|Control Excel, Power Query, and ERP-assisted workflows]] · [[30_Cases/M02 AR change, unallocated cash, and net-zero reconciliation traps|M02 AR change, unallocated cash, and net-zero reconciliation traps]]
- **Uses input:** [[20_Playbooks_and_Tools/Read the R3 100-row spend input and reconcile it|Read the R3 100-row spend input and reconcile it]]
- **Produces:** [[10_Knowledge/Clean and reconcile the spend ledger|Clean and reconcile the spend ledger]] · [[10_Knowledge/Define table grain, unique keys, and data quality dimensions|Define table grain, unique keys, and data quality dimensions]]
